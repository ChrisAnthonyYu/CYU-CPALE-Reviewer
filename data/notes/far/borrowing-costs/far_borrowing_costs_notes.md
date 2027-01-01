# FAR — Borrowing Costs (PAS 23)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 17 — Borrowing Costs  
**Applicable Standard:** PAS 23 (*Borrowing Costs*) | Contrast: PFRS for SMEs Section 25 | Presentation: PFRS 18 (*effective Jan 1, 2027*)  
**Updated as of December 2026** *(incorporating 2026–2027 FSRSC-adopted PFRS updates)*

---

## Table of Contents

1. [Basic Concepts & Qualifying Assets](#1-basic-concepts--qualifying-assets)
2. [Scope: Inclusions & Exclusions](#2-scope-inclusions--exclusions)
3. [Recognition Rule (Full PFRS vs. SMEs)](#3-recognition-rule-full-pfrs-vs-smes)
4. [Capitalization Period (Commencement, Suspension, Cessation)](#4-capitalization-period-commencement-suspension-cessation)
5. [Accounting for Specific, General & Mixed Borrowings](#5-accounting-for-specific-general--mixed-borrowings)
6. [Disclosures (PAS 23.26)](#6-disclosures-pas-2326)
7. [Worked Example (₱)](#7-worked-example-)
8. [One-Page Summary](#8-one-page-summary)
9. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Philippine Standard Updates & Key Framework Differences**
> - **PAS 23 (Borrowing Costs):** No structural overhaul or deferral in 2026–2027; continues to mandate capitalization for qualifying assets. Remember **PAS 23.14 (2019 amendment)**: if a specific borrowing remains outstanding *after* the related qualifying asset is ready for intended use or sale, that borrowing becomes part of **general borrowings** for capitalization rate computations.
> - **PFRS for SMEs Third Edition (Section 25 — adopted by FSRSC May 16, 2025; effective January 1, 2027):** Unchanged in substance — SMEs **MUST expense ALL borrowing costs immediately** in profit or loss. Capitalization is **not permitted**.
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027):** For non-financing entities, **expensed** borrowing costs are classified under the **Financing** category of the statement of profit or loss.

---

## 1. Basic Concepts & Qualifying Assets

Under **PAS 23**, **borrowing costs** are interest and other costs incurred in connection with the borrowing of funds. As a general rule, interest is expensed as incurred; **PAS 23 is the exception** requiring borrowing costs directly attributable to a **qualifying asset** to be **capitalized** as part of that asset's cost.

A **qualifying asset** is an asset that *necessarily takes a substantial period of time to get ready for its intended use or sale*.

| Qualifying Assets (May Capitalize) | NOT Qualifying Assets (Expense Interest) |
|---|---|
| Inventories that take a **long period** to produce (e.g., aging liquor, bespoke ships) | Assets measured at **Fair Value** (e.g., biological assets under PAS 41, investment property at FV model) |
| PPE that takes a **long period** to construct or prepare (e.g., power plant, factory) | Financial assets (cash, receivables, equity/debt investments) |
| Intangible assets that take a **long period** to develop | Inventories **routinely produced** or mass-produced in large quantities over a short period |
| Investment properties measured under the **cost model** | Assets **ready for intended use or sale** when acquired |

---

## 2. Scope: Inclusions & Exclusions

| Included in Borrowing Costs (PAS 23.6) | Excluded from Borrowing Costs |
|---|---|
| Interest expense calculated using the **effective interest method** (PFRS 9) | Actual or imputed **cost of equity** |
| **Interest in respect of lease liabilities** recognized under PFRS 16 | Preferred share capital **not classified as a liability** |
| **Exchange differences** from foreign currency borrowings to the extent regarded as an adjustment to interest costs | — |

---

## 3. Recognition Rule (Full PFRS vs. SMEs)

| Entity Framework | Directly Attributable to Qualifying Asset | All Other Borrowing Costs |
|---|---|---|
| **Full PFRS (PAS 23)** | **Capitalized** as part of the asset's cost | **Expensed** when incurred |
| **PFRS for SMEs (Sec. 25, including 3rd Ed. 2027)** | **Expensed** when incurred *(capitalization prohibited)* | **Expensed** when incurred |

> [!LAYMAN]
> Think of interest on a construction loan for a new mall like paying for the cement and steel: without borrowing the money, you couldn't build the mall, so full PFRS lets you roll that interest into the building's cost. Once it's ready to open (or if you're an SME), interest goes straight to expense.

---

## 4. Capitalization Period (Commencement, Suspension, Cessation)

```mermaid
flowchart LR
    A["COMMENCE (PAS 23.17)<br/>All 3 must exist (E-B-A):<br/>1. Expenditures incurred<br/>2. Borrowing costs incurred<br/>3. Activities necessary to prepare"] --> B["SUSPEND (PAS 23.20)<br/>Extended interruption of<br/>active development<br/>(Interest → EXPENSED)"]
    B --> C["CEASE (PAS 23.22)<br/>Substantially ALL activities<br/>necessary for intended use/sale<br/>are complete"]
```

| Stage | Rule | Key Exceptions / Nuances |
|---|---|---|
| **Commencement (E-B-A)** | Starts only when ALL 3 are present: **(E)** Expenditures for the asset, **(B)** Borrowing costs incurred, **(A)** Activities necessary to prepare the asset (including permits, plans, blueprints). | Merely holding land **without** associated development activity does **not** qualify for capitalization. |
| **Suspension** | Suspend capitalization during **extended periods** when active development is interrupted (expense interest during the interruption). | **Do NOT suspend** during (a) substantial technical/administrative work or (b) a **temporary delay** that is a necessary part of the process (e.g., high water delaying bridge construction). |
| **Cessation** | Cease when **substantially all activities** necessary to prepare the asset for its intended use or sale are complete. | If completed in **parts** and each part can be used independently while others continue, cease capitalization for that **completed part**. |

---

## 5. Accounting for Specific, General & Mixed Borrowings

Borrowing costs are capitalizable if they are **avoidable** — meaning they would not have been incurred if the expenditures on the qualifying asset had not been made.

### A. Specific Borrowing
Funds borrowed **specifically** to obtain a qualifying asset:

$$\text{Capitalizable Borrowing Cost} = \text{Actual Borrowing Costs} - \text{Temporary Investment Income}$$

*(Only investment income earned on the temporary investment of those specific borrowings is deducted.)*

### B. General Borrowing
Funds borrowed **generally** (for multiple purposes) and used in part for a qualifying asset:

$$\text{Capitalizable Borrowing Cost} = \min\big(\text{Actual General Borrowing Costs},\ \text{Maximum Avoidable Interest}\big)$$

$$\text{Maximum Avoidable Interest} = \text{Average Accumulated Expenditures} \times \text{Capitalization Rate}$$

$$\text{Capitalization Rate} = \frac{\text{Total Interest Expense on General Borrowings}}{\text{Total Weighted-Average General Borrowings}}$$

> [!TIP]
> **PAS 23.14 Rule (Crucial Exam Trap):** Exclude any specific borrowings from the capitalization rate *only while* the qualifying asset is still under construction. Once that asset is substantially complete, any remaining balance of that specific borrowing **moves into the general borrowing pool**!

### C. Mixed Borrowing (Both Specific & General)

| Method | How It Works |
|---|---|
| **Traditional / Average Accumulated Expenditure Method** | 1. **Specific Borrowing:** `Actual Borrowing Cost − Investment Income`<br/>2. **General Borrowing:** `Lower of Actual General Borrowing Cost vs. (Excess Avg. Expenditures × Cap. Rate)`<br/>*(Total = Specific + General)* |
| **Avoidable Interest Method** | Allocate actual expenditures **first** to specific borrowing; **only the excess expenditures** allocated to general borrowings are time-weighted (averaged) and multiplied by the capitalization rate. |

---

## 6. Disclosures (PAS 23.26)

An entity shall disclose:
1. The **amount of borrowing costs capitalized** during the period.
2. The **capitalization rate** used to determine the amount of borrowing costs eligible for capitalization.

*(Note: Separate segregation of "qualifying assets" from other assets on the face of the statement of financial position is **not required**.)*

---

## 7. Worked Example (₱)

**Given:** Bonifacio Builders constructs a qualifying building during calendar year **2026**:
- **Specific borrowing:** ₱2,000,000 at **10%** (issued Jan 1, 2026). Temporary investment income earned: **₱40,000**.
- **General borrowings (outstanding all year 2026):**
  - ₱3,000,000 at **8%** → Annual interest = ₱240,000
  - ₱5,000,000 at **12%** → Annual interest = ₱600,000
- **Construction expenditures (2026):**
  - Jan 1, 2026: **₱1,600,000**
  - Jul 1, 2026: **₱2,400,000**

**Step 1 — Weighted-Average Accumulated Expenditures:**
- Jan 1 expenditure: `₱1,600,000 × 12/12` = **₱1,600,000**
- Jul 1 expenditure: `₱2,400,000 × 6/12` = **₱1,200,000**
- **Total Average Accumulated Expenditures** = **₱2,800,000**

**Step 2 — Specific Borrowing Capitalizable Cost:**
- Actual interest (`₱2,000,000 × 10%`) = ₱200,000
- Less: Temporary investment income = (₱40,000)
- **Specific Capitalizable** = **₱160,000**

**Step 3 — General Borrowing Capitalization Rate:**
- Total general interest = `₱240,000 + ₱600,000` = **₱840,000**
- Total general borrowings = `₱3,000,000 + ₱5,000,000` = **₱8,000,000**
- **Capitalization Rate** = `₱840,000 ÷ ₱8,000,000` = **10.50%**

**Step 4 — General Borrowing Capitalizable Cost (Traditional Method):**
- Excess average expenditures applied to general borrowing = `₱2,800,000 − ₱2,000,000` = **₱800,000**
- Maximum avoidable interest = `₱800,000 × 10.50%` = **₱84,000**
- Lower of actual (₱840,000) and maximum (₱84,000) = **₱84,000**

**Step 5 — Total Capitalizable Borrowing Cost & Expense:**
- **Total Capitalized (Building cost):** `₱160,000 + ₱84,000` = **₱244,000**
- **Total Interest Expensed (P&L):** `(₱200,000 + ₱840,000) − ₱244,000` = **₱796,000** *(Note: investment income of ₱40,000 reduced the capitalized asset cost, not interest expense.)*

---

## 8. One-Page Summary

- **Rule:** Capitalize directly attributable borrowing costs on **qualifying assets** (full PFRS only). **SMEs expense all.**
- **Commence (E-B-A):** Expenditures + Borrowing costs + Activities.
- **Suspend:** Extended active-development interruptions only (not temporary necessary delays).
- **Cease:** When substantially all activities are complete (or per completed independent part).
- **Specific:** `Actual Interest − Investment Income`.
- **General:** `Lower of Actual General Interest vs. (Avg. Expenditures × Cap. Rate)`.
- **Disclose:** (1) Amount capitalized and (2) Capitalization rate used.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Original Content / Issue | Classification | Resolution Applied |
|---|---|---|---|
| General Borrowing | Typo `"obtained fir more than one purpose"` | Typo | Corrected to `"funds obtained for more than one purpose"`. |
| Mixed Borrowing | Typo `"two difference computations"` | Typo | Corrected to `"two different computations"`. |
| Framework Contrast | Omitted **PFRS for SMEs Section 25** prohibition on capitalization (still applies under 3rd Ed. effective Jan 1, 2027) | Missing | Added `> [!IMPORTANT]` block and comparison table contrasting full PFRS vs. PFRS for SMEs. |
| Capitalization Rate | Omitted **PAS 23.14** rule on completed-asset specific borrowings rolling into the general borrowing pool | Missing nuance | Added `> [!TIP]` explaining the PAS 23.14 rule. |
| Presentation Update | Omitted **PFRS 18 (effective Jan 1, 2027)** Financing category classification for expensed borrowing costs | Outdated / Missing | Added PFRS 18 note in `> [!IMPORTANT]`. |
| Worked Examples | No numerical computation for Specific/General/Mixed borrowings | Missing | Added a complete ₱ worked example covering all three steps. |
