# Government Grants

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 16  
> **Applicable Standards:** **PAS 20** (*Accounting for Government Grants and Disclosure of Government Assistance*) | **PFRS 18** *(consequential amendments effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 24** *(effective January 1, 2027)*  
> **Edition:** Updated as of December 2026 *(with January 1, 2027 PFRS 18 & SME 3rd Ed. alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update](#1-20262027-standards-update)
2. [Definitions & Scope (PAS 20)](#2-definitions--scope-pas-20)
3. [Recognition Criteria](#3-recognition-criteria)
4. [Measurement Rules (Monetary & Non-Monetary)](#4-measurement-rules-monetary--non-monetary)
5. [Income Approach: Systematic Matching Principles](#5-income-approach-systematic-matching-principles)
6. [Presentation: Gross vs. Net Approach](#6-presentation-gross-vs-net-approach)
7. [Repayment of Government Grants (Approaches 1 & 2)](#7-repayment-of-government-grants-approaches-1--2)
8. [Disclosure Requirements](#8-disclosure-requirements)
9. [Side-by-Side: Full PFRS (PAS 20) vs. PFRS for SMEs (Sec. 24)](#9-side-by-side-full-pfrs-pas-20-vs-pfrs-for-smes-sec-24)
10. [Worked Examples (₱)](#10-worked-examples-)
11. [CPALE Exam Traps, Tricks & Memory Hooks](#11-cpale-exam-traps-tricks--memory-hooks)
12. [One-Page Summary](#12-one-page-summary)
13. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update

> [!IMPORTANT]
> **Key 2027 Philippine Standard Interactions**  
> 1. **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027):** Consequential amendments align PAS 20 profit or loss presentation with PFRS 18's five categories. Income-related government grants recognized in profit or loss — whether presented separately (*gross*) or deducted from related expenses (*net*) — **normally fall under the Operating category** (the default residual category for ongoing business activities), unless directly linked to an item outside operating.
> 2. **PFRS for SMEs Third Edition — Section 24 (*Government Grants*, effective January 1, 2027):** Unlike full PAS 20 (which uses the **income/matching approach** and allows nominal amount for non-monetary grants), SMEs use the **performance model** and measure **all** grants strictly at **fair value**.

---

## 2. Definitions & Scope (PAS 20)

- **Government Assistance:** Action by government designed to provide an economic benefit **specific to an entity** or range of entities qualifying under certain criteria. *No value can reasonably be placed upon it* (or it cannot be distinguished from normal trading transactions).
- **Government Grants** *(a.k.a. subsidy, subvention, or premium)*: Assistance by government in the form of **transfers of resources** to an entity in return for **past or future compliance** with certain conditions relating to the operating activities of the entity.

> **Golden Rule:** *All government grants are government assistance, but NOT all government assistance are government grants.* What distinguishes them is that a **government grant can be reasonably measured**!

| Government Assistance (NOT a Grant) | NOT Government Assistance |
|---|---|
| Free technical or marketing advice | General infrastructure in development areas (e.g., roads, bridges, telecom networks) |
| Provision of guarantees (no cash transfer) | Imposition of trading constraints on competitors |
| Government procurement policy responsible for part of sales | Improved facilities (e.g., irrigation) benefiting an entire local community |
| Tax benefits *(conceptually assistance, **but excluded from PAS 20 scope** — governed by PAS 12!)* | |

> [!LAYMAN]
> **Think of the difference between Advice, a Free Bridge, and a Cash Check:**  
> - **Government builds a public highway near your factory** → *NOT government assistance* (everyone benefits, not specific to you).  
> - **Government gives you free marketing consultants** → *Government assistance, NOT a grant* (specific to you, but hard to put an exact peso price on it → disclose only!).  
> - **Government gives you ₱5,000,000 to buy solar panels** → *Government grant* (specific transfer of measurable resources → record on the balance sheet & income statement!).

### Scope of PAS 20
**Applies to:**
1. Accounting and disclosure of **government grants**.
2. Disclosure of **other forms of government assistance**.

**Does NOT apply to:**
1. Accounting for government grants reflecting effects of changing prices / **hyperinflationary economies** (PAS 29).
2. **Tax benefits** such as income tax holidays, investment tax credits, accelerated depreciation allowances, and reduced income tax rates (**PAS 12**).
3. Government participation in the **ownership** of the entity (equity contribution, not a grant).
4. Government grants covered by **PAS 41 (*Agriculture*)** — biological assets measured at fair value less costs to sell.

---

## 3. Recognition Criteria

A government grant (including a non-monetary grant at fair value) shall **NOT** be recognized until there is **reasonable assurance** that:
1. The entity **will comply** with the conditions attaching to the grant; **AND**
2. The grant **will be received**.

> [!IMPORTANT]
> **Receipt alone is NOT enough!** Actually receiving the cash does **not** by itself provide conclusive evidence that the attached conditions have been or will be fulfilled.

```mermaid
flowchart TD
    A["Government Grant / Transfer"] --> B{"Reasonable assurance:<br/>(1) Comply with conditions?<br/>(2) Grant will be received?"}
    B -- "NO" --> C["Do NOT recognize grant<br/>(If cash already received:<br/>record as refundable liability)"]
    B -- "YES" --> D["Recognize & Measure Grant"]
    D --> E{"Type of Grant?"}
    E -- "Asset-Related" --> F["Gross: Deferred Income<br/>OR Net: Deduct from Asset Cost"]
    E -- "Income-Related" --> G["Gross: Other Operating Income<br/>OR Net: Deduct from Related Expense"]
```

---

## 4. Measurement Rules (Monetary & Non-Monetary)

| Grant Type | Measurement Rule (PAS 20) |
|---|---|
| **Monetary — Cash** | **Face value** (amount received) |
| **Monetary — Receivable** | **Fair value** (present value if long-term) |
| **Monetary — Forgivable Loan** | Treated as a government grant **when there is reasonable assurance** the entity will meet the forgiveness terms → **Carrying amount of the loan** |
| **Monetary — Zero-Interest or Below-Market Government Loan** | Measure loan initially at **fair value** (PV discounted at prevailing market rate per **PFRS 9**). **Grant benefit** = $\text{Cash Proceeds} - \text{Fair Value of Loan}$ (recorded as Deferred Grant Income / Discount on Loan Payable, amortized systematically) |
| **Non-Monetary Grant** *(e.g., land, equipment)* | Policy choice — **EITHER**:<br>1. **Fair value** of *both* the asset and the grant; **OR**<br>2. **Nominal amount** *(plus any expenditure directly attributable to preparing the asset for its intended use)* |

---

## 5. Income Approach: Systematic Matching Principles

Under PAS 20, government grants are **never credited directly to equity** (capital approach is prohibited). They are recognized in profit or loss on a **systematic basis** over the periods in which the entity recognizes as **expenses** the related costs the grant is intended to compensate (*Matching Concept*).

| Scenario | How to Recognize Grant Income |
|---|---|
| **(a) Grant for specific expenses** *(e.g., payroll, training)* | Recognized over the period(s) the **related expense** is incurred |
| **(b) Grant related to depreciable asset** *(e.g., building, machine)* | Recognized over the asset's useful life **in proportion to depreciation** (same method: straight-line, SYD, double-declining, etc.) |
| **(c) Grant related to non-depreciable asset** *(e.g., land with conditions)* | Recognized over the periods that **bear the cost of meeting the conditions** *(e.g., land granted on condition you build a factory → recognize grant income over the **factory's** useful life!)* |
| **(d) Grant compensating past expenses/losses OR immediate financial support** (no future related costs) | Recognized **immediately in full** in profit or loss in the period it **becomes receivable** |

---

## 6. Presentation: Gross vs. Net Approach

### A. Grants Related to Assets
*(Primary condition: entity must purchase, construct, or acquire long-term assets.)*

| Financial Statement | **Gross Presentation** *(Deferred Income Method)* | **Net Presentation** *(Deduction from Asset Method)* |
|---|---|---|
| **Statement of Financial Position** | Grant presented separately as **Deferred Income** (liability — split current/non-current) | Grant is **deducted directly** from the carrying amount of the related asset |
| **Statement of Profit or Loss** *(Operating Category under PFRS 18)* | Periodic amortization reported separately in **Other Income** (Operating) | Periodic benefit is **deducted from Depreciation Expense** (lower depreciation!) |

### B. Grants Related to Income
*(Residual definition: any government grant other than a grant related to assets.)*

| Financial Statement | **Gross Presentation** | **Net Presentation** |
|---|---|---|
| **Statement of Profit or Loss** *(Operating Category under PFRS 18)* | Reported separately in **Other Income** (Operating) | **Deducted directly from the related expense** |

> [!TIP]
> **Exam Shortcut:** Whether an entity uses **Gross** or **Net** presentation, the **net effect on Profit or Loss** (and **Retained Earnings**!) is **100% identical**! Only the individual line items and total assets/liabilities differ.

---

## 7. Repayment of Government Grants (Approaches 1 & 2)

If a government grant becomes **repayable** because conditions were breached, the repayment is accounted for as a **change in accounting estimate** (PAS 8) — applied **prospectively** (no restatement of prior periods!).

| Grant Type | Presentation Method Used | Repayment Treatment |
|---|---|---|
| **Grant Related to Income** | Gross or Net | **Approach 1** |
| **Grant Related to Assets** | Gross (Deferred Income) | **Approach 1** |
| **Grant Related to Assets** | Net (Deducted from Asset Cost) | **Approach 2** |

### Approach 1 (Applied to Deferred Income / Income Grants)
1. Apply repayment **first** against any **unamortized Deferred Grant Income** balance.
2. Any **excess** repayment over the unamortized deferred income is recognized **immediately as an expense** (Loss on Repayment of Grant) in profit or loss.

### Approach 2 (Applied to Asset Grants under Net Presentation)
1. **Increase the carrying amount of the asset** by the amount of repayment (Cr. Cash).
2. Calculate the **cumulative additional depreciation** that *would have been recognized to date* had the grant never existed, and recognize that **catch-up depreciation immediately as an expense** in profit or loss! (Cr. Accumulated Depreciation).

---

## 8. Disclosure Requirements

Under PAS 20.39, an entity must disclose:
1. The **accounting policy adopted** for government grants, including the **methods of presentation** (gross vs. net) adopted in the financial statements.
2. The **nature and extent** of government grants recognized in the financial statements and an indication of **other forms of government assistance** from which the entity has directly benefited.
3. **Unfulfilled conditions and other contingencies** attaching to government assistance that has been recognized.

> [!TIP]
> **Classic CPALE Trick Question:** Is an entity **required** to disclose the **name of the government agency** that gave the grant, the date of sanction, or the date cash was received?  
> **NO!** PAS 20 does **NOT** require disclosing the name of the government agency!

---

## 9. Side-by-Side: Full PFRS (PAS 20) vs. PFRS for SMEs (Sec. 24)

| Feature | Full PFRS — **PAS 20** (w/ PFRS 18 in 2027) | PFRS for SMEs **3rd Ed. — Section 24** (≥Jan 1, 2027) |
|---|---|---|
| **Recognition Model** | **Income / Matching approach** (systematic basis over related cost periods) | **Performance model**: No future conditions → recognize immediately when receivable; With conditions → recognize **only when met** |
| **Non-Monetary Grants** | **Fair value** OR **Nominal amount** + direct costs | **Fair value ONLY** (no nominal amount option) |
| **Presentation (Asset Grants)** | Choice: **Gross** (Deferred Income) OR **Net** (deduct from asset) | Recognized as **liability** until performance conditions met; no net-against-asset deduction |
| **P&L Category (2027)** | **Operating category** (default under PFRS 18) | Traditional income statement (other income) |

---

## 10. Worked Examples (₱)

### Example 1: Grant Related to Depreciable Asset — Gross vs. Net Presentation
**Facts:** On **January 1, 2026**, Bacolod Solar Corp. purchased solar equipment costing `₱10,000,000` (useful life: **5 years**, straight-line, zero residual value). On the same date, it received a `₱2,000,000` government grant to help acquire the equipment.

| Transaction / 2026 Entry | **Gross Presentation** | **Net Presentation** |
|---|---|---|
| **Jan 1, 2026: Buy equipment** | Dr. Equipment `10,000,000`<br>&nbsp;&nbsp;Cr. Cash `10,000,000` | Dr. Equipment `10,000,000`<br>&nbsp;&nbsp;Cr. Cash `10,000,000` |
| **Jan 1, 2026: Receive grant** | Dr. Cash `2,000,000`<br>&nbsp;&nbsp;Cr. Deferred Grant Income `2,000,000` | Dr. Cash `2,000,000`<br>&nbsp;&nbsp;Cr. Equipment `2,000,000` |
| **Dec 31, 2026: Depreciation** | Dr. Depreciation Exp. `2,000,000`<br>&nbsp;&nbsp;Cr. Accum. Depr. `2,000,000` | Dr. Depreciation Exp. `1,600,000`<br>&nbsp;&nbsp;Cr. Accum. Depr. `1,600,000`<br>*(₱8,000,000 ÷ 5 yrs)* |
| **Dec 31, 2026: Grant income** | Dr. Deferred Grant Income `400,000`<br>&nbsp;&nbsp;Cr. Grant Income (Operating) `400,000` | *(Already reflected in lower depreciation!)* |
| **Net P&L Effect (2026)** | `₱400,000 − ₱2,000,000 =` **(₱1,600,000)** | **(₱1,600,000)** — *Identical!* |
| **Dec 31, 2026: Carrying Amount of Equipment** | `₱8,000,000` *(+ Deferred Income `₱1,600,000`)* | `₱6,400,000` *(Net: `₱8,000,000 − ₱1,600,000`)* |

### Example 2: Repayment of Grant (Same Facts as Example 1)
**Facts:** On **January 1, 2028** (beginning of Year 3 — 2 years have passed), Bacolod Solar Corp. breaches a condition and must **repay the entire `₱2,000,000` grant** in cash.

- **Under Approach 1 (Gross Presentation):**
  - Unamortized Deferred Grant Income at Jan 1, 2028 = `₱2,000,000 − (2 × ₱400,000) = ₱1,200,000`
  - Excess repayment over deferred income = `₱2,000,000 − ₱1,200,000 = ₱800,000` (immediate expense!)
  ```text
  Dr. Deferred Grant Income                  1,200,000
  Dr. Loss on Repayment of Grant               800,000
      Cr. Cash                                           2,000,000
  ```
- **Under Approach 2 (Net Presentation):**
  - **Step 1:** Increase asset carrying amount by full repayment (`₱2,000,000`).
  - **Step 2:** Catch-up cumulative additional depreciation for Years 1 & 2 (`2 × ₱400,000 = ₱800,000`) immediately to expense!
  ```text
  Dr. Equipment                              2,000,000
      Cr. Cash                                           2,000,000

  Dr. Depreciation Expense (catch-up)          800,000
      Cr. Accumulated Depreciation                         800,000
  ```
  *(Verify: New net carrying amount = `₱4,800,000 + ₱2,000,000 − ₱800,000 = ₱6,000,000` — exact carrying amount of a `₱10M` asset after 2 years of depreciation! Remaining 3 years will depreciate at `₱2,000,000/yr`.)*

### Example 3: Zero-Interest Government Loan (Below-Market Rate)
**Facts:** On **January 1, 2026**, Laguna Tech Corp. receives a `₱1,000,000` 3-year, **0%-interest** loan from a government agency. The prevailing market interest rate is **10%**. (`PV of 1 at 10%, 3 periods = 0.7513`).

- **Fair value of loan** = `₱1,000,000 × 0.7513 = ₱751,300`
- **Government grant benefit** = `₱1,000,000 − ₱751,300 = ₱248,700`
```text
Jan 1, 2026 (Initial recognition):
Dr. Cash                                   1,000,000
Dr. Discount on Loan Payable                 248,700
    Cr. Loan Payable                                   1,000,000
    Cr. Deferred Grant Income                            248,700

Dec 31, 2026 (Year 1 interest accretion @ 10%):
Dr. Interest Expense                          75,130   (₱751,300 × 10%)
    Cr. Discount on Loan Payable                          75,130

Dr. Deferred Grant Income                     75,130   (matched to interest expense!)
    Cr. Grant Income (Operating)                          75,130
```
*(Zero net P&L impact because the government grant exactly subsidizes the imputed interest expense!)*

### Example 4: Non-Depreciable Asset (Land) With Construction Condition
**Facts:** Government grants land (fair value `₱5,000,000`) to Tacloban Foods on condition that it constructs a factory (cost `₱12,000,000`, useful life **20 years**) on the land.
- **Rule:** Land is non-depreciable, so recognize the `₱5,000,000` grant income systematically over the **20-year useful life of the factory** (`₱250,000 per year`).

---

## 11. CPALE Exam Traps, Tricks & Memory Hooks

1. **Trap — Crediting Government Grants to Equity (Donated Capital):** **WRONG under PAS 20!** Grants are **never** credited directly to equity — always use the **Income Approach**.
2. **Trap — Immediate Recognition Upon Cash Receipt:** Cash receipt alone is **not** enough if future conditions exist. Defer the grant until conditions are met / costs are incurred.
3. **Trap — Forgetting Catch-Up Depreciation on Approach 2 Repayment:** When repaying a net-presented asset grant, you don't just debit the asset — you **must** also recognize the cumulative missed depreciation immediately in P&L!
4. **Trap — Non-Monetary Grant Measurement Mix-Up:** Under PAS 20, use **either** fair value for both asset & grant **or** nominal amount + direct costs. Under **PFRS for SMEs Sec. 24**, **only fair value** is allowed.
5. **Trap — Disclosing Government Agency Name:** **NOT** required under PAS 20.
6. **Trap — Tax Holidays as PAS 20 Grants:** Tax holidays, reduced tax rates, and investment tax credits are **excluded** from PAS 20 (they fall under **PAS 12**).

---

## 12. One-Page Summary

- **Definition:** Transfer of measurable resources from government for **past or future compliance** with operating conditions.
- **Recognition:** Reasonable assurance of **(1) compliance** AND **(2) receipt**.
- **Measurement:** Cash (face), Receivable (FV), Forgivable loan (carrying amount when assured), Below-market loan (`Proceeds − PV at market rate`), Non-monetary (FV **or** nominal amount + direct costs; SMEs = FV only).
- **Income Approach:** Systematic matching to related costs (expense → expense period; depreciable asset → depreciation; non-depreciable asset → condition fulfillment period; past/immediate support → immediately when receivable).
- **Presentation:** Gross (Deferred Income / Other Operating Income) vs. Net (deduct from Asset / deduct from Depreciation or Expense) → **identical net P&L**. Under **PFRS 18 (Jan 1, 2027)**, grant income normally belongs in the **Operating category**.
- **Repayment (Change in Estimate, prospective):** **Approach 1** (clear Deferred Income, excess → expense); **Approach 2** (increase Asset carrying amount + catch-up cumulative depreciation → expense).
- **PFRS for SMEs 3rd Ed. (Sec. 24, Jan 1, 2027):** Uses **performance model**, **fair value only**, no net-against-asset option.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Issue Found in Original Material | Correction / Enhancement Applied |
|---|---|---|
| Definition of Terms | Critical typo: `"for part or future compliance"` | Corrected to `"for **past** or future compliance"` |
| Government Assistance Table | Listed `"Tax benefits"` in table without warning it is excluded from PAS 20 scope | Clarified that tax benefits are excluded from PAS 20 (governed by **PAS 12**) |
| Measurement Table (Non-Monetary) | Blended `"Fair value or Nominal amount plus direct costs"` ambiguously | Clarified the two separate policy choices: (1) Fair value of both, OR (2) Nominal amount + directly attributable costs |
| Measurement Table (Forgivable / Below-Market Loans) | Omitted reasonable-assurance trigger for forgivable loans and PV formula for below-market loans | Added full PFRS 9 PV measurement rule (`Cash Proceeds − FV of Loan`) and reasonable-assurance requirement |
| 2027 Updates | Zero mention of **PFRS 18** consequential amendments or **PFRS for SMEs 3rd Ed. Sec. 24** | Added `> [!IMPORTANT]` update callout, PFRS 18 **Operating category** mapping, and full side-by-side PAS 20 vs. SME Section 24 comparison table |
| Entire Document | Zero worked examples (`₱`), zero journal entries, zero Mermaid diagrams, no layman analogies, no exam traps | Added 4 complete `₱` worked examples (Gross vs. Net, Repayment Approaches 1 & 2, 0% Loan, Land w/ Factory), Mermaid decision tree, layman callout, traps, and One-Page Summary |
