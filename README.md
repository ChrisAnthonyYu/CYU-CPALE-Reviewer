# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline with silent background pre-caching, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 31, 2026 (version 2.0).

---

## How content is organised

- **Quizzes:** `data/<subject>/<topic folder>/*.json`. Topics appear automatically from the folders. Subfolders inside a topic become groups.
- **Notes:** `.md` or `.pdf` files in `data/notes/<subject>/<topic folder>/`, or dropped straight into `data/notes/<subject>/` (see below).
- **Recall:** `data/notes/<subject>/<topic folder>/<topic>-recall.json`, next to the note. One file per topic feeds all three games.
- **Naming scheme (one rule for everything):** the topic folder uses hyphens, and every file in it is `<subject>_<topic words>_<nn>.json` in lowercase with underscores. Example: `data/afar/business-combination/afar_business_combination_03.json`. The set name shown in the app comes from the `title` inside the file, not from the file name.
- `github_uploader.py` reads this same scheme, so a converted file named `at_code_of_ethics_04.json` lands in `data/at/code-of-ethics/` by itself.
- Renaming a file or folder later: add the old and new path to `data/renames.json` and your progress follows it (see below).

## Dropping notes in without folders (since 1.8.1)

A note or PDF placed directly in `data/notes/<subject>/` (for example `data/notes/tax/Capital Gains_final.pdf`) becomes its own topic in the Notes list, named after the file. You do not need to make a folder for it.
- A trailing "final" is hidden everywhere: `Capital Gains_final.pdf` shows as **Capital Gains**. Your own capital letters are kept, and underscores become spaces.
- Files with the same title are grouped into one topic. `Fringe Benefit.md` and `Fringe Benefit_final.pdf` show as one topic, **Fringe Benefit**, with two notes.
- A loose file whose title matches an existing topic folder (for example `Estate Tax.pdf` next to the `estate-tax` folder) joins that topic.
- Recall files (`*-recall.json`) still need a topic folder.
- Renaming a file later starts its annotations and reading position again, because they are saved under the file's path.

## PDF notes

PDFs open in the app with the same toolbar as Markdown notes. Pages load as you scroll. Pen, highlighter, eraser and shapes work on every page, and the marks are saved per page in the browser and in the progress file. The top bar shows the page number (type a number to jump to a page) and resumes at the page you left. The PDF reader is bundled in the repo (`pdf.min.js` and `pdf.worker.min.js`, version 3.11.174), so PDFs open offline after the first time. Text in a PDF page cannot be selected or copied.

## Reading and annotating notes (since 1.8)

When you open a note, a bar stays at the top while you scroll:
- **← Back to Notes** returns to the list (the Quiz screen has **← Save & Back**, and the Recall games have **← Back**).
- **☰ Contents** lists every heading in the note. Tap one to jump there, or type in the filter box to find a section.
- **‹ ›** jump to the previous or next section. **↑** goes to the top.
- The middle of the bar shows the section you are in, and the percentage shows how far through the note you are. For PDFs it shows the page number, and you can type a page to jump to it.
- **Resume:** the app remembers the section (and the spot inside it) where you stopped, for each note. Open the note again and it scrolls back there, with a small "Resumed at ..." message and a **Start from top** option.

**Annotations** (pen, highlighter, eraser, shapes) work on notes of any length. Long notes are drawn in small pieces so that iPad Safari can handle them. Marks and reading positions are saved in the browser right away and are included in the progress file (`ink` and `notepos`), so **Back up progress** and sync carry them.
- Marks are placed by position on the page, not attached to the words. If you edit the text of a note, the marks stay where they were.
- If the device runs out of storage, the app shows a warning. Back up when you see it.

## What notes can contain (since 1.7.2)

Notes are plain Markdown (`.md`). Supported:
- Headings, bold, italic, `inline code`, lists, tables, `---` lines, blockquotes and callouts (`> [!RULE]`, `> [!LAYMAN]`, ...)
- **Links:** `[text](#chapter-1--title)` jumps to that heading inside the note (the anchor is the heading in lowercase with spaces as hyphens and symbols removed, like GitHub). `[text](https://...)` opens in a new tab.
- **Diagrams:** a fenced block starting with ```` ```mermaid ```` is drawn as a diagram (flowcharts, timelines, mind maps and the other Mermaid types), in the app's light or dark colours. If Mermaid cannot read a diagram, the code is shown with a short message instead.
- **SVG / HTML pictures:** a ```` ```svg ```` or ```` ```html ```` block, or a raw `<svg>...</svg>` block, is shown as a picture. Scripts, event handlers and `<style>` tags are removed.
- Images `![alt](https://...)` or `![alt](picture.png)` (a picture placed in the same folder as the note), `==highlight==`, `~~strike~~`, and task lists `- [ ]` / `- [x]`.

Mermaid is bundled in `vendor/mermaid.min.js` (version 11.17.2, about 3.5 MB), so diagrams work offline after you have opened a note with a diagram once online. Keep that file in the repo.

## Renaming files (since 1.7.1)

Progress is saved under each file's path. `data/renames.json` lists `"old path": "new path"` pairs (paths are relative to `data/`). When the app starts it moves progress, flags, drawings, saved quizzes and tries from the old path to the new one. Keep the file in the repo; it does nothing once the progress has moved.

## Question ids (since 1.7)

Every quiz file has its own ids. Part 2 can reuse `AFAR_001` and nothing clashes: the app stores progress, flags, drawings and saved quizzes under `file path # id`. Two things to know:
- Moving or renaming a quiz file starts that file's progress from zero, because the path is part of the key.
- Inside one file, ids should still differ from each other. If a file repeats an id, the repeats are numbered by position.

## Recall files (the template)

`data/notes/tax/estate-tax/estate-tax-recall.json` is the reference file. Structure:

```json
{
  "schema": "cpale-recall/1",
  "title": "Estate Tax – Recall",
  "sets": {
    "gross-estate": { "title": "In or out of the gross estate?", "buckets": ["IN", "OUT"] }
  },
  "items": [
    { "id": "tx-t001", "type": "fact",  "chapter": "7.5", "front": "Rate and effectivity?", "back": "6% flat; deaths on or after Jan 1, 2018", "src": "6% flat; deaths on/after Jan 1, 2018" },
    { "id": "tx-t021", "type": "list",  "front": "Hook: ShiFTERS", "back": ["Shipwreck", "Fire", "Theft"], "src": "Shipwreck · Fire · Theft" },
    { "id": "tx-s001", "type": "sort",  "set": "gross-estate", "item": "SSS death benefit", "bucket": "OUT", "why": "W2AVeS CUFFS: SSS/GSIS.", "src": "SSS death benefit" },
    { "id": "tx-c001", "type": "cloze", "text": "Estate tax is a flat {{6%}} of the net estate.", "wrong": ["5%", "12%", "20%"], "why": "TRAIN replaced the old table.", "src": "Flat 6% of net estate" }
  ]
}
```

| Type | Fields | Used by |
|---|---|---|
| `term`, `fact` | `front`, `back` | Flashcards |
| `list`, `steps` | `front`, `back` (array) | Flashcards (steps are numbered) |
| `sort` | `set`, `item`, `bucket`, `why` | Sort it (the buckets come from `sets`) |
| `cloze` | `text` with exactly one `{{blank}}`, optional `wrong` (up to 3), `why` | Fill in the blank (missing wrong options are taken from other answers) |

Rules: each `id` is unique inside the file. `src` is a short quote copied from the note. It is not shown in the app, but it lets `tools/verify_recall.py` prove an item really comes from the note. If a topic has no recall file, the app falls back to the old tables in the note (headings with "Flashcards", "In or out" or "Matching").

Check a new file before uploading: `python3 tools/verify_recall.py <topic>-recall.json <note>.md`

### Mastery

Each item has its own progress. Right: it moves up a box and returns after 1, 3, 7, then 14 days. Wrong: it returns in 10 minutes. A round picks due items first, then new ones. Mastered means box 3 or higher. "Reset mastery for this topic" clears one topic. Mastery is part of `progress.json` backups and sync.

## Changelog

**2.0 (December 31, 2026)**
- **Modern Dashboard & Unified Header:** Deep slate-navy dark theme (with matching light mode), icon navigation tabs in the sticky header, working `Ctrl/⌘+K` Quick Search modal (searches quizzes, notes, and recall decks), weekly `M–S` streak dots, 4 live KPI cards (streak sparkline, editable exam countdown, completion rate, wrong-answer bank), Subject Tracks with Active Session resume banner, compact Data & Progress Sync panel, and Recent Notes & Active Recall panel.
- **Firebase Cloud Sync (Firestore + Google Sign-In):** Optional, private, offline-friendly auto-sync across Mac, iPad, and iPhone. Zero keys are stored in the repo — paste your own `firebaseConfig` once in the in-app **Cloud Sync** modal on each device. Annotations sync per page (`users/{uid}/ink_pages/`) to avoid Firestore's 1 MB document limit. Existing `progress.json` Export/Import stays intact.
- **Local & Offline File Discovery:** Added `tools/update_manifest.py` and `data/manifest.json` so quizzes, notes, PDFs, and recall decks load locally and fall back cleanly when offline or GitHub API rate-limited. Updated `data/catalog.json` with all current subjects/topics.
- **UI Polish across Quiz, Notes, Recall & Analytics:** Cohesive slate-navy cards, hover/active states, recall card polish, and responsive mobile/iPad toolbar behavior. Service worker cache `cpale-v16`.

**1.8.1 (December 28, 2026)**
- Notes and PDFs dropped directly into `data/notes/<subject>/` now appear as topics, named after the file, with a trailing "final" hidden. Same-title files are grouped.
- The PDF reader is now bundled in the repo (`pdf.min.js`, `pdf.worker.min.js`) instead of loading from the internet. Service worker cache `cpale-v12`.

**1.8 (December 26, 2026)**
- **Fixed: no annotation on long notes.** Each note used one giant drawing canvas, which iPad Safari refuses above a certain size. Drawing now uses small tiles that only exist near the screen, which also saves memory on long PDFs.
- **Note viewer bar:** Back, Contents, previous/next section, progress %, current section name, jump to top; page box for PDFs. The bar stays visible while scrolling.
- **Resume:** each note reopens where you stopped. Positions are saved in the progress file.
- Clear back buttons in Quiz (← Save & Back) and the Recall games (← Back).
- Storage-full warning. Progress file version 1.8. Service worker cache `cpale-v11`.

**1.7.2 (December 26, 2026)**
- Notes now draw `mermaid` diagrams and inline SVG/HTML pictures instead of showing their code.
- Links in notes work: `#anchor` links jump to the heading, web links open in a new tab. Added images, highlight, strike-through and task lists.
- Added `vendor/mermaid.min.js`. Service worker cache `cpale-v10`.

**1.7.1 (December 19, 2026)**
- All quiz files and folders renamed to one scheme (hyphen folders, underscore file names). `data/renames.json` makes the app carry your progress over to the new names.
- Service worker cache `cpale-v9`.

**1.7 (December 19, 2026)**
- **Quiz ids are per file.** Ids no longer need to be unique across files. Existing progress, drawings, flags, activity and saved quizzes are migrated once on first launch. Where the same old id existed in several files, that old progress cannot be assigned and is dropped.
- **Recall rebuilt.** One `*-recall.json` per topic drives three games: **Flashcards**, **Sort it**, **Fill in the blank**. Per-item mastery with spaced review, round size 10 / 15 / 25 / All, and a mastery bar per topic. The old table-in-note format still works as a fallback.
- Added the Estate Tax recall file (188 items) as the template, and `tools/verify_recall.py` for checking new files.
- Fixed: the two AFAR monthly assessment files had no `.json` extension, so the app ignored them. The PPE note was copied into `data/notes/far/ppe/` so it shows in Notes.
- Service worker cache `cpale-v8`.

**1.5 (December 18, 2026)**
- **Inline Quiz Navigation:** Moved `← Previous`, `Discard`, and `Submit Answer` directly under the choices; once you submit an answer, `Submit Answer` automatically becomes **`Next →`** (or **`Finish`** on the last question) so you never have to scroll to the bottom.
- **Native Pinch-to-Zoom Quiz Notepad:** Removed the `−` / `+` buttons and added smooth two-finger pinch-to-zoom and pan directly on the Notepad canvas (100%–400%), with transform-aware stylus coordinate mapping so writing stays pixel-accurate while zoomed in. Tap the zoom percentage label to reset to 100%.
- **Quiz Completion Analytics Screen:** Finishing a quiz now displays a **PASS (≥ 75%) / FAIL (< 75%)** banner, stat cards (Correct, Incorrect, Accuracy, Attempt #, Best Score, Target), a list of missed questions with your picked vs. correct answer, and quick **Retry Missed** / **Retake Full Quiz** buttons.
- **Per-Quiz Try Counter:** Every quiz set card (and the active quiz header) now tracks how many times you have taken it (`Tries: N`), along with your best score and last PASS/FAIL badge. Included in `progress.json` backups.
- **Service Worker Cache:** Bumped cache version to `cpale-v7`.

**1.4 (December 17, 2026)**
- Silent background pre-caching (`silentPrecacheAll()`), local `pdf.js` fallback, per-quiz Resume/Discard (`SESSIONS`), per-topic Wrong-Answer Bank, and Force Download / Daily Auto-Download (`progress.json`).
