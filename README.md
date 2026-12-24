# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline with silent background pre-caching, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 24, 2026 (version 1.6).

---

## Changelog

**1.6 (December 24, 2026)**
- **Composite Question IDs (`file::id`):** `loadQ()` now scopes every question ID to its file path (`${f}::${q.id}`) while keeping `rawId` for display. Quizzes can now reuse simple sequential IDs (`1`, `2`, `3`...) across files without colliding in progress, flags, annotations, logs, or the Wrong-Answer Bank.
- **Recall Parser Fixes:** Updated `parseRecallFromMd()` to properly handle 4-column Markdown tables (`# | Item | Answer | Reason`) without shifting columns, and expanded heading matching so existing sections like `## 7.5 30-SECOND RECALL`, `## 7.1 ALL THE HOOKS ON ONE PAGE`, and `## 6.1 DRILL: IN OR OUT` automatically unlock all 3 Recall games.
- **Slate-Blue PWA Manifest:** Updated `manifest.json` `background_color` and `theme_color` from `#12372a` to `#1B3C53` to match the app theme.
- **Service Worker Cache:** Bumped cache version to `cpale-v8`.

**1.5 (December 18, 2026)**
- **Inline Quiz Navigation:** Moved `← Previous`, `Discard`, and `Submit Answer` directly under the choices; once you submit an answer, `Submit Answer` automatically becomes **`Next →`** (or **`Finish`** on the last question) so you never have to scroll to the bottom.
- **Native Pinch-to-Zoom Quiz Notepad:** Removed the `−` / `+` buttons and added smooth two-finger pinch-to-zoom and pan directly on the Notepad canvas (100%–400%), with transform-aware stylus coordinate mapping so writing stays pixel-accurate while zoomed in. Tap the zoom percentage label to reset to 100%.
- **Quiz Completion Analytics Screen:** Finishing a quiz now displays a **PASS (≥ 75%) / FAIL (< 75%)** banner, stat cards (Correct, Incorrect, Accuracy, Attempt #, Best Score, Target), a list of missed questions with your picked vs. correct answer, and quick **Retry Missed** / **Retake Full Quiz** buttons.
- **Per-Quiz Try Counter:** Every quiz set card (and the active quiz header) now tracks how many times you have taken it (`Tries: N`), along with your best score and last PASS/FAIL badge. Included in `progress.json` backups.
- **Service Worker Cache:** Bumped cache version to `cpale-v7`.

**1.4 (December 17, 2026)**
- Silent background pre-caching (`silentPrecacheAll()`), local `pdf.js` fallback, per-quiz Resume/Discard (`SESSIONS`), per-topic Wrong-Answer Bank, and Force Download / Daily Auto-Download (`progress.json`).
