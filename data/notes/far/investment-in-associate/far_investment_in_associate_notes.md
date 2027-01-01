# Investment in Associates

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 24  
> **Applicable Standards:** **PAS 28** (*Investments in Associates and Joint Ventures*) | **PFRS 18** *(effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 14** *(effective January 1, 2027)* | **PAS 36** (*Impairment of Assets*)  
> **Edition:** Updated as of December 2026 *(with January 1, 2027 PFRS 18 & SME 3rd Ed. alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update](#1-20262027-standards-update)
2. [Basic Concepts & Significant Influence](#2-basic-concepts--significant-influence)
3. [Initial Measurement (Equity Method)](#3-initial-measurement-equity-method)
4. [Subsequent Measurement & T-Account Framework](#4-subsequent-measurement--t-account-framework)
5. [Investee with Heavy Losses](#5-investee-with-heavy-losses)
6. [Changes in Percentage Ownership](#6-changes-in-percentage-ownership)
7. [Intercompany Transactions (Upstream & Downstream)](#7-intercompany-transactions-upstream--downstream)
8. [Presentation, Reporting & Policy Alignment](#8-presentation-reporting--policy-alignment)
9. [Side-by-Side: Full PFRS (PAS 28) vs. PFRS for SMEs (Sec. 14)](#9-side-by-side-full-pfrs-pas-28-vs-pfrs-for-smes-sec-14)
10. [Worked Examples (₱)](#10-worked-examples-)
11. [CPALE Exam Traps, Tricks & Memory Hooks](#11-cpale-exam-traps-tricks--memory-hooks)
12. [One-Page Summary](#12-one-page-summary)
13. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update

> [!IMPORTANT]
> **Key 2027 Philippine Standard Alignment**  
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027):** Income and expenses from investments in associates and joint ventures accounted for using the **equity method** under PAS 28 (including the investor's share of profit or loss, impairment losses/reversals, and gains/losses on disposal) **must be classified in the Investing category** on the statement of profit or loss — contributing to *Profit or loss before financing and income taxes*, **NOT Operating Profit**. Even entities whose main business activity is investing in assets **cannot** move equity-accounted associates into Operating Profit.  
> - **PFRS for SMEs Third Edition — Section 14 (*Investments in Associates*, effective January 1, 2027):** Adopted by the FSRSC on May 16, 2025. Aligns treatment of long-term interests that in substance form part of the net investment (apply **Section 11** *Financial Instruments* first before applying Section 14 loss absorption) and clarifies that when an impairment indicator arises, the **entire carrying amount** (including such long-term interests) is tested for impairment.

---

## 2. Basic Concepts & Significant Influence

### Definitions
- **Associate:** An entity (including an unincorporated entity such as a partnership) over which the investor has **significant influence**.
- **Significant influence:** The power to **participate** in the financial and operating policy decisions of the investee, but **not** control or joint control over those policies.
- **Control (PFRS 10):** The power to direct the relevant activities of an investee, exposure or rights to variable returns, and the ability to use power to affect those returns *(replaces the outdated PAS 27 wording "power to govern financial and operating policies")*.

> [!LAYMAN]
> **Think of a restaurant group chat.**  
> - **Less than 20% (PFRS 9):** You're just a customer/passive investor — you eat the food (dividends) and check if the value goes up, no seat at the decision table.  
> - **20%–50% (PAS 28 — Significant Influence):** You're in the management group chat. You can't force a vote alone, but your voice genuinely matters when picking the menu and budget.  
> - **More than 50% (PFRS 10 — Control):** You own the restaurant. You make the final call.

### Quantitative vs. Qualitative Thresholds

- **Quantitative threshold (rebuttable presumption):** Holding **20% or more** of the **voting power** (directly or indirectly through subsidiaries) presumes significant influence, *unless it can be clearly demonstrated that this is not the case*. Conversely, holding less than 20% presumes *no* significant influence unless clearly demonstrated otherwise.
- **Qualitative indicators (PAS 28.6 — Memory Hook: `PaRE ProMI`):**
  1. **Pa**rticipation in policy-making processes (including decisions about dividends or other distributions)
  2. **R**epresentation on the board of directors or equivalent governing body
  3. **P**rovision of **e**ssential technical information
  4. **M**aterial transactions between the investor and the investee
  5. **I**nterchange of managerial personnel

### Potential Voting Rights vs. Present Ownership Interest
- When **assessing** whether significant influence exists (the 20% test), include **potential voting rights** that are *currently exercisable or convertible* (e.g., share warrants, share options, convertible debt/preference shares).
- When **computing the investor's share of profit/loss and OCI**, use **present ownership interest ONLY** — *ignore* potential voting rights (unless an in-substance current access to returns exists).

```mermaid
flowchart TD
    A["Equity Investment in Ordinary Shares"] --> B{"Power to control?"}
    B -- "Yes (PFRS 10)" --> C["Subsidiary: Consolidation (Acquisition Method)"]
    B -- "No" --> D{"Joint control?"}
    D -- "Yes (PFRS 11 / PAS 28)" --> E["Joint Venture: Equity Method"]
    D -- "No" --> F{"Significant influence? (20%+ voting power incl. currently exercisable potential voting rights, or PaRE ProMI)"}
    F -- "Yes (PAS 28)" --> G["Associate: Equity Method (One-Line Consolidation)"]
    F -- "No (PFRS 9)" --> H["Financial Asset: FVPL or FVOCI"]
```

---

## 3. Initial Measurement (Equity Method)

Under the **equity method** ("one-line consolidation"), the investment is initially recognized at **cost + directly attributable transaction costs** (unlike FVPL, transaction costs are **capitalized**).

On acquisition date, compare **Acquisition Cost** against the investor's **Share of Fair Value (FV) of the Associate's Net Identifiable Assets**:

$$\text{Goodwill / (Bargain Purchase Gain)} = \text{Cost} - \left(\%\text{ Ownership} \times \text{FV of Associate's Net Assets}\right)$$

| Comparison | Result | Accounting Treatment |
|---|---|---|
| **Cost = Share of FV of Net Assets** | Neither goodwill nor gain | No excess amortization problem beyond any FV adjustments. |
| **Cost > Share of FV of Net Assets** | **Implied Goodwill** | Included in carrying amount of investment; **NOT** accounted for separately and **NOT** amortized. Tested for impairment together with the investment as a whole under **PAS 36**. |
| **Cost < Share of FV of Net Assets** | **Gain on Bargain Purchase** | Included immediately as **income** in determining the investor's share of the associate's profit or loss in the acquisition period (`Dr Investment in Associate / Cr Investment Income`). |

> [!NOTE]
> **Under-/Over-valuation of Net Assets:** Differences between the **FV** and **carrying amount (CA)** of the associate's identifiable assets and liabilities at acquisition date are **not** booked separately on the investor's balance sheet. Instead, their **amortization** (for depreciable/amortizable assets, inventory, or liabilities) adjusts **Investment Income** and the **Investment in Associate** account in subsequent periods. Land and indefinite-life intangibles are adjusted only when sold or impaired.

---

## 4. Subsequent Measurement & T-Account Framework

The investment carrying amount changes every period for the investor's share of post-acquisition changes in the associate's equity:

$$\text{Ending Investment} = \text{Beg. CA} + \text{Investment Income} + \text{Share of OCI} - \text{Share of Dividends} - \text{Share of OCL} - \text{Impairment Loss}$$

### Investment in Associate — T-Account

| Debit (+) | Credit (−) |
|---|---|
| Beginning balance | Share of **dividends** declared (ordinary shares) |
| **Investment income** (P/L) — see breakdown below | Share of investee's **OCL** (OCI losses) |
| Share of investee's **OCI** (e.g., revaluation surplus) | **Impairment loss** (P/L — PAS 36) |
| **Ending Balance** | |

### Investment Income (P/L — Investing Category under PFRS 18)

| Deductions (−) | Additions (+) |
|---|---|
| Amortization of **undervaluation of assets** (e.g., equipment FV > CA) | **Share in investee's profit** (or deduct share of loss) |
| Amortization of **overvaluation of liabilities** | Amortization of **overvaluation of assets** (FV < CA) |
| Investor's share of **unrealized intercompany profit** | Amortization of **undervaluation of liabilities** |
| | **Gain on bargain purchase** (year of acquisition only) |
| | Investor's share of **realized intercompany profit** (from prior periods) |
| | **Net Investment Income** |

### Preference Share Dividends Adjustment
When the associate has **outstanding preference shares held by parties other than the investor**, adjust the associate's profit/loss *before* multiplying by the investor's ownership %:
- **Cumulative preference shares:** Deduct **1 year's preference dividend**, *whether declared or not* (do not deduct arrears from prior years — those were deducted in prior years!).
- **Non-cumulative preference shares:** Deduct preference dividend **only if declared**.

### Impairment of Investment in Associate (PAS 28.40–43 & PAS 36)
1. Apply **PFRS 9** first to any other financial instruments in the associate that are not equity-accounted.
2. Check for **objective evidence of impairment** (significant financial difficulty, breach of contract, bankruptcy, adverse market changes).
3. If an indicator exists, test the **entire carrying amount** of the investment (including embedded goodwill) as a **single asset** under **PAS 36**: compare CA vs. higher of **FV less costs of disposal** and **Value in Use (VIU)**.
4. Because goodwill is *not* separately recognized, **impairment losses CAN be reversed** in subsequent periods to the extent the recoverable amount subsequently increases (PAS 28.42 / PAS 36.114).

---

## 5. Investee with Heavy Losses

Per **PAS 28.38–39**, if the investor's share of losses equals or exceeds its **interest in the associate**, the investor **discontinues recognizing further losses** — the investment is reported at **nil (₱0)**.

**Order of Loss Absorption** *(reverse order of liquidity / seniority)*:
1. **Investment in Associate** (ordinary shares)
2. **Investment in Preference Shares** of the associate *(long-term interest)*
3. **Unsecured long-term receivables / loans** *(settlement neither planned nor likely in the foreseeable future)*

*(Note: Trade receivables, trade payables, and secured loans are **NOT** part of the investor's interest in the associate.)*

- **After interest reaches ₱0:** Disclose **unrecognized losses** in the notes. Only recognize *additional* losses if the investor has incurred **legal or constructive obligations** or made payments on behalf of the associate (record a **liability**).
- **Recovery:** When the associate subsequently reports profits, resume recognizing share of profits **only after** the investor's share of profits **equals** the cumulative unrecognized losses.

> [!LAYMAN]
> **Limited liability shields your wallet.**  
> You can't lose more than what you put into the associate (plus long-term loans you don't expect back soon). Once your investment hits `₱0`, you stop subtracting losses on the balance sheet — you just track the "IOU shadow loss" in the notes. When the associate starts making money again, it has to pay off that shadow loss first before you report positive income.

---

## 6. Changes in Percentage Ownership

### A. Step-Acquisition (Achieving Significant Influence in Stages)
When an investor holds an equity investment under PFRS 9 (e.g., 5%) and acquires additional shares (e.g., +15% = 20%) to gain significant influence:
- **Under PFRS (Fair Value Approach — by analogy to PFRS 3):**
  $$\text{Initial Cost of Investment in Associate} = \text{FV of Previously Held Interest} + \text{Cost of New Investment}$$
  - If the previous investment was **FVPL**, remeasure to FV at acquisition date with gain/loss in **P/L**.
  - If the previous investment was **FVOCI (equity)**, remeasure to FV in **OCI**; transfer cumulative OCI directly to **Retained Earnings** (do *not* recycle to P/L).
- **Note on U.S. GAAP (Cost Approach):** The source notes also mention the Cost Approach (prospective vs. retrospective catch-up). On the Philippine CPALE, **always use the Fair Value Approach unless the problem explicitly specifies U.S. GAAP / Cost Approach**.

### B. Deemed Sale or Dilution
Occurs when the associate issues **new shares to other parties** and the investor does **not** participate (or buys fewer than its pro-rata share), reducing the investor's ownership percentage while **retaining** significant influence.

$$\text{Deemed Selling Price} = \text{New Share Issuance Proceeds} \times \text{New \% Ownership (after dilution)}$$
$$\text{Dilution Gain/(Loss) before OCI} = \text{Deemed Selling Price} - \left(\text{CA before dilution} \times \frac{\%\text{ Decrease}}{\%\text{ Original}}\right)$$

- Reclassify a **proportionate share** of any *recyclable* OCI/OCL (e.g., FCTR, FVOCI debt reserve) to **P/L**! (Non-recyclable OCI like revaluation surplus goes to **Retained Earnings**.)
- The resulting net **dilution gain or loss** is recognized in **P/L** (Investing category under PFRS 18).

### C. Cessation (Loss of Significant Influence)
When the investor sells shares (or otherwise loses significant influence) and drops below 20%:
1. **Discontinue the equity method** from the date significant influence ceases.
2. Remeasure the **retained interest** to **fair value** under PFRS 9 (as FVPL or irrevocable FVOCI).
3. Recognize the difference between *(Proceeds + FV of retained shares)* and *CA of investment* in **P/L** (Investing category under PFRS 18).
4. **Reclassify 100%** of any OCI previously recognized for the associate on the **same basis** as if the associate had directly disposed of the related assets/liabilities:
   - *Recyclable OCI* (e.g., foreign currency translation reserve, cash flow hedge, FVOCI debt) → **recycle to P/L**.
   - *Non-recyclable OCI* (e.g., revaluation surplus under PAS 16, actuarial gains/losses under PAS 19, FVOCI equity) → transfer to **Retained Earnings**.

| Component | Realized (Sold) | Unrealized (Retained) | Total |
|---|---|---|---|
| Proceeds from sale (net of disposal costs) | XX | — | XX |
| Fair value of remaining shares (reclassified to PFRS 9) | — | XX | XX |
| Less: Carrying amount of Investment in Associate | (XX) | (XX) | (XX) |
| Gain/(loss) before OCI recycling | XX/(XX) | XX/(XX) | XX/(XX) |
| Add/(less): Recycling of *recyclable* OCI to P/L | XX/(XX) | XX/(XX) | XX/(XX) |
| **Total Gain/(Loss) on Cessation (P/L)** | **XX/(XX)** | **XX/(XX)** | **XX/(XX)** |

---

## 7. Intercompany Transactions (Upstream & Downstream)

- **Upstream transaction:** Associate **sells to** Investor.
- **Downstream transaction:** Investor **sells to** Associate.

Under **PAS 28.28**, gains and losses from *both* upstream and downstream transactions are eliminated **only to the extent of the investor's unrelated ownership percentage** in the associate:

$$\text{Adjusted Investment Income} = \text{Share of Profit} - \left(\text{Unrealized Profit} \times \%\right) + \left(\text{Realized Prior Unrealized Profit} \times \%\right)$$

- **Non-depreciable assets (Inventory, Land):** Unrealized profit is eliminated while the asset stays unsold at year-end; **realized in full** when sold to unrelated third parties.
- **Depreciable/amortizable assets (Equipment, Building):** Unrealized profit is eliminated on sale date and **realized piecemeal** over the remaining useful life via depreciation/amortization (or in full upon disposal).
- **Upstream/Downstream Losses:** *Do NOT eliminate* losses if the transaction provides evidence of a **reduction in NRV** or **impairment loss** (PAS 28.29).

---

## 8. Presentation, Reporting & Policy Alignment

- **Statement of Financial Position:** Presented under **Non-current Assets** (single line item).
- **Statement of Profit or Loss (PFRS 18, Jan 1, 2027):** Presented under the **Investing category** (below Operating Profit).
- **Reporting Dates:** Use the **most recent available** financial statements of the associate. If reporting dates differ, prepare special FS as of the investor's date unless impracticable. The gap **must never exceed 3 months** (with adjustments for significant intervening transactions/events).
- **Accounting Policies:** Conform the associate's accounting policies to the investor's accounting policies for like transactions and events in similar circumstances.

---

## 9. Side-by-Side: Full PFRS (PAS 28) vs. PFRS for SMEs (Sec. 14)

| Feature | Full PFRS (PAS 28 + PFRS 18) | PFRS for SMEs 3rd Ed. (Sec. 14 — Jan 1, 2027) |
|---|---|---|
| **Allowed Models** | **Equity Method** only (exemptions in PAS 28.17) | Accounting policy choice: **Cost Model**, **Equity Method**, or **Fair Value Model** |
| **Implied Goodwill** | Not separated; **not amortized** | Included in carrying amount; **amortized** (max 10 years if life cannot be reliably estimated) |
| **Transaction Costs** | Capitalized into cost | Capitalized (under Equity or Cost model); expensed under Fair Value model |
| **Long-Term Interests (Loss Absorption)** | Apply PFRS 9 first, then absorb losses in reverse order of liquidity | **3rd Ed. aligned:** Apply **Section 11** first before Section 14 loss absorption; test entire carrying amount for impairment |
| **P/L Presentation (2027)** | Strictly **Investing category** (PFRS 18) | Not subject to PFRS 18 categories |

---

## 10. Worked Examples (₱)

### Example 1 — Comprehensive Equity Method (Excess FV, Cumulative Preference Shares, OCI, Dividends)
On **January 1, 2026**, Alpha Corp. acquires **30%** of Beta Corp.'s ordinary shares for **₱4,000,000** cash plus **₱100,000** directly attributable broker fees. At acquisition date:
- Beta's carrying amount of ordinary equity: **₱10,000,000**.
- Beta's equipment (5-year remaining life, straight-line): CA ₱1,500,000; FV **₱2,500,000** (undervalued by ₱1,000,000).
- Beta's land: CA ₱2,000,000; FV **₱3,000,000** (undervalued by ₱1,000,000).

During **2026**, Beta reports:
- Net income: **₱2,000,000** (Beta has 10% cumulative preference shares with **₱200,000** annual dividend, **not declared** in 2026).
- OCI (revaluation surplus): **₱300,000**.
- Ordinary cash dividends declared and paid: **₱500,000**.

**Step 1 — Initial Cost & Implied Goodwill:**
- Initial cost = ₱4,000,000 + ₱100,000 = **₱4,100,000**
- FV of Beta's net assets = ₱10,000,000 + ₱1,000,000 + ₱1,000,000 = **₱12,000,000**
- Share of FV of net assets = 30% × ₱12,000,000 = **₱3,600,000**
- Implied goodwill = ₱4,100,000 − ₱3,600,000 = **₱500,000** *(not separately booked, not amortized)*

**Step 2 — 2026 Investment Income (Investing Category under PFRS 18):**
- Profit attributable to ordinary shares = ₱2,000,000 − ₱200,000 (1 yr cumulative pref. div.) = **₱1,800,000**
- Alpha's share of profit = 30% × ₱1,800,000 = **₱540,000**
- Less: Amortization of undervalued equipment = (30% × ₱1,000,000) ÷ 5 yrs = **(₱60,000)**
- **2026 Investment Income = ₱480,000** *(land is not depreciated)*

**Step 3 — Ending Investment Carrying Amount (Dec 31, 2026):**
$$\text{Ending CA} = ₱4,100,000 + ₱480,000 + (30\% \times ₱300,000) - (30\% \times ₱500,000)$$
$$= ₱4,100,000 + ₱480,000 + ₱90,000 - ₱150,000 = \mathbf{₱4,520,000}$$

**Journal Entries (Alpha Corp., 2026):**
```text
Jan 1  Investment in Associate                     4,100,000
           Cash                                                4,100,000

Dec 31 Investment in Associate                       480,000
           Investment Income (P/L – Investing)                   480,000

Dec 31 Investment in Associate                        90,000
           Share in OCI – Revaluation Surplus (OCI)               90,000

Dec 31 Cash                                          150,000
           Investment in Associate                               150,000
```

---

### Example 2 — Upstream Inventory & Cessation of Significant Influence
**Part A (Upstream Sale):** In 2026, Beta (30% owned) sells inventory to Alpha for **₱400,000** (cost **₱280,000**; gross profit = **₱120,000**). At Dec 31, 2026, **25%** remains unsold in Alpha's warehouse.
- Unrealized profit in ending inventory = ₱120,000 × 25% = **₱30,000**.
- Alpha's share eliminated in 2026 = ₱30,000 × 30% = **₱9,000** *(deduct from Investment Income & Investment in Associate)*.
- In 2027, when Alpha sells the remaining goods to customers, Alpha **adds back ₱9,000** to Investment Income.

**Part B (Cessation):** Suppose Alpha holds **25%** of Gamma (CA = **₱3,000,000**; accumulated OCI revaluation surplus = **₱200,000**). Alpha sells **15%** for **₱2,100,000** cash. Remaining **10%** (reclassified to FVPL) has FV = **₱1,400,000**.
- Proceeds + FV of retained 10% = ₱2,100,000 + ₱1,400,000 = **₱3,500,000**
- Less: Total CA of investment = **(₱3,000,000)**
- **Total Gain on Cessation (P/L – Investing) = ₱500,000** *(Realized: ₱2,100,000 − ₱1,800,000 = ₱300,000; Unrealized: ₱1,400,000 − ₱1,200,000 = ₱200,000)*
- The **₱200,000 revaluation surplus** is **NOT** recycled to P/L — transfer directly to **Retained Earnings**!

---

## 11. CPALE Exam Traps, Tricks & Memory Hooks

1. **Dividends from an associate are NOT income!** They are a *return of investment* that **reduces** the `Investment in Associate` account (`Dr Cash / Cr Investment in Associate`).
2. **Transaction costs:** *Capitalized* under PAS 28 (unlike FVPL where expensed).
3. **Cumulative vs. Non-cumulative preference shares:** Only deduct **1 year** of cumulative preference dividend (whether declared or not) — ignore prior-year arrears!
4. **Goodwill vs. Bargain Purchase:** Excess cost (goodwill) stays buried in the asset (no amortization, no separate line). Excess FV over cost (bargain purchase) goes straight to **Investment Income** in Year 1.
5. **Reclassification of OCI on cessation/dilution:** Only **recyclable** OCI (e.g., FCTR, FVOCI debt) hits P/L. Revaluation surplus (PAS 16) and FVOCI equity go to **Retained Earnings**.
6. **Memory Hook — `PaRE ProMI`:** **Pa**rticipation, **R**epresentation, **P**rovision of **e**ssential tech info, **M**aterial transactions, **I**nterchange of managers.
7. **2027 PFRS 18 Trap:** Share of profit of associates is ALWAYS in the **Investing** category — never Operating Profit!

---

## 12. One-Page Summary

| Topic | Key Rule / Formula |
|---|---|
| **Significant Influence** | ≥ 20% voting power (include currently exercisable potential voting rights) or `PaRE ProMI` |
| **Share of Profit %** | Use **present ownership % only** (exclude potential voting rights) |
| **Initial Measurement** | Cost + transaction costs; implied goodwill not separated/amortized; bargain purchase → P/L income |
| **Subsequent CA** | Beg CA + Inv. Income + Share of OCI − Dividends − Share of OCL − Impairment |
| **Heavy Losses** | Cap at **₱0** in order: (1) Ordinary shares → (2) Pref. shares → (3) Unsecured LT receivables; track excess in notes |
| **Intercompany Profit** | Eliminate **unrealized profit × investor %** for *both* upstream and downstream |
| **Cessation** | Discontinue equity method; remeasure retained shares to FV; gain/loss = (Proceeds + FV) − CA; recycle *recyclable* OCI only |
| **Presentation (2027)** | Balance sheet: **Non-current Asset** \| P/L (PFRS 18): **Investing category** |

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location in Source Notes | Error / Outdated / Missing Item | Resolution in This Master Note |
|---|---|---|
| Basic Concepts | Control defined using outdated PAS 27 wording (`"power to govern... so as* to obtain benefits"`) with typo `*`. | Updated to **PFRS 10** control definition and removed typo. |
| Basic Concepts | Typos: `"usually e such as evidenced"`, `"significance influence"`. | Cleaned up grammar and spelling. |
| Initial Measurement | Missing journal entries and clear formula separating goodwill vs. bargain purchase gain. | Added formula, summary table, and worked peso journal entries. |
| Subsequent Measurement | Did not distinguish **recyclable** vs. **non-recyclable** OCI on cessation/dilution. | Added explicit PAS 28.22–23 recycling rules (P/L vs. Retained Earnings). |
| Cessation & Dilution | Table lacked numerical illustration; Step-acquisition didn't emphasize PFRS Fair Value Approach as default. | Clarified Fair Value Approach for CPALE, noted Cost Approach is U.S. GAAP, added worked peso examples. |
| Heavy Losses | Omitted legal/constructive obligation liability exception and note on trade receivables/secured loans being excluded. | Added complete PAS 28.38–39 rules. |
| 2026–2027 Standards | Omitted **PFRS 18** (Jan 1, 2027 — Investing category) and **PFRS for SMEs 3rd Ed. Sec. 14** (Jan 1, 2027). | Added Section 1 callout and Section 9 side-by-side comparison table. |
| Learning Aids | Missing Mermaid decision tree, worked peso examples, layman analogies, CPALE traps, and One-Page Summary. | Added all editorial master-note components. |
