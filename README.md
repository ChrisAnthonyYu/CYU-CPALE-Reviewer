# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline for quizzes and Markdown notes, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 17, 2026 (version 1.2).

---

## 1. What it does

- **Dashboard:** clean, distraction-free welcome view highlighting your Study Streak, Target Exam Date, active quiz resume card, and global **Your Data & Progress Sync** controls.
- **Study:** pick a subject (FAR, AFAR, MAS, AT, TAX, RFBT), then a topic. Displays organized quiz set cards (grouped by subfolder) and a dedicated Study Notes card view.
- **Quiz with Submit & Full Solutions:** select an option and tap **Submit Answer** before revealing the answer and full breakdown (rationale, statement-format step-by-step solution, simple explanation, why each wrong choice fails, board traps, tips and tricks, and AX-120ST calculator keystrokes). Includes a numbered question jump grid, question flagging, and a toggleable side-by-side unlined Notepad (`Show Notepad` / `Hide Notepad`).
- **Parent-Child Case Inheritance:** multi-part questions (linked via `parent_id` or shared entity reference) automatically display the parent question's scenario/case details above the follow-up question.
- **Clean Retake Reset:** advancing via `Next →`, finishing a quiz, discarding, or starting a quiz automatically wipes question annotations and scratchpad ink so every retake starts fresh.
- **Stylus & annotation tools:** write and highlight directly over questions, Markdown notes, and PDF pages with a GoodNotes-inspired floating toolbar (`Pen`, `Highlighter`, `Eraser` with size picker, `Style`, `Straight` line lock, `Undo`, `Redo`, `Clear`, and `Touch draw` toggle). Hold still 0.35s to snap lines, arrows, boxes, and circles.
- **Study Notes:** organized note cards for repository Markdown notes and PDFs with direct on-page stylus annotation (without the quiz scratchpad).
- **Analytics:** coverage, accuracy, 14-day activity, weak spots, score trend, and exam readiness.
- **Global Backup & Auto-Sync:** export all quiz progress, study notes ink, flags, and logs into `progress.json`, or upload it to `data/progress.json` on GitHub for automatic syncing across devices.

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
├── service-worker.js     offline support (cache cpale-v4)
├── icon-180.png / icon-192.png / icon-512.png
├── README.md             this file
└── data/
    ├── catalog.json      table of contents: subjects, topics, files
    ├── progress.json     optional global backup file for cross-device sync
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

**1.2 (December 17, 2026)**
- **Quiz Submit Flow:** Selecting an option now highlights your choice without revealing the answer immediately; added a **Submit Answer** button to confirm and reveal the solution.
- **Auto-Clear Quiz Ink on Next / Finish:** Question annotations and Notepad scratchpad ink are automatically cleared when tapping `Next →`, finishing a quiz, discarding, or starting a quiz so retakes always start clean (while Study Notes annotations remain saved).
- **Study Notes Cleanup:** Removed the side-by-side Notepad from Study Notes so the scratchpad appears exclusively in the Quiz module.
- **Parent-Child Case Inheritance Fix:** Enhanced `resolveParents()` to match both explicit `parent_id` fields and shared-data follow-up references (such as *"Using the same LONDON CORP. data..."* in `far-ppe 01` Q2 → Q3), rendering a **Shared Case / Reference Data** box directly above the follow-up question.
- **Service Worker Cache:** Bumped cache version to `cpale-v4`.

**1.1 (December 16, 2026)**
- **Global Top App Bar & Navigation:** Added frozen top bar with `CYU CPALE Reviewer` brand button (auto-saves active quiz state and returns to Dashboard) and Dark/Light toggle.
- **Dashboard Your Data & Auto-Sync:** Moved Wrong-Answer Bank, Backup (`progress.json`), Restore, Rescan GitHub Files, and Reset Progress to the Dashboard, with automatic loading of `data/progress.json` from GitHub.
- **Quiz Jump Grid & Flagging:** Added numbered question navigator pills, solve history counters, question flagging (`Flag / Flagged`), `← Previous` / `Next →` buttons, and `Save & Close`.
- **Toolbar & Notes Enhancements:** Added `Straight` line-lock toggle and Eraser size options; removed Device PDF uploader from Study Notes.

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
