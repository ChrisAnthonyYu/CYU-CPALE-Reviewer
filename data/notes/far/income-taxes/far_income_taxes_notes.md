# Income Taxes

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 35  
> **Applicable Standards:** **PAS 12** (*Income Taxes*, incl. Pillar Two & Single-Transaction amendments) | **PFRS 18** *(effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 29** *(effective January 1, 2027)*  
> **Edition:** Updated as of December 2026 *(with 2026–2027 PH standards & CREATE/tax-rate alignment)*

---

## Table of Contents

1. [2026–2027 Standards & PH Tax Updates](#1-20262027-standards--ph-tax-updates)
2. [Core Concepts: Accounting vs. Taxable Income](#2-core-concepts-accounting-vs-taxable-income)
3. [Permanent vs. Temporary Differences (TTD & DTD)](#3-permanent-vs-temporary-differences-ttd--dtd)
4. [Tax Base Rules (Assets & Liabilities)](#4-tax-base-rules-assets--liabilities)
5. [Balance Sheet Approach & Computing Tax Expense](#5-balance-sheet-approach--computing-tax-expense)
6. [Initial Recognition Exceptions (incl. Leases & Decommissioning)](#6-initial-recognition-exceptions-incl-leases--decommissioning)
7. [Intra-Period vs. Inter-Period Allocation & Presentation](#7-intra-period-vs-inter-period-allocation--presentation)
8. [Worked Examples (₱)](#8-worked-examples-)
9. [CPALE Exam Traps, Tricks & Memory Hooks](#9-cpale-exam-traps-tricks--memory-hooks)
10. [One-Page Summary](#10-one-page-summary)
11. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards & PH Tax Updates

> [!IMPORTANT]
> **Critical PAS 12 Amendments & 2027 Rules**  
> 1. **Pillar Two Model Rules (OECD 15% Global Minimum Tax — FSRSC-adopted PAS 12 amendment):** Provides a **mandatory temporary exception** prohibiting entities from recognizing *or disclosing* deferred tax assets and liabilities related to Pillar Two income taxes. Targeted disclosure of current tax expense and qualitative exposure is required instead.
> 2. **Deferred Tax — Single Transaction Amendment (PAS 12.15(b)/(c) & 22A):** Narrows the initial recognition exemption! Transactions that give rise to **equal taxable and deductible temporary differences** on day 1 — most notably **PFRS 16 Leases** (ROU asset + lease liability) and **decommissioning liabilities** — **DO require recognizing BOTH a DTA and a DTL**!
> 3. **Philippine Corporate Income Tax Rates (CREATE Act, RA 11534 & CREATE MORE):** Domestic corporations generally pay **25% RCIT** (*20%* if net taxable income ≤ `₱5,000,000` AND total assets excluding land ≤ `₱100,000,000`). Use **enacted or substantively enacted** future tax rates for deferred taxes!
> 4. **PFRS 18 (effective January 1, 2027):** Income tax expense is its own dedicated **Income Taxes category** in the Statement of Profit or Loss (between Profit before Taxes and Discontinued Operations).

---

## 2. Core Concepts: Accounting vs. Taxable Income

| Basis | **Accounting / Financial Income** | **Taxable Income** |
|---|---|---|
| **Governing Rules** | **PFRS** (for external reporting) | **Tax Laws / NIRC** (BIR compliance) |
| **Purpose** | Measures true economic performance | Determines **income tax payable / refundable** |

> [!LAYMAN]
> **Why do we have "Deferred Taxes"?**  
> Imagine your accountant and the BIR keep two different scoreboards. Because PFRS records revenue/expenses on the **accrual basis** while tax rules sometimes wait for **cash**, your two scoreboards disagree this year — *but they catch up later!*  
> - **DTL (Deferred Tax Liability)** = *"Pay less tax today, pay MORE tax later."* (You owe the BIR in the future!)  
> - **DTA (Deferred Tax Asset)** = *"Pay MORE tax today, save tax later."* (You hold a future tax coupon!)

---

## 3. Permanent vs. Temporary Differences (TTD & DTD)

- **Permanent Differences:** Items included in *either* accounting income *or* taxable income that **NEVER reverse** (no DTA/DTL ever created!).
  - *Non-taxable / Final-tax income:* Interest on bank deposits/gov't securities (final tax), inter-corporate domestic dividends.
  - *Non-deductible expenses:* Fines/penalties, premiums on key-person life insurance where entity is irrevocable beneficiary, goodwill impairment loss.
- **Temporary Differences:** Differences between **Carrying Amount (CA)** and **Tax Base (TB)** that **reverse** in future periods!

### Taxable vs. Deductible Temporary Differences

| Feature | **Taxable Temporary Difference (TTD)** | **Deductible Temporary Difference (DTD)** |
|---|---|---|
| **Future Tax Effect** | Future **taxable** amounts (pay MORE tax later) | Future **deductible** amounts (pay LESS tax later) |
| **Gives rise to:** | **Deferred Tax Liability (DTL)** | **Deferred Tax Asset (DTA)** |
| **For ASSETS:** | **CA > TB** | **CA < TB** |
| **For LIABILITIES:** | **CA < TB** | **CA > TB** |
| **Income-Stmt Shortcut *(only for timing diffs)*:** | `FI > TI` (deferred tax = liability) | `FI < TI` (deferred tax = asset) |
| **Classic Examples** | Installment sales, Prepayments, Revaluation surplus, Straight-line (book) vs. Accelerated (tax) | Unearned income, Accrued warranty/expenses, Allowance for bad debts, Accelerated (book) vs. Straight-line (tax), **NOLCO** |

---

## 4. Tax Base Rules (Assets & Liabilities)

- **Tax Base of an Asset:** Amount deductible for tax purposes against future taxable economic benefits (if benefits are not taxable, `TB = CA`).
- **Tax Base of a Liability:** `CA − Any amount deductible for tax purposes in future periods` *(for unearned revenue: `CA − Revenue NOT taxable in future periods` → typically **`TB = ₱0`** when taxed upon receipt!)*.

| Quick Situation | Tax Base (`TB`) |
|---|---|
| Depreciable / amortizable asset | Cost − Accumulated depreciation/amortization **per tax laws** |
| Income taxable only when cash is collected (e.g., installment receivable) | **`₱0`** |
| Item with **no future tax consequence** (e.g., accrued fine payable) | **`TB = CA`** (no DTA/DTL!) |
| Long-term non-interest-bearing note | Present value (principal portion) |

---

## 5. Balance Sheet Approach & Computing Tax Expense

**PAS 12 mandates the Statement of Financial Position (Balance Sheet) Approach** — *NOT* the outdated Income Statement Approach — because some temporary differences (e.g., revaluation surplus) bypass profit or loss!

```mermaid
flowchart TD
    A["Accounting Income (before tax)"] --> B["− Non-taxable / Final-tax Income<br/>+ Non-deductible Expenses"]
    B --> C["Profit Subject to Tax<br/>(Accounting Income ± Permanent Diffs)"]
    C --> D["− Increase in TTD / + Decrease in TTD<br/>+ Increase in DTD / − Decrease in DTD"]
    D --> E["Taxable Income × Current Tax Rate<br/>= Current Tax Expense (CTE)"]
```

### Key Computation Rules
- **Current Tax Expense (CTE)** = $\text{Taxable Income} \times \text{Current Tax Rate}$ *(Current Tax Liability = `CTE − Quarterly tax payments / creditable withholding taxes`)*.
- **DTL** = $\text{Cumulative TTD} \times \text{Enacted/Substantively Enacted Future Tax Rate}$.
- **DTA** = $\text{Cumulative DTD (or NOLCO)} \times \text{Enacted/Substantively Enacted Future Tax Rate}$ *(only if probable future taxable profit exists!)*.
- **Total Income Tax Expense (TITE)** = $\text{CTE} + \Delta \text{DTL} - \Delta \text{DTA}$.
- **NO DISCOUNTING!** DTAs and DTLs are **never** discounted to present value (even if reversing in 20 years!).

---

## 6. Initial Recognition Exceptions (incl. Leases & Decommissioning)

1. **DTL is NOT recognized** for taxable temporary differences arising from:
   - Initial recognition of **goodwill** (non-deductible for tax).
   - Initial recognition of an asset/liability in a transaction that: (a) is *not* a business combination, (b) affects *neither* accounting profit *nor* taxable profit, **AND** (c) *(Single-Transaction Amendment!)* does **NOT** give rise to **equal taxable and deductible temporary differences**!
   - Undistributed profits of subsidiaries, associates, or JVs where the parent/investor **controls timing of reversal** and reversal is **not probable** in the foreseeable future.
2. **DTA is recognized** for DTDs and unused tax losses (**NOLCO**) **only to the extent it is probable** that future taxable profit will be available.

---

## 7. Intra-Period vs. Inter-Period Allocation & Presentation

- **Inter-period tax allocation:** Accounting for temporary differences across different years (creates DTA/DTL).
- **Intra-period tax allocation:** Allocating total tax expense *within the same year* to where the underlying item sits: (a) Continuing operations, (b) Discontinued operations, (c) **OCI** (e.g., revaluation surplus DTL!), (d) Directly in **Retained Earnings** (e.g., retrospective adjustments).
- **Offsetting Rule (PAS 12.74):** Current tax assets/liabilities and **DTAs/DTLs** are offset **only when**: (1) there is a **legally enforceable right** to offset current taxes, **AND** (2) both relate to the **same taxation authority** (and same taxable entity / net-settling entities).
- **Balance Sheet Classification:**
  - Current Tax Asset / Liability → **Current**
  - **Deferred Tax Asset / Liability** → **ALWAYS Non-Current!** *(Never split into current vs. non-current!)*

---

## 8. Worked Examples (₱)

### Example 1: Full Tax Reconciliation & Journal Entries (25% PH Rate)
**Facts:** Clark Corp. reports **2026 Accounting Income before tax** of `₱2,000,000`. Corporate tax rate is **25%** (same enacted rate for future years). Beginning DTA = `₱0`; Beginning DTL = `₱0`.
- Interest income on bank deposit (final tax): `₱100,000` *(permanent)*
- Non-deductible BIR penalties: `₱40,000` *(permanent)*
- Excess tax depreciation over book depreciation: `₱160,000` *(creates TTD)*
- Accrued warranty expense (deductible when paid): `₱120,000` *(creates DTD)*

**Step-by-Step Computation:**
1. **Profit subject to tax:** `₱2,000,000 − ₱100,000 + ₱40,000 = ₱1,940,000`
2. **Taxable Income:** `₱1,940,000 − ₱160,000 (↑TTD) + ₱120,000 (↑DTD) = ₱1,900,000`
3. **Current Tax Expense (CTE):** `₱1,900,000 × 25% = ₱475,000`
4. **Deferred Tax Liability (DTL):** `₱160,000 × 25% = ₱40,000` *(↑DTL → Deferred Tax Expense)*
5. **Deferred Tax Asset (DTA):** `₱120,000 × 25% = ₱30,000` *(↑DTA → Deferred Tax Benefit)*
6. **Total Income Tax Expense (TITE):** `₱475,000 + ₱40,000 − ₱30,000 = ₱485,000`
   - **Quick Proof:** `Profit subject to tax × 25% = ₱1,940,000 × 25% = ₱485,000`! ✅

```text
Dr. Income Tax Expense – Current           475,000
Dr. Income Tax Expense – Deferred           10,000   (₱40,000 − ₱30,000)
Dr. Deferred Tax Asset                      30,000
    Cr. Income Tax Payable                             475,000
    Cr. Deferred Tax Liability                          40,000
```

### Example 2: Revaluation Surplus (Intra-Period Tax Allocation → OCI!)
**Facts:** Land (cost `₱4,000,000`) is revalued upward by `₱1,000,000` on Dec 31, 2026 (`25%` tax rate).
- `CA = ₱5,000,000`, `TB = ₱4,000,000` → **TTD = `₱1,000,000`** → **DTL = `₱250,000`**.
- **Where does the `₱250,000` tax go?** **OCI (reduces Revaluation Surplus)** — **NOT** Profit or Loss!
```text
Dr. Land                                 1,000,000
    Cr. Revaluation Surplus (OCI)                      750,000
    Cr. Deferred Tax Liability                         250,000
```

---

## 9. CPALE Exam Traps, Tricks & Memory Hooks

1. **Trap — Quick Proof Formula:** When the tax rate is constant, **`TITE = (Accounting Income ± Permanent Differences) × Tax Rate`**! Check your answer in 5 seconds!
2. **Trap — Discounting DTA / DTL:** **NEVER discount** deferred taxes!
3. **Trap — Current vs. Non-Current DTA/DTL:** **ALL** DTAs and DTLs are **NON-CURRENT** on the balance sheet!
4. **Trap — Revaluation Surplus DTL in P&L:** **WRONG!** Because revaluation surplus goes to **OCI**, its DTL reduces **Revaluation Surplus (OCI)**, NOT Income Tax Expense!
5. **Trap — Leases & Single-Transaction Amendment:** Under PAS 12.15/22A, equal Day-1 TTD & DTD on **PFRS 16 leases** and decommissioning obligations **DO** require recognizing **both DTA and DTL**!
6. **Trap — Permanent Differences Creating DTA/DTL:** Fines, final-tax interest, and goodwill impairment **NEVER** create DTA or DTL!

---

## 10. One-Page Summary

- **Permanent Diff:** Never reverses → adjust Accounting Income, **NO DTA/DTL**.
- **Temporary Diff (BS Approach):**
  - Asset: `CA > TB` → TTD (DTL); `CA < TB` → DTD (DTA)
  - Liability: `CA < TB` → TTD (DTL); `CA > TB` → DTD (DTA)
- **Rates:** Current tax = current rate; Deferred tax = **enacted/substantively enacted future rate**.
- **Formula:** `TITE = CTE + ΔDTL − ΔDTA`. Quick proof (constant rate): `(AI ± Permanent Diffs) × Rate`.
- **Rules:** **NO discounting.** Always **Non-Current**. Offset DTA/DTL only with legal right + same tax authority. **Pillar Two** = mandatory temporary exception (no deferred tax!). **PFRS 18 (Jan 1, 2027)** = dedicated *Income Taxes* category.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Issue Found in Original Material | Correction / Enhancement Applied |
|---|---|---|
| 2026–2027 Amendments | Omitted **PAS 12 Pillar Two** mandatory temporary exception and **Single-Transaction** amendment (leases/decommissioning) | Added `> [!IMPORTANT]` callout covering Pillar Two, single-transaction DTA/DTL, PH CREATE rates, and PFRS 18 category |
| Measurement Notes | Wrote `"Future Enacted Tax Rate"` only; stated DTA/DTL are `"presented separately"` without PAS 12.74 offsetting rule | Updated to `"enacted or substantively enacted"`, and added PAS 12.74 legal-right + same-authority offsetting rule |
| Presentation | Typo: `"OCI or OCL"` | Fixed to `"OCI"` |
| Entire Document | Zero worked numerical examples (`₱`), zero journal entries, no quick-proof formula, no layman analogy, no exam traps | Added 2 full `₱` worked examples (full reconciliation + OCI revaluation DTL), Mermaid flowchart, quick-proof shortcut, layman callout, traps, and One-Page Summary |
