# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline with silent background pre-caching, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 17, 2026 (version 1.4).

---

## 1. What it does

- **Silent Background Offline Pre-Caching:** Whenever you open the app on Wi-Fi, it silently caches your entire `data/` folder (quizzes, Markdown notes, and PDFs) into local device storage so everything works offline without tapping a manual download button. PDF viewing checks for local `pdf.min.js` / `pdf.worker.min.js` first (with online CDN fallback).
- **Per-Quiz Resume & Discard:** Every quiz set maintains its own independent in-progress session (`Resume` / `Discard` right on each quiz card and listed under **Quizzes in Progress** on the Dashboard).
- **Per-Topic Wrong-Answer Bank:** Inside each topic (e.g., PPE), **Wrong Answers** combines every missed question from *all* quiz files in that topic into one review quiz—with its own independent Resume/Discard state.
- **Zoomable Quiz Notepad:** Use the `−`, `100%`, and `+` controls on the Quiz Notepad to zoom in (50%–350%) so you can write smaller and pan smoothly around a larger canvas.
- **Force Download & Daily Auto-Download (`progress.json`):** Use **Force Download progress.json** on the Dashboard anytime to save a fresh copy (overwriting/updating in your device Downloads), or toggle **Daily Auto-Download** ON to automatically download a backup once per day when you open the app.
- **Zero-Config Folder & File Auto-Discovery:** `data/catalog.json` only needs the 6 CPALE subjects (`far`, `afar`, `mas`, `at`, `tax`, `rfbt`). Any topic folders and subfolders added under `data/<subject>/` auto-discover automatically.
- **Quiz with Submit & Full Solutions:** Select an option and tap **Submit Answer** before revealing the rationale, step-by-step statement-format solution, simple explanation, wrong-choice analysis, board traps, tips, and AX-120ST keystrokes.
- **Parent-Child Case Inheritance & Clean Retake Reset:** Follow-up questions automatically show the parent question's scenario box. Advancing via `Next →`, finishing, discarding, or starting a quiz clears quiz annotations and Notepad ink for fresh retakes.
- **Stylus & annotation tools:** Write and highlight over questions, Markdown notes, and PDF pages with the GoodNotes-inspired floating toolbar (`Pen`, `Highlighter`, `Eraser` with size picker, `Style`, `Straight` line lock, `Undo`, `Redo`, `Clear`, `Touch draw`).

---

## 2. Changelog

**1.4 (December 17, 2026)**
- **Silent Background Pre-Caching (`silentPrecacheAll()`):** Automatically caches all repository `.json`, `.md`, and `.pdf` files in the background when opened online so you can study offline without a manual download button.
- **Local `pdf.js` Support:** Updated `loadPdfJs()` to load local `pdf.min.js` and `pdf.worker.min.js` first (falling back to CDN if not yet uploaded to your repo).
- **Per-Quiz Resume & Discard:** Replaced the single global session with per-quiz `SESSIONS` storage so every quiz set card (and the Dashboard **Quizzes in Progress** list) tracks its own `Resume` and `Discard` state independently.
- **Per-Topic Wrong-Answer Bank:** Confirmed and enhanced topic-level Wrong Answers to combine all missed questions across every quiz file in that topic, with its own independent Resume/Discard session.
- **Zoomable Quiz Notepad:** Added `−` / `100%` / `+` zoom controls (50%–350%) with a scrollable viewport so you can write smaller and utilize more scratchpad space.
- **Force Download & Daily Auto-Download (`progress.json`):** Added a **Force Download progress.json** action and a **Daily Auto-Download: ON/OFF** toggle on the Dashboard (runs automatically at most once per day on open).
- **Service Worker Cache:** Bumped cache version to `cpale-v6` and added `PRECACHE_URLS` background caching listener.

**1.3 (December 17, 2026)**
- **Full Topic & Subfolder Auto-Discovery (`syncCatalogFolders()`):** Eliminated the need to manually register new topic folders in `data/catalog.json`. Any folder created under `data/<subject>/<topic>/` and any nested subfolders/files auto-discover automatically.
- **Service Worker Cache:** Bumped cache version to `cpale-v5`.

**1.2 (December 17, 2026)**
- **Quiz Submit Flow:** Added **Submit Answer** button before revealing solutions.
- **Auto-Clear Quiz Ink on Next / Finish:** Clears question annotations and Notepad ink for fresh retakes.
- **Study Notes Cleanup:** Removed the side-by-side Notepad from Study Notes.
- **Parent-Child Case Inheritance Fix:** Enhanced `resolveParents()` to render a **Shared Case / Reference Data** box on follow-up questions.
- **Service Worker Cache:** Bumped cache version to `cpale-v4`.

**1.1 (December 16, 2026)**
- Global top bar, Dashboard **Your Data & Progress Sync**, `data/progress.json` auto-sync, question jump grid, flagging, and `Straight` line-lock toggle.

**0.9 – 0.7 (December 16, 2026)**
- Dashboard cleanup, Study Notes card redesign, complete quiz sets, subfolder grouping, and full solution format.
