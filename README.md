# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline for quizzes and Markdown notes, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown, and PDF files in this repository.

Last updated: December 16, 2026 (version 1.1).

---

## 1. What it does

- **Frozen Global App Bar:** Sticky top header featuring the clickable **CYU CPALE Reviewer** home button (which automatically saves active quiz progress and annotations before returning to the Dashboard) and a **Dark / light** theme toggle.
- **Dashboard & Global Data Sync:** Distraction-free welcome view highlighting your Study Streak, Target Exam Date, any quiz currently in progress, and a global **Your Data & Progress Sync** hub (Wrong-Answer Bank, `.json` backup/restore, GitHub file rescan, and automatic `data/progress.json` sync).
- **Study:** Pick a subject (FAR, AFAR, MAS, AT, TAX, RFBT), then a topic. Displays organized quiz set cards (grouped by subfolder) and a dedicated Study Notes card view.
- **Quiz with Full Solutions & Question Navigator:** Full-width quiz view with a numbered question jump grid, per-question solve history (`Solved X×`), question flagging (`Flag / Flagged`), `← Previous` / `Next →` navigation, and a toggleable side-by-side unlined Notepad (`Show Notepad` / `Hide Notepad`). Supports multi-part parent/child questions. After each answer you get the rationale, a step-by-step statement-format solution, a simple explanation, why each wrong choice fails, board traps, tips and tricks, and AX-120ST calculator keystrokes.
- **Stylus & Annotation Tools:** Write and highlight over questions, notes, PDF pages, and scratchpads. Includes a **Straight** ruler lock for straight lines/highlights, hold-to-snap shape recognition, customizable colors/thicknesses, eraser sizing, and a `Touch draw` toggle.
- **Study Notes:** Clean topic note cards for repository Markdown notes and PDFs with saved-annotation indicators and a toggleable side-by-side unlined Notepad.
- **Analytics:** Coverage, accuracy, 14-day activity chart, subject/topic breakdown, weak spots, accuracy score trend, and exam readiness.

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
    ├── progress.json     optional global backup file for cross-device auto-sync
    └── far/
        ├── ppe/
        │   ├── ppe-01.json      quiz file
        │   └── notes.md         notes (Markdown)
        └── inventories/
            ├── inv-05.json      quiz set (shown under "Quiz Sets")
            ├── inv-06.json      another quiz set
            ├── preboard/        subfolder = a group on the same topic page
            │   ├── pre-01.json
            │   └── notes.md     notes for this group (shown in Study Notes)
            └── monthly-assessment/
                └── ma-01.json
```

Use lowercase names with hyphens and no spaces. GitHub has no "new folder" button: use **Add file, Create new file** and type the full path (for example `data/far/inventories/inv-06.json`).

---

## 4. Changelog

**1.1 (December 16, 2026)**
- **Frozen Top App Bar:** Renamed header to **CYU CPALE Reviewer**, locked it across all screens alongside the **Dark / light** toggle, and made the title clickable to auto-save active quizzes/annotations and return to the Dashboard.
- **Global Data & GitHub Progress Sync:** Moved **Your Data & Progress Sync** out of individual quizzes onto the Dashboard. Standardized backups into a single global `progress.json` file (containing all quiz answers, mistakes, note/PDF annotations, scratchpads, flags, and logs) and added automatic reading/merging of `data/progress.json` on app startup and **Rescan GitHub Files**.
- **Study Notes Streamlining:** Simplified the Notes header to show only the topic title and note count, removed the local device PDF uploader and `GITHUB SYNCED` card badges (leaving clean **Markdown** and **PDF** type tags), and added a side-by-side toggleable Notepad (`Show Notepad` / `Hide Notepad`) inside the note viewer.
- **Expanded Unlined Scratchpad:** Removed horizontal ruled lines and increased the Notepad height across both Quiz and Notes views.

**1.0 (December 16, 2026)**
- **Quiz Navigator & Question Flagging:** Added a numbered question jump grid (highlighting current, correct, wrong, and flagged items), per-question solve counters, a `Flag / Flagged` button, and `← Previous` / `Next →` / `Save & Close` controls.
- **Drawing & Multi-Part Enhancements:** Added a **Straight** ruler-lock toggle and Eraser size selector to the floating annotation toolbar, plus `resolveParents()` support so sub-questions inherit shared parent scenarios and exhibits.

**0.9 (December 16, 2026)**
- **Dashboard:** Cleaned up layout to reduce visual clutter, keeping the top header, "Welcome back" message, Study Streak card, and Target Exam Date card.
- **Study Notes:** Redesigned into organized note cards grouped by folder/type with annotation status indicators.
- **Quiz Module:** Focused exclusively on complete quiz sets (removed the question-count picker and disabled flashcards for now). Made the Notepad toggleable via a `Show Notepad` / `Hide Notepad` icon button (defaulting to full-width quiz view) and updated touch-drawing label to `Touch draw`.

**0.8 (December 16, 2026)**
- Topic page lists each quiz file as its own set card with progress.
- Subfolders inside a topic's folder are read and shown as groups.

**0.7.1 (December 16, 2026)**
- New quiz, notes and PDF files in a topic's folder are found automatically, with no `catalog.json` edit. Added **Rescan files**.

**0.7 (December 16, 2026)**
- New quiz format with full solutions: rationale, statement-format step-by-step solution, simple explanation, why the other choices fail, board traps, tips and tricks, AX-120ST calculator tips.

---

## 5. Roadmap

- Reintroduce Flashcards powered by Study Notes content rather than quiz banks.
- Timed mock exam and a board-style results report.
- Spaced recall of missed questions (1, 3 and 7 days).
- Convert the remaining REO reviewers (FAR, AFAR, MAS, AT, TAX, RFBT) to the full format.