# Contributing to Headstone Detective

Thanks for helping other family historians. Headstone Detective is free and
always will be.

## Ways to help

- **Add a free records source.** Know a free vital-records site for a
  province, state or country? Add it to
  `plugins/headstone-detective/skills/headstone-detective/references/vital-records-sources.md`
  with its address and what it covers (record types and years). Please check
  the address works first.
- **Report a problem.** Open an issue saying what you asked Claude, what you
  expected, and what happened. Leave out living people's details.
- **Suggest an improvement.** Open an issue describing the change and why it
  would help researchers.

## Ground rules for changes

- Keep every step that posts, edits or uploads waiting for the user's yes.
- Don't add anything that automates Ancestry or bulk-downloads from Find a
  Grave. Both are covered by Ancestry's Terms and Conditions, which allow only
  normal human use.
- Don't add URLs you haven't checked, and don't put passwords, keys or other
  credentials anywhere in the skill.
- Use made-up people in examples, unless the family has agreed.

## Making a release (maintainer)

1. Update the version in `plugins/headstone-detective/.claude-plugin/plugin.json`.
2. Add a section for the new version at the top of `CHANGELOG.md`.
3. Build the zip: `tools/build-zip.sh` (it writes
   `dist/headstone-detective-vX.Y.Z.zip`, using the version from plugin.json).
4. On GitHub, open Releases, choose "Draft a new release", create the tag
   `vX.Y.Z`, paste that version's CHANGELOG section as the notes, attach the
   zip, and publish.

By contributing, you agree that your contribution is released under the
project's MIT License.
