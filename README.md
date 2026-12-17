# CYU CPALE Reviewer

A personal, installable study app for the CPALE (Philippines). It runs in Safari on iPad and iPhone, works offline with silent background pre-caching, and needs no server: it is a static site hosted on GitHub Pages, with all content stored as simple JSON, Markdown and PDF files in this repository.

Last updated: December 18, 2026 (version 1.5).

---

## Changelog

**1.5 (December 18, 2026)**
- **Inline Quiz Navigation:** Moved `← Previous`, `Discard`, and `Submit Answer` directly under the choices; once you submit an answer, `Submit Answer` automatically becomes **`Next →`** (or **`Finish`** on the last question) so you never have to scroll to the bottom.
- **Native Pinch-to-Zoom Quiz Notepad:** Removed the `−` / `+` buttons and added smooth two-finger pinch-to-zoom and pan directly on the Notepad canvas (100%–400%), with transform-aware stylus coordinate mapping so writing stays pixel-accurate while zoomed in. Tap the zoom percentage label to reset to 100%.
- **Quiz Completion Analytics Screen:** Finishing a quiz now displays a **PASS (≥ 75%) / FAIL (< 75%)** banner, stat cards (Correct, Incorrect, Accuracy, Attempt #, Best Score, Target), a list of missed questions with your picked vs. correct answer, and quick **Retry Missed** / **Retake Full Quiz** buttons.
- **Per-Quiz Try Counter:** Every quiz set card (and the active quiz header) now tracks how many times you have taken it (`Tries: N`), along with your best score and last PASS/FAIL badge. Included in `progress.json` backups.
- **Service Worker Cache:** Bumped cache version to `cpale-v7`.

**1.4 (December 17, 2026)**
- Silent background pre-caching (`silentPrecacheAll()`), local `pdf.js` fallback, per-quiz Resume/Discard (`SESSIONS`), per-topic Wrong-Answer Bank, and Force Download / Daily Auto-Download (`progress.json`).
