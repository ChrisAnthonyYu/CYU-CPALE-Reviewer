# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline for quizzes and Markdown notes, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 16, 2026 (version 0.8).

---

## 1. What it does

- **Dashboard:** study streak, days to your exam, quick access, course progress with accuracy per subject, score trend, study plan, achievements.
- **Study:** pick a subject (FAR, AFAR, MAS, AT, TAX, RFBT), then a topic. A topic shows every quiz set in it as its own card (grouped by subfolder), plus a Mixed quiz, Flashcards, Notes and Wrong answers. A "Questions per quiz" selector (5, 10, 15, 20, 25 or All) keeps long topics manageable.
- **Quiz with full solutions:** after each answer you get the rationale, a step-by-step statement-format solution, a simple explanation, why each wrong choice fails, board traps, tips and tricks, and AX-120ST calculator keystrokes.
- **Pencil tools:** write and highlight over questions, notes and PDF pages. Hold still to straighten lines and snap shapes.
- **Notepad:** a free-writing area beside each question.
- **Notes:** Markdown notes and PDFs (from this repo, or uploaded from your iPad), all annotatable.
- **Analytics:** coverage, accuracy, activity, weak spots, score trend, exam readiness.
- **Resume or discard** a quiz in progress. **Backup and restore** your progress as a file.

---

## 2. Install on iPad or iPhone

1. Open `https://chrisanthonyyu.github.io/CYU-CPALE-Reviewer/` in Safari.
2. Tap Share, then **Add to Home Screen**.
3. Open it from the Home Screen icon. Use the same method every time: the Home Screen app and a Safari tab keep **separate** saved data.

---

## 3. Folder structure

```
CYU-CPALE-Reviewer/
├── index.html            the whole app (HTML, CSS, JavaScript)
├── manifest.json         makes it installable
├── service-worker.js     offline support
├── icon-180.png / icon-192.png / icon-512.png
├── README.md             this file
└── data/
    ├── catalog.json      table of contents: subjects, topics, files
    └── far/
        ├── ppe/
        │   ├── ppe-01.json      quiz file
        │   └── notes.md         notes (Markdown)
        └── inventories/
            ├── inv-05.json      quiz set (shown under "Quiz sets")
            ├── inv-06.json      another quiz set
            ├── preboard/        subfolder = a group on the same topic page
            │   ├── pre-01.json
            │   └── notes.md     notes for this group (shown in Notes)
            └── monthly-assessment/
                └── ma-01.json
```

Use lowercase names with hyphens and no spaces. GitHub has no "new folder" button: use **Add file, Create new file** and type the full path (for example `data/far/inventories/inv-06.json`).

---

## 4. Adding content

### 4.1 Register a topic in `data/catalog.json`

```json
{ "id": "inventories", "name": "Inventories",
  "quiz": ["far/inventories/inv-05.json", "far/inventories/inv-06.json"],
  "notes": ["far/inventories/notes.md"] }
```

- Paths are relative to the `data/` folder.
- **New quiz files are found automatically.** Every `.json` file in the same folder as the topic's first quiz file, **and in any subfolder of it**, is loaded as part of the topic, so you only need to upload the file. Alternatively, give the topic a folder with `"dir": "far/inventories"` and leave `quiz` out.
- **Subfolders become groups.** A file in `data/far/inventories/preboard/` appears under the Inventories topic in a group called "Preboard". Folder names are prettified (`monthly-assessment` becomes "Monthly Assessment"). Files directly in the topic folder appear under "Quiz sets". Notes and PDFs in subfolders appear in Notes too, labelled with the group name. Do not also list a subfolder as its own topic in `catalog.json`, or its questions will be counted twice.
- **Question ids must be unique across all files.** Progress is saved by id, so two questions sharing an id share their results.
- `quiz` can still list files by hand (they load first, in that order). Automatically found files follow in name order (`inv-02` before `inv-10`).
- After adding a file, wait a minute or two for GitHub Pages to publish it, then open Study and tap **Rescan files** at the bottom of the topic page.
- A file that cannot be read (for example a missing comma) is skipped, and the topic page shows "Could not read: file name".
- `notes` is optional. Any `.md` or `.pdf` file placed in the same folder as the topic's quiz file is also found automatically through the GitHub API (it can take a minute after you commit).
- The six subjects are already defined in the file. Add topics under the matching subject.

### 4.2 Quiz file format (version 2)

A quiz file is `{ "title": "...", "questions": [ ... ] }`. One question:

```json
{
  "id": "FAR_INV_046",
  "topic": "Inventories",
  "q": "The following information is available from BHUTAN COMPANY's 2002 records:",
  "exhibit": { "title": "2002 Accounting Records", "headers": ["", "Amount"],
               "rows": [["Purchases", "₱530,000"], ["Purchase discounts", "10,000"]] },
  "adjustments": ["Optional bullet notes shown under the exhibit"],
  "statements": ["I. Optional Roman-numeral statements"],
  "ask": "BHUTAN's 2002 cost of goods sold is",
  "choices": { "A": "585,000", "B": "475,000", "C": "505,000", "D": "465,000" },
  "answer": "D",
  "flag": "Optional warning shown above the solution (for example, a doubtful key)",
  "solution": {
    "rationale": ["Concept and why this approach works."],
    "statement": {
      "title": "Cost of goods sold schedule",
      "cols": ["Item", "Amount", "How we got it"],
      "rows": [
        { "kind": "head",  "label": "Section heading" },
        { "kind": "line",  "label": "Purchases", "amt": "₱530,000", "how": "Given" },
        { "kind": "sub",   "label": "Net purchases", "amt": "₱520,000", "how": "₱530,000 − ₱10,000" },
        { "kind": "total", "label": "Cost of goods sold", "amt": "₱465,000" }
      ]
    },
    "steps": [
      "A plain string step",
      { "title": "Average inventory", "text": "Optional sentence",
        "lines": [ { "label": "Beginning", "value": "₱1,100,000" },
                   { "label": "Ending", "value": "₱1,200,000", "op": "+" } ],
        "result": { "label": "Average inventory", "value": "₱1,150,000" } }
    ],
    "layman": "Plain-language explanation.",
    "why": { "A": "Why A fails", "B": "Why B fails", "C": "Why C fails" },
    "traps": ["Board trap 1"],
    "tips": ["Tip or trick 1"],
    "calc": ["Keystrokes in `backticks` render as code."],
    "technique": { "title": "Board technique", "headers": ["Step", "What to do", "Why"], "rows": [["1", "...", "..."]] }
  }
}
```

Field notes:

| Field | Required | Notes |
|---|---|---|
| `id` | yes | Unique across all files. Progress is saved by this id, so do not change it later. |
| `topic` | yes | Small label shown above the question. |
| `q` | no | Scenario text. Leave out when the exhibit and `ask` are enough. |
| `exhibit`, `adjustments`, `statements`, `ask` | no | Displayed in this order after `q`. |
| `choices`, `answer` | yes | Letters `A`, `B`, `C`... and the correct letter. |
| `solution` | recommended | Every part is optional. A section with no content is hidden. |
| `statement.rows[].kind` | no | `head`, `line`, `sub` (subtotal) or `total` (double underline). Negative amounts in parentheses. |
| `statement.cols` | no | Column titles. Use it for tables that are not amounts (for example Item, Verdict, Why). |
| `why` | no | One entry per wrong letter. The correct letter is skipped. |
| `calc` | no | Hidden when empty, so leave it out for theory questions. |

Everything in `solution` supports `**bold**` and `` `code` ``. Older files that use top-level `steps` and `layman` still work.

### 4.3 Old-format files (from the previous web app)

Files that are a bare array of items with `scenario_text`, `options`, `correctIndex`, `solution.visual` and so on are read directly: put the file in `data/` and list it under `quiz`. The app converts them on load. They show the rationale, step blocks, why-others-fail, board traps and tips, but not the statement table, plain-language explanation or calculator tips, because the old format has none. Ask for a conversion to get the full format.

### 4.4 Notes

- **Markdown:** headings (`#`, `##`, `###`), bullets (`- `), bold (`**`), and tables with `|` all work.
- **PDF from GitHub:** drop the PDF in the topic's folder. It appears as a tab in Notes.
- **PDF from your device:** Notes, **Upload PDF**. Stored on that device only (not in backups).
- PDF viewing loads a reader library from the internet, so PDFs need a connection. Markdown notes work offline.

---

## 5. Using the app

### Choosing what to quiz on

Open a topic in Study. Under **Questions per quiz**, pick 5, 10, 15, 20, 25 or All (the choice is remembered).

- Each **quiz set card** has its own **Quiz** and **Flashcards** buttons. With All, the set runs in file order. With a number, you get that many questions picked at random from the set.
- **Mixed quiz** and **Flashcards** at the top combine every set in the topic, shuffled, limited to your number.
- **Wrong answers** retries your missed questions in that topic, also limited to your number.

### Quiz and solutions

Tap a choice. The solution opens in collapsible sections: Rationale and concepts, Step-by-step solution, and In simple terms are open. Why the other choices fail, Board traps, Tips and tricks, and Calculator (AX-120ST) are closed until you tap them.

Calculator keystrokes are written for Casio-style desktop calculators (M+, M−, MRC, the percent key for discounts). Check the keys on your own unit.

### Drawing (Notes, PDFs, questions, notepad)

- **Only the Apple Pencil draws.** Your finger scrolls. On a computer, the mouse draws.
- Toolbar: Pen, Highlighter, Eraser, color and size (tap the color dot, or tap an active Pen or Highlighter again), Undo, Redo, Clear (tap twice), and **Finger** (turn on to draw with a finger, for example on iPhone).
- **Hold the Pencil still for about half a second** after drawing: a rough line becomes straight (snapped horizontal or vertical when close), a loop becomes a circle or rectangle, and a line with a quick arrowhead becomes an arrow. Keep dragging a snapped line to adjust its end.
- Marks are saved per question, notes file and PDF page, and scale with the page width.

### Resume and discard

Save & exit keeps your place. A "Quiz in progress" card appears on the Dashboard and the Study page. One saved quiz at a time.

### Backup and restore

Study, then **Back up progress** downloads a `.json` file (progress, annotations, activity log, exam date). **Restore from backup** merges it, keeping whichever side has more attempts per question. Back up weekly and keep the file in Google Drive or iCloud.

---

## 6. Where your data is stored

Everything lives in your browser's local storage on that device. Nothing is sent anywhere.

| Key | Contents |
|---|---|
| `cpale-progress` | Right and wrong counts per question |
| `cpale-log` | Dated answer history (last 5,000) for streaks and trends |
| `cpale-ink` | Pencil strokes (questions, notepad, notes, PDF pages) |
| `cpale-session` | Quiz in progress |
| `cpale-tools` | Pen, highlighter, color, size, Finger setting |
| `cpale-exam`, `cpale-theme`, `cpale-padon` | Exam date, theme, notepad open or closed |
| IndexedDB `cpale` | PDFs you uploaded |

Clearing Safari website data erases all of this, so back up first.

---

## 7. Known limitations

- Progress does not sync between iPad and iPhone. Use backup and restore.
- Annotations scale with width, so after rotating the device lines can sit slightly off the text.
- PDF viewing needs internet. Uploaded PDFs are device-only.
- A new quiz saved over an unfinished one replaces the saved session.
- Some "why the other choices fail" lines say "likely". They are inferred from the arithmetic of the wrong choice, not from the source.
- Finding new files uses GitHub's public API, which allows about 60 requests per hour per network. The app asks once per two minutes at most. If it is rate-limited, files listed in `catalog.json` still load.
- The repository is public, so anyone with the link can read the questions. Keep the link private.
- Question `FAR_INV_043` is flagged: the PAS 2 working gives ₱817,000, which is not among the choices, while the key says C (₱835,000). Check it against your source.

---

## 8. Troubleshooting

| Problem | Fix |
|---|---|
| Blank page or "Could not load the catalog" | Open the full link (with `/CYU-CPALE-Reviewer/`). Check that `data/catalog.json` exists and is valid JSON. |
| A new quiz file does not appear | Wait a minute for GitHub Pages, then Study, **Rescan files**. Make sure it is in the same folder as the topic's other quiz files and ends in `.json`. |
| A topic page says "Could not read: ..." | That file has a JSON typo (missing comma, quote or bracket). Open it on GitHub, fix it and commit. |
| A topic says it could not load its files | A path in `catalog.json` does not match the file's real path. Names are case-sensitive. |
| Old version still showing | Close the tab, open a Private tab, or clear Safari website data (back up first). |
| New PDF or note not appearing | Wait a minute or two for GitHub Pages to publish, then reopen Notes. |
| Pencil draws but the page scrolls | Make sure Finger is off and you are touching inside the question, notes or PDF area. |

---

## 9. Changelog

**0.8 (December 16, 2026)**
- Topic page now lists each quiz file as its own set card with progress, Quiz and Flashcards buttons.
- Added the Questions per quiz selector (5, 10, 15, 20, 25, All) for sets, mixed quizzes, flashcards and wrong answers.
- Subfolders inside a topic's folder are read and shown as groups (for example Preboard, Monthly Assessment). Notes and PDFs in subfolders are found too.

**0.7.1 (December 16, 2026)**
- New quiz, notes and PDF files in a topic's folder are found automatically, with no `catalog.json` edit. Added **Rescan files**.
- Files with typos are skipped with a visible warning instead of failing silently.

**0.7 (December 16, 2026)**
- New quiz format with full solutions: rationale, statement-format step-by-step solution, simple explanation, why the other choices fail, board traps, tips and tricks, AX-120ST calculator tips.
- Old-format JSON files from the previous app load directly.
- Converted FAR PPE 01 (12 questions) and FAR Inventories REO Drills 05 (10 problems) to the new format. Added the Inventories topic.
- Added this README. A README now accompanies every update.

**0.6**
- Drawing rewrite: pen-only drawing (finger scrolls), GoodNotes-style toolbar, colors and sizes, eraser, undo and redo, hold-to-straighten for lines, circles, rectangles and arrows.
- Dashboard: streak, course progress, score trend, study plan, achievements, quick access. Top menu: Dashboard, Study, Analytics.

**0.5**
- Notes accept Markdown and PDFs (repo, auto-discovered, or uploaded) with annotation.
- Analytics page. Free-writing notepad. Wider writing margins.

**0.4**
- Pencil annotation on questions. Side-by-side notepad.

**0.3**
- Resume and discard for quizzes. Backup and restore.

**0.2**
- Subjects and topics catalog. Two-panel Study screen with topic filter. Exam countdown. Subject tabs.

**0.1**
- First version: quiz with solutions, flashcards, wrong-answer bank, dark mode, installable offline app.

---

## 10. Roadmap ideas

- Timed mock exam and a board-style results report.
- Spaced recall of missed questions (1, 3 and 7 days).
- Convert the remaining REO reviewers (FAR, AFAR, MAS, AT, TAX, RFBT) to the full format.
- Optional sync of progress across devices.

---

## 11. Notes on content

Question content is from REO CPA Review and is used here for personal study. Keep the site link private and do not redistribute the files.
