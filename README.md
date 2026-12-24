# Headstone Detective

A free skill for Claude that helps family historians turn a photo of a
headstone into sourced research. You use it with your own Claude account.
Nobody else pays for your use, and it costs nothing to install.

## What it does

1. **Reads your photo.** Claude transcribes the inscription line by line,
   marks worn or unclear characters, and lists what's missing or doubtful
   (worn digits, ages that don't add up, no maiden name, no full dates).
   If the photo file still holds its date and GPS location, a small script
   reads them.
2. **Asks before researching.** You see what Claude found and decide whether
   it should look for answers.
3. **Researches the gaps** in free official vital records for the province or
   state, on Find a Grave, and in other free sources such as FamilySearch.
4. **Shows the findings:** stone vs memorial vs record, which source is
   stronger and why, unsourced memorial claims, leads, a search log, and
   *Evidence Explained*-style citations.
5. **Asks what you want to do next**, for example:
   - suggest a sourced correction to a Find a Grave memorial,
   - add your photo to the memorial,
   - create a memorial if none exists,
   - get paste-ready facts and citations for your Ancestry or other online tree,
   - save the report.

Nothing is posted, edited or uploaded without your yes at that step. You sign
in to your own accounts; Claude never asks for your passwords.

## What you need

- **A Claude account.** Skills work on all Claude plans, and the claude.ai
  setting for code execution must be on.
- **For Find a Grave lookups: Google Chrome with the Claude in Chrome
  extension.** Find a Grave blocks automated access from Claude's own tools,
  so Claude looks things up in your Chrome instead. Claude in Chrome needs a
  paid plan (Pro, Max, Ultra, Team or Enterprise). Without it, Claude tells you
  what to search and you paste the memorial link back.
- **Optional:** a free FamilySearch account.

## Install on claude.ai or the Claude desktop app (easiest)

1. Download the latest `headstone-detective-vX.Y.Z.zip` from the [Releases page](https://github.com/selenatravels/headstone-detective/releases). Don't unzip it.
2. Make sure code execution is turned on in your Claude settings.
3. Go to **Customize > Skills** (https://claude.ai/customize/skills) and add
   the skill by uploading the zip.
4. Turn the skill on in the list.
5. Start a chat, attach a headstone photo, and ask "Can you research this
   headstone?"

## Install in Claude Code (plugin)

In a Claude Code session, run:

```
/plugin marketplace add selenatravels/headstone-detective
/plugin install headstone-detective@headstone-detective-tools
```

If you don't have a GitHub SSH key and the install fails, set
`CLAUDE_CODE_PLUGIN_PREFER_HTTPS=1` and try again.

You can also copy the `headstone-detective` folder into `~/.claude/skills/`.

## Getting the photo's date and location

Many apps remove a photo's date and GPS when you share it (texts, social
media, some uploads, screenshots). To keep them, send the original file: on a
computer, attach it from your photos folder; from a phone, use a "share as
file" or "original size" option, or email it as an attachment at actual size.

**Privacy:** GPS shows exactly where a photo was taken. Check it before you
post a photo anywhere public.

## Respecting the sites you use

Find a Grave and Ancestry share Ancestry's Terms and Conditions, which allow
only normal human use and forbid using their content to train AI. This skill
looks up only the people on your stone, one search at a time, and never
automates Ancestry: for your tree, it gives you text to paste in yourself.

## What's inside

```
headstone-detective/
├── SKILL.md                         the workflow Claude follows
├── scripts/photo_info.py            reads photo date and GPS
├── references/vital-records-sources.md
├── references/find-a-grave.md
├── references/follow-ups.md
├── references/ancestry.md
├── references/citation-templates.md
└── assets/report-template.md
```

## Contributing

Ideas, fixes and new free records sources are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## What's changed

See [CHANGELOG.md](CHANGELOG.md) for what each release adds or fixes.

## Not affiliated

This project isn't affiliated with or endorsed by Find a Grave, Ancestry,
FamilySearch, Anthropic or any archive it mentions. Names are used only to
describe what the skill works with.

## License

MIT. See `LICENSE`.
