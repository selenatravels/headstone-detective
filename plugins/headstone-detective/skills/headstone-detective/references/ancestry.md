# Ancestry: prepare, don't automate

## Why

Ancestry's Terms and Conditions (effective 12 May 2026, section 1.3) say users
agree "not to access, acquire, copy, or monitor any portion of the Services by
any manual, automated, or programmatic method that exceeds the intended
standard human use of the Services" and not "to use any data or content from
the Services to train, develop, or fine-tune any machine learning model,
algorithm, or artificial intelligence system". The same terms cover Find a
Grave, Fold3 and Newspapers.com.
Source: https://www.ancestry.com/legal/terms.aspx

So this skill never drives Ancestry. It hands the user text to paste and the
steps to follow. Ancestry's menus change, so describe the steps in general
terms and let the user adapt them.

## What to give the user

For each person, a block like this:

```
PERSON: [Full name as in their tree] ([birth year]–[death year])

FACTS TO ADD OR CORRECT
- Death: [day month year], [place]
  Source: [short citation]
- Burial: [cemetery], [town, county, province/state]
  Source: headstone photo, [date taken]; Find a Grave memorial [ID]
- Birth: [day month year] (from death registration; stone says [what it says])
  Source: [short citation]

SOURCE CITATION (paste into the source's citation or notes field)
[full Evidence Explained-style citation from citation-templates.md]

NOTE (optional, paste into a note or story)
[2–4 sentences: what the stone says, what the records say, how the
difference was resolved]

MEDIA
- Upload your headstone photo to this person. Check its GPS first.
```

## Steps for the user (general)

1. Open the person in your tree.
2. Edit or add each fact above, keeping the old value as an alternate fact if
   it came from another source.
3. Add a source to each fact and paste the citation.
4. Add the headstone photo as media, and the note if you want it.
5. If you made the change because a record disagreed with an Ancestry hint,
   you can leave the hint unaccepted.
