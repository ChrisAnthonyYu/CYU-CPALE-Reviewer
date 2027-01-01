# Impairment of Assets

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 21  
> **Applicable Standards:** **PAS 36** (*Impairment of Assets*) | **PFRS 18** *(effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 27** *(effective January 1, 2027)*  
> **Edition:** Updated as of December 2026 *(with January 1, 2027 PFRS 18 & SME 3rd Ed. alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update](#1-20262027-standards-update)
2. [Core Principle & Scope of PAS 36](#2-core-principle--scope-of-pas-36)
3. [Identification of Assets & Impairment Indicators](#3-identification-of-assets--impairment-indicators)
4. [Measurement of Recoverable Amount (FV-CTS vs. VIU)](#4-measurement-of-recoverable-amount-fv-cts-vs-viu)
5. [Recognition of Impairment Loss (Cost vs. Revaluation Model)](#5-recognition-of-impairment-loss-cost-vs-revaluation-model)
6. [Cash-Generating Units (CGUs) & Corporate Assets](#6-cash-generating-units-cgus--corporate-assets)
7. [Reversal of Impairment Loss](#7-reversal-of-impairment-loss)
8. [Side-by-Side: Full PFRS (PAS 36) vs. PFRS for SMEs (Sec. 27)](#8-side-by-side-full-pfrs-pas-36-vs-pfrs-for-smes-sec-27)
9. [Worked Examples (₱)](#9-worked-examples-)
10. [CPALE Exam Traps, Tricks & Memory Hooks](#10-cpale-exam-traps-tricks--memory-hooks)
11. [One-Page Summary](#11-one-page-summary)
12. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update

> [!IMPORTANT]
> **Key 2027 Philippine Standard Alignment**  
> - **PFRS 18 (effective January 1, 2027):** Impairment losses and reversals of impairment losses on core operating assets (PPE, intangibles, goodwill) are presented in the **Operating category**. When expenses are presented by **function**, PFRS 18 requires explicit **note disclosures** showing where impairment losses/reversals are included across functional line items.  
> - **PFRS for SMEs Third Edition — Section 27 (*Impairment of Assets*, effective January 1, 2027):** Unlike full PAS 36, **goodwill and indefinite-life intangibles are NOT tested annually** — they are **amortized** (max 10 years if life cannot be estimated reliably) and tested for impairment **only when indicators exist**!

---

## 2. Core Principle & Scope of PAS 36

**Impairment** occurs when an asset's **Carrying Amount (CA)** exceeds its **Recoverable Amount (RA)** — meaning the asset is carried at *more* than the value you can recover through selling it or using it.

$$\text{If } CA > RA \implies \textbf{Impairment Loss} = CA - RA$$
$$\text{If } CA \le RA \implies \textbf{NO Impairment}$$

> [!LAYMAN]
> **Think of a damaged delivery truck.**  
> Your books say the truck is worth `₱500,000` (CA). After a flood, you could sell it for `₱300,000` (FV-CTS), or keep using it to earn `₱360,000` in future cash flows (VIU). The best you can get out of it is `₱360,000` (RA). Leaving it at `₱500,000` lies to investors — so you write it down to `₱360,000` and record a `₱140,000` impairment loss!

### Scope of PAS 36
**Applies to:** PPE (PAS 16), Investment property under **cost model** (PAS 40), Intangible assets (PAS 38), Goodwill (PFRS 3), and Investments in associates, JVs & subsidiaries (PAS 28 / PFRS 10 / PAS 27).  
**Does NOT apply to:** Inventories (PAS 2), Contract assets (PFRS 15), Deferred tax assets (PAS 12), Financial assets (PFRS 9 — ECL model), Investment property at **fair value model** (PAS 40), Biological assets at FVLCTS (PAS 41), Non-current assets held for sale (PFRS 5).

---

## 3. Identification of Assets & Impairment Indicators

- **General Rule:** Test for impairment **only when impairment indicators exist** at the reporting date.
- **3 Mandatory Annual Exceptions (tested every year even with ZERO indicators!):**
  1. **Goodwill** acquired in a business combination.
  2. **Intangible assets with an indefinite useful life** (e.g., renewable trademarks).
  3. **Intangible assets not yet available for use** (e.g., ongoing capitalizable development projects).

| **External Sources** of Indicators | **Internal Sources** of Indicators |
|---|---|
| Significant drop in asset's **market value** | Evidence of **obsolescence or physical damage** |
| Adverse changes in **technological, market, legal, or economic** environment | Significant change in **manner or extent of use** (e.g., asset idle, plans to discontinue/restructure) |
| Increase in **market interest rates** (raises discount rate → lowers VIU!) | Internal evidence that **economic performance** is worse than expected |
| **Carrying amount of net assets > market capitalization** | |

---

## 4. Measurement of Recoverable Amount (FV-CTS vs. VIU)

$$\textbf{Recoverable Amount (RA)} = \max\Big(\text{Fair Value Less Costs of Disposal},\; \text{Value in Use}\Big)$$

- **Not always necessary to compute both!** If *either* `FV-CTS` or `VIU` exceeds `CA`, the asset is **not impaired**.
- If `FV-CTS` cannot be reliably measured → use **VIU** as `RA`.
- If there is no reason to believe `VIU` materially exceeds `FV-CTS` (e.g., asset held for disposal) → use **`FV-CTS`**.

### A. Fair Value Less Costs of Disposal (FV-CTS)
- **Fair Value:** **Exit price** in an orderly transaction between market participants at measurement date (PFRS 13).
- **Costs of Disposal:** Incremental costs *directly attributable* to disposing of the asset (legal fees, stamp duty, transaction taxes, removal costs, costs to bring asset to saleable condition). **EXCLUDES:** finance costs, income tax expense, and restructuring costs.

### B. Value in Use (VIU)
Present value of estimated future **pre-tax cash flows**, discounted at a **pre-tax discount rate**!

| **INCLUDE** in VIU Cash Flows | **EXCLUDE** from VIU Cash Flows |
|---|---|
| Projected cash **inflows** from continuing use | Future cash flows from **uncommitted restructuring** |
| Projected cash **outflows** necessary to generate those inflows | Future costs of **improving or enhancing** asset performance |
| Net cash flows on **disposal** at end of useful life (residual value − disposal costs) | **Financing activities** (loan proceeds, interest payments) |
| | **Income tax** receipts or payments |

- **5-Year Budget Rule:** Base projections on reasonable/supportable budgets covering a maximum of **5 years** (unless longer justified). Extrapolate beyond 5 years using a **steady or declining** growth rate.
- **Perpetuity Formula (Indefinite-life asset with constant cash flows):** $\text{VIU} = \dfrac{\text{Annual Pre-Tax Cash Flow}}{\text{Pre-Tax Discount Rate}}$ *(with constant growth $g$: $\frac{CF_1}{r - g}$)*.

---

## 5. Recognition of Impairment Loss (Cost vs. Revaluation Model)

- **Cost Model:** Charge **100% of impairment loss** to **Profit or Loss**.
- **Revaluation Model:** **First reduce any existing Revaluation Surplus** (OCI) for that asset; charge any **excess** to **Profit or Loss**.

```text
Dr. Impairment Loss (P&L)                 xx
Dr. Revaluation Surplus (if revalued)     xx
    Cr. Accumulated Depreciation / Amortization / Impairment Loss    xx
```
- **Prospective Depreciation:** After impairment, allocate the **new carrying amount** (less any residual value) over the **remaining useful life**.

---

## 6. Cash-Generating Units (CGUs) & Corporate Assets

If an asset's `RA` cannot be determined individually, group it into the smallest identifiable group of assets generating **largely independent cash inflows** — a **Cash-Generating Unit (CGU)**.

### Order of Allocating CGU Impairment Loss

```mermaid
flowchart TD
    A["CGU Impairment Loss = CGU CA − CGU RA"] --> B["Step 1: Reduce GOODWILL<br/>allocated to the CGU first (down to ₱0)"]
    B --> C["Step 2: Allocate remaining loss<br/>PRO RATA to other non-current assets<br/>based on Carrying Amounts"]
    C --> D{"Does any asset drop below<br/>its FLOOR?"}
    D -- "Floor = HIGHEST of:<br/>FV-CTS, VIU, or ₱0" --> E["Cap that asset at its Floor;<br/>reallocate excess PRO RATA<br/>to remaining CGU assets!"]
```

- **Corporate Assets** (e.g., headquarters building, R&D center): Do not generate independent cash inflows. Allocate them to CGUs on a **reasonable and consistent basis**; if not possible, test at the **smallest group of CGUs** to which they can be allocated.

---

## 7. Reversal of Impairment Loss

### Individual Asset — The Reversal Ceiling (PAS 36.117)
A reversal **cannot increase** the asset's carrying amount **above the LOWER of**:
1. **New Recoverable Amount (RA)**; **OR**
2. **Carrying Amount had NO impairment loss ever been recognized** (`Historical CA as if unimpaired`).

| Portion of Reversal | **Cost Model** | **Revaluation Model** |
|---|---|---|
| From **CA before reversal** up to **CA as if no impairment** | **Gain on Reversal (P&L)** | **Gain on Reversal (P&L)** |
| From **CA as if no impairment** up to **Higher RA** | **NOT allowed (capped!)** | **Revaluation Surplus (OCI)** |

### CGU Reversal Rules
- Allocate reversal **pro rata** to the CGU's assets based on carrying amounts.
- **No asset** may exceed the **lower** of its recoverable amount (if determinable) or its unimpaired carrying amount. Reallocate any excess pro rata to other CGU assets.
- **GOLDEN RULE:** **An impairment loss recognized for GOODWILL shall NEVER be reversed in a subsequent period!** *(Even if future prospects recover completely!)*

---

## 8. Side-by-Side: Full PFRS (PAS 36) vs. PFRS for SMEs (Sec. 27)

| Feature | Full PFRS — **PAS 36** | PFRS for SMEs **3rd Ed. — Section 27** (≥Jan 1, 2027) |
|---|---|---|
| **Goodwill Amortization** | Not amortized; tested **annually** | **Amortized** (max 10 yrs if life unknown) |
| **Goodwill / Indefinite Intangible Testing** | **Mandatory annually** + on indicators | Tested **ONLY when impairment indicators exist** |
| **Reversal of Goodwill Impairment** | **NEVER** permitted | **NEVER** permitted |

---

## 9. Worked Examples (₱)

### Example 1: Individual Asset Impairment & Reversal Ceiling (Cost Model)
**Facts:** On Jan 1, 2024, Tagaytay Corp. buys equipment for `₱1,000,000` (10-year life, straight-line, zero residual value).
- **Dec 31, 2025 (end of Year 2):** `CA = ₱1,000,000 − ₱200,000 = ₱800,000`. Impairment indicator exists: `FV-CTS = ₱560,000`, `VIU = ₱600,000`.
  - `RA = max(₱560,000, ₱600,000) = ₱600,000`.
  - **Impairment loss (2025)** = `₱800,000 − ₱600,000 = ₱200,000`.
  - New annual depreciation (remaining 8 years): `₱600,000 ÷ 8 = ₱75,000/yr`.
- **Dec 31, 2027 (end of Year 4 — 2 years later):** Conditions improve! New `RA = ₱660,000`.
  - Current `CA` before reversal = `₱600,000 − (2 × ₱75,000) = ₱450,000`.
  - `CA` **as if no impairment** (end of Year 4) = `₱1,000,000 − (4 × ₱100,000) = ₱600,000`.
  - **Reversal ceiling** = `min(₱660,000, ₱600,000) = ₱600,000`!
  - **Gain on Reversal (P&L)** = `₱600,000 − ₱450,000 = ₱150,000`. *(The extra `₱60,000` above `₱600,000` is **ignored** under the cost model!)*

### Example 2: CGU Impairment Allocation (Goodwill + Pro-Rata + Floor)
**Facts:** CGU carrying amounts: Goodwill `₱200,000`, Building `₱600,000`, Equipment `₱400,000` (`Total CA = ₱1,200,000`). `CGU RA = ₱700,000`. Building's individual `FV-CTS = ₱500,000`.
- **Total CGU Impairment Loss** = `₱1,200,000 − ₱700,000 = ₱500,000`.
- **Step 1 (Goodwill first):** Wipe out `₱200,000` Goodwill → Remaining loss = **`₱300,000`**.
- **Step 2 (Tentative pro-rata on Building `600k` & Equipment `400k`):**
  - Building (`60%`): `₱180,000` → tentative CA = `₱420,000` (**BELOW `₱500,000` floor!**)
  - Equipment (`40%`): `₱120,000` → tentative CA = `₱280,000`
- **Step 3 (Apply floor & reallocate excess):**
  - Cap Building loss at `₱600,000 − ₱500,000 = ₱100,000` (`New CA = ₱500,000`).
  - Reallocate remaining `₱80,000` excess to Equipment → Total Equipment loss = `₱120,000 + ₱80,000 = ₱200,000` (`New CA = ₱200,000`).
- **Final Check:** Goodwill `₱0` + Building `₱500,000` + Equipment `₱200,000` = **`₱700,000`** (`= CGU RA`!).

---

## 10. CPALE Exam Traps, Tricks & Memory Hooks

1. **Trap — After-Tax Cash Flows in VIU:** VIU **always** uses **pre-tax** cash flows and a **pre-tax** discount rate.
2. **Trap — Reversing Goodwill Impairment:** **NEVER!** Even in subsequent profitable years.
3. **Trap — Ignoring the `CA as if unimpaired` Ceiling:** Under Cost Model, you can never reverse above what the asset would have been worth without impairment.
4. **Trap — Forgetting Goodwill Comes First in CGU:** Always reduce Goodwill to `₱0` *before* allocating pro rata to PPE/intangibles.
5. **Trap — Testing Every Asset Annually:** Only **Goodwill, indefinite-life intangibles, and intangibles not yet available for use** require mandatory annual testing!

---

## 11. One-Page Summary

- **Rule:** Impaired when `CA > RA`. `RA = Higher of FV-CTS or VIU`.
- **Mandatory Annual Tests:** Goodwill, indefinite-life intangibles, intangibles not yet available for use (SME Sec. 27: indicators only!).
- **VIU:** **Pre-tax** cash flows & **pre-tax** discount rate; max 5-year budget; exclude financing, taxes, uncommitted restructurings, and enhancements.
- **CGU Loss:** Goodwill → `₱0` first, then pro rata to other assets (floor = `max(FV-CTS, VIU, 0)`).
- **Reversal:** Individual asset capped at `min(New RA, CA as if no impairment)`. **Goodwill NEVER reverses.**
- **PFRS 18 (Jan 1, 2027):** Operating category + note disclosures by functional line item.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Issue Found in Original Material | Correction / Enhancement Applied |
|---|---|---|
| Core Principle | Wrote `CA < RA` instead of `CA ≤ RA` for no impairment | Corrected inequality to `CA ≤ RA` |
| FV-CTS | Missing comma: `"restructuring cost finance cost and income tax expense"` | Fixed grammar and clarified disposal-cost exclusions |
| Reversal Ceiling | Footnote labeled `"* The maximum recoverable amount"` next to `CA as if no impairment` | Clarified exact PAS 36.117 ceiling: `min(New RA, CA as if no impairment)` |
| CGU Impairment | Mentioned in outline but omitted allocation procedure & corporate assets | Added Mermaid flowchart, goodwill-first/pro-rata/floor rules, corporate assets, and Example 2 (`₱`) |
| 2027 Updates | Zero mention of **PFRS 18** or **PFRS for SMEs 3rd Ed. Sec. 27** | Added `> [!IMPORTANT]` callout and side-by-side Full PFRS vs. SME Sec. 27 table |
| Entire Document | Zero worked numerical examples (`₱`), no layman analogy, no exam traps | Added 2 full `₱` worked examples, Mermaid diagram, layman callout, traps, and One-Page Summary |
