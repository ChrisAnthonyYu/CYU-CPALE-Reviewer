# Investment in Debt Securities

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 25  
> **Applicable Standards:** **PFRS 9** (*Financial Instruments*, incl. 2026 amendments) | **PFRS 7** (*Disclosures*) | **PFRS 18** *(effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 11** *(effective January 1, 2027)*  
> **Edition:** Updated as of December 2026 *(with January 1, 2026 PFRS 9 & January 1, 2027 PFRS 18 / SME 3rd Ed. alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update](#1-20262027-standards-update)
2. [Basic Concepts & Types of Bonds](#2-basic-concepts--types-of-bonds)
3. [Classification, Measurement & Presentation (PFRS 9)](#3-classification-measurement--presentation-pfrs-9)
4. [Effective Interest Method & Accrued Interest](#4-effective-interest-method--accrued-interest)
5. [Disposal of Debt Investments](#5-disposal-of-debt-investments)
6. [Reclassification (Business Model Change)](#6-reclassification-business-model-change)
7. [Impairment & Reversal (PFRS 9 Expected Credit Loss)](#7-impairment--reversal-pfrs-9-expected-credit-loss)
8. [Side-by-Side: Full PFRS (PFRS 9) vs. PFRS for SMEs (Sec. 11)](#8-side-by-side-full-pfrs-pfrs-9-vs-pfrs-for-smes-sec-11)
9. [Worked Examples (₱)](#9-worked-examples-)
10. [CPALE Exam Traps, Tricks & Memory Hooks](#10-cpale-exam-traps-tricks--memory-hooks)
11. [One-Page Summary](#11-one-page-summary)
12. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update

> [!IMPORTANT]
> **Key 2026–2027 Philippine Standard Alignment**  
> - **PFRS 9 & PFRS 7 Amendments (*Classification and Measurement of Financial Instruments*, effective January 1, 2026):** Adopted by the FSRSC. Clarifies (1) **SPPI testing** for contingent cash flow features such as **ESG-linked interest rate adjustments** (must still resemble a basic lending arrangement), (2) **non-recourse** and **contractually linked instruments (CLI)**, (3) **electronic payment system** derecognition timing (settlement date rule + narrow policy choice), and (4) enhanced PFRS 7 disclosures for ESG/contingent terms.  
> - **PFRS 18 (effective January 1, 2027):** For typical non-financial entities, interest income, FV gains/losses, ECL impairment, and disposal gains/losses on debt securities are classified in the **Investing category** (unless investing in financial assets is a **specified main business activity**, in which case they appear in **Operating Profit**).  
> - **PFRS for SMEs Third Edition — Section 11 (*Financial Instruments*, effective January 1, 2027):** Merges old Sections 11 & 12 into a **single Section 11** (new Section 12 is *Fair Value Measurement*). **Removes the PAS 39 option**, aligns principles with PFRS 9, yet **retains the incurred-loss impairment model** (not PFRS 9's ECL model!).

---

## 2. Basic Concepts & Types of Bonds

A **bond** is a formal unconditional promise to pay a specified principal amount at a determinable maturity date and periodic interest payments at a stated (nominal/coupon) rate. The **bondholder** is the creditor/investor; the **issuer** is the debtor. The contractual terms are contained in the **bond indenture**.

| Type of Bond | Key Feature |
|---|---|
| **Term bonds** | Mature on a **single** date. |
| **Serial bonds** | Mature in **installments** (series of maturity dates). |
| **Callable bonds** | May be redeemed/called by the **issuer** before maturity (usually at a call premium; gain/loss = proceeds − carrying amount → P/L). |
| **Convertible bonds** | Give bondholders the right to convert bonds into **shares** of the issuer. *(Note: Fail SPPI as a debt asset → **FVPL**!)* |
| **Registered bonds** | Owner's name is registered in the issuer's books; interest paid to holder of record. |
| **Coupon (bearer) bonds** | Unregistered; interest paid to whoever presents the detachable coupon. |
| **Collateral trust bonds** | Secured by investments in **stocks and bonds** of other entities. |

---

## 3. Classification, Measurement & Presentation (PFRS 9)

Classification of a **debt** security under PFRS 9 requires **TWO tests**:
1. **Business Model Test** (*How does management manage the asset to generate cash flows?*), and
2. **SPPI Test** (*Are contractual cash flows Solely Payments of Principal and Interest on the principal amount outstanding?*).

```mermaid
flowchart TD
    A["Debt Security Investment"] --> B{"Passes SPPI Test?"}
    B -- "No (e.g., convertible bond)" --> C["FVPL (Mandatory)"]
    B -- "Yes" --> D{"Business Model?"}
    D -- "Hold to Collect contractual cash flows" --> E["Amortized Cost (FAC)"]
    D -- "Hold to Collect AND Sell" --> F["FVOCI (with recycling to P/L)"]
    D -- "Trading / Other / FV Option (accounting mismatch)" --> C
```

> [!LAYMAN]
> **Three buckets for lending money via bonds:**  
> - **Amortized Cost (`FAC`):** *"Buy & sit tight until maturity."* You don't care about daily market price swings — just collect coupons and principal.  
> - **FVOCI (Debt):** *"Collect coupons, but ready to sell if a good opportunity comes."* You report interest using the effective rate in P/L, while temporary market price swings park in **OCI** until you actually sell (then they move to P/L).  
> - **FVPL:** *"Trade for short-term gains (or failed SPPI)."* Every price wiggle hits P/L immediately.

| Feature | **FVPL** | **FVOCI (Debt)** | **Amortized Cost (FAC)** |
|---|---|---|---|
| **Business Model** | Trading / other / FV option (mismatch) | Hold to collect **AND** sell | Hold to collect contractual cash flows |
| **Initial Measurement** | **Fair Value** *(exclude accrued interest)* | **Fair Value + Transaction Costs** | **Fair Value + Transaction Costs** |
| **Transaction Costs** | **Expensed** outright (P/L) | **Capitalized** (adjusts effective rate!) | **Capitalized** (adjusts effective rate!) |
| **Subsequent Measurement** | **Fair Value** | **Fair Value** | **Amortized Cost** |
| **FV Changes** | **Profit or Loss** | **OCI** *(recycled to P/L on disposal!)* | Not recognized |
| **Amortization of Disc./Prem.** | **No** | **Yes** (effective interest method) | **Yes** (effective interest method) |
| **Interest Income Basis** | **Nominal / stated** rate *(or effective)* | **Effective interest** rate | **Effective interest** rate |
| **Impairment (ECL)?** | **No** *(FV changes already in P/L)* | **Yes** *(loss allowance in OCI; expense in P/L)* | **Yes** *(loss allowance deducted from CA; expense in P/L)* |
| **BS Classification** | Usually Current Asset | Non-current (or Current if maturing ≤ 12 mos) | Non-current (or Current if maturing ≤ 12 mos) |

---

## 4. Effective Interest Method & Accrued Interest

- **Accrued Interest (Between Interest Dates):** Bond prices quoted in the market exclude accrued interest unless stated otherwise. **Always deduct accrued interest** from the total cash paid to determine the initial carrying amount / fair value of the bond (`Dr Interest Receivable / Cr Cash`).
- **Present Value when price is not given:**
  $$\text{Bond FV} = \text{PV of Principal (at } i_{\text{eff}}\text{)} + \text{PV of Periodic Coupons (at } i_{\text{eff}}\text{)}$$
- **Premium vs. Discount (FAC and FVOCI only):**
  - **Premium** (`Cost > Face Value`, i.e., `Stated > Effective`): Amortization **decreases** both Carrying Amount and Interest Income.
  - **Discount** (`Cost < Face Value`, i.e., `Stated < Effective`): Amortization **increases** both Carrying Amount and Interest Income.
- **Cumulative Unrealized Gain/(Loss) on FVOCI Debt:**
  $$\text{Cumulative OCI (End of Year)} = \text{Fair Value} - \text{Amortized Cost}$$
  $$\text{Current-Year OCI Change} = \text{Cumulative OCI}_{\text{end}} - \text{Cumulative OCI}_{\text{beg}}$$

---

## 5. Disposal of Debt Investments

**Net proceeds MUST exclude accrued interest** received from the buyer (`Dr Cash / Cr Interest Receivable` for the accrued coupon).

| Classification | Realized Gain / (Loss) in P/L | Treatment of Cumulative OCI on Disposal |
|---|---|---|
| **FVPL** | Net Proceeds − Carrying Amount (FV) | N/A |
| **Amortized Cost (FAC)** | Net Proceeds − Amortized Cost | N/A |
| **FVOCI (Debt)** | **Net Proceeds − Amortized Cost** *(includes recycled OCI!)* | **RECYCLED to Profit or Loss** *(NOT Retained Earnings!)* |

> [!WARNING]
> **Critical Correction from Source Notes!**  
> The source notes erroneously stated that for **FVOCI debt investments**, cumulative unrealized gain/loss is reclassified to **Retained Earnings** on disposal. **That rule applies ONLY to FVOCI *equity* investments (PFRS 9.5.7.5)!** Under **PFRS 9.5.7.10–11**, for **FVOCI *debt* investments**, the cumulative OCI gain or loss **MUST be recycled (reclassified) to Profit or Loss** upon derecognition!  
> Also note: the old **PAS 39 "tainting rule"** applied to *Held-to-Maturity (HTM)* investments (not FVOCI/AFS), and is completely **eliminated** under PFRS 9!

---

## 6. Reclassification (Business Model Change)

Reclassification of **debt** investments is **mandatory** (not optional) *only* when the entity changes its **business model** (very rare — must be significant to operations and demonstrable to external parties). Apply **prospectively** from the **reclassification date** (*first day of the first reporting period following the change*). **Never restate prior periods.**

| From → To | Accounting Treatment on Reclassification Date (PFRS 9.5.6.2–5.6.7) | P/L Impact? |
|---|---|---|
| **FAC → FVPL** | Remeasure to FV; diff between FV and AC → **P/L**. | **YES** |
| **FVPL → FAC** | FV on reclassification date = new **deemed gross CA**; compute new effective rate from FV. | **No** (already at FV) |
| **FAC → FVOCI** | Remeasure to FV; diff between FV and AC → **OCI** (not P/L!). Effective rate unchanged. | **NO** |
| **FVOCI → FAC** | Remove cumulative OCI against FV so asset equals original AC ("as if always AC"). Effective rate unchanged. | **NO** |
| **FVPL → FVOCI** | Continues at FV; compute new effective rate from FV on reclassification date. | **No** (already at FV) |
| **FVOCI → FVPL** | Continues at FV; **recycle cumulative OCI to P/L** as a reclassification adjustment! | **YES** |

> [!WARNING]
> **Correction from Source Notes:** The source notes claimed *"For all reclassifications, the difference between the current fair value and carrying value before transfer is recognized in profit or loss."* **FALSE!** Only **FAC → FVPL** and **FVOCI → FVPL** affect profit or loss on the reclassification date.

---

## 7. Impairment & Reversal (PFRS 9 Expected Credit Loss)

Under **PFRS 9.5.5**, impairment applies **ONLY to FAC and FVOCI (debt)** (never FVPL) and uses the forward-looking **Expected Credit Loss (ECL) model** — *not* the old PAS 39 incurred-loss model!

### Three-Stage ECL Model (General Approach)

| Stage | Credit Risk Status | Loss Allowance Basis | Interest Revenue Basis |
|---|---|---|---|
| **Stage 1** | No significant increase in credit risk (low risk) | **12-month ECL** | **Gross** carrying amount × original EIR |
| **Stage 2** | Significant increase in credit risk (not yet impaired) | **Lifetime ECL** | **Gross** carrying amount × original EIR |
| **Stage 3** | Credit-impaired (objective evidence of default) | **Lifetime ECL** | **Net** carrying amount (Gross CA − Allowance) × original EIR |

- **FAC Journal Entry:** `Dr Impairment Loss (P/L) / Cr Loss Allowance (contra-asset reducing CA)`.
- **FVOCI (Debt) Journal Entry:** `Dr Impairment Loss (P/L) / Cr OCI (Other Comprehensive Income)` — *do **NOT** reduce the FV carrying amount on the balance sheet!*
- **Reversal:** Subsequent decreases in ECL are recognized as **reversal of impairment gain in P/L** for both FAC and FVOCI (debt), limited only by restoring the loss allowance to zero (or historical amortized cost for FAC).

---

## 8. Side-by-Side: Full PFRS (PFRS 9) vs. PFRS for SMEs (Sec. 11)

| Feature | Full PFRS (PFRS 9 + PFRS 18) | PFRS for SMEs 3rd Ed. (Sec. 11 — Jan 1, 2027) |
|---|---|---|
| **Standard Structure** | PFRS 9 (all financial instruments) | Old Sec. 11 & 12 **merged into Sec. 11** (new Sec. 12 = Fair Value) |
| **PAS 39 Option** | Removed | **Removed in 3rd Edition** |
| **Debt Classifications** | FAC, FVOCI (debt), FVPL | Basic debt instruments → **Amortized cost** (other/complex → FVPL) |
| **Impairment Model** | **3-stage Expected Credit Loss (ECL)** | **Incurred-loss model** (retained in 3rd Ed.) |
| **P/L Presentation (2027)** | Investing category (or Operating if main business activity) | Not subject to PFRS 18 |

---

## 9. Worked Examples (₱)

### Example 1 — Discount Bond (Effective Interest Table, FVOCI & Disposal Recycling)
On **January 1, 2026**, Vega Corp. buys a **3-year, ₱1,000,000 face value, 8% annual coupon bond** (interest paid every Dec 31). Market/effective yield = **10%**. No transaction costs.

**Step 1 — Acquisition Price (Present Value at 10%):**
- PV of Principal = `₱1,000,000 × 0.7513148` = **₱751,315**
- PV of Coupons = `₱80,000 × 2.4868520` = **₱198,948**
- **Initial Carrying Amount = ₱950,263** *(Discount = **₱49,737**)*

**Step 2 — Effective Interest Amortization Table:**

| Year | Cash Coupon (8%) | Interest Income (10% × Beg CA) | Discount Amortization | Ending Amortized Cost |
|---|---|---|---|---|
| Jan 1, 2026 | — | — | — | **₱950,263** |
| Dec 31, 2026 | ₱80,000 | ₱95,026 | ₱15,026 | **₱965,289** |
| Dec 31, 2027 | ₱80,000 | ₱96,529 | ₱16,529 | **₱981,818** |
| Dec 31, 2028 | ₱80,000 | ₱98,182* | ₱18,182 | **₱1,000,000** |
| **Total** | **₱240,000** | **₱289,737** | **₱49,737** | |

*(\*₱18,182 rounded to extinguish exact discount: ₱1,000,000 − ₱981,818.)*

**Step 3 — If Classified as FVOCI (Debt) and Fair Value at Dec 31, 2026 = ₱975,000:**
- Cumulative Unrealized Gain (OCI) = `₱975,000 − ₱965,289` = **₱9,711**
- Entry:
  ```text
  Dec 31  Debt Investment – FVOCI                   9,711
              Unrealized Gain – FVOCI (OCI)                   9,711
  ```

**Step 4 — Sold on January 1, 2027 for ₱975,000 Cash:**
- Realized Gain (P/L) = `₱975,000 − ₱965,289` = **₱9,711** *(the OCI gain is **recycled** to P/L!)*
  ```text
  Jan 1   Cash                                    975,000
          Unrealized Gain – FVOCI (OCI)             9,711
              Debt Investment – FVOCI                       975,000
              Gain on Sale of Debt Investment (P/L)           9,711
  ```

---

## 10. CPALE Exam Traps, Tricks & Memory Hooks

1. **FVOCI *Debt* vs. FVOCI *Equity* Recycling Trap (THE #1 PFRS 9 EXAM TRAP):**
   - **Debt FVOCI:** **Recycles to P/L** on sale (`Yes, D for Debt = Double-check P/L!`).
   - **Equity FVOCI:** **Never recycles** — transfers to **Retained Earnings**.
2. **Accrued interest trap:** Always strip accrued interest from *both* the purchase price and the selling price!
3. **Impairment on FVOCI Debt:** Credit **OCI** (not the investment asset account!).
4. **Reclassification timing:** Always **first day of the next reporting period** — never mid-year!
5. **Convertible bonds (investor side):** Contain equity conversion option → **fail SPPI** → mandatory **FVPL**.
6. **2026 ESG-linked bond tip:** Under the Jan 1, 2026 PFRS 9 amendments, ESG-linked interest adjustments must be evaluated for consistency with a basic lending arrangement before passing SPPI.

---

## 11. One-Page Summary

| Area | Rule / Formula |
|---|---|
| **Classification Tests** | Business Model + SPPI (incl. 2026 ESG-linked / non-recourse clarifications) |
| **Transaction Costs** | FVPL: **Expense** \| FVOCI & FAC: **Capitalize** |
| **Interest Income** | FVPL: Nominal (stated) \| FVOCI & FAC: Effective interest rate |
| **FVOCI Cumulative OCI** | `Fair Value − Amortized Cost` (diff from prior year = current-year OCI) |
| **Disposal of FVOCI Debt** | `Net Proceeds − Amortized Cost` → **Recycle cumulative OCI to P/L!** |
| **Reclassification** | Prospective on 1st day of next period; only **FAC→FVPL** & **FVOCI→FVPL** hit P/L |
| **Impairment** | **ECL** (Stages 1/2/3) on FAC & FVOCI only; SME 3rd Ed. keeps incurred-loss model |

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location in Source Notes | Error / Outdated / Missing Item | Resolution in This Master Note |
|---|---|---|
| Classification Table | Header sentence wrote `"two classifications"` despite showing **three** (FVPL, FVOCI, FAC). | Corrected and added **SPPI test** + Mermaid decision tree. |
| Disposal Notes (Note 3) | **CRITICAL ERROR:** Stated cumulative unrealized gain/loss on **FVOCI debt** is reclassified to **Retained Earnings** upon disposal. | Fixed to **PFRS 9.5.7.10–11**: **recycled to Profit or Loss**! Contrasted against FVOCI equity. |
| Disposal Notes (Note 2) | Misstated that the old PAS 39 "tainting provision" applied to FVOCI (it applied to **HTM**, not AFS/FVOCI). | Clarified tainting rule history and elimination under PFRS 9. |
| Reclassification | **CRITICAL ERROR:** Stated *"For all reclassifications, the difference between the current fair value and carrying value before transfer is recognized in profit or loss."* | Replaced with full 6-path PFRS 9 reclassification table (only transfers **to FVPL** hit P/L). |
| Impairment | Used outdated **PAS 39 incurred-loss** ("PV of FCF at original EIR") instead of **PFRS 9 ECL**; omitted Stages 1–3 and OCI credit entry for FVOCI. | Replaced with full **3-stage ECL model** and accurate journal entries. |
| 2026–2027 Standards | Omitted **2026 PFRS 9/7 amendments** (ESG/SPPI, electronic payment derecognition), **PFRS 18** (Jan 1, 2027), and **PFRS for SMEs 3rd Ed. Sec. 11** (Jan 1, 2027). | Added Section 1 callout and Section 8 side-by-side comparison table. |
| Learning Aids | Missing worked effective-interest table, disposal recycling entry, layman analogies, traps, and One-Page Summary. | Added all editorial master-note components. |
