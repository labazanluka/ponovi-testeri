# Brief: Ponovi, a study app for high-school students

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
This brief adds what is special about Ponovi.

## What the app is
Ponovi (Croatian for "repeat") helps a high-school student learn a lesson by
active recall. The student adds study material (pasted text, a PDF or photos of
textbook pages), the app finds the important facts and turns them into
multiple-choice and open questions, cards, a timed exam and a script. The UI is
in Croatian and English. There is a short first-run introduction (onboarding)
before the main screen. Professors named after flowers (Mak, Mimoza, Perunika,
Trn, Djetelina) "teach" the student; that is intended, not a bug.

## Hard rules for this app (they win over anything else)
- Stay a guest. Do NOT create an account, do NOT sign in, do NOT type any
  e-mail address or password. If the app asks you to sign in for a feature,
  note what it asked and go back: that is not a bug by itself.
- Do NOT start anything that uses AI. If a dialog asks for consent to send
  your material to AI, or offers an AI teacher, AI grading or "generate with
  AI", decline it (No, Cancel, Not now, Back). Write down where it appeared.
  Never type a real person's name anywhere; if the app asks for your name,
  use your persona id.
- Do not use "Delete account", "Erase all data" or restore from a backup.
- Sample content is labelled "Primjer" (example). Using it is fine and expected.

## Lesson to paste
When you add a lesson by pasting text, use this text exactly (subject:
Povijest, unit: Rani srednji vijek, title: Karlo Veliki). Paste it in one go.

Karlo Veliki bio je franački kralj iz dinastije Karolinga. Na prijestolje je
došao 768. godine. Ratovao je protiv Langobarda, Sasa i Avara te znatno proširio
Franačko Kraljevstvo. Na Božić 800. godine papa Lav III. okrunio ga je u Rimu za
cara. Njegova prijestolnica bio je Aachen. Za njegove vladavine došlo je do
karolinške renesanse: osnivale su se škole pri samostanima i katedralama, a
prepisivale su se stare knjige. Carstvo je podijelio na grofovije kojima su
upravljali grofovi, a nadzirali su ih carski izaslanici. Umro je 814. godine.
Verdunskim ugovorom 843. godine njegovi su unuci podijelili carstvo na tri dijela.

If the app cannot make questions from it without AI, use the sample lesson
(Primjer, Karlo Veliki) for practice instead, and note what blocked you.

## What to cover (as your persona would)
1. Onboarding from the first screen to Home. Read every screen.
2. Add a lesson (pasted text above), choose or create a subject and unit.
3. Practise: answer at least 5 questions, get one wrong on purpose and read the
   explanation. Try the recall buttons (Ne znam / Mislim da znam / Znam).
4. Open cards (kartice) and the timed exam (ispit) for the same lesson.
5. Open Postavke (the gear): change the theme or colour, switch the language
   to English and back, and check every screen you visit for text left in the
   other language.
6. Leave the app or reload, come back, and check that your lesson and progress
   are still there.

Pay special attention to: Croatian text cut off or overflowing (Croatian words
are long), buttons hidden under the keyboard or the home bar, the floating
glass menu at the bottom covering content, untranslated text, and anything a
16-year-old would not understand.

## Budget for this app
This run is meant to be thorough: use about 60 actions instead of 30, and
cover every point of "What to cover" before writing the report. Look at each
screenshot closely (edges, the bottom bar, long Croatian words, contrast)
before the next action.

## Report language
Write `report.md` and every `title` in `findings.json` in Croatian, in simple
words a non-technical reader understands. Keep the file structure and field
names from AGENT_BRIEF.md in English.
