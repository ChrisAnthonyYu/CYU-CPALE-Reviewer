# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline for quizzes and Markdown notes, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 16, 2026 (version 0.9).

---

## 1. What it does

- **Dashboard:** clean, distraction-free welcome view highlighting your Study Streak and Target Exam Date (plus any quiz currently in progress).
- **Study:** pick a subject (FAR, AFAR, MAS, AT, TAX, RFBT), then a topic. Displays organized quiz set cards (grouped by subfolder) and a dedicated Study Notes card view.
- **Quiz with full solutions:** full-width quiz view by default with a toggleable side-by-side Notepad (`Show Notepad` / `Hide Notepad`). After each answer you get the rationale, a step-by-step statement-format solution, a simple explanation, why each wrong choice fails, board traps, tips and tricks, and AX-120ST calculator keystrokes.
- **Stylus & annotation tools:** write and highlight over questions, notes and PDF pages. Hold still to straighten lines and snap shapes.
- **Study Notes:** organized note cards for Markdown notes and PDFs (from this repo or uploaded from your device), all annotatable.
- **Analytics:** coverage, accuracy, activity, weak spots, score trend, and exam readiness.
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

**0.9 (December 16, 2026)**
- **Dashboard:** Cleaned up layout to reduce visual clutter, keeping the top header, "Welcome back" message, Study Streak card, and Target Exam Date card.
- **Study Notes:** Redesigned into organized note cards grouped by folder/type (Markdown, PDF, Device PDF) with annotation status indicators.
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
