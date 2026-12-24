# Changelog

All notable changes to Headstone Detective are listed here, newest first.
Versions follow [Semantic Versioning](https://semver.org): a new first number
means a big change in how it works, a new middle number adds features, and a
new last number fixes problems.

## [0.1.0] - 2026-12-24

First release.

### Added

- Reads a headstone photo: line-by-line transcription, worn or unclear
  characters marked, and a list of what's missing or doubtful.
- Reads the photo's date taken and GPS location when the file still has them,
  and explains how to send the original file when they've been removed.
- Asks before researching, then checks free official vital records, Find a
  Grave and other free sources.
- Findings report: stone vs memorial vs record, unsourced memorial claims,
  leads, a search log and Evidence Explained-style citations.
- Follow-ups that each wait for the user's yes: a sourced Find a Grave edit,
  adding the user's photo, creating a memorial, paste-ready text for Ancestry
  or another tree, or saving the report.
- Starter list of free vital-record sources for Canadian provinces and several
  US states.
- Install as a zip in Claude (Customize > Skills) or as a Claude Code plugin.
