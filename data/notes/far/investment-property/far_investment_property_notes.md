# FAR — Investment Property (PAS 40)

> **Subject:** Financial Accounting and Reporting (FAR) · Topic 26  
> **Primary Standard:** PAS 40 (*Investment Property*) · Cross-references: PFRS 16, PAS 16, PAS 2, PAS 8, PFRS 18, PFRS for SMEs (3rd Ed.)  
> **Updated as of:** December 2026

---

## Table of Contents

1. [2026–2027 Standard Updates](#1-20262027-standard-updates)
2. [Core Definition & Scope](#2-core-definition--scope)
3. [Investment Property vs. Owner-Occupied Property & Inventory](#3-investment-property-vs-owner-occupied-property--inventory)
4. [Special Classification Issues](#4-special-classification-issues)
5. [Recognition Criteria](#5-recognition-criteria)
6. [Initial Measurement](#6-initial-measurement)
7. [Subsequent Measurement: Cost Model vs. Fair Value Model](#7-subsequent-measurement-cost-model-vs-fair-value-model)
8. [Change in Accounting Policy](#8-change-in-accounting-policy)
9. [Transfers (Change in Use)](#9-transfers-change-in-use)
10. [Derecognition & Disposals](#10-derecognition--disposals)
11. [Presentation & Disclosure (incl. PFRS 18)](#11-presentation--disclosure-incl-pfrs-18)
12. [Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)](#12-full-pfrs-vs-pfrs-for-smes-3rd-edition-2027)
13. [Worked Examples & Journal Entries](#13-worked-examples--journal-entries)
14. [CPALE Exam Traps & Memory Hooks](#14-cpale-exam-traps--memory-hooks)
15. [One-Page Summary](#15-one-page-summary)
16. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standard Updates

> [!IMPORTANT]
> **PFRS 18 (*Presentation and Disclosure in Financial Statements*) — Effective January 1, 2027**  
> Replacing PAS 1, PFRS 18 changes **where** PAS 40 income, expenses, and fair value changes appear in the Statement of Profit or Loss (recognition and measurement under PAS 40 remain unchanged):
> - **Property / Real Estate Investment Entities** (investing in property is a *specified main business activity*): rental income, direct operating expenses, depreciation (cost model), and fair value gains/losses are presented in the **Operating** category.
> - **Non-Property Entities** (e.g., a manufacturer holding an extra building for rent): rental income, direct operating expenses, and fair value gains/losses are presented in the **Investing** category so Operating Profit reflects core operations only.

> [!IMPORTANT]
> **PFRS for SMEs Third Edition — Effective January 1, 2027**  
> Adopted by the FSRSC in May 2025, the 3rd Edition retains the core Section 16 structure for investment property, introduces the new **Section 12 (*Fair Value Measurement*)**, tightens the former "undue cost or effort" phrasing for fair value measurement, and adds **paragraph 16.4A** giving private groups an accounting policy choice to measure **intra-group leased investment properties at cost** instead of fair value through profit or loss. Meanwhile, **Section 20 (*Leases*)** did *not* adopt IFRS 16 — the dual operating/finance model remains for SMEs.

---

## 2. Core Definition & Scope

**Investment property (IP)** is **land, a building, part of a building, or both** — held by the **owner** or by a **lessee as a right-of-use (ROU) asset** — to:
- earn **rentals**, **or**
- achieve **capital appreciation**, **or**
- **both**.

It does **not** include property held for:
- use in producing or supplying goods/services or for administrative purposes (*owner-occupied property*, PAS 16), or
- sale in the ordinary course of business (*inventory*, PAS 2).

> [!LAYMAN]
> **Why does PAS 40 exist separately from PAS 16?**  
> A factory building makes money *together with* machines and workers — you cannot easily tell how much cash the walls alone generated, so you depreciate it as PPE. A rental condo or idle land held for appreciation makes money **on its own** (rent check or rising market value). Because it behaves like a financial investment, PAS 40 lets you measure it at **fair value** every year and put market swings straight into profit or loss.

```mermaid
flowchart TD
    A["Land, building, or part of a building<br/>(owned or lessee ROU asset)"] --> B{"Held for sale in<br/>ordinary course of business?"}
    B -- Yes --> C["Inventory (PAS 2)"]
    B -- No --> D{"Used in production,<br/>supply, or admin?"}
    D -- Yes --> E["Owner-Occupied Property (PAS 16)"]
    D -- No --> F{"Held for rent, capital appreciation,<br/>or undetermined use?"}
    F -- Yes --> G["Investment Property (PAS 40)"]
    F -- No --> H["Evaluate other standards<br/>(e.g., PFRS 5 if held for sale)"]
```

---

## 3. Investment Property vs. Owner-Occupied Property & Inventory

| Feature | Investment Property (PAS 40) | Owner-Occupied Property (PAS 16) | Inventory (PAS 2) |
|---|---|---|---|
| **Primary purpose** | Earn rentals and/or capital appreciation | Production, supply of goods/services, or admin | Sale in the ordinary course of business |
| **Cash flow generation** | **Independently** of other entity assets | **In conjunction** with other entity assets | Through ordinary sales cycle |
| **Asset types covered** | **Only** land, building, part of building (or related ROU asset) | Land, buildings, **plus** machinery, equipment, vehicles, etc. | Any asset held for ordinary-course sale (incl. developer lots) |
| **Measurement options** | Cost model **or** Fair value model (P/L) | Cost model **or** Revaluation model (OCI) | Lower of cost and NRV |

### Classic Classification Examples

| Treated as **Investment Property (PAS 40)** | **NOT** Investment Property (Standard) |
|---|---|
| Land held for long-term capital appreciation | Land/building held for short-term sale in ordinary business (PAS 2) |
| Land held for a **currently undetermined future use** (presumed capital appreciation) | Property being constructed/developed on behalf of third parties (PFRS 15) |
| Owned building (or ROU building) leased out under **operating lease(s)** | Owner-occupied property, incl. property held for *future* owner use or future development as OOP (PAS 16) |
| Vacant building held to be leased out under operating lease(s) | Property occupied by **employees**, whether or not employees pay market rent (PAS 16) |
| Property being constructed or developed for **future use as IP** | Owner-occupied property awaiting disposal (PAS 16 / PFRS 5) |
|  | Property leased to another entity under a **finance lease** (lessor derecognizes asset; recognizes Lease Receivable under PFRS 16) |

---

## 4. Special Classification Issues

### A. Dual-Use Property (Partly IP, Partly OOP)

- **Can portions be sold or leased out separately (under a finance lease)?**  
  Account for each portion **separately**: the rented/held portion is IP (PAS 40); the used portion is OOP (PAS 16).
- **Cannot be sold or leased out separately?**  
  The whole property is **IP only if the owner-occupied portion is insignificant**. Otherwise, the whole property is **OOP (PAS 16)**.

### B. Ancillary Services

- **Insignificant services** (e.g., ordinary office building security, janitorial, and maintenance) → **IP (PAS 40)**.
- **Significant services** (e.g., a hotel providing housekeeping, dining, concierge, and room service, where customers mainly buy the hospitality experience) → **OOP (PAS 16)**.

### C. Intra-Group (Intercompany) Rentals

- **Parent/Subsidiary separate financial statements** (the legal owner's books) → **IP (PAS 40)** because the owner earns rental income from another legal entity.
- **Consolidated financial statements** (the economic group as a whole) → **OOP (PAS 16)** because the group occupies the building itself.

> [!LAYMAN]
> **Group-level check:** Imagine a holding company renting a floor to its own wholly owned subsidiary. On the landlord subsidiary's stand-alone books, it's a landlord earning rent (IP). When the group combines everyone's books into one set of consolidated statements, it's just the left hand paying the right hand — the group is occupying its own building (OOP).

---

## 5. Recognition Criteria

An owned investment property is recognized as an asset **only when both** criteria are met:
1. **Probable** that future economic benefits associated with the property will flow to the entity.
2. Its **cost can be measured reliably**.

For an IP held by a lessee as an **ROU asset**, initial recognition follows **PFRS 16 (*Leases*)**.

---

## 6. Initial Measurement

An owned investment property is initially measured at **cost**, which equals purchase price **plus** directly attributable expenditures (e.g., legal fees, property transfer taxes, broker/transaction costs).

**Excluded from cost (expensed immediately):**
- Start-up costs (unless strictly necessary to bring the property to its intended operating condition)
- Initial operating losses before planned occupancy is reached
- Abnormal waste of material, labor, or other resources during construction/development

### Cost by Mode of Acquisition

| Mode of Acquisition | Initial Cost Rule |
|---|---|
| **Cash basis** | Invoice price + directly attributable costs |
| **On account (with cash discount)** | Invoice price **less** cash discount (whether taken or not, under net method) |
| **Deferred settlement** | **Cash price equivalent** (total payments minus cash price equivalent = interest expense over credit period) |
| **Self-constructed** | Direct materials + direct labor + overhead + eligible borrowing costs (PAS 23) |
| **Lessee ROU asset (PFRS 16)** | **At cost:** Initial lease liability + payments at/before commencement − lease incentives received + lessee initial direct costs + PV of dismantling/restoration obligation |
| **Exchange — WITH commercial substance** | 1st: FV of asset given ± cash paid/received<br/>2nd: FV of asset received (if more clearly evident)<br/>3rd: Carrying amount of asset given ± cash paid/received |
| **Exchange — WITHOUT commercial substance** | Carrying amount of asset given ± cash paid/received (no gain/loss recognized) |

> [!TIP]
> **Watch out for outdated PAS 17 wording:** Older reviewers state that a property held under a lease is initially measured at the *lower of fair value and present value of minimum lease payments*. Under **PFRS 16** (full PFRS), lessees measure the **ROU asset at cost** (formula above). The *lower-of-FV-and-PV* formula now applies only to **PFRS for SMEs (Section 20.9)**.

---

## 7. Subsequent Measurement: Cost Model vs. Fair Value Model

After initial recognition, an entity chooses **one policy** — **Cost Model** or **Fair Value Model** — and generally applies it to **all** of its investment properties.

| Feature | Cost Model | Fair Value Model |
|---|---|---|
| **Carrying amount** | Cost − Accum. Depreciation − Accum. Impairment Losses (PAS 16 / PAS 36) | **Fair value** at the end of each reporting period (PFRS 13) |
| **Depreciation** | **Yes** (depreciate building over useful life; land is not depreciated) | **No** depreciation |
| **Impairment** | Tested under PAS 36 | Reflected automatically in fair value changes |
| **Periodic changes** | Depreciation & impairment → **Profit or Loss** | FV gain or loss → **Profit or Loss** (never OCI) |
| **Fair value disclosure?** | **Yes** — must still disclose FV in the notes (unless unmeasurable) | Recognized directly on the balance sheet |

### Exceptional Case: Inability to Measure Fair Value Reliably

PAS 40 creates a **rebuttable presumption** that an entity can reliably determine fair value on a continuing basis. In **rare, exceptional cases** where market transactions are infrequent and reliable alternative valuations are unavailable at initial acquisition (or upon transfer into IP):
- Measure that **specific property** under the **cost model** until disposal.
- Assume its **residual value is zero** (only for this exceptional case).
- Continue measuring **all other** investment properties at **fair value**.

> [!TIP]
> **PFRS 16 alignment on leased IP:** Under full PFRS, if an entity elects the **fair value model** for its investment property, it applies fair value to **all** IP including lessee ROU assets meeting the IP definition. If it elects the **cost model**, it measures ROU assets at cost under PFRS 16 (less accumulated depreciation and impairment).

---

## 8. Change in Accounting Policy

A voluntary switch between subsequent measurement models is governed by **PAS 8 (*Accounting Policies, Changes in Accounting Estimates and Errors*)**:
- **Cost → Fair Value:** Permitted **only if** the change provides reliable and more relevant financial information. Because it is a **voluntary change in accounting policy**, it is applied **retrospectively** (adjusting comparative periods and opening retained earnings), unless retrospective application is impracticable.
- **Fair Value → Cost:** **Effectively prohibited** — PAS 40 states it is highly unlikely that moving from fair value back to cost would yield a more relevant presentation.

---

## 9. Transfers (Change in Use)

Transfers to or from IP happen **only when there is an actual change in use**, supported by evidence (management intent alone is **not** enough). Common non-exhaustive triggers:
1. **IP → OOP:** Commencement of owner-occupation (or development for owner-occupation).
2. **IP → Inventory:** Commencement of development with a view to sale in the ordinary course of business.
3. **OOP → IP:** End of owner-occupation.
4. **Inventory → IP:** Inception of an operating lease to another party.

```mermaid
flowchart TD
    T["Change in Use<br/>(Transfer)"] --> M{"Entity's IP Model"}
    M -- "Cost Model" --> CM["Transfer at CARRYING AMOUNT<br/>No gain/loss; no change in cost/accum. dep."]
    M -- "Fair Value Model" --> FM{"Direction of Transfer"}
    FM -- "IP → OOP or Inventory" --> OUT["New deemed cost = FV at transfer date<br/>Difference (FV vs CA) → Profit or Loss"]
    FM -- "Inventory → IP" --> IN1["New CA = FV at transfer date<br/>Difference (FV vs CA) → Profit or Loss"]
    FM -- "OOP → IP" --> IN2["Apply PAS 16 revaluation up to transfer date"]
    IN2 --> UP["If FV > CA:<br/>1st reverse prior Impairment Loss (P/L)<br/>Excess → Revaluation Surplus (OCI)"]
    IN2 --> DN["If FV < CA:<br/>1st reduce existing Revaluation Surplus (OCI)<br/>Excess → Impairment Loss (P/L)"]
```

> [!LAYMAN]
> **Why does OOP → IP go through OCI, while Inventory → IP goes through P/L?**  
> While the building was OOP, you were following PAS 16 (where upward revaluations hit **Revaluation Surplus / OCI**). So on the exact day it switches to IP, you close out its PAS 16 life using PAS 16 rules. While the building was Inventory, it had no Revaluation Surplus — it lived in PAS 2 — so stepping up to fair value flows directly through **P/L**.

---

## 10. Derecognition & Disposals

Derecognize an investment property upon **disposal** or when it is **permanently withdrawn from use** and no future economic benefits are expected.

$$\text{Gain or Loss on Disposal} = \text{Net Disposal Proceeds} - \text{Carrying Amount at Disposal Date}$$

- Recognized in **Profit or Loss** (never as revenue, unless sold as inventory).
- **Compensation from third parties** (e.g., insurance proceeds for damaged/lost IP) is recognized in P/L when it becomes **receivable** (separately from impairment/write-off).

---

## 11. Presentation & Disclosure (incl. PFRS 18)

### Statement of Financial Position
- Presented as a separate line item under **Non-Current Assets** (`Investment Property`), distinct from PPE and Inventories.

### Statement of Profit or Loss (PFRS 18 — eff. Jan 1, 2027)
- **Property/rental as main business activity:** Rental income, direct operating expenses, depreciation, and FV gains/losses → **Operating category**.
- **Non-property entity:** Rental income, direct operating expenses, and FV gains/losses → **Investing category**.

### Key Disclosures
- **General:** Model chosen (cost vs. FV); classification criteria when difficult; extent of valuation by an independent qualified valuer; P/L amounts for rental income, direct operating expenses (split between rent-generating and non-rent-generating), and cumulative FV change on transfers from cost-model pool to FV-model pool; restrictions on realizability/remittance; contractual obligations to buy/construct/repair IP.
- **Fair Value Model (additional):** Beginning-to-ending reconciliation of carrying amount; valuation method and use of independent valuer; net FV gain/loss; adjustments made to avoid double-counting separately recognized assets/liabilities (e.g., lifts, air-conditioning, accrued/prepaid operating lease income).
- **Cost Model (additional):** Depreciation method, useful life/rate; gross cost and accumulated depreciation reconciliation; **fair value** of the IP (or explanation if reliably unmeasurable).

---

## 12. Full PFRS vs. PFRS for SMEs (3rd Edition, 2027)

| Area | Full PFRS (PAS 40) | PFRS for SMEs 3rd Ed. (Section 16, eff. Jan 1, 2027) |
|---|---|---|
| **Measurement rule** | Accounting policy choice: **Cost** OR **Fair Value** for all IP | **Fair value through P/L** if measurable reliably without undue cost or effort; otherwise cost model |
| **Intra-group rentals** | IP in separate books; OOP in consolidated books | **New para. 16.4A:** Option to measure intra-group rented IP at **cost** instead of FVTPL |
| **Fair value guidance** | PFRS 13 | New **Section 12 (*Fair Value Measurement*)** |
| **Leased IP (lessee)** | Single ROU model at cost (PFRS 16) | Dual finance/operating lease model retained (Section 20) |
| **Cost → FV switch** | Voluntary change in policy (retrospective under PAS 8) | Driven by reliable FV availability (change in circumstance) |

---

## 13. Worked Examples & Journal Entries

### Example 1: Acquisition + Subsequent Measurement (Cost vs. Fair Value)

On January 1, 2026, **Apex Corp.** buys a commercial building to rent out under operating leases:
- Purchase price: **₱10,000,000** (Land ₱3,000,000; Building ₱7,000,000)
- Legal & transfer taxes: **₱500,000** (allocated 30% land / 70% building → ₱150,000 / ₱350,000)
- Initial operating losses before tenants move in: **₱120,000**
- Building useful life: **20 years**, zero residual value (straight-line)
- Dec 31, 2026 fair value: Land **₱3,400,000**; Building **₱7,500,000** (Total **₱10,900,000**)

**Initial Cost (Jan 1, 2026):**
- Land = `₱3,000,000 + ₱150,000 = ₱3,150,000`
- Building = `₱7,000,000 + ₱350,000 = ₱7,350,000`
- Total IP Cost = **₱10,500,000** *(₱120,000 initial operating loss is expensed immediately)*

```text
Jan 1, 2026 (Initial Acquisition)
Dr. Investment Property – Land              3,150,000
Dr. Investment Property – Building          7,350,000
Dr. Operating Loss / Pre-occupancy Expense    120,000
    Cr. Cash                                            10,620,000
```

| Item (Dec 31, 2026) | Cost Model | Fair Value Model |
|---|---|---|
| Depreciation expense | `₱7,350,000 / 20` = **₱367,500** | **₱0** |
| FV Gain (P/L) | **₱0** | `₱10,900,000 − ₱10,500,000` = **₱400,000** |
| Ending Carrying Amount | `₱10,500,000 − ₱367,500` = **₱10,132,500** | **₱10,900,000** |

```text
Dec 31, 2026 — Cost Model:
Dr. Depreciation Expense – IP                 367,500
    Cr. Accumulated Depreciation – IP                     367,500

Dec 31, 2026 — Fair Value Model:
Dr. Investment Property – Land                250,000
Dr. Investment Property – Building            150,000
    Cr. Gain on Change in Fair Value – IP                 400,000
```

*(Under PFRS 18 in 2027, Apex puts the ₱367,500 depreciation or ₱400,000 FV gain in **Operating** if Apex is a property investment company, or **Investing** if property rental is incidental.)*

---

### Example 2: Transfer from OOP to IP (Fair Value Model)

On June 30, 2026, **Metro Co.** vacates its office building and leases it to a third party under an operating lease.
- Original Cost (building): **₱8,000,000**
- Accumulated Depreciation on June 30, 2026: **₱2,400,000**
- Carrying Amount on June 30, 2026: **₱5,600,000**
- Fair Value on June 30, 2026: **₱6,500,000**
- *(Prior impairment loss of ₱300,000 had been recognized in 2024; remaining revaluation effect if never impaired would have allowed full ₱300,000 reversal.)*

**Step-by-step computation:**
- Total excess of FV over CA = `₱6,500,000 − ₱5,600,000 = ₱900,000`
- First reverse prior impairment loss (P/L): **₱300,000** *(capped at depreciated historical cost limit under PAS 36)*
- Excess to **Revaluation Surplus (OCI)**: `₱900,000 − ₱300,000 = ₱600,000`

```text
June 30, 2026 (Transfer OOP → IP under Fair Value Model)
Dr. Investment Property                     6,500,000
Dr. Accumulated Depreciation – Building     2,400,000
    Cr. Building (PPE)                                   8,000,000
    Cr. Gain on Impairment Reversal (P/L)                  300,000
    Cr. Revaluation Surplus (OCI)                          600,000
```

---

### Example 3: Transfer from Inventory to IP (Fair Value Model)

A real estate developer holds a finished condo unit as **Inventory** (carrying amount **₱4,200,000**). On October 1, 2026, it signs a 3-year operating lease with a tenant. Fair value on Oct 1, 2026 is **₱4,900,000**.

```text
Oct 1, 2026 (Transfer Inventory → IP under Fair Value Model)
Dr. Investment Property                     4,900,000
    Cr. Inventory                                        4,200,000
    Cr. Gain on Transfer to IP (P/L)                       700,000
```

---

## 14. CPALE Exam Traps & Memory Hooks

- **Trap 1 — Employee-occupied building:** Even if employees pay *full market rent*, it is **OOP (PAS 16)**, never IP!
- **Trap 2 — Land with undetermined use:** Exam tricks you into putting it under "Other Non-Current Assets" or PPE. Under PAS 40, **undetermined use = capital appreciation = IP**!
- **Trap 3 — Cost model still requires FV disclosure:** Candidates forget that choosing the cost model doesn't excuse you from disclosing fair value in the notes.
- **Trap 4 — Transfer OOP → IP with Revaluation Surplus:** Do **not** credit P/L for the whole upward difference — reverse prior impairment first (P/L), then push excess to **OCI (Revaluation Surplus)**.
- **Trap 5 — Change in policy vs. change in use:** Switching Cost → FV is a **PAS 8 retrospective** policy change; transferring OOP → IP is a **change in use** accounted for on the **transfer date** (no retrospective restatement!).
- **Memory Hook — "I-P-U-R":** **I**ndependent cash flows, **P**art of land/building, **U**ndetermined land use, **R**ent or appreciation.

---

## 15. One-Page Summary

- **What qualifies:** Land, building, part of building, or lessee ROU asset held for **rent**, **capital appreciation**, or **both** (plus undetermined land use & vacant buildings held for lease).
- **What never qualifies:** Inventory (PAS 2), OOP incl. employee housing (PAS 16), hotel/significant services (PAS 16), third-party construction (PFRS 15), lessor finance-lease assets (PFRS 16).
- **Initial measurement:** Cost + directly attributable costs (exclude start-up costs, initial operating losses, abnormal waste). Lessee ROU asset = **cost under PFRS 16**.
- **Subsequent measurement:** **Cost model** (dep. + impairment) **OR** **Fair value model** (no dep.; FV Δ → P/L). Cost → FV is voluntary retrospective policy change (PAS 8).
- **Transfers (actual change in use):**
  - Under Cost Model: transfer at **CA** (no gain/loss).
  - Under FV Model: `IP → OOP/Inv` (**P/L**); `Inv → IP` (**P/L**); `OOP → IP` (reverse prior impairment **P/L**, excess **OCI**).
- **2027 Updates:** **PFRS 18** splits IP P/L items between **Operating** (main business activity) and **Investing** (incidental). **PFRS for SMEs 3rd Ed.** adds **Sec. 16.4A** cost option for intra-group rentals.

---

## Appendix: Index of Errors, Outdated & Missing Items

| # | Area | Issue in Original Lecture Material | Fix / Update Applied |
|---|---|---|---|
| 1 | Definition & OOP Table | Used outdated PAS 17 wording ("held by lessee under a **finance lease**") | Updated to **PFRS 16 right-of-use (ROU) asset** wording; noted SMEs Sec. 20 retains dual model |
| 2 | Scope Note | Stated "ONLY land and/or building" without mentioning part of a building or ROU asset | Clarified **land, building, part of a building, or related ROU asset** |
| 3 | Initial Measurement Table | Listed "Properties Held under Finance Lease" at **lower of FV and PV of MLP** (outdated PAS 17) | Replaced with **PFRS 16 ROU asset at cost** formula; noted lower-of-FV-and-PV applies to PFRS for SMEs Sec. 20.9 |
| 4 | Subsequent Measurement | Section cut off after heading — missing Cost Model vs. Fair Value Model comparison | Added full comparison table covering depreciation, impairment, P/L impact, and disclosures |
| 5 | Operating Lease Lessee Note | Stated lessee operating lease IP **must** use Fair Value Model only (outdated PAS 17) | Clarified PFRS 16 alignment (policy choice applies across all IP including ROU assets) |
| 6 | Change in Accounting Policy | Stated Cost → FV change is **prospective** and recognized in **profit or loss** (**incorrect**) | Corrected under **PAS 8**: voluntary change in accounting policy is applied **retrospectively** (adjusting opening retained earnings), unless impracticable |
| 7 | Transfers | Missing disposal/derecognition rules and 2016 non-exhaustive transfer-evidence clarification | Added full Derecognition section + clarified non-exhaustive change-in-use triggers |
| 8 | 2027 Standards | Missing PFRS 18 and PFRS for SMEs 3rd Edition updates | Added dedicated **2026–2027 Standard Updates** callouts, PFRS 18 P/L mapping, and **Sec. 16.4A** SME comparison table |
| 9 | Practice & Visuals | No worked numerical examples or journal entries; static outline graphic | Added 3 worked `₱` examples with full JEs, Mermaid flowcharts, exam traps, and One-Page Summary |
