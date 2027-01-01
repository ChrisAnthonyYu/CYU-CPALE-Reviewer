# FAR — Notes Payable, Loans Payable & Debt Restructuring (PFRS 9)

> **Subject:** Financial Accounting and Reporting (FAR) · Topic 30  
> **Primary Standard:** PFRS 9 (*Financial Instruments*) · Cross-references: IFRIC 19, PAS 1 / PFRS 18, PFRS for SMEs (3rd Ed.)  
> **Updated as of:** December 2026

---

## Table of Contents

1. [2026–2027 Standard Updates](#1-20262027-standard-updates)
2. [Notes Payable: Classification & Measurement](#2-notes-payable-classification--measurement)
3. [Present Value & Effective Interest Computation Guide](#3-present-value--effective-interest-computation-guide)
4. [Current vs. Non-Current Presentation & Covenants](#4-current-vs-non-current-presentation--covenants)
5. [Debt Restructuring: Asset Swap](#5-debt-restructuring-asset-swap)
6. [Debt Restructuring: Equity Swap (IFRIC 19)](#6-debt-restructuring-equity-swap-ifric-19)
7. [Debt Restructuring: Modification of Terms (10% Test)](#7-debt-restructuring-modification-of-terms-10-test)
8. [Loans Payable & Origination Fees](#8-loans-payable--origination-fees)
9. [Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)](#9-full-pfrs-vs-pfrs-for-smes-3rd-edition-2027)
10. [Worked Examples & Journal Entries](#10-worked-examples--journal-entries)
11. [CPALE Exam Traps & Memory Hooks](#11-cpale-exam-traps--memory-hooks)
12. [One-Page Summary](#12-one-page-summary)
13. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standard Updates

> [!IMPORTANT]
> **PFRS 9 Amendments — Electronic Payment Systems (Effective January 1, 2026)**  
> The *Amendments to the Classification and Measurement of Financial Instruments* clarify that a financial liability is generally derecognized on its **settlement date** (when discharged, cancelled, or expires). However, an entity may elect (system-by-system) to **derecognize early** upon initiating an **electronic payment instruction** if **all three** conditions are met:
> 1. No practical ability to withdraw, stop, or cancel the payment instruction.
> 2. No practical ability to access the cash used for settlement.
> 3. Settlement risk associated with the electronic payment system is **insignificant**.

> [!IMPORTANT]
> **PFRS 18 (*Presentation and Disclosure in Financial Statements*) — Effective January 1, 2027**  
> Interest expense on notes/loans payable, modification gains/losses, and debt extinguishment gains/losses are generally classified in the **Financing category** (unless providing financing to customers is a specified main business activity).

> [!IMPORTANT]
> **PFRS for SMEs Third Edition — Effective January 1, 2027**  
> Old Sections 11 and 12 are **merged into a single Section 11 (*Financial Instruments*)**, removing the former PAS 39 fallback option and adding mandatory **liquidity maturity disclosures** for financial liabilities.

---

## 2. Notes Payable: Classification & Measurement

A **note payable** is a liability evidenced by a written **promissory note** — an unconditional signed promise to pay a fixed sum of money on demand or at a determinable future date.

| Classification | Initial Measurement | Subsequent Measurement | Amortized? | Fair Value Changes | Interest Expense Basis |
|---|---|---|---|---|---|
| **FVTPL** (held for trading / short sales / designated) | Fair value *(transaction costs **expensed**)* | Fair value | No | **Profit or Loss** *(except **own credit risk** on designated FVTPL → **OCI**, non-recyclable!)* | **Nominal / stated rate** |
| **Amortized Cost (FAC)** *(default)* | Fair value **minus** directly attributable transaction costs | Amortized cost (effective interest method) | **Yes** | Not recognized | **Effective interest rate (EIR)** |

### Initial Measurement of Notes Payable at Amortized Cost

```mermaid
flowchart TD
    N["Note Payable<br/>(Amortized Cost)"] --> T{"Term"}
    T -- "Short-Term" --> ST{"Interest-Bearing?"}
    ST -- Yes --> FV1["FACE VALUE"]
    ST -- No --> FV2["FACE VALUE<br/>(unless discounting is material → PV)"]
    T -- "Long-Term" --> LT{"Interest-Bearing?"}
    LT -- "No (Non-interest bearing)" --> PV1["PRESENT VALUE<br/>of future cash flows"]
    LT -- "Yes" --> IR{"Reasonable / Market Rate?"}
    IR -- Yes --> FV3["FACE VALUE"]
    IR -- "No (Unreasonable / Below-market)" --> PV2["PRESENT VALUE<br/>of future cash flows"]
```

> [!LAYMAN]
> **Why do we discount a "non-interest-bearing" long-term note?**  
> Nobody lends ₱1,000,000 for 3 years for free! The lender simply hid the interest inside the ₱1,000,000 face value (maybe giving you only ₱751,315 today). Discounting strips out that hidden interest so your liability starts at the **true economic amount borrowed**, and the hidden interest gets recognized gradually as **Interest Expense** each year.

---

## 3. Present Value & Effective Interest Computation Guide

Follow these 4 steps to compute the initial carrying amount of a discounted note:

1. **Identify all contractual future cash flows:**
   - *Non-interest-bearing note:* **1 cash flow type** (principal / maturity value only — lump-sum or installments).
   - *Interest-bearing note (unreasonable rate):* **2 cash flow types** (periodic nominal interest payments + principal).
2. **Identify the timing of payments** (end of period vs. beginning of period, lump-sum vs. equal installments).
3. **Select the correct PV factor** (using the **prevailing market / effective interest rate**):
   - **PV of 1** (`(1+r)^−n`) — single **lump-sum** payment.
   - **PV of Ordinary Annuity of 1** — equal periodic payments, **first payment 1 period after** issuance.
   - **PV of Annuity Due of 1** — equal periodic payments, **first payment today** (at issuance).
4. **Compute Present Value** = `Sum of (Cash Flow × PV Factor)`.

### Effective Interest Amortization Mechanics
- **Interest Expense (P/L)** = `Beginning Carrying Amount × Effective Interest Rate (EIR)`
- **Cash Interest Paid** = `Face Value × Nominal Rate`
- **Amortization of Discount / (Premium)** = `Interest Expense − Cash Interest Paid`
- **Ending Carrying Amount** = `Beginning Carrying Amount + Discount Amortized` *(or `− Premium Amortized`)*

---

## 4. Current vs. Non-Current Presentation & Covenants

- **Trade notes payable:** Entire carrying amount → **Current Liability** (within normal operating cycle).
- **Non-trade notes payable:**
  - *Single lump-sum maturity:* **Non-current** until maturity is within 12 months of reporting date (then **Current**).
  - *Installment principal repayments:*
    - Measured at **face value:** Principal due within 12 months → **Current**.
    - Measured at **present value (amortized cost):** Total cash payment due within 12 months **less implied interest** (= principal reduction portion) → **Current**; remainder → **Non-current**.
- **Loan Covenants & Refinancing:** Classify as **non-current** only if the entity has a **substantive right at the reporting date** to defer settlement for at least 12 months. A covenant breach occurring *on or before* year-end makes the debt **current** unless a waiver is obtained **on or before** year-end.

---

## 5. Debt Restructuring: Asset Swap

A debtor in financial difficulty transfers a non-cash asset (real estate, inventory, investments) to the creditor in full settlement of the debt.

| Framework | Formula & P/L Recognition |
|---|---|
| **PFRS 9 (Single Gain/Loss)** | `Gain (Loss) on Extinguishment (P/L) = Total Liability Extinguished (incl. accrued interest) − Carrying Amount of Asset Given` |
| **US GAAP (Two-Step Split)** | 1. **Gain/Loss on Exchange** = `FV of Asset Given − CA of Asset Given`<br/>2. **Gain/Loss on Restructuring** = `Total Liability − FV of Asset Given`<br/>*(Note: sum of 1 + 2 equals the exact same net total as PFRS 9!)* |

> [!TIP]
> **Always read the question carefully:** Philippine CPALE problems usually follow **PFRS 9** (single net extinguishment gain/loss), *unless* the problem explicitly asks for the "gain/loss on exchange" and "gain/loss on restructuring" separately (US GAAP format).

---

## 6. Debt Restructuring: Equity Swap (IFRIC 19)

The debtor extinguishes all or part of a financial liability by issuing its own **equity instruments** (ordinary/preference shares) to the creditor.

### Measurement Priority Order for Equity Instruments Issued
1. **Fair value of equity instruments issued** *(most reliable primary basis)*
2. **Fair value of financial liability extinguished** *(if equity FV cannot be reliably measured)*
3. **Carrying amount of financial liability extinguished** *(last resort)*

$$\text{Gain (Loss) on Extinguishment (P/L)} = \text{Carrying Amount of Liability (incl. accrued interest)} - \text{Initial Measurement of Equity Issued}$$

$$\text{Share Premium (Equity)} = \text{Initial Measurement of Equity Issued} - \text{Aggregate Par / Stated Value of Shares}$$

> [!LAYMAN]
> **Two completely separate pieces in an equity swap:**  
> Suppose you owe ₱1,000,000 and hand over shares with a ₱200,000 par value and ₱850,000 market value. You earned a **₱150,000 extinguishment gain** (you saved ₱150k of value: `₱1,000k − ₱850k`) → **Profit or Loss**. The extra **₱650,000** above par (`₱850k − ₱200k`) is **Share Premium** → **Equity**. Never lump them together!

---

## 7. Debt Restructuring: Modification of Terms (10% Test)

Modifications may reduce the interest rate, forgive unpaid interest, reduce principal, or extend the maturity date.

```mermaid
flowchart TD
    M["Modification of Debt Terms"] --> S1["Step 1: Compute PV of modified cash flows<br/>(incl. net fees paid/received between parties)<br/>at ORIGINAL Effective Interest Rate"]
    S1 --> S2{"Step 2: |Old CA − Step 1 PV|<br/>≥ 10% of Old CA?"}
    S2 -- "YES (≥ 10%: SUBSTANTIAL)" --> SUB["EXTINGUISHMENT<br/>Derecognize old liability<br/>Record new liability at PV using<br/>PREVAILING MARKET RATE<br/>Difference + fees → Gain/Loss (P/L)"]
    S2 -- "NO (< 10%: NON-SUBSTANTIAL)" --> NON["MODIFICATION (NOT Extinguished)<br/>Keep old liability<br/>New CA = Step 1 PV (at ORIGINAL EIR)<br/>(Old CA − Step 1 PV) → Mod. Gain/Loss (P/L)<br/>Deduct transaction fees from CA & amortize"]
```

### Summary of Accounting for Direct Costs / Fees
- **Substantial modification (≥ 10%):** Fees/costs paid between parties or third-party costs → included directly in **Gain or Loss on Extinguishment (P/L)**.
- **Non-substantial modification (< 10%):** Transaction costs/fees adjust the **carrying amount** of the existing liability and are **amortized** over the remaining term using the revised effective interest rate.

---

## 8. Loans Payable & Origination Fees

A **loan payable** is a financial liability arising from borrowings granted by banks or other financial institutions.

| Party | Origination Fee Treatment | Effect on Effective Interest Rate |
|---|---|---|
| **Borrower (Debtor)** | `Initial Liability = Face Value − Origination Fees Paid` (deducted from carrying amount) | **Increases** borrower's effective interest expense over the loan term |
| **Lender (Creditor)** | Origination fees *received* = **unearned interest income** (deducted from loan receivable); direct origination costs *incurred* = **added** to loan receivable | Amortized over the loan term via effective interest method |

---

## 9. Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)

| Feature | Full PFRS (PFRS 9) | PFRS for SMEs 3rd Ed. (Section 11, eff. Jan 1, 2027) |
|---|---|---|
| **Section structure** | Single standard (PFRS 9) | Old Sec. 11 & 12 **merged into one Section 11** (*Financial Instruments*) |
| **PAS 39 fallback** | N/A | **Removed** in 3rd Edition |
| **Impairment (lender side)** | Expected Credit Loss (ECL) | **Incurred loss model** retained |
| **Electronic payment derecognition** | Optional early derecognition exception (eff. Jan 1, 2026) | Not aligned to 2024 IFRS 9 amendment |
| **Liquidity disclosures** | Detailed maturity analysis (PFRS 7) | **New** maturity analysis required for financial liabilities |

---

## 10. Worked Examples & Journal Entries

### Example 1: Non-Interest-Bearing Note (Amortized Cost)

On Jan 1, 2026, **Solara Corp.** buys equipment by issuing a **3-year, non-interest-bearing note** with a face value of **₱1,500,000**, payable in 3 equal annual installments of **₱500,000** every Dec 31. Prevailing market rate: **10%** (`PVOA 10%, 3 = 2.4869`).

- **Initial PV / Carrying Amount** = `₱500,000 × 2.4869` = **₱1,243,450**
- **Discount on Notes Payable** = `₱1,500,000 − ₱1,243,450` = **₱256,550**
- **Year 1 (2026) Interest Expense** = `₱1,243,450 × 10%` = **₱124,345**
- **Year 1 Principal Reduction** = `₱500,000 − ₱124,345` = **₱375,655**
- **Ending CA (Dec 31, 2026)** = `₱1,243,450 − ₱375,655` = **₱867,795**

```text
Jan 1, 2026 (Issuance)
Dr. Equipment                               1,243,450
Dr. Discount on Notes Payable                 256,550
    Cr. Notes Payable                                   1,500,000

Dec 31, 2026 (First Installment & Amortization)
Dr. Notes Payable                             500,000
    Cr. Cash                                              500,000

Dr. Interest Expense                          124,345
    Cr. Discount on Notes Payable                         124,345
```
*(Dec 31, 2026 Current vs. Non-Current split: Year 2 interest = `₱867,795 × 10% = ₱86,780`; **Current portion** = `₱500,000 − ₱86,780 = ₱413,220`; **Non-current portion** = `₱867,795 − ₱413,220 = ₱454,575`.)*

---

### Example 2: Equity Swap (IFRIC 19)

**Verge Inc.** owes a bank **₱2,000,000** principal plus **₱200,000** accrued interest (total **₱2,200,000**). It settles the debt in full by issuing **150,000 ordinary shares** (par value **₱10**, market price **₱12** per share).

- **FV of equity issued** = `150,000 × ₱12` = **₱1,800,000** *(Priority #1)*
- **Extinguishment Gain (P/L)** = `₱2,200,000 − ₱1,800,000` = **₱400,000**
- **Share Capital (Par)** = `150,000 × ₱10` = **₱1,500,000**
- **Share Premium (Equity)** = `₱1,800,000 − ₱1,500,000` = **₱300,000**

```text
Equity Swap Settlement
Dr. Notes Payable                           2,000,000
Dr. Accrued Interest Payable                  200,000
    Cr. Ordinary Share Capital                          1,500,000
    Cr. Share Premium                                     300,000
    Cr. Gain on Debt Extinguishment (P/L)                 400,000
```
*(Check: `2,200,000` DR = `2,200,000` CR!)*

---

### Example 3: Modification of Terms (10% Test — Substantial)

**Delta Co.** has a **₱5,000,000** loan due today (with **₱0** accrued interest; original EIR **10%**). The bank agrees to extend maturity by **3 years** and cut the interest rate to **6%** (₱300,000/yr). Prevailing market rate today for Delta is **12%**.

- `PVOA 10%, 3 = 2.4869`; `PV 10%, 3 = 0.7513`
- `PVOA 12%, 3 = 2.4018`; `PV 12%, 3 = 0.7118`

**Step 1 (PV at *original* EIR 10%):**  
`(₱300,000 × 2.4869) + (₱5,000,000 × 0.7513)` = `₱746,070 + ₱3,756,500` = **₱4,502,570**

**Step 2 (10% Test):**  
`|₱5,000,000 − ₱4,502,570| / ₱5,000,000` = `₱497,430 / ₱5,000,000` = **9.95% < 10%** → **Non-substantial!** *(So close — classic CPALE border trap!)*

*(Because 9.95% < 10%, **do NOT use 12%!** Recognize a modification gain of **₱497,430** in P/L and carry the liability at **₱4,502,570** amortized at original EIR 10%.)*

```text
Non-Substantial Modification Entry (9.95% < 10%)
Dr. Loan Payable (Old CA adjustment)          497,430
    Cr. Gain on Modification of Debt (P/L)                497,430
```
*(Had the difference been ≥ 10%, Step 3 would remeasure the new loan at 12% = `₱720,540 + ₱3,559,000 = ₱4,279,540` and record an extinguishment gain of `₱720,460`!)*

---

## 11. CPALE Exam Traps & Memory Hooks

- **Trap 1 — Forgetting accrued interest in debt restructuring:** Always add unpaid accrued interest to principal to get **Total Liability Carrying Amount** before computing gain/loss!
- **Trap 2 — Using market rate for the 10% test:** Step 1 **always** uses the **ORIGINAL** effective interest rate. Use the **new market rate** *only* in Step 3 (if difference ≥ 10%).
- **Trap 3 — Equity swap priority order:** For **debt extinguishment (IFRIC 19)**, **FV of equity issued** comes **FIRST**! (Contrast with **buying PPE for shares under PFRS 2**, where **FV of asset received** comes first!)
- **Trap 4 — Current portion of discounted installment notes:** Never put the whole annual cash payment in Current Liabilities — subtract the **implied next-year interest**!
- **Trap 5 — Non-substantial modification P/L gain/loss:** Under PFRS 9, even when `< 10%`, you still book `Old CA − PV at original EIR` immediately in P/L!
- **Memory Hook — "O-M-S":** **O**riginal rate for 10% test; **M**arket rate if **S**ubstantial!

---

## 12. One-Page Summary

- **Notes Payable (FAC):** Short-term → face value (unless discounting material). Long-term non-interest-bearing or unreasonable rate → **PV** of future cash flows at market rate.
- **Asset Swap:** PFRS 9 single gain/loss = `Total Liability − CA of Asset Given`. (US GAAP splits into exchange G/L + restructuring G/L.)
- **Equity Swap (IFRIC 19):** Priority: (1) FV of equity issued, (2) FV of liability, (3) CA of liability. Difference vs. CA of liability → **P/L extinguishment G/L**; excess over par → **Share Premium**.
- **Modification of Terms:** 10% test uses **original EIR** (incl. fees between parties). `≥ 10%` → extinguishment (new liability at **market rate**). `< 10%` → non-substantial (new CA = PV at **original EIR**, difference → **P/L modification G/L**).
- **2026–2027 Updates:** PFRS 9 **electronic payment derecognition** exception (eff. Jan 1, 2026); **PFRS 18 (2027)** Financing category; **PFRS for SMEs 3rd Ed. (2027)** merged Sec. 11 + maturity disclosures.

---

## Appendix: Index of Errors, Outdated & Missing Items

| # | Area | Issue in Original Lecture Material | Fix / Update Applied |
|---|---|---|---|
| 1 | FVPL Financial Liabilities | Stated all FV changes go to P/L without noting designated FVTPL **own credit risk** rule | Added **PFRS 9.5.7.7** exception: own credit risk Δ on designated FVTPL goes to **OCI** (non-recyclable) |
| 2 | FAQ (2) Typo | Printed *"financial **assets** at amortized cost"* instead of liabilities | Corrected to **financial liabilities** at amortized cost |
| 3 | Current vs. Non-Current | Omitted **loan covenant breach / waiver** rules | Added substantive-right-at-reporting-date & year-end waiver requirement |
| 4 | Equity Swap | Missing distinction between **Extinguishment G/L (P/L)** and **Share Premium (Equity)** | Added explicit formulas + Example 2 showing split |
| 5 | Modification 10% Test | Omitted **net fees paid/received between parties** in 10% test; omitted P/L **modification G/L** on `< 10%` non-substantial modifications | Clarified full **PFRS 9.B3.3.6** 10% test + Step 1/2/3 Mermaid diagram + borderline 9.95% Example 3 |
| 6 | Loans Payable | Origination fee perspective slightly blurred between borrower and lender | Separated Borrower (deducted from loan payable) vs. Lender (unearned interest income / adds direct costs) |
| 7 | 2026–2027 Standards | Missing Jan 1, 2026 **electronic payment derecognition** amendment, **PFRS 18 (2027)**, and **PFRS for SMEs 3rd Ed. Sec. 11** | Added dedicated **2026–2027 Standard Updates** callouts + SME comparison table |
| 8 | Grammar & Practice | Minor grammar typos (`is should be measured`); no worked examples or JEs | Polished prose and added 3 balanced `₱` worked examples with JEs and exam traps |
