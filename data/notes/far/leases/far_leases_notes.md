# FAR — Leases (PFRS 16)

> **Subject:** Financial Accounting and Reporting (FAR) · Topic 36  
> **Primary Standard:** PFRS 16 (*Leases*) · Cross-references: PFRS 15, PFRS 9, PAS 16, PAS 36, PAS 40, PFRS 18, PFRS for SMEs (3rd Ed.)  
> **Updated as of:** December 2026

---

## Table of Contents

1. [2026–2027 Standard Updates](#1-20262027-standard-updates)
2. [Core Concepts: Identifying a Lease & Lease Term](#2-core-concepts-identifying-a-lease--lease-term)
3. [Lessee Accounting: Single ROU Model & Exemptions](#3-lessee-accounting-single-rou-model--exemptions)
4. [Measurement of Lease Liability & Right-of-Use Asset](#4-measurement-of-lease-liability--right-of-use-asset)
5. [Special Lessee Issues (Components, Variable Payments, GRV, Modifications)](#5-special-lessee-issues-components-variable-payments-grv-modifications)
6. [Lessor Accounting: Finance vs. Operating Leases](#6-lessor-accounting-finance-vs-operating-leases)
7. [Direct Financing Lease vs. Sales-Type Lease](#7-direct-financing-lease-vs-sales-type-lease)
8. [Land & Building Leases and Operating Leases](#8-land--building-leases-and-operating-leases)
9. [Sale and Leaseback Transactions](#9-sale-and-leaseback-transactions)
10. [Presentation & Disclosure (incl. PFRS 18)](#10-presentation--disclosure-incl-pfrs-18)
11. [Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)](#11-full-pfrs-vs-pfrs-for-smes-3rd-edition-2027)
12. [Worked Examples & Journal Entries](#12-worked-examples--journal-entries)
13. [CPALE Exam Traps & Memory Hooks](#13-cpale-exam-traps--memory-hooks)
14. [One-Page Summary](#14-one-page-summary)
15. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standard Updates

> [!IMPORTANT]
> **Lease Liability in a Sale and Leaseback (Amendments to PFRS 16) — Effective Jan 1, 2024 (Active 2026–2027)**  
> Clarifies how a seller-lessee subsequently measures a leaseback liability when payments include **variable lease payments not depending on an index or rate** (e.g., % of sales). The seller-lessee must determine "lease payments" so it **never recognizes any gain or loss relating to the right-of-use (ROU) asset it retained**.

> [!IMPORTANT]
> **PFRS 18 (*Presentation and Disclosure in Financial Statements*) — Effective January 1, 2027**  
> Under PFRS 18, lessee **interest expense on lease liabilities** is generally classified in the **Financing** category, while **depreciation of ROU assets** goes to the **Operating** category (unless financing/investing is a specified main business activity). Sale-and-leaseback gains/losses and lessor finance-lease interest are mapped strictly according to PFRS 18's Operating, Investing, and Financing definitions.

> [!IMPORTANT]
> **PFRS for SMEs Third Edition (Effective Jan 1, 2027) — No Alignment with PFRS 16**  
> The IASB/FSRSC decided **not** to align Section 20 (*Leases*) with PFRS 16. SMEs **retain the dual finance vs. operating lease model** for both lessees and lessors (operating leases remain off-balance-sheet with straight-line rent expense).

---

## 2. Core Concepts: Identifying a Lease & Lease Term

A **lease** is a contract (or part of a contract) that conveys the **right to control the use of an identified asset** for a period of time in exchange for consideration.

- **Lessee:** Customer obtaining the right to use the underlying asset.
- **Lessor:** Supplier providing the right to use the underlying asset.

```mermaid
flowchart TD
    A["Contract involving an asset"] --> B{"Is there an<br/>identified asset?"}
    B -- No --> S1["Service contract<br/>(not a lease)"]
    B -- Yes --> C{"Does supplier have substantive<br/>substitution rights?"}
    C -- Yes --> S1
    C -- No --> D{"Customer obtains substantially all<br/>economic benefits AND directs use?"}
    D -- No --> S1
    D -- Yes --> L["Contains a LEASE<br/>(Apply PFRS 16)"]
```

### Key Definitions
- **Identified Asset:** Explicitly or implicitly specified in the contract.
  - **Portion of an asset:** Identified if **physically distinct** (e.g., 3rd floor of a building), or not physically distinct only if it represents **substantially all** of the asset's capacity.
  - **Substantive substitution rights:** *Not* an identified asset if the supplier has both the **practical ability** to substitute alternative assets and would **economically benefit** from doing so.
- **Right to Control Use:** Requires **both** (1) right to obtain **substantially all economic benefits** (exclusive use), and (2) right to **direct how and for what purpose** the asset is used.
- **Lease Term:** Equals the **non-cancellable period** of the lease, **plus**:
  - periods covered by an **extension option** if the lessee is **reasonably certain** to exercise it; and
  - periods covered by a **termination option** if the lessee is **reasonably certain *not*** to exercise it.

> [!LAYMAN]
> **Why did PFRS 16 kill off-balance-sheet operating leases for lessees?**  
> Under old rules, signing a 10-year non-cancellable building lease looked "debt-free" on the balance sheet — even though the company owed millions in future rent! PFRS 16 forces lessees to put almost every lease on the balance sheet as a **Right-of-Use Asset** (the right to occupy) and a **Lease Liability** (the obligation to pay).

---

## 3. Lessee Accounting: Single ROU Model & Exemptions

Under PFRS 16, a lessee applies a **single right-of-use (ROU) model** — it does *not* classify leases as "finance" or "operating." At commencement date, the lessee recognizes a **Lease Liability** and a **Right-of-Use Asset**.

### Two Optional Recognition Exemptions (Straight-Line Rent Expense)

| Exemption | Qualifying Condition | Election Basis | Key Watch-Out |
|---|---|---|---|
| **Short-term lease** | Lease term ≤ **12 months** at commencement date | **By class** of underlying asset | A lease with a **purchase option** is **never** a short-term lease |
| **Low-value asset lease** | Low value **when new** (regardless of actual age; PFRS 16 BC100 illustrative guide: **~USD 5,000**) | **Lease-by-lease** | Examples: laptops, phones, small office furniture. Cars/buildings never qualify; subleased head leases do not qualify |

---

## 4. Measurement of Lease Liability & Right-of-Use Asset

### A. Lease Liability

- **Initial Measurement:** **Present value (PV)** of lease payments *not yet paid* at commencement date.
  - **Included lease payments:**
    1. Fixed payments (incl. in-substance fixed payments) **less** lease incentives receivable
    2. Variable lease payments **that depend on an index or a rate** (using index/rate at commencement)
    3. Amounts expected to be payable under **residual value guarantees (GRV)**
    4. Exercise price of a **purchase option** (if reasonably certain to exercise)
    5. **Termination penalties** (if lease term reflects exercising the option)
  - **Discount rate:** Use the **interest rate implicit in the lease** (rate equating PV of lease payments + UGRV to FV of asset + lessor's initial direct costs). If not readily determinable, use the **lessee's incremental borrowing rate (IBR)**.
- **Subsequent Measurement:** Amortized cost (effective interest method):
  - `Interest Expense = Carrying Amount of Lease Liability × Discount Rate`
  - `Principal Reduction = Cash Lease Payment − Interest Expense`

### B. Right-of-Use (ROU) Asset

$$\text{Initial Cost of ROU Asset} = \text{Initial Lease Liability} + \text{Prepayments at/before Commencement} - \text{Lease Incentives Received} + \text{Lessee Initial Direct Costs} + \text{PV of Dismantling/Restoration Obligation}$$

- **Subsequent Measurement:**
  - **Default:** **Cost model** = Cost − Accumulated Depreciation − Accumulated Impairment Losses (PAS 36).
  - **Optional / Mandatory Exceptions:**
    - Relates to a class of PPE under the **Revaluation model** (PAS 16) → lessee *may* apply revaluation model.
    - Meets the definition of **Investment Property** (PAS 40) and entity uses **Fair Value model** → lessee *must* apply fair value model.
- **Depreciation Period** (starts at **commencement date**):
  - **Useful life of underlying asset** if ownership transfers **or** purchase option is reasonably certain to be exercised.
  - **Shorter of** useful life and lease term in all other cases.

---

## 5. Special Lessee Issues (Components, Variable Payments, GRV, Modifications)

### 1. Separating Lease and Non-Lease Components
- Allocate total consideration using **relative stand-alone prices** of lease vs. non-lease components (e.g., maintenance).
- **Practical expedient:** By **class of underlying asset**, a lessee may elect *not* to separate them and treat the entire contract as a **single lease component**.
- Note: Property taxes and insurance that do not transfer a separate good/service to the lessee are **not** separate components.

### 2. Variable Lease Payments

| Type of Variable Payment | Initial Accounting | Subsequent Accounting |
|---|---|---|
| **Based on an index or rate** (e.g., CPI, prime rate) | Include in Lease Liability & ROU asset using rate at commencement | Remeasure Lease Liability & adjust ROU asset when cash flows change (unchanged discount rate unless floating interest rate) |
| **Other variable** (e.g., % of sales, usage/mileage) | **Exclude** from Lease Liability & ROU asset | Expense in P/L when the triggering event occurs |
| **In-substance fixed payments** | Treat as fixed lease payments | Treat as fixed lease payments |

### 3. Guaranteed Residual Value (GRV) — Lessee Perspective
- For the lessee, a residual value is guaranteed if guaranteed by the **lessee** or a **party related to the lessee**.
- Include only the **amount expected to be payable** under the guarantee (not automatically the full stated guarantee amount!).
- If ownership **transfers** to the lessee, residual value is irrelevant (asset does not revert back to lessor).

### 4. Remeasurement vs. Lease Modifications
- **Remeasurement (PFRS 16.40–42):** Change in lease term or purchase option → **revised discount rate**. Change in expected GRV or index/rate → **unchanged discount rate** (except floating interest rate).
- **Lease Modification:**
  - **Separate lease** if *both*: (a) increases scope by adding right to use additional underlying asset(s), **and** (b) consideration increases commensurate with standalone price for the added scope.
  - **Not a separate lease:** Remeasure lease liability using a **revised discount rate**. If **scope decreases**, proportionally reduce ROU asset and liability and recognize any gain/loss in **P/L**. For all other modifications, adjust the **ROU asset** against the liability change.

---

## 6. Lessor Accounting: Finance vs. Operating Leases

Unlike lessees, **lessors still classify leases** at **inception** as either **Finance Lease** or **Operating Lease**.

- **Inception date:** Earlier of lease agreement date and date of commitment to principal terms (used for **classification**).
- **Commencement date:** Date lessee is entitled to use the asset (used for **initial recognition**).

### Indicators of a Finance Lease (Transfers Substantially All Risks & Rewards)

| Primary Indicators (any one normally leads to Finance Lease) | Secondary Indicators (individually or combined) |
|---|---|
| Ownership transfers to lessee by end of lease term | Asset is specialized (only lessee can use without major modification) |
| Bargain purchase option (exercisable at price sufficiently below FV) | Lessor's cancellation losses borne by lessee |
| Lease term = major part of economic life *(US GAAP rule of thumb: ≥ 75%)* | Gains/losses from residual FV fluctuation accrue to lessee |
| PV of lease payments = substantially all of FV *(US GAAP rule of thumb: ≥ 90%)* | Secondary renewal period at rent substantially below market |

---

## 7. Direct Financing Lease vs. Sales-Type Lease

On the lessor's side, finance leases are split between **Direct Financing Lease** (lessor is a financier/bank; earns **interest only**) and **Sales-Type Lease** (lessor is a manufacturer/dealer; earns **dealer profit/loss + interest**).

| Element | Direct Financing Lease (Financier) | Sales-Type Lease (Manufacturer/Dealer) |
|---|---|---|
| **Gross Investment (Lease Receivable)** | Gross lease payments + **total residual value** (both GRV & UGRV) | Gross lease payments + **total residual value** (both GRV & UGRV) |
| **Net Investment** | PV of lease payments + PV of UGRV = **FV of asset + Initial Direct Costs (IDC)** | PV of lease payments + PV of UGRV |
| **Unearned Interest Income** | Gross Investment − Net Investment | Gross Investment − Net Investment |
| **Initial Direct Costs (IDC)** | **Added** to net investment (reduces implicit interest rate over lease term) | **Expensed immediately** at commencement (do *not* capitalize into receivable) |
| **Sales Revenue** | None | **Lower of** (a) FV of asset, **or** (b) **PV of lease payments** *(excludes UGRV!)* |
| **Cost of Sales** | None | **Carrying amount (cost) of asset − PV of unguaranteed residual value (UGRV)** |
| **Gross Profit** | None (interest income only) | Sales Revenue − Cost of Sales |
| **Residual Value** | Accounts for **both GRV & UGRV** (if asset reverts) | Accounts for **both GRV & UGRV** (if asset reverts) |

> [!TIP]
> **Notice the crucial UGRV symmetry:** In a **sales-type lease**, subtracting `PV of UGRV` from Cost of Sales keeps gross profit identical whether the residual value is guaranteed or unguaranteed — only **Sales** and **Cost of Sales** are lower when it's unguaranteed!

*(Note on third-party guarantees: A residual value guaranteed by an **unrelated financially capable third party** counts as guaranteed **for the lessor**, NOT for the lessee.)*

---

## 8. Land & Building Leases and Operating Leases

### Land and Building Leases
- Assess **land and building separately** at inception (land normally has an indefinite life, so often operating unless title transfers or very long term).
- Allocate lease payments in proportion to **relative fair values of leasehold interests** at inception.
- If payments **cannot be reliably allocated**, classify the **entire lease as a finance lease**, unless it is clear that *both* elements are operating leases.

### Operating Leases (Lessor — and Lessee *Exempt* Leases Only)
- **Rental income / expense:** Recognized on a **straight-line basis** over the lease term (unless another systematic basis better reflects benefit pattern).
- **Lessor Initial Direct Costs:** **Capitalized** to the carrying amount of the underlying asset and **expensed** over the lease term on the same basis as lease income.
- **Depreciation:** Lessor keeps the asset on its books and continues to depreciate it.
- **Lease Bonus:** Lessor → **Unearned Rent Income** (amortized over lease term). Lessee → **Prepaid Rent** (amortized over lease term — for short-term/low-value; otherwise reduces ROU initial measurement).
- **Refundable Security Deposit:** Lessor → **Liability**; Lessee → **Asset** (discount to PV if material/long-term).

---

## 9. Sale and Leaseback Transactions

First apply **PFRS 15** to test whether the transfer of the asset satisfies a performance obligation (**is it a true "sale"?**).

```mermaid
flowchart TD
    A["Sale and Leaseback<br/>Transaction"] --> B{"Qualifies as a SALE<br/>under PFRS 15?"}
    B -- No --> F["FINANCING TRANSACTION (PFRS 9)<br/>Seller-lessee keeps asset & records Financial Liability<br/>Buyer-lessor records Financial Asset"]
    B -- Yes --> C["True SALE + LEASEBACK (PFRS 16)<br/>Adjust sale price if off-market"]
    C --> D["Seller-Lessee:<br/>ROU = Prev. CA × (PV of Leaseback ÷ FV)<br/>Gain/Loss = Total Gain/Loss × (Rights Transferred ÷ FV)"]
    C --> E["Buyer-Lessor:<br/>Record asset purchase (PAS 16/40)<br/>+ Lease under lessor rules"]
```

### Seller-Lessee Formulas (When Transfer IS a Sale)

$$\text{ROU Asset} = \text{Previous Carrying Amount} \times \frac{\text{PV of Lease Payments (at market)}}{\text{Fair Value of Asset}}$$

$$\text{Gain (or Loss) Recognized} = (\text{FV} - \text{Previous CA}) \times \frac{\text{FV} - \text{PV of Lease Payments (at market)}}{\text{FV}}$$

### Off-Market Adjustments
Use the **more readily determinable** of: (a) `Sale Price − FV`, or (b) `PV of Contractual Payments − PV of Market Payments`.
- **Below-market** (sale price < FV, or rent < market) → **Prepayment of lease payments** (increases PV of lease payments).
- **Above-market** (sale price > FV, or rent > market) → **Additional financing** provided by buyer-lessor (reduces PV of lease payments; split payments between lease liability and financing loan).

> [!LAYMAN]
> **Why can't you book the whole gain on a sale and leaseback?**  
> If you sell a ₱10M building (book value ₱6M) and immediately lease back 40% of its value for 5 years, you didn't really give up 100% of the building — you **kept 40%** of it! PFRS 16 only lets you recognize the profit on the **60% you truly transferred**.

---

## 10. Presentation & Disclosure (incl. PFRS 18)

| Item | Statement of Financial Position | Statement of Profit or Loss (incl. PFRS 18, 2027) | Statement of Cash Flows |
|---|---|---|---|
| **ROU Asset** | Non-current asset (separate line or grouped w/ underlying class + note) | Depreciation → **Operating** category | Non-cash |
| **Lease Liability** | Split **Current** and **Non-current** (separate or grouped + note) | Interest expense → **Financing** category (PFRS 18) | Principal → **Financing**; Interest → Financing or Operating (policy) |
| **Exempt / Variable-on-sales** | Accrued/prepaid if timing differs | Rent expense → **Operating** category | **Operating** cash flow |

---

## 11. Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)

| Feature | Full PFRS (PFRS 16) | PFRS for SMEs 3rd Ed. (Section 20, eff. Jan 1, 2027) |
|---|---|---|
| **Lessee model** | **Single ROU model** (exemptions: short-term & low-value) | **Dual model retained** (Finance vs. Operating) |
| **Lessee initial finance lease asset** | Cost (initial liability + prepayments − incentives + IDC + dismantling) | **Lower of** FV and PV of minimum lease payments (+ IDC) |
| **Sale & leaseback (true sale)** | Proportional ROU + partial gain/loss on rights transferred | Operating leaseback at FV: full gain/loss; Finance leaseback: defer & amortize over lease term |
| **2024 variable payment amendment** | Applies (protects retained ROU from gain/loss) | N/A (dual model retained) |

---

## 12. Worked Examples & Journal Entries

### Example 1: Lessee Initial Recognition & Year 1 Amortization

On Jan 1, 2026, **Kaya Co.** leases a delivery truck for **4 years** (no purchase option, useful life 6 years).
- Annual lease payment (payable Dec 31): **₱500,000**
- Lessee initial direct costs: **₱40,000**
- Implicit rate (known to lessee): **8%** (`PVOA of 1 at 8% for 4 periods = 3.3121`)

**Initial Measurement:**
- Lease Liability = `₱500,000 × 3.3121` = **₱1,656,050**
- ROU Asset = `₱1,656,050 + ₱40,000` = **₱1,696,050**
- Year 1 Interest = `₱1,656,050 × 8%` = **₱132,484**
- Year 1 Principal Reduction = `₱500,000 − ₱132,484` = **₱367,516**
- Year 1 Depreciation = `₱1,696,050 / 4 years` *(shorter of 4 & 6)* = **₱424,013**

```text
Jan 1, 2026 (Commencement)
Dr. Right-of-Use Asset – Truck              1,696,050
    Cr. Lease Liability                                 1,656,050
    Cr. Cash (initial direct costs)                        40,000

Dec 31, 2026 (Payment & Depreciation)
Dr. Interest Expense                          132,484
Dr. Lease Liability                           367,516
    Cr. Cash                                              500,000

Dr. Depreciation Expense – ROU Asset          424,013
    Cr. Accumulated Depreciation – ROU Asset              424,013
```

---

### Example 2: Lessor Sales-Type Lease with Unguaranteed Residual Value (UGRV)

On Jan 1, 2026, **BuildPro (manufacturer)** leases machinery to a customer for **5 years**.
- Annual payment (end of year): **₱400,000**
- Residual value (reverts to lessor, **unguaranteed**): **₱100,000**
- Cost of machine (inventory): **₱1,200,000**; Initial direct costs: **₱25,000**
- Implicit / market rate: **10%** (`PVOA 10%, 5 = 3.7908`; `PV 10%, 5 = 0.6209`)

**Key Computations:**
- PV of lease payments = `₱400,000 × 3.7908` = **₱1,516,320**
- PV of UGRV = `₱100,000 × 0.6209` = **₱62,090**
- **Gross Investment (Lease Receivable)** = `(5 × ₱400,000) + ₱100,000` = **₱2,100,000**
- **Net Investment** = `₱1,516,320 + ₱62,090` = **₱1,578,410**
- **Unearned Interest Income** = `₱2,100,000 − ₱1,578,410` = **₱521,590**
- **Sales Revenue** = **₱1,516,320** *(PV of lease payments — excludes UGRV!)*
- **Cost of Sales** = `₱1,200,000 − ₱62,090` = **₱1,137,910** *(Gross Profit = ₱378,410)*

```text
Jan 1, 2026 (Sales-Type Lease Commencement)
Dr. Lease Receivable                        2,100,000
Dr. Cost of Sales                           1,137,910
Dr. Selling Expense (IDC)                      25,000
    Cr. Sales Revenue                                   1,516,320
    Cr. Unearned Interest Income                          521,590
    Cr. Inventory                                       1,200,000
    Cr. Cash (IDC)                                         25,000
```
*(Debit check: `2,100,000 + 1,137,910 + 25,000 = 3,262,910`. Credit check: `1,516,320 + 521,590 + 1,200,000 + 25,000 = 3,262,910`. Balanced to the peso!)*

---

### Example 3: Sale and Leaseback (At Fair Value — True Sale)

**Prime Corp.** sells a building (carrying amount **₱6,000,000**) for its fair value of **₱10,000,000** and leases it back for 5 years. PV of market lease payments = **₱4,000,000**.

- **Total Gain** = `₱10,000,000 − ₱6,000,000` = **₱4,000,000**
- **ROU Asset retained** = `₱6,000,000 × (₱4,000,000 ÷ ₱10,000,000)` = **₱2,400,000**
- **Gain recognized** = `₱4,000,000 × (₱6,000,000 ÷ ₱10,000,000)` = **₱2,400,000**

```text
Sale and Leaseback Commencement
Dr. Cash                                   10,000,000
Dr. Right-of-Use Asset                      2,400,000
    Cr. Building (CA)                                   6,000,000
    Cr. Lease Liability                                 4,000,000
    Cr. Gain on Rights Transferred (P/L)                2,400,000
```
*(Debit check: `12,400,000` = Credit check: `12,400,000`!)*

---

## 13. CPALE Exam Traps & Memory Hooks

- **Trap 1 — Sales-type lease with UGRV:** Never include `PV of UGRV` in Sales Revenue; subtract it from **Cost of Sales**!
- **Trap 2 — Variable payments based on % of sales:** **Exclude** from initial Lease Liability (only *index/rate* variable payments go in).
- **Trap 3 — Guaranteed residual value (unrelated 3rd party):** Counts as **guaranteed for the lessor**, *NOT* for the lessee.
- **Trap 4 — Purchase option in a short-term lease:** Even if the term is 9 months, a purchase option **disqualifies** the short-term exemption.
- **Trap 5 — Low-value vs. Short-term election level:** Short-term = **by class**; Low-value = **lease-by-lease**.
- **Trap 6 — Above-market sale & leaseback:** The excess over FV is **NOT** extra gain — it's an **additional loan (financial liability)**!

---

## 14. One-Page Summary

- **Lease test:** Identified asset (no substantive substitution) + right to control (substantially all economic benefits + direct use).
- **Lessee (single ROU model):** Recognize **Lease Liability** (PV of unpaid fixed, index/rate variable, expected GRV, RC purchase option, termination penalties) and **ROU Asset** (liability + prepayments − incentives + IDC + dismantling PV). Exemptions: short-term (≤ 12 mo, by class) & low-value (when new, lease-by-lease).
- **Lessor (dual model):** **Operating** (SL rent; capitalize IDC) or **Finance** (**Direct Financing** = interest only, IDC capitalized; **Sales-Type** = dealer profit + interest, IDC expensed, Sales excludes UGRV, Cost of Sales = Cost − PV of UGRV).
- **Sale & Leaseback:** Test PFRS 15. If **no sale** → PFRS 9 financing. If **sale** → ROU at proportional CA, gain/loss only on rights transferred; adjust off-market terms as prepayment or extra financing.
- **2026–2027 Updates:** 2024 S&LB variable-payment rule active; **PFRS 18 (2027)** puts lease interest in **Financing** & ROU dep. in **Operating**; **PFRS for SMEs 3rd Ed. (2027)** retains dual model!

---

## Appendix: Index of Errors, Outdated & Missing Items

| # | Area | Issue in Original Lecture Material | Fix / Update Applied |
|---|---|---|---|
| 1 | Lease Liability — Variable Payments | Listed "Variable lease payments" generically without limiting to **index or rate** | Corrected to **variable payments depending on an index or rate** (aligned with later table) |
| 2 | Terminology & Exemptions | Called lessee model "finance lease" vs. "operating lease"; omitted **~USD 5,000** low-value guide & lease-by-lease election level | Clarified single ROU model vs. recognition exemptions + added election basis comparison table |
| 3 | Sales-Type Lease Heading | Misprinted *"The following terms are used in a **direct finance** lease"* under Sales-Type Lease | Corrected heading to **Sales-Type Lease** |
| 4 | Sales-Type Lease Formulas (**CRITICAL**) | Defined **Sales** as `lower of net investment or FV` (wrong when UGRV exists!) and **Cost of Sales** as `cost + IDC` (omitted `− PV of UGRV`!) | Corrected under **PFRS 16.71**: Sales = lower of FV or PV of lease payments *(excl. UGRV)*; Cost of Sales = Cost − PV of UGRV; IDC expensed immediately |
| 5 | GRV — Lessee vs. Lessor | Listed *unrelated third-party guarantee* under *"As to the lessee"* | Clarified third-party guarantee counts as guaranteed **for the lessor only**, not the lessee |
| 6 | Lease Modifications | Stopped after listing criteria for a *separate lease* | Added **non-separate lease modification** & **remeasurement discount rate** rules (PFRS 16.40–46) |
| 7 | Minor Typos | `NCEPTION`, `BOT GUARANTEED`, `continue the least`, `incurred by the leases`, `patter`, inline `4) SECURITY DEPOSITS`, duplicate spacing | Corrected all typos and formatted cleanly |
| 8 | 2026–2027 Standards | Missing 2024 **Sale & Leaseback variable-payment amendment**, **PFRS 18** P/L classification, and **PFRS for SMEs 3rd Ed.** non-alignment | Added dedicated **2026–2027 Standard Updates** callouts + SME comparison table |
| 9 | Practice & Visuals | No worked numerical examples, JEs, or P/L–Cash Flow table | Added 3 balanced `₱` worked examples (lessee, sales-type w/ UGRV, S&LB), Mermaid flowcharts, and presentation matrix |
