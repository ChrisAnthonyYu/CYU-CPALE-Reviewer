# FAR — Earnings Per Share / EPS (PAS 33)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 42 — Earnings Per Share (EPS)  
**Applicable Standards:** PAS 33 (*Earnings per Share*), PFRS 18 (*Presentation and Disclosure in Financial Statements*, consequential amendments effective Jan 1, 2027)  
**Updated as of December 2026** *(expanded CPALE mastery edition with 2026–2027 PH updates)*

---

## Table of Contents

1. [Basic Concepts & Scope](#1-basic-concepts--scope)
2. [Basic EPS — Formula Breakdown & Share Rules](#2-basic-eps--formula-breakdown--share-rules)
3. [Bonus Issues, Share Splits & Stock Rights](#3-bonus-issues-share-splits--stock-rights)
4. [Diluted EPS — Core Concept & "As-If" Rules](#4-diluted-eps--core-concept--as-if-rules)
5. [Multiple Potential Ordinary Shares & Ranking](#5-multiple-potential-ordinary-shares--ranking)
6. [Presentation, Disclosure & Consolidated vs. Separate FS](#6-presentation-disclosure--consolidated-vs-separate-fs)
7. [CPALE Exam Traps & Memory Hooks](#7-cpale-exam-traps--memory-hooks)
8. [Worked Examples (₱)](#8-worked-examples-)
9. [One-Page Summary](#9-one-page-summary)
10. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Philippine Standard Updates Affecting PAS 33 (EPS)**
> - **Consequential Amendments to PAS 33 (tied to PFRS 18, effective January 1, 2027):** Entities may disclose **additional EPS figures** calculated using **Management-Defined Performance Measures (MPMs)** or other PFRS 18 subtotals (e.g., *Adjusted EPS* or *Operating EPS*), **ONLY in the Notes** to the financial statements — **never** on the face of the statement of profit or loss. Basic and diluted EPS remain anchored to profit or loss attributable to ordinary equity holders of the parent.
> - **PFRS for SMEs Third Edition (effective January 1, 2027):** SMEs without public accountability are **not required** to present EPS.

---

## 1. Basic Concepts & Scope

**Earnings Per Share (EPS)** measures the profit or loss earned by **each ordinary share** during the reporting period. Because preference shareholders generally receive a fixed return, **EPS applies ONLY to ordinary shares**.

| Entity Type | EPS Presentation Requirement |
|---|---|
| **Publicly traded** (or in the process of issuing ordinary/potential ordinary shares in public markets) | **MANDATORY** |
| **Non-public entities** | Not required *(voluntary presentation is **encouraged**, and if presented, must follow PAS 33 completely)* |

**Why Users Care About EPS:**
- Assessing **share value** (e.g., P/E ratio = Market Price ÷ EPS)
- Promoting **comparability** across companies of different sizes
- Serving as a basis for **dividend policy**

> [!LAYMAN]
> Total net income alone can mislead you: Company A earning ₱10 million sounds richer than Company B earning ₱5 million—until you learn Company A has 10 million shares (₱1/share) while Company B has only 1 million shares (₱5/share). EPS turns raw profit into **"profit per slice of pizza."**

---

## 2. Basic EPS — Formula Breakdown & Share Rules

$$\text{Basic EPS} = \frac{\text{Profit or Loss (after tax)} - \text{Preference Dividends}}{\text{Weighted Average Ordinary Shares Outstanding (WAOS)}}$$

### Variable-by-Variable Breakdown

| Component | Exact Rule | *Why* This Rule Exists |
|---|---|---|
| **Profit or Loss** | After-tax profit or loss **attributable to ordinary equity holders** of the parent (excluding non-controlling interest in consolidated FS). | Measures earnings that actually belong to the parent's ordinary shareholders. |
| **Preference Dividends — Cumulative** | Deduct **ONE YEAR's dividend**, **whether declared or not**. Ignore **dividends in arrears** from prior years! | Even if the board skipped declaring it this year, cumulative preferred holders earned their annual claim before ordinary holders get anything. Prior arrears were already deducted in those prior years' EPS. |
| **Preference Dividends — Non-Cumulative** | Deduct **ONLY dividends declared** during the period. | If the board doesn't declare a dividend, non-cumulative preferred holders lose that year's claim permanently. |
| **Outstanding Shares** | `Issued Shares + Subscribed Shares − Treasury Shares` | Treasury shares are owned by the company itself, not outside investors; subscribed shares carry shareholder rights once binding. |
| **Time-Weighting (WAOS)** | Weight each change in shares by the **fraction of the year** outstanding, generally from the date consideration becomes **receivable** (usually the issue date). | If you issued new shares on July 1, those investors only funded the business for half the year—giving them a full year's weight would unfairly shrink EPS. |

> [!LAYMAN]
> Think of the **numerator** as the money left for ordinary owners after paying off the VIP line (preferred shareholders). Think of the **denominator** as the average number of ordinary seats filled during the year.

---

## 3. Bonus Issues, Share Splits & Stock Rights

### A. Bonus Issues (Stock Dividends) & Share Splits
When ordinary shares are issued **without a corresponding change in resources** (e.g., stock dividend, share split, reverse split):
- Adjust WAOS **retrospectively** — treat the bonus/split shares as if they had **existed from the beginning of the earliest period presented**.
- Restate prior-year comparative Basic and Diluted EPS as well.

> [!LAYMAN]
> If you cut every existing pizza slice in half (2-for-1 split), the pizza didn't get bigger—you just have twice as many smaller slices. So you adjust *all* slices before the split to keep comparisons apples-to-apples.

### B. Stock Rights (Bonus Element)
Stock rights are normally issued at a **subscription price below current fair value**, creating a hidden **bonus element**. Therefore, shares outstanding **BEFORE the exercise date** are multiplied by an **adjustment factor**:

$$\text{Theoretical Value of 1 Right} = \frac{\text{FV Right-On} - \text{Subscription Price}}{\text{No. of Rights Needed for 1 Share} + 1}$$

$$\text{FV Ex-Right} = \text{FV Right-On} - \text{Theoretical Value of 1 Right}$$

$$\text{Adjustment Factor} = \frac{\text{FV Right-On}}{\text{FV Ex-Right}}$$

*Why is there a `+ 1` in the denominator?* Because to own 1 new share **right-on**, you must already hold `N` rights (from existing shares) **plus** the 1 right attached to the share you're evaluating — or equivalently, buying `N` shares right-on gives you `N` shares plus 1 cheap share, spreading the discount over `N + 1` shares.

---

## 4. Diluted EPS — Core Concept & "As-If" Rules

**Diluted EPS (DEPS)** shows the **maximum dilution** (worst-case drop in EPS) if all **dilutive potential ordinary shares** were converted or exercised.

- **Dilutive:** Decreases Basic EPS *(or increases Basic Loss Per Share — wait: actually **increases** loss per share? **Check carefully!** Under PAS 33.41, potential ordinary shares are **dilutive** when conversion **decreases EPS from continuing operations** OR **increases loss per share** from continuing operations. Conversely, if a company has a net **loss**, adding shares spreads the loss over more shares and *decreases* loss per share — which is **anti-dilutive**!)*
- **Anti-dilutive:** Increases EPS *(or decreases loss per share)* → **EXCLUDE** from Diluted EPS!
- **Timing Rule ("As-If" Assumption):** Assume conversion/exercise happened at the **beginning of the period**, or the **date the potential ordinary shares were issued**, if later — regardless of when actually converted.

```mermaid
flowchart TD
    A["Compute Basic EPS (BEPS)"] --> B["Identify Potential Ordinary Shares<br/>(Options/Warrants, Convertible Bonds, Convertible Pref.)"]
    B --> C["Test Dilution Individually<br/>(Incremental EPS per share)"]
    C --> D{"Incremental EPS < Running EPS?"}
    D -->|"Yes → DILUTIVE"| E["Include in sequence from<br/>LOWEST Incremental EPS upward"]
    D -->|"No → ANTI-DILUTIVE"| F["STOP / EXCLUDE<br/>(Lowest computed EPS = Diluted EPS)"]
```

### Formulas by Instrument

| Instrument | Numerator Adjustment | Denominator Adjustment | Key Rule |
|---|---|---|---|
| **Convertible Bonds** | **+ After-tax Interest Expense** *(Interest Expense × `(1 − Tax Rate)`)* | **+ Potential OS** from conversion | Only if dilutive. If converted during the year, time-weight the potential OS up to conversion date, then actual OS after. |
| **Convertible Preference Shares** | **+ Preference Dividends** *(i.e., do NOT deduct them)* | **+ Potential OS** from conversion | If actually converted mid-year, **only deduct dividends declared BEFORE conversion** for Basic EPS. |
| **Options & Warrants** *(Treasury Share Method)* | **₱0** (no P&L impact) | **+ Incremental Shares** = `Option Shares − (Proceeds ÷ Avg. Market Price)` | Dilutive **ONLY when Exercise Price < Average Market Price** (*in-the-money*). Time-weight only until exercise date. |
| **Contingently Issuable Shares** | **₱0** | **+ Shares** once all conditions are satisfied | Included from the date conditions are satisfied (not retroactively before satisfied). |

> [!LAYMAN]
> **Treasury Share Method:** Imagine employees pay you cash to exercise stock options at ₱40 when the market price is ₱50. You instantly take that cash and buy back your own shares at ₱50 to cancel them out. You can't buy back *all* the shares you just issued (because ₱40 < ₱50)—the **leftover shares** you couldn't buy back are the "free" dilution!

---

## 5. Multiple Potential Ordinary Shares & Ranking

When **two or more** potential ordinary share types exist, you **cannot** throw them all in at once (some might be anti-dilutive!). Follow the strict **Incremental EPS Ranking Method**:

1. **Step 1:** Compute **Basic EPS**.
2. **Step 2:** Compute each security's **Incremental EPS**:
   - **Options & Warrants:** `₱0 ÷ Incremental Shares` = **₱0.00** *(almost always most dilutive / ranked #1!)*
   - **Convertible Bonds:** `After-tax Interest Expense ÷ Potential OS`
   - **Convertible Preference Shares:** `Preference Dividends ÷ Potential OS`
3. **Step 3:** Rank from **lowest Incremental EPS (most dilutive)** to **highest**.
4. **Step 4:** Add them **one by one** to the running BEPS calculation. **Stop immediately** if the next security would *increase* EPS (anti-dilutive). The **lowest EPS** achieved is **Diluted EPS**.

---

## 6. Presentation, Disclosure & Consolidated vs. Separate FS

- Present **Basic and Diluted EPS** with **equal prominence** on the face of the **statement of profit or loss** for profit/loss from **continuing operations**.
- For **discontinued operations**, disclose Basic and Diluted EPS either on the **face of the statement of profit or loss** or in the **notes**.
- **Consolidated vs. Separate FS (PAS 33.4):** When an entity presents **both** consolidated and separate financial statements, EPS is **required ONLY on the basis of consolidated information**. If the entity voluntarily chooses to present EPS for its **separate** financial statements, it must display that separate-FS EPS **only on the face of the separate statement of profit or loss** — **NOT** in the consolidated financial statements.

---

## 7. CPALE Exam Traps & Memory Hooks

| Trap | Why Candidates Lose Points | Correct Rule |
|---|---|---|
| **Dividends in arrears** | Subtracting 2 or 3 years of unpaid cumulative preferred dividends | Deduct **1 year only** (current period). |
| **Net loss + options/bonds** | Treating all options/bonds as dilutive | When Basic EPS is a **loss**, adding shares reduces loss per share → **anti-dilutive** (DEPS = BEPS). |
| **Convertible bond interest tax shield** | Adding back *pre-tax* interest expense | Always multiply by **`(1 − Tax Rate)`**! |
| **Stock dividend vs. Share issue for cash** | Time-weighting stock dividends | Bonus issues/splits are **retrospective** (never time-weighted from issue date). |
| **Consolidated FS wording** | Showing separate-FS EPS inside consolidated FS | **Consolidated EPS → Consolidated FS only.** |

---

## 8. Worked Examples (₱)

### Example 1 — Basic EPS with Bonus Issue & Preference Dividends
**Luzon Retail Corp.** had **100,000** ordinary shares on Jan 1, 2027. On **July 1, 2027**, it issued **20,000** new shares for cash. On **October 1, 2027**, it declared a **20% share dividend**. Net income after tax is **₱2,880,000**. It also has **10,000 shares** of 10%, ₱100 par **cumulative** preference shares (no dividends declared in 2026 or 2027).

1. **Preference Dividend Deduction:** `10,000 × ₱100 × 10%` = **₱100,000** *(1 year only — ignore 2026 arrears!)*
2. **WAOS (retrospective 1.20 bonus factor):**
   - Jan 1 shares: `100,000 × 1.20 × (12/12)` = `120,000`
   - July 1 shares: `20,000 × 1.20 × (6/12)` = `12,000`
   - Total WAOS = **132,000 shares** *(Check: Oct 1 dividend shares are already captured by the × 1.20 factor!)*
3. **Basic EPS:** `(₱2,880,000 − ₱100,000) ÷ 132,000` = `₱2,780,000 ÷ 132,000` = **₱21.06**

### Example 2 — Treasury Share Method (Options)
**50,000** share options outstanding all year at an exercise price of **₱30**. Average market price is **₱50**.
- Proceeds assumed = `50,000 × ₱30` = **₱1,500,000**
- Treasury shares bought back = `₱1,500,000 ÷ ₱50` = **30,000 shares**
- Incremental (dilutive) shares = `50,000 − 30,000` = **20,000 shares**

### Example 3 — Multiple Potential Ordinary Shares (Ranking)
Using **Basic EPS = ₱2,000,000 ÷ 200,000 = ₱10.00**:
- **Options:** 20,000 incremental shares → Incremental EPS = `₱0 ÷ 20,000` = **₱0.00** *(Rank 1)*
- **Convertible Bonds:** After-tax interest = `₱180,000`; Potential OS = `30,000` → Incremental EPS = `₱180,000 ÷ 30,000` = **₱6.00** *(Rank 2)*
- **Convertible Pref. Shares:** Dividends = `₱240,000`; Potential OS = `20,000` → Incremental EPS = `₱240,000 ÷ 20,000` = **₱12.00** *(Rank 3)*

**Step-by-Step Inclusion:**
- **Start (BEPS):** `₱2,000,000 ÷ 200,000` = **₱10.00**
- **+ Rank 1 (Options):** `₱2,000,000 ÷ 220,000` = **₱9.09** *(dilutive ✓)*
- **+ Rank 2 (Bonds):** `(₱2,000,000 + ₱180,000) ÷ 250,000` = `₱2,180,000 ÷ 250,000` = **₱8.72** *(dilutive ✓)*
- **+ Rank 3 (Pref.):** `₱12.00 > ₱8.72` → **ANTI-DILUTIVE ✗ (Stop & Exclude!)**
- **Final Diluted EPS = ₱8.72**

---

## 9. One-Page Summary

- **Basic EPS:** `(NI after tax − Pref. Dividends) ÷ WAOS`. Cumulative = **1 year** (declared or not); Non-cumulative = **declared only**.
- **Bonus/Split:** Adjust **retrospectively**. **Stock Rights:** Multiply pre-exercise shares by `FV Right-On ÷ FV Ex-Right`.
- **Diluted EPS:** **As-if** conversion/exercise at start of period (or issue date if later). Exclude **anti-dilutive** securities.
- **Treasury Share Method:** `Option Shares − (Proceeds ÷ Avg. Market Price)`.
- **Ranking:** Options (`₱0`) → lowest Incremental EPS first; stop once EPS rises.
- **2027 PFRS 18 Update:** Additional MPM-based EPS may be disclosed **only in the Notes**.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Source Section | Issue Found in Original Notes | Correction / Addition Made |
|---|---|---|
| Presentation & Disclosure | **Critical reversal error:** Source wrote `"An entity shall not present such earnings per share information on the consolidated financial statements."` | Corrected per **PAS 33.4**: EPS is required on **consolidated FS**; optional *separate-FS* EPS appears only on the separate statement of profit or loss, never inside consolidated FS. |
| Presentation & Disclosure | Typo: `"shah disclose"` | Fixed to `"shall disclose"`. |
| Convertible Bonds Formula | Formatting typo `Dividends+` and missing explicit tax-shield explanation. | Cleaned formula and explained `Interest × (1 − Tax Rate)` tax effect. |
| Worked Examples | **Missing:** Zero worked `₱` examples in source. | Added 3 worked `₱` examples (bonus issue + cumulative arrears trap, treasury share method, and multiple-security ranking). |
| Standards Update | Missing **PFRS 18** consequential amendments to PAS 33 (effective Jan 1, 2027). | Added `> [!IMPORTANT]` alert explaining notes-only rule for MPM-based EPS metrics. |
