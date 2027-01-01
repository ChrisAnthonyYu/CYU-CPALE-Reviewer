# FAR — Employee Benefits (PAS 19)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 34 — Employee Benefits  
**Applicable Standards:** PAS 19 (*Employee Benefits*), PAS 26 (*Accounting and Reporting by Retirement Benefit Plans*), PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective Jan 1, 2027)  
**Updated as of December 2026** *(expanded CPALE mastery edition with 2026–2027 PH updates)*

---

## Table of Contents

1. [Definition & the Four Categories (S-P-O-T)](#1-definition--the-four-categories-s-p-o-t)
2. [Short-Term Employee Benefits & Compensated Absences](#2-short-term-employee-benefits--compensated-absences)
3. [Profit Sharing & Bonus Plans — All 4 Formulas Derived](#3-profit-sharing--bonus-plans--all-4-formulas-derived)
4. [Post-Employment Benefits — Classifications](#4-post-employment-benefits--classifications)
5. [Defined Contribution vs. Defined Benefit Plans (5-Step Model)](#5-defined-contribution-vs-defined-benefit-plans-5-step-model)
6. [Other Long-Term Benefits & Termination Benefits](#6-other-long-term-benefits--termination-benefits)
7. [CPALE Exam Traps & Memory Hooks](#7-cpale-exam-traps--memory-hooks)
8. [Worked Examples (₱)](#8-worked-examples-)
9. [One-Page Summary](#9-one-page-summary)
10. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Philippine Standard Updates Affecting PAS 19**
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027, replacing PAS 1):** Entities must classify statement of profit or loss line items into **Operating, Investing, Financing, Income Taxes, or Discontinued Operations**. Under PFRS 18, **service costs** are classified in **Operating**, while **net interest on the net defined benefit liability/asset** is generally classified in **Financing** *(unless the entity's policy/standard classification places it otherwise, consistently applied)*. **Remeasurements** continue to be recognized in **OCI** and are **never reclassified (recycled)** to profit or loss.
> - **PFRS for SMEs Third Edition (effective January 1, 2027):** Section 28 (*Employee Benefits*) continues to permit the **simplified valuation method** if undue cost or effort is required for the Projected Unit Credit Method.

---

## 1. Definition & the Four Categories (S-P-O-T)

Under **PAS 19**, **employee benefits** are **all forms of consideration** given by an entity **in exchange for services rendered** by employees or **for the termination of employment** *(including directors and key management personnel)*.

| Code | Category | Core Timing / Trigger | Discounted? |
|---|---|---|---|
| **S** | **Short-Term Employee Benefits** | Expected to be settled **wholly within 12 months** after the end of the annual reporting period in which employees render service | **No** (undiscounted) |
| **P** | **Post-Employment Benefits** | Payable **after completion of employment** (retirement, pensions, life/medical post-employment care) | **Yes** (if Defined Benefit) |
| **O** | **Other Long-Term Benefits** | Residual: **not** short-term, post-employment, or termination (long-service leave, jubilee, deferred comp) | **Yes** (all cost in **P&L**) |
| **T** | **Termination Benefits** | Payable due to **termination of employment** (involuntary or voluntary redundancy) | Depends (≤ 12 mos → short-term; > 12 mos → other long-term) |

---

## 2. Short-Term Employee Benefits & Compensated Absences

No actuarial assumptions are needed:
- **Unpaid** benefits at year-end → **Accrued Expense (Liability)**
- **Paid in advance** → **Prepayment (Asset)**
- **Recognition:** Expense when incurred, *unless* capitalized into an asset (e.g., direct factory labor in Inventory or PPE under PAS 2 / PAS 16).

### Short-Term Compensated Absences (Paid Vacation / Sick Leave)

```mermaid
flowchart TD
    A["Paid Absence Entitlement"] --> B{"Can unused days carry forward<br/>to future periods?"}
    B -->|"No (lapses at year-end)"| C["NON-ACCUMULATING<br/>Recognize expense ONLY when absence occurs<br/>(Automatically non-vesting)"]
    B -->|"Yes (carried forward)"| D["ACCUMULATING<br/>Accrue as employees render service"]
    D --> E{"Vesting (paid cash on leaving)?"}
    E -->|"Yes"| F["Accrue ALL expected unused days"]
    E -->|"No (non-vesting)"| G["Accrue ONLY unused days expected to be USED<br/>(adjust for probability of employees leaving)"]
```

> [!LAYMAN]
> **Use-it-or-lose-it leave** (non-accumulating) costs the company nothing extra at year-end, so no accrual. **Roll-over leave** (accumulating) means employees already earned future paid days off, so you must record that liability now.

---

## 3. Profit Sharing & Bonus Plans — All 4 Formulas Derived

An entity recognizes a **bonus/profit-sharing liability** when: (1) a **present legal or constructive obligation** exists from a past event, and (2) a **reliable estimate** can be made.

Let: **P** = Profit *before* bonus and *before* tax | **B%** = Bonus rate | **T%** = Tax rate | **B** = Bonus amount.

| Case | Basis of Bonus | Clean Formula | Algebraic Derivation (*Why It Works*) |
|---|---|---|---|
| **1** | **Before** bonus, **Before** tax | $B = P \times B\%$ | Direct percentage of pre-bonus, pre-tax profit. |
| **2** | **After** bonus, **Before** tax | $B = \dfrac{P \times B\%}{1 + B\%}$ | $B = B\%(P - B) \Rightarrow B(1 + B\%) = P \cdot B\%$ *(note: also equals $P - \frac{P}{1+B\%}$)* |
| **3** | **After** tax, **Before** bonus | $B = \dfrac{P \cdot B\%(1 - T\%)}{1 - B\% T\%}$ | $B = B\%[P - T\%(P - B)] \Rightarrow B(1 - B\% T\%) = P \cdot B\%(1 - T\%)$ *(equivalent to $P \times \frac{1 - T\%}{(1/B\%) - T\%}$)* |
| **4** | **After** bonus, **After** tax | $B = \dfrac{P \cdot B\%(1 - T\%)}{1 + B\%(1 - T\%)}$ | $B = B\%[(P - B)(1 - T\%)] \Rightarrow B[1 + B\%(1 - T\%)] = P \cdot B\%(1 - T\%)$ *(equivalent to $P \times \frac{1 - T\%}{(1/B\%) - T\% + 1}$)* |

> [!LAYMAN]
> In Cases 2–4, the bonus depends on **profit after subtracting the bonus itself** (circular!). Algebra solves that loop in one clean line so you don't have to guess-and-check during the CPALE.

*Note on Case 3 & 4:* Because the bonus is a **tax-deductible expense**, tax expense is `T = T% × (P − B)`! That's why `(P − B)` appears inside the tax term even in Case 3!

---

## 4. Post-Employment Benefits — Classifications

| Pair | Type A | Type B |
|---|---|---|
| **Major Category** | **Defined Contribution (DC):** Employer commits to **fixed contributions** only. **Employee** bears investment/shortfall risk. | **Defined Benefit (DB):** Employer promises a **definite retirement benefit** regardless of fund balance. **Employer** bears risk. |
| **Contributory?** | **Contributory:** Both employer and employee contribute (e.g., SSS). | **Non-Contributory:** Only employer contributes. |
| **Funding** | **Funded:** Assets held by a separate legal trustee. | **Unfunded:** Employer manages and pays directly. |
| **Multi-Employer / Insured** | Classified as **DC or DB** depending on who retains obligation for shortfalls (if employer guarantees insurer deficiency → **DB**). | |

---

## 5. Defined Contribution vs. Defined Benefit Plans (5-Step Model)

### A. Defined Contribution Plan (Simple)
- **Required Contribution = Employee Benefit Expense** *(undiscounted unless due > 12 months)*.
- Unpaid contribution → **Accrued Expense**; excess paid → **Prepaid Expense** *(only if refundable or reduces future payments)*.

### B. Defined Benefit Plan (5-Step Model — Projected Unit Credit Method)

> [!LAYMAN]
> Under a Defined Benefit plan, **DBO** is what you *owe* retirees (like a piggy bank target), and **FVPA** is what you *actually saved* in the separate trust fund. Only the **net difference (Surplus or Deficit)** goes on the employer's balance sheet—DBO and FVPA live in **memorandum records**.

#### Step 1 — Defined Benefit Obligation (DBO, PV)

| DBO — Debit Side (Decreases) | DBO — Credit Side (Increases) |
|---|---|
| Actuarial **Gain** | Beginning Balance |
| Benefits Paid *(routine settlement)* | **Current Service Cost** |
| Carrying Amount of DBO **settled in advance** | **Past Service Cost** *(all expensed immediately!)* |
| | **Interest Expense** *(Beg. DBO × Discount Rate)* |
| | Actuarial **Loss** |
| | **Ending Balance** |

*Discount Rate:* Yields on **high-quality corporate bonds** (or government bonds where no deep market exists).

#### Step 2 — Fair Value of Plan Assets (FVPA)

| FVPA — Debit Side (Increases) | FVPA — Credit Side (Decreases) |
|---|---|
| Beginning Balance | Benefits Paid |
| **Actual Return** *(Interest Income + Remeasurement)* | Settlement Price of DBO settled in advance |
| Employer Contributions Made | **Ending Balance** |

*Interest Income* = `Beginning FVPA × Discount Rate` *(same discount rate used for DBO!)*.

#### Step 3 & 4 — Surplus/Deficit & Net DB Liability / Asset
- **Deficit** (`FVPA < DBO`) → **Net Defined Benefit Liability (Accrued Pension)** = `DBO − FVPA`
- **Surplus** (`FVPA > DBO`) → **Net Defined Benefit Asset (Prepaid Pension)** = **LOWER of** `(FVPA − DBO)` **and** `Asset Ceiling` *(PV of refunds or reductions in future contributions)*.

#### Step 5 — Defined Benefit Cost (3 Buckets)

| Component | Items Included | Where Recognized |
|---|---|---|
| **1. Service Cost** | • Current Service Cost (+)<br/>• Past Service Cost — plan amendment/curtailment (+)<br/>• Gain (−) / Loss (+) on early settlement | **Profit or Loss** *(Operating under PFRS 18)* |
| **2. Net Interest** | • Interest Expense on Beg. DBO (+)<br/>• Interest Income on Beg. FVPA (−)<br/>• Interest on Effect of Asset Ceiling (+) | **Profit or Loss** *(Financing under PFRS 18, subject to policy)* |
| **3. Remeasurements** | • Actuarial Gains (−) & Losses (+) on DBO<br/>• Remeasurement of FVPA: `Actual Return − Interest Income` *(positive = gain −; negative = loss +)*<br/>• Change in Effect of Asset Ceiling (excl. net interest) | **OCI** — **NEVER recycled to P&L!** |

---

## 6. Other Long-Term Benefits & Termination Benefits

### Other Long-Term Employee Benefits
- Measured the **same way as Defined Benefit Plans** (`PV of Benefit Liability − FV of Plan Assets`), **EXCEPT**:
- **ALL components** (including actuarial gains/losses and remeasurements!) are recognized in **Profit or Loss** — **NO OCI**.

### Termination Benefits
Recognized at the **EARLIER** of:
1. When the entity **can no longer withdraw** the offer of termination benefits (e.g., plan formally communicated); or
2. When the entity recognizes the cost of a **restructuring** (PAS 37) that involves paying termination benefits.

- Expected to settle **≤ 12 months** → Short-term rules (undiscounted).
- Expected to settle **> 12 months** → Other long-term rules (discounted).

---

## 7. CPALE Exam Traps & Memory Hooks

| Trap | Common Mistake | Correct Rule |
|---|---|---|
| **Past Service Cost** | Amortizing unvested past service cost over vesting period | **ALL** past service cost (vested **and** unvested) is **expensed immediately** in P&L! |
| **Remeasurement recycling** | Reclassifying actuarial gains/losses to P&L when employees retire | **NEVER reclassified** to P&L (may transfer inside equity). |
| **Other Long-Term vs. Post-Employment** | Putting actuarial gains/losses on long-service awards in OCI | **100% in P&L** for Other Long-Term benefits! |
| **Discount rate for FVPA** | Using *expected* rate of return on plan assets | PAS 19 uses **the SAME discount rate** as DBO! |
| **Bonus Case 3 tax deduction** | Writing `T% × P` instead of `T% × (P − B)` | Bonus is tax-deductible → tax is `T% × (P − B)`. |

---

## 8. Worked Examples (₱)

### Example 1 — All 4 Bonus Formulas (`P = ₱1,000,000`, `B% = 10%`, `T% = 25%`)
- **Case 1 (Before B, Before T):** `₱1,000,000 × 0.10` = **₱100,000**
- **Case 2 (After B, Before T):** `₱1,000,000 × 0.10 ÷ 1.10` = **₱90,909.09** *(Check: `0.10 × (1,000,000 − 90,909.09) = ₱90,909.09` ✓)*
- **Case 3 (After T, Before B):** `(1,000,000 × 0.10 × 0.75) ÷ (1 − 0.025)` = `75,000 ÷ 0.975` = **₱76,923.08** *(Check: Tax = `0.25 × (1,000,000 − 76,923.08) = ₱230,769.23`; `0.10 × (1,000,000 − 230,769.23) = ₱76,923.08` ✓)*
- **Case 4 (After B, After T):** `(1,000,000 × 0.10 × 0.75) ÷ (1 + 0.075)` = `75,000 ÷ 1.075` = **₱69,767.44** *(Check: `0.10 × (1,000,000 − 69,767.44) × 0.75 = ₱69,767.44` ✓)*

### Example 2 — Defined Benefit Plan (5-Step Summary)
Beginning balances: **DBO = ₱4,000,000**, **FVPA = ₱3,200,000** (Beg. Net DB Liability = **₱800,000**). Discount rate = **8%**.  
Current service cost = **₱500,000** | Past service cost = **₱100,000** | Actual return on plan assets = **₱310,000** | Contributions = **₱600,000** | Benefits paid = **₱250,000** | Actuarial loss on DBO = **₱70,000**.

- **Ending DBO:** `₱4,000,000 + ₱500,000 + ₱100,000 + ₱320,000 (8%×4M) + ₱70,000 − ₱250,000` = **₱4,740,000**
- **Ending FVPA:** `₱3,200,000 + ₱310,000 + ₱600,000 − ₱250,000` = **₱3,860,000**
- **Ending Net DB Liability:** `₱4,740,000 − ₱3,860,000` = **₱880,000** *(Net increase of **₱80,000**)*
- **P&L — Defined Benefit Cost:** Service Cost (`₱500k + ₱100k`) + Net Interest (`₱320k − ₱256k [8%×3.2M]`) = `₱600,000 + ₱64,000` = **₱664,000**
- **OCI — Remeasurement Loss:** Actuarial Loss on DBO (`₱70,000`) − FVPA Remeasurement Gain (`₱310k − ₱256k = ₱54,000`) = **₱16,000 Loss**
- **Journal Entry:**
  - Dr. Retirement Benefit Expense (P&L) `₱664,000`
  - Dr. Remeasurement Loss (OCI) `₱16,000`
    - Cr. Cash (Contributions) `₱600,000`
    - Cr. Accrued Benefit Liability `₱80,000` *(Check: `₱664k + ₱16k = ₱680k = ₱600k + ₱80k` ✓)*

---

## 9. One-Page Summary

- **SPOT:** Short-term (undiscounted), Post-employment (DC vs. DB), Other Long-Term (100% P&L), Termination (earlier of irrevocable offer or restructuring).
- **Compensated Absences:** Non-accumulating = expense when taken; Accumulating = accrue as earned.
- **Defined Benefit 3 Buckets:** Service Cost (**P&L**), Net Interest (**P&L**), Remeasurements (**OCI, never recycled**).
- **Net Asset Cap:** Lower of Surplus and Asset Ceiling.
- **2027 PFRS 18:** Service Cost = **Operating**; Net Interest = **Financing** (generally); Remeasurements = **OCI**.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Source Section | Issue Found in Original Notes | Correction / Addition Made |
|---|---|---|
| Post-Employment Table | Stray `"%4"` characters appearing at the start of every bullet inside the comparison table. | Cleaned all bullets into readable Markdown table. |
| Defined Benefit Heading | **Copy-paste error:** Wrote `"Accounting for a defined contribution plan more complex"` under the *Defined Benefit Plans* section. | Corrected to **Defined Benefit Plan**. |
| Typos | `"PROJECTED UNIT CREDIT MEHOD"`, `"can. no longer withdraw"`. | Fixed to `"METHOD"` and `"can no longer withdraw"`. |
| Bonus Formulas | Formulas presented without algebraic derivation or `₱` checks (easy to misread parentheses). | Added clean simplified formulas, full algebraic derivations, and worked `₱` verification checks for all 4 cases. |
| Worked Examples | **Missing:** Zero worked `₱` examples in source. | Added complete 4-case bonus example + full 5-step Defined Benefit example with balanced journal entry. |
| Standards Update | Missing **PFRS 18** (effective Jan 1, 2027) classification & **PFRS for SMEs 3rd Ed.** note. | Added `> [!IMPORTANT]` alert box. |
