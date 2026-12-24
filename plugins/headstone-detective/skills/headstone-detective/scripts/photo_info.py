#!/usr/bin/env python3
"""Read the date taken and GPS location from a headstone photo.

Usage:
    python3 photo_info.py PHOTO [PHOTO ...] [--json]

Works with the Python standard library alone. It reads EXIF from JPEG,
HEIC/HEIF, PNG, TIFF and most camera files by finding the EXIF (TIFF)
block inside the file. If Pillow is installed it is used as a second try.

What it prints for each photo:
  - date and time taken (DateTimeOriginal), with the time-zone offset if the
    camera recorded one
  - latitude and longitude in decimal degrees, altitude, and GPS date/time
  - camera make and model
  - an OpenStreetMap link to the spot, when GPS is present

Privacy: GPS shows exactly where a photo was taken. Check it before you
share a photo or post it anywhere public.

License: MIT (see the LICENSE file that came with this skill).
"""

import json
import struct
import sys

# EXIF tag numbers
TAG_EXIF_IFD = 0x8769
TAG_GPS_IFD = 0x8825
TAG_MAKE = 0x010F
TAG_MODEL = 0x0110
TAG_DATETIME = 0x0132
TAG_ORIENTATION = 0x0112
TAG_DATETIME_ORIGINAL = 0x9003
TAG_DATETIME_DIGITIZED = 0x9004
TAG_OFFSET_TIME_ORIGINAL = 0x9011
TAG_PIXEL_X = 0xA002
TAG_PIXEL_Y = 0xA003

GPS_LAT_REF = 0x0001
GPS_LAT = 0x0002
GPS_LON_REF = 0x0003
GPS_LON = 0x0004
GPS_ALT_REF = 0x0005
GPS_ALT = 0x0006
GPS_TIMESTAMP = 0x0007
GPS_DATESTAMP = 0x001D

TYPE_SIZES = {1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 6: 1, 7: 1, 8: 2, 9: 4, 10: 8, 11: 4, 12: 8}


class TiffReader:
    """Minimal reader for the TIFF structure that holds EXIF data."""

    def __init__(self, data):
        self.data = data
        order = data[:2]
        if order == b"II":
            self.end = "<"
        elif order == b"MM":
            self.end = ">"
        else:
            raise ValueError("not a TIFF header")
        if struct.unpack(self.end + "H", data[2:4])[0] != 42:
            raise ValueError("bad TIFF magic number")
        self.first_ifd = struct.unpack(self.end + "I", data[4:8])[0]

    def _unpack(self, fmt, offset):
        size = struct.calcsize(self.end + fmt)
        if offset < 0 or offset + size > len(self.data):
            raise ValueError("offset out of range")
        return struct.unpack(self.end + fmt, self.data[offset:offset + size])

    def read_ifd(self, offset):
        """Return {tag: value} for one IFD. Bad entries are skipped."""
        entries = {}
        if offset <= 0 or offset + 2 > len(self.data):
            return entries
        (count,) = self._unpack("H", offset)
        if count > 1000:
            return entries
        for i in range(count):
            pos = offset + 2 + i * 12
            try:
                tag, typ, n = self._unpack("HHI", pos)
                entries[tag] = self._value(typ, n, pos + 8)
            except (ValueError, struct.error, ZeroDivisionError):
                continue
        return entries

    def _value(self, typ, n, value_pos):
        size = TYPE_SIZES.get(typ)
        if size is None:
            raise ValueError("unknown type")
        total = size * n
        if total > 4:
            (ptr,) = self._unpack("I", value_pos)
            start = ptr
        else:
            start = value_pos
        if start + total > len(self.data):
            raise ValueError("value out of range")
        raw = self.data[start:start + total]
        if typ == 2:  # ASCII
            return raw.split(b"\x00", 1)[0].decode("utf-8", "replace").strip()
        if typ in (1, 7):
            return list(raw)
        if typ == 3:
            return list(struct.unpack(self.end + "H" * n, raw))
        if typ == 4:
            return list(struct.unpack(self.end + "I" * n, raw))
        if typ == 9:
            return list(struct.unpack(self.end + "i" * n, raw))
        if typ in (5, 10):
            fmt = "I" if typ == 5 else "i"
            nums = struct.unpack(self.end + fmt * (2 * n), raw)
            out = []
            for k in range(n):
                num, den = nums[2 * k], nums[2 * k + 1]
                out.append(num / den if den else None)
            return out
        return list(raw)


def find_tiff_block(data):
    """Find the EXIF TIFF block in a JPEG, HEIC, PNG, TIFF or similar file."""
    # Plain TIFF (and many raw camera files) start with the TIFF header.
    if data[:4] in (b"II*\x00", b"MM\x00*"):
        return data
    # JPEG APP1, HEIC Exif item and WebP EXIF chunk all use this marker.
    idx = data.find(b"Exif\x00\x00")
    while idx != -1:
        block = data[idx + 6:]
        if block[:4] in (b"II*\x00", b"MM\x00*"):
            return block
        idx = data.find(b"Exif\x00\x00", idx + 1)
    # PNG keeps EXIF in an eXIf chunk with no "Exif" marker.
    idx = data.find(b"eXIf")
    if idx != -1:
        block = data[idx + 4:]
        if block[:4] in (b"II*\x00", b"MM\x00*"):
            return block
    return None


def dms_to_decimal(dms, ref):
    if not dms or len(dms) < 3 or any(v is None for v in dms[:3]):
        return None
    value = dms[0] + dms[1] / 60.0 + dms[2] / 3600.0
    if isinstance(ref, str) and ref.upper() in ("S", "W"):
        value = -value
    return round(value, 6)


def parse_exif(data):
    block = find_tiff_block(data)
    if block is None:
        return None
    tiff = TiffReader(block)
    ifd0 = tiff.read_ifd(tiff.first_ifd)
    exif = {}
    gps = {}
    if TAG_EXIF_IFD in ifd0 and ifd0[TAG_EXIF_IFD]:
        exif = tiff.read_ifd(ifd0[TAG_EXIF_IFD][0])
    if TAG_GPS_IFD in ifd0 and ifd0[TAG_GPS_IFD]:
        gps = tiff.read_ifd(ifd0[TAG_GPS_IFD][0])
    return ifd0, exif, gps


def summarize(ifd0, exif, gps):
    info = {}
    taken = exif.get(TAG_DATETIME_ORIGINAL) or exif.get(TAG_DATETIME_DIGITIZED)
    if taken:
        info["date_taken"] = taken
        info["date_source"] = "DateTimeOriginal"
    elif ifd0.get(TAG_DATETIME):
        # File-change date, often set by editing apps. Weaker evidence.
        info["date_taken"] = ifd0[TAG_DATETIME]
        info["date_source"] = "DateTime (may be the date the file was edited, not taken)"
    if exif.get(TAG_OFFSET_TIME_ORIGINAL):
        info["time_zone_offset"] = exif[TAG_OFFSET_TIME_ORIGINAL]
    for tag, key in ((TAG_MAKE, "camera_make"), (TAG_MODEL, "camera_model")):
        if ifd0.get(tag):
            info[key] = ifd0[tag]
    if exif.get(TAG_PIXEL_X) and exif.get(TAG_PIXEL_Y):
        info["pixels"] = "%s x %s" % (exif[TAG_PIXEL_X][0], exif[TAG_PIXEL_Y][0])

    lat = dms_to_decimal(gps.get(GPS_LAT), gps.get(GPS_LAT_REF))
    lon = dms_to_decimal(gps.get(GPS_LON), gps.get(GPS_LON_REF))
    if lat is not None and lon is not None and not (lat == 0 and lon == 0):
        info["latitude"] = lat
        info["longitude"] = lon
        info["map_link"] = (
            "https://www.openstreetmap.org/?mlat=%s&mlon=%s#map=18/%s/%s" % (lat, lon, lat, lon)
        )
        alt = gps.get(GPS_ALT)
        if alt and alt[0] is not None:
            below = gps.get(GPS_ALT_REF) in ([1], 1)
            info["altitude_m"] = round(-alt[0] if below else alt[0], 1)
    if gps.get(GPS_DATESTAMP):
        stamp = gps[GPS_DATESTAMP]
        t = gps.get(GPS_TIMESTAMP)
        if t and len(t) == 3 and None not in t:
            stamp += " %02d:%02d:%02d UTC" % (int(t[0]), int(t[1]), int(t[2]))
        info["gps_date_time"] = stamp
    return info


def pillow_fallback(path):
    """Second try with Pillow, when it is installed."""
    try:
        from PIL import Image  # noqa: WPS433
    except ImportError:
        return None
    try:
        try:
            import pillow_heif  # optional HEIC support
            pillow_heif.register_heif_opener()
        except ImportError:
            pass
        with Image.open(path) as img:
            exif = img.getexif()
            if not exif:
                return None
            ifd0 = dict(exif)
            sub = dict(exif.get_ifd(TAG_EXIF_IFD)) if TAG_EXIF_IFD in exif else {}
            gps_raw = dict(exif.get_ifd(TAG_GPS_IFD)) if TAG_GPS_IFD in exif else {}
        def norm(v):
            if isinstance(v, tuple):
                return [float(x) for x in v]
            return [v] if isinstance(v, (int, float)) else v
        def wrap(d):
            out = {}
            for k, v in d.items():
                if isinstance(v, str):
                    out[k] = v.strip("\x00 ").strip()
                elif isinstance(v, (tuple, int, float)):
                    out[k] = norm(v)
                else:
                    try:
                        out[k] = [float(v)]
                    except (TypeError, ValueError):
                        out[k] = v
            return out
        return summarize(wrap(ifd0), wrap(sub), wrap(gps_raw))
    except Exception:  # Pillow could not read the file
        return None


def read_photo(path):
    result = {"file": path}
    try:
        with open(path, "rb") as fh:
            data = fh.read()
    except OSError as err:
        result["error"] = "could not open file: %s" % err
        return result
    info = None
    try:
        parsed = parse_exif(data)
        if parsed:
            info = summarize(*parsed)
    except (ValueError, struct.error):
        info = None
    if not info or ("latitude" not in info and "date_taken" not in info):
        alt = pillow_fallback(path)
        if alt and (alt.get("latitude") is not None or alt.get("date_taken")):
            info = alt
    info = info or {}
    result.update(info)
    if "latitude" not in info:
        result["gps_note"] = (
            "No GPS location in this file. The camera may not have saved it, or the "
            "app used to send the photo may have removed it."
        )
    if "date_taken" not in info:
        result["date_note"] = (
            "No date taken in this file. Sharing apps often remove it. "
            "Ask the person when they took the photo."
        )
    return result


def print_human(r):
    print("Photo: %s" % r["file"])
    if "error" in r:
        print("  " + r["error"])
        return
    if "date_taken" in r:
        line = "  Date taken: %s" % r["date_taken"]
        if r.get("time_zone_offset"):
            line += " (UTC offset %s)" % r["time_zone_offset"]
        print(line)
        if r.get("date_source", "").startswith("DateTime ("):
            print("  Note: " + r["date_source"])
    else:
        print("  Date taken: not found. " + r["date_note"])
    if "latitude" in r:
        print("  Location: %s, %s" % (r["latitude"], r["longitude"]))
        if "altitude_m" in r:
            print("  Altitude: %s m" % r["altitude_m"])
        print("  Map: %s" % r["map_link"])
        print("  Privacy: this shows exactly where the photo was taken.")
    else:
        print("  Location: not found. " + r["gps_note"])
    if r.get("gps_date_time"):
        print("  GPS clock: %s" % r["gps_date_time"])
    cam = " ".join(x for x in (r.get("camera_make"), r.get("camera_model")) if x)
    if cam:
        print("  Camera: %s" % cam)


def main(argv):
    as_json = "--json" in argv
    paths = [a for a in argv if a != "--json"]
    if not paths:
        print(__doc__.strip().splitlines()[2])
        return 2
    results = [read_photo(p) for p in paths]
    if as_json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print_human(r)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
