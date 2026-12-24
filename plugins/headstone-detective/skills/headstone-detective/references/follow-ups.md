# Follow-ups after the findings

Each of these goes to other people or the public. Get it ready, show the user
exactly what will go out, and wait for their yes. The user signs in to their
own accounts; never handle their password.

## 1. Suggest a sourced edit on Find a Grave

Find a Grave sends suggested edits to the memorial's manager, who accepts or
declines them.

1. Change only what the evidence supports. One fact per edit is easiest for a
   manager to accept.
2. Write a short, polite source note, e.g.:

   > Birth date correction to 5 Jan 1833. Source: [jurisdiction] death
   > registration for [name], [place], [year], [book/file], [number]. It gives
   > the birth date as 5 Jan 1833 and age at death as 91 years 9 months, which
   > agrees with the obituary on this memorial.

3. Show the user: the memorial, the field, old value → new value, and the note.
4. On their yes, open the memorial in their Chrome, use **Suggest Edits**, fill
   in the change and the note, and let them press the save button, or press it
   only on their yes.
5. Afterwards, check the user's sent suggestions to confirm it's pending. Don't
   submit twice.

## 2. Add the user's photo to a memorial

1. Use the user's own photo only. Never upload someone else's photo.
2. Check the photo first: is it the right stone, readable, not blurry? If the
   memorial already has a good photo of this stone, ask whether theirs adds
   anything (clearer, newer, the back or a footstone).
3. Remind them that the photo may carry GPS and date data (run
   `scripts/photo_info.py`) and that posting makes the photo public.
4. Show: the memorial, the photo, the photo type (usually "Grave"), and any
   caption (e.g. "Photographed [date] by [name]").
5. On their yes, add it with **Add Photos**, then check the photos count went
   up.

## 3. Create a new memorial

Only after searching and finding none. Check the cemetery's memorial list for
spelling variants and the spouse's memorial, which may already link to this
person. Fill in only what the stone and records support, add sources in the
bio, show the full draft, and create it only on their yes.

## 4. Update an online family tree (Ancestry and others)

Don't automate Ancestry. Prepare the update for the user to paste in
themselves; see `ancestry.md` for the format. For other tree sites (FamilySearch
Family Tree, WikiTree, MyHeritage), do the same unless the user asks otherwise
and the site allows it: paste-ready facts, a citation for each, and the steps.

## 5. Save the research

Write the report from `../assets/report-template.md` to a file the user can keep
(Markdown or a document), with the citations and the search log. Ask where to
save it.
