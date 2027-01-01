# FAR — Bonds Payable (PFRS 9)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 31 — Bonds Payable  
**Applicable Standard:** PFRS 9 (*Financial Instruments*), PAS 32 (*Financial Instruments: Presentation*), PFRS 18 (*Presentation and Disclosure in Financial Statements*)  
**Updated as of December 2026** *(incorporating 2026–2027 FSRSC-adopted PFRS updates)*

---

## Table of Contents

1. [Basic Concepts & Definitions](#1-basic-concepts--definitions)
2. [Types of Bonds](#2-types-of-bonds)
3. [Classification & Measurement (PFRS 9)](#3-classification--measurement-pfrs-9)
4. [Premium vs. Discount Amortization](#4-premium-vs-discount-amortization)
5. [Issuance Between Interest Dates](#5-issuance-between-interest-dates)
6. [Retirement & Refunding of Bonds](#6-retirement--refunding-of-bonds)
7. [Worked Examples (₱)](#7-worked-examples-)
8. [One-Page Summary](#8-one-page-summary)
9. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Philippine Standard Updates Affecting Bonds Payable**
> - **PFRS 9 & PFRS 7 Amendments (effective January 1, 2026):** Clarifies the derecognition of financial liabilities settled via electronic payment systems (permitting an accounting policy choice to derecognize *before* settlement date when specific criteria are met) and updates classification/SPPI rules for contingent and ESG-linked features.
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027, replacing PAS 1):** For non-financial entities whose main business activity is not providing financing, interest expense on bonds payable and gains/losses on bond extinguishment are classified under the **Financing** category of the statement of profit or loss. Comparative 2026 figures must be restated on transition.

---

## 1. Basic Concepts & Definitions

| Term | Definition |
|---|---|
| **Bond** | A formal debt contract whereby the **borrower (issuer)** borrows funds from **investors (bondholders)** and promises to repay principal at maturity plus periodic interest (if stated). |
| **Bond Indenture (Deed of Trust)** | The legal contract specifying the exact terms of the bond issue, covenants, interest rate, maturity, and the rights and duties of both issuer and bondholders. |
| **Bond Certificate** | The document issued to bondholders evidencing their ownership of the bonds. |

> [!LAYMAN]
> A bond is basically a formal, tradable IOU. Instead of borrowing ₱100 million from one bank, a company chops that debt into 100,000 pieces of ₱1,000 each and sells them to investors. The **indenture** is the rulebook; the **certificate** is the receipt proving you own a piece.

---

## 2. Types of Bonds

### A. As to Maturity

| Type | Feature |
|---|---|
| **Term Bonds** | Mature on a **single date** (entire principal repaid at once). |
| **Serial Bonds** | Mature on a **series of dates** (principal repaid in installments). |
| **Extendable Bonds** | Give the **holder and/or the issuer** the right to extend the initial maturity to a later date. |
| **Retractable Bonds** | Give the **holder** the right to advance the return of principal to an earlier date than original maturity. |

### B. As to Transferability & Payment of Interest

| Type | Feature |
|---|---|
| **Registered Bonds** | Bondholder's name is **recorded on the issuer's books**. When sold, the old certificate is surrendered and a new certificate is issued to the buyer. |
| **Coupon / Bearer Bonds** | Bondholder's name is **not registered**. Interest is paid to whoever holds (bears) the bond or submits the detachable interest coupon. |
| **Zero-Coupon Bonds** | Pay **no periodic cash interest**; issued at a deep discount and redeemed at full face value at maturity. |
| **Income Bonds** | Principal is payable at maturity, but periodic coupon payments are paid **only if the issuer earns sufficient income**. |
| **Participating Bonds** | Entitled to a fixed interest rate **plus** a share in additional distributions (earnings). |

### C. As to Security & Risk

| Type | Feature |
|---|---|
| **Mortgage Bonds** | Secured by real property (land, buildings). |
| **Collateral Trust Bonds** | Secured by investments in stocks and bonds (pledged securities). |
| **Debenture Bonds** | **Unsecured** — no specific collateral pledged. |
| **Junk Bonds** | High-risk, high-yield bonds issued by heavily indebted or financially weak entities. |

### D. As to Redemption & Conversion

| Type | Feature |
|---|---|
| **Callable Bonds** | Can be **called (redeemed) by the issuer** for payment before maturity. |
| **Convertible Bonds** | Can be exchanged into equity shares of the issuing entity, typically **at the option of the bondholder** (accounted for as a compound financial instrument under PAS 32). |

---

## 3. Classification & Measurement (PFRS 9)

```mermaid
flowchart TD
    A["Bond Issuance (Issuer)"] --> B{"Classification under PFRS 9"}
    B -->|"Designated at FVPL"| C["Initial: Fair Value<br/>(Transaction costs → EXPENSED)"]
    B -->|"Amortized Cost (Default)"| D["Initial: Fair Value − Transaction Costs<br/>(Bond issue costs REDUCE carrying amount)"]
    C --> E["Subsequent: Fair Value<br/>FV changes → P&L (own credit risk → OCI if designated)<br/>Interest expense = Nominal Rate"]
    D --> F["Subsequent: Amortized Cost<br/>No FV remeasurement<br/>Interest expense = Effective Interest Rate"]
```

| Classification | Initial Measurement | Bond Issue Costs | Subsequent Measurement | Fair Value Changes | Interest Expense Basis |
|---|---|---|---|---|---|
| **Financial Liability at FVPL** | Fair Value | **Expensed immediately** in P&L | Fair Value | Yes (P&L; own credit risk change in OCI if designated under PFRS 9.5.7.7) | **Nominal (Stated) Rate** |
| **Financial Liability at Amortized Cost** *(Default)* | Fair Value − Transaction Costs | **Deducted** from initial carrying amount *(increases effective interest rate)* | Amortized Cost (Effective Interest Method) | No | **Effective Interest Rate** |

> [!LAYMAN]
> Almost every bond on the CPALE uses **Amortized Cost** by default. Transaction costs (underwriting, legal, printing) make you receive *less* net cash upfront—so you effectively pay a slightly **higher** interest rate over the life of the bond.

---

## 4. Premium vs. Discount Amortization

For bonds measured at amortized cost, whenever the **initial carrying amount ≠ face value**, a **premium** or **discount** arises:

| Scenario | Comparison of Initial Value vs. Face Value | Nominal Rate vs. Effective Rate | Effect of Amortization on Interest Expense | Result |
|---|---|---|---|---|
| **Premium** | Initial Carrying Amount **>** Face Value | Nominal Rate **>** Effective Rate | Amortization is **DEDUCTED** from nominal interest | Interest Expense **<** Interest Paid |
| **Discount** | Initial Carrying Amount **<** Face Value | Nominal Rate **<** Effective Rate | Amortization is **ADDED** to nominal interest | Interest Expense **>** Interest Paid |

**Key Rule:**
- **Interest Paid / Accrued** = Face Value × **Nominal (Stated) Rate**
- **Interest Expense (P&L)** = Beginning Carrying Amount × **Effective Interest Rate**

---

## 5. Issuance Between Interest Dates

When bonds are issued between interest payment dates:
- **Fair value excludes accrued interest.**
- **Net Cash Received (Issue Price)** = `Fair Value (excluding accrued interest) − Transaction Costs + Accrued Interest`
- The accrued interest collected at issuance is credited to **Interest Payable** (or **Interest Expense**) and offset on the next interest payment date.

---

## 6. Retirement & Refunding of Bonds

- **Retirement at Maturity:** Carrying amount equals face value (all premium/discount amortized). **No gain or loss.**
  - Entry: `Dr. Bonds Payable (face value) / Cr. Cash (face value)`
- **Retirement Before Maturity (Early Extinguishment):**

$$\text{Gain or (Loss) on Retirement} = \text{Carrying Amount} - \text{Retirement Price}$$

  - If **Carrying Amount > Retirement Price** → **Gain** on retirement (settled a larger debt for less cash).
  - If **Carrying Amount < Retirement Price** → **Loss** on retirement (paid more cash than the debt on the books).
  - **Crucial Rule:** The **retirement price excludes accrued interest** if the bonds are retired between interest dates. Accrued interest is recorded separately as interest expense.
- **Bond Refunding:** Issuing **new bonds** and using the proceeds to prematurely retire **old bonds**.

```mermaid
flowchart LR
    A["Old Bonds Outstanding"] --> B["Issue New Bonds for Cash"]
    B --> C["Pay Retirement Price + Accrued Interest"]
    C --> D["Derecognize Old Bonds"]
    D --> E["Gain/(Loss) = Carrying Amount − Retirement Price<br/>(Excludes accrued interest)"]
```

---

## 7. Worked Examples (₱)

### Example 1: Bond Issued at a Discount (Effective Interest Method)

On **January 1, 2026**, Rizal Corp. issued 3-year, **10%** bonds with a face value of **₱1,000,000**. Interest is payable annually every December 31. The bonds were sold to yield an **effective interest rate of 12%**. Direct bond issue costs were **₱15,000**.

**Step 1 — Compute Issue Price (excluding issue costs):**
- PV of Principal = ₱1,000,000 × PV of 1 (12%, n = 3) = ₱1,000,000 × 0.71178 = **₱711,780**
- PV of Interest = ₱100,000 × PV of Ordinary Annuity (12%, n = 3) = ₱100,000 × 2.40183 = **₱240,183**
- Gross Fair Value = ₱711,780 + ₱240,183 = **₱951,963**
- Less: Bond issue costs = (₱15,000)
- **Initial Carrying Amount** = **₱936,963** *(new effective rate ≈ 12.64%)*

**Step 2 — Amortization Table (Simplified illustration at 12% effective rate, ignoring issue costs):**

| Date | Interest Paid (10% × ₱1,000,000) | Interest Expense (12% × Beg. CA) | Discount Amortization | Ending Carrying Amount |
|---|---:|---:|---:|---:|
| Jan 1, 2026 | — | — | — | ₱951,963 |
| Dec 31, 2026 | ₱100,000 | ₱114,236 | ₱14,236 | ₱966,199 |
| Dec 31, 2027 | ₱100,000 | ₱115,944 | ₱15,944 | ₱982,143 |
| Dec 31, 2028 | ₱100,000 | ₱117,857 | ₱17,857 | ₱1,000,000 |

### Example 2: Early Retirement Between Interest Dates

Continuing the **12% table** above, assume Rizal Corp. retires the bonds on **April 1, 2027** (3 months after Dec 31, 2026) at **101** (`₱1,010,000`) plus accrued interest:
- Accrued interest (Jan 1 – Apr 1, 2027): ₱1,000,000 × 10% × 3/12 = **₱25,000** *(paid separately, excluded from retirement price)*
- Interest expense (Jan 1 – Apr 1, 2027): ₱966,199 × 12% × 3/12 = **₱28,986**
- Discount amortization (Jan 1 – Apr 1, 2027): ₱28,986 − ₱25,000 = **₱3,986**
- Updated Carrying Amount on Apr 1, 2027: ₱966,199 + ₱3,986 = **₱970,185**
- **Gain or (Loss) on Retirement:** `₱970,185 − ₱1,010,000` = **`(₱39,815)` Loss on Early Retirement**
- Total cash paid: ₱1,010,000 + ₱25,000 = **₱1,035,000**

---

## 8. One-Page Summary

- **Default Classification:** Financial liability at **amortized cost** (effective interest method).
- **Transaction Costs:** **Deduct** from carrying amount (amortized cost) | **Expense** immediately (FVPL).
- **Interest Paid** = Face × Nominal Rate | **Interest Expense** = Carrying Amount × Effective Rate.
- **Premium:** Nominal > Effective → Interest Expense < Interest Paid (CA decreases toward face).
- **Discount:** Nominal < Effective → Interest Expense > Interest Paid (CA increases toward face).
- **Between Interest Dates:** Fair value and retirement price both **exclude** accrued interest.
- **Early Retirement:** `Carrying Amount − Retirement Price = Gain or (Loss)`.
- **2027 PFRS 18 Note:** Non-financing entities present bond interest expense and extinguishment gains/losses in the **Financing** category.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Original Content / Issue | Classification | Resolution Applied |
|---|---|---|---|
| Types of Bonds (Extendable Bonds) | `"gives the holder and/or the user"` | Typo | Corrected to `"holder and/or the issuer"`. |
| Types of Bonds (Convertible Bonds) | `"can be exchanged by the issuer for equity shares"` | Conceptual inaccuracy | Clarified that conversion is typically **at the option of the bondholder** (compound financial instrument under PAS 32). |
| Retirement of Bonds | Formula shown as `Retirement Price − Carrying Amount = Gain or (loss)` | Reversed sign | Corrected to **`Carrying Amount − Retirement Price = Gain or (Loss)`** so losses are negative and gains are positive. |
| 2026–2027 Standards | No mention of PFRS 9 (2026) or PFRS 18 (2027) | Outdated / Missing | Added `> [!IMPORTANT]` block covering PFRS 9/7 amendments (effective Jan 1, 2026) and PFRS 18 Financing category (effective Jan 1, 2027). |
| Worked Examples | No numerical amortization or retirement illustration | Missing | Added two complete ₱ worked examples (discount amortization table + early retirement between interest dates). |
