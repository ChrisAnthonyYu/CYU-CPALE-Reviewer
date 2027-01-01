# FAR — Compound Financial Instruments (PAS 32 & PFRS 9)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 32 — Compound Financial Instruments  
**Applicable Standards:** PAS 32 (*Financial Instruments: Presentation*), PFRS 9 (*Financial Instruments*), PFRS 18 (*Presentation and Disclosure in Financial Statements*)  
**Updated as of December 2026** *(incorporating 2026–2027 FSRSC-adopted PFRS updates)*

---

## Table of Contents

1. [Definition & Split Accounting Principle](#1-definition--split-accounting-principle)
2. [Transaction (Issue) Costs Allocation](#2-transaction-issue-costs-allocation)
3. [Bonds Payable with Share Warrants](#3-bonds-payable-with-share-warrants)
4. [Convertible Bonds](#4-convertible-bonds)
5. [Comparison: Bonds with Warrants vs. Convertible Bonds](#5-comparison-bonds-with-warrants-vs-convertible-bonds)
6. [Worked Examples (₱)](#6-worked-examples-)
7. [One-Page Summary](#7-one-page-summary)
8. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Philippine Standard Updates Affecting Compound Financial Instruments**
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027, replacing PAS 1):** For non-financial entities whose main business activity is not providing financing, interest expense on the liability component and any profit-or-loss gain or loss on early retirement of the liability component are classified in the **Financing** category of the statement of profit or loss. Comparative 2026 figures must be restated on transition.
> - **PFRS for SMEs Third Edition (adopted by FSRSC May 16, 2025; effective January 1, 2027):** Retains **split accounting** for compound financial instruments (e.g., convertible debt) under Sections 11 and 22, while **removing the option to apply PAS 39** recognition and measurement requirements.
> - **PFRS 9 & PFRS 7 Amendments (effective January 1, 2026):** Updates settlement/derecognition rules for electronic payments and clarifies classification guidance; does not alter PAS 32 split accounting for compound instruments.

---

## 1. Definition & Split Accounting Principle

Under **PAS 32, paragraph 28**, a **compound financial instrument** is a non-derivative financial instrument that contains **both a liability and an equity element** from the perspective of the **issuer**.

| Instrument Type | Holder (Investor) | Issuer |
|---|---|---|
| **Typical Financial Instrument** | Asset | Liability **OR** Equity |
| **Compound Financial Instrument** | Asset | Liability **AND** Equity |

> [!LAYMAN]
> Think of a compound instrument as a **combo meal** sold by a company. You pay one lump sum, and inside the box are two separate items: a **bond (debt)** the company must repay, plus a **ticket to buy or convert into shares (equity)**. Because debt and equity obey completely different accounting rules, the issuer must split the price tag on day one.

### Split Accounting — Residual Approach (PAS 32.31–32)

```mermaid
flowchart TD
    A["Total Issue Proceeds<br/>(Cash Received from Compound Instrument)"] --> B["Step 1: Measure LIABILITY Component First<br/>Fair value of bonds payable alone<br/>(PV of contractual cash flows at market rate for similar non-convertible debt)"]
    B --> C["Step 2: Compute Residual EQUITY Component<br/>Total Proceeds − Fair Value of Liability Component<br/>(OSWO or Bond Conversion Privilege)"]
    C --> D["No Gain or Loss on Initial Recognition<br/>Liability → Amortized Cost (PFRS 9)<br/>Equity → Not Remeasured Subsequently (PAS 32)"]
```

- **Step 1:** Determine the **fair value of the liability component** first (typically the market price of similar bonds *without* the equity feature, or the present value of contractual principal and interest cash flows discounted at the prevailing market rate for comparable non-convertible debt).
- **Step 2:** Deduct the liability component's fair value from the **total consideration received**. The **residual amount** is allocated to the **equity component**.

*Note: Never measure the equity component first and assign the residual to the liability (PAS 32.31).*

---

## 2. Transaction (Issue) Costs Allocation

When an issuer incurs **directly attributable transaction costs** (e.g., underwriting fees, legal fees, registration fees, printing costs) in issuing a compound financial instrument:

Under **PAS 32.38** and **AG31–AG32**, transaction costs are allocated **pro rata** to the liability and equity components **in proportion to the allocation of gross proceeds** (i.e., their initial carrying amounts *before* issue costs):

| Component | Allocation Formula | Accounting Effect |
|---|---|---|
| **Liability Component** | Total Issue Costs × (Gross Liability ÷ Gross Proceeds) | **Deducted** from initial carrying amount of Bonds Payable *(increases effective interest rate)* |
| **Equity Component** | Total Issue Costs × (Gross Equity ÷ Gross Proceeds) | **Deducted** from the Equity component (OSWO / BCP / Share Premium) |

> [!LAYMAN]
> You already split the cake between "Debt" and "Equity." So you split the delivery fee (issue costs) in the exact same proportion.

---

## 3. Bonds Payable with Share Warrants

When bonds are sold with **share warrants**, the bondholders receive the right to acquire shares of the issuing entity at a specified exercise price at some future date. Two separate securities are sold: **the bonds** and **the share warrants**.

- **Detachable share warrants:** Can be traded separately from the bond.
- **Non-detachable share warrants:** Cannot be traded separately from the bond.
- **Key Rule:** **The bonds and the share warrants do NOT affect each other's status.**
  - Exercising the share warrants does **not** extinguish the bond liability.
  - Retiring the bonds does **not** cancel or expire the share warrants.

### Journal Entries Summary

| Event | Debit | Credit |
|---|---|---|
| **Issuance** | Cash (Net Proceeds)<br/>Discount on Bonds Payable *(if any)* | Bonds Payable (Face Value)<br/>Premium on Bonds Payable *(if any)*<br/>Ordinary Share Warrants Outstanding (OSWO) |
| **Exercise of Warrants** | Cash (at Exercise Price)<br/>OSWO | Share Capital (Par/Stated Value)<br/>Share Premium *(balancing figure)* |
| **Expiration of Warrants** | OSWO | Share Premium (from Expired Warrants) |

*Presentation Note:* **OSWO** is presented within **Equity** (specifically under **Share Premium**).

---

## 4. Convertible Bonds

**Convertible bonds** are bonds that can be exchanged **for equity shares** of the issuing entity, usually at the option of the bondholder.

- **Key Rule:** The conversion privilege is embedded in the bond. **The two components affect each other's status.**
  - Upon **conversion**, the bond liability is extinguished *and* the **Bond Conversion Privilege (BCP)** is closed to Share Premium.
  - Upon **retirement before maturity**, both the bond liability and the BCP are derecognized.
  - Upon **payment at maturity** (without conversion), the bond is settled at face value and the BCP balance is transferred to Share Premium.

### Journal Entries Summary

| Event | Debit | Credit |
|---|---|---|
| **Issuance** | Cash (Net Proceeds)<br/>Discount on Bonds Payable *(if any)* | Bonds Payable (Face Value)<br/>Premium on Bonds Payable *(if any)*<br/>Bond Conversion Privilege (BCP) |
| **Conversion** | Bonds Payable (Face Value)<br/>Premium on Bonds Payable *(if any)*<br/>BCP | Discount on Bonds Payable *(if any)*<br/>Share Capital (Par/Stated Value)<br/>Share Premium *(balancing figure)* |
| **Payment at Maturity (Not Converted)** | Bonds Payable (Face Value)<br/>BCP | Cash (Face Value)<br/>Share Premium |
| **Expiration of Conversion Privilege** | BCP | Share Premium |

### Retirement Prior to Maturity (Split Allocation Rule)

When convertible bonds are retired **before maturity**, the total retirement price is **allocated between the liability and equity components** using the same **residual approach** used at issuance:

1. Allocate the **fair value of the liability component** at the retirement date to the bonds payable.
2. Allocate the **residual retirement price** (Total Retirement Price − FV of Liability) to the **equity component (BCP)**.

| Component | Comparison | Where Recognized |
|---|---|---|
| **Liability Component (Bonds)** | Allocated Retirement Price vs. Updated Carrying Amount of Bonds | **Gain or Loss in Profit or Loss** *(Financing category under PFRS 18)* |
| **Equity Component (BCP)** | Allocated Retirement Price vs. Original Carrying Amount of BCP | **Gain:** credited to **Share Premium**<br/>**Loss:** charged first to **related Share Premium**, any excess to **Retained Earnings** |

> [!LAYMAN]
> On early retirement of a convertible bond, treat it like buying back the combo meal separately. Any profit/loss on buying back the **debt** hits **P&L**; any difference on buying back the **equity option** stays inside **Equity** (Share Premium / Retained Earnings).

---

## 5. Comparison: Bonds with Warrants vs. Convertible Bonds

| Feature | Bonds with Share Warrants | Convertible Bonds |
|---|---|---|
| **Equity Account Used** | Ordinary Share Warrants Outstanding (**OSWO**) | Bond Conversion Privilege (**BCP**) |
| **Relationship Between Components** | **Independent** (do not affect each other) | **Interrelated** (affect each other) |
| **When Equity Feature Is Used** | Holder pays **cash** (exercise price); bonds remain outstanding | Holder surrenders **bonds** (no cash paid); liability is extinguished |
| **Effect of Bond Retirement** | Warrants remain outstanding until exercised or expired | Conversion privilege is extinguished along with the bond |
| **Issue Costs Allocation** | Pro rata (PAS 32.38) | Pro rata (PAS 32.38) |
| **Initial Allocation Method** | Residual approach (FV of bonds first) | Residual approach (FV of bonds first) |

---

## 6. Worked Examples (₱)

### Example 1 — Bonds with Share Warrants + Pro Rata Issue Costs

On January 1, 2027, **Manila Corp.** issued ₱5,000,000 face value, 10%, 5-year bonds with detachable share warrants at **106** (gross proceeds = ₱5,300,000). Each ₱1,000 bond carries 10 warrants, and each warrant allows the holder to buy 1 ordinary share (par ₱20) for **₱35**. Bond issue costs totaled **₱106,000**. Without the warrants, the bonds would sell at **98** (₱4,900,000).

**Step 1 — Gross Split Allocation (Residual Approach):**
- Gross Proceeds = ₱5,300,000
- Fair Value of Bonds (Liability) = ₱4,900,000 *(92.45%)*
- Residual Equity Component (**OSWO**) = ₱5,300,000 − ₱4,900,000 = **₱400,000** *(7.55%)*

**Step 2 — Pro Rata Allocation of Issue Costs (₱106,000):**
- Liability share: `₱106,000 × (4,900,000 / 5,300,000)` = **₱98,000**
- Equity share: `₱106,000 × (400,000 / 5,300,000)` = **₱8,000**

**Step 3 — Net Initial Carrying Amounts:**
- Net Bonds Payable = ₱4,900,000 − ₱98,000 = **₱4,802,000** *(Discount = ₱198,000)*
- Net OSWO = ₱400,000 − ₱8,000 = **₱392,000**
- Net Cash Received = ₱5,300,000 − ₱106,000 = **₱5,194,000** *(check: ₱4,802,000 + ₱392,000 = ₱5,194,000)*

**Issuance Entry:**
- Dr. Cash `₱5,194,000`
- Dr. Discount on Bonds Payable `₱198,000`
  - Cr. Bonds Payable `₱5,000,000`
  - Cr. OSWO `₱392,000`

**Exercise Entry** *(assuming 60% of the 50,000 warrants = 30,000 warrants are exercised at ₱35)*:
- Cash received = `30,000 × ₱35` = ₱1,050,000
- OSWO derecognized = `₱392,000 × 60%` = ₱235,200
- Share Capital = `30,000 × ₱20` = ₱600,000
- Share Premium = `₱1,050,000 + ₱235,200 − ₱600,000` = **₱685,200**
- Dr. Cash `₱1,050,000`
- Dr. OSWO `₱235,200`
  - Cr. Share Capital `₱600,000`
  - Cr. Share Premium `₱685,200`

*(Note: The ₱5,000,000 Bonds Payable remains untouched!)*

---

### Example 2 — Convertible Bonds: Issuance & Early Retirement

On January 1, 2027, **Cebu Tech Inc.** issued ₱2,000,000 face value, 8%, 4-year convertible bonds for **₱2,150,000**. Without the conversion option, the bonds would sell for **₱1,940,000** (ignoring transaction costs). Each ₱1,000 bond is convertible into 25 ordinary shares (par ₱25).

**Issuance Split:**
- Liability (Bonds Payable, net of ₱60,000 discount) = **₱1,940,000**
- Equity (**BCP**) = ₱2,150,000 − ₱1,940,000 = **₱210,000**

**Early Retirement Scenario:**  
Two years later, when the bond's updated carrying amount is **₱1,970,000** (unamortized discount = ₱30,000), Cebu Tech retires all bonds for **₱2,200,000**. On that date, the fair value of similar *non-convertible* bonds is **₱2,020,000**.

| Component | Allocated Retirement Price | Carrying Amount | Difference | Recognition |
|---|---|---|---|---|
| **Liability (Bonds)** | ₱2,020,000 | ₱1,970,000 | **₱50,000 Loss** | **Profit or Loss** *(Financing)* |
| **Equity (BCP)** | ₱180,000 *(₱2,200,000 − ₱2,020,000)* | ₱210,000 | **₱30,000 Gain** | **Share Premium** |

**Early Retirement Entry:**
- Dr. Bonds Payable `₱2,000,000`
- Dr. Loss on Retirement of Bonds *(P&L)* `₱50,000`
- Dr. BCP `₱210,000`
  - Cr. Discount on Bonds Payable `₱30,000`
  - Cr. Share Premium `₱30,000`
  - Cr. Cash `₱2,200,000`

*(Check: Debits = ₱2,260,000; Credits = ₱2,260,000.)*

---

## 7. One-Page Summary

- **Definition (PAS 32.28):** Non-derivative instrument with **both liability and equity** components from the issuer's perspective.
- **Initial Allocation:** **Residual Approach** — always measure **Liability first** (FV of bonds ex-equity feature); **Equity = Total Proceeds − FV of Liability**.
- **Transaction Costs (PAS 32.38):** Allocate **pro rata** between Liability and Equity based on gross initial allocations.
- **Bonds with Warrants:** Two independent securities (**OSWO** + Bonds). Exercising warrants brings in **cash**; retiring bonds does **not** affect warrants.
- **Convertible Bonds:** Interrelated (**BCP** + Bonds). Conversion extinguishes bonds into shares (**no gain/loss**); early retirement splits retirement price (Liability diff → **P&L**; Equity diff → **Share Premium / RE**).
- **2027 Updates:** Under **PFRS 18**, bond interest expense and debt-retirement P&L go to **Financing**. Under **PFRS for SMEs 3rd Ed.**, split accounting continues (no PAS 39 option).

---

## Appendix: Index of Errors, Outdated & Missing Items

| Source Section | Issue Found in Original Notes | Correction / Addition Made |
|---|---|---|
| Convertible Bonds | Typo: `"exchanged by for equity shares"` | Fixed to `"exchanged for equity shares"`. |
| Transaction Costs | **Missing rule:** Source omitted PAS 32.38 / AG31–AG32 pro rata allocation of issue costs between liability and equity components. | Added dedicated Section 2 with allocation formulas and reflected in Example 1. |
| Worked Examples | **Missing:** Source contained no computational `₱` examples for either instrument type. | Added complete worked `₱` examples for bonds with share warrants (issuance, issue costs, exercise) and convertible bonds (issuance and early retirement). |
| Early Retirement | **Incomplete presentation:** Did not show the complete balanced journal entry for early retirement of convertible bonds. | Added balanced table and journal entry showing P&L loss vs. Share Premium gain. |
| Standards Update | Missing 2026–2027 PFRS 18 & PFRS for SMEs Third Edition updates. | Added `> [!IMPORTANT]` alert box and aligned presentation category (**Financing**) to PFRS 18. |
