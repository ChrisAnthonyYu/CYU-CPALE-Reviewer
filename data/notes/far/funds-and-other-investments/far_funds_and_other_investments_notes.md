# Funds and Other Investments

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 27  
> **Applicable Standards:** No single standalone PFRS; governed by **PFRS 9** (*Financial Instruments* — underlying fund assets), **PAS 1 / PFRS 18** (*Presentation & Classification*, PFRS 18 effective January 1, 2027), and **Philippine Practice / Conceptual Framework** (Cash Surrender Value)  
> **Edition:** Updated as of December 2026 *(with January 1, 2027 PFRS 18 classification alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update & Scope Note](#1-20262027-standards-update--scope-note)
2. [Topic Overview Flowchart](#2-topic-overview-flowchart)
3. [Cash Surrender Value (CSV)](#3-cash-surrender-value-csv)
4. [Bond Sinking Fund](#4-bond-sinking-fund)
5. [Time Value of Money (TVM) Formulas for Sinking Fund Contributions](#5-time-value-of-money-tvm-formulas-for-sinking-fund-contributions)
6. [Other Long-Term Funds](#6-other-long-term-funds)
7. [Worked Examples (₱)](#7-worked-examples-)
8. [CPALE Exam Traps, Tricks & Memory Hooks](#8-cpale-exam-traps-tricks--memory-hooks)
9. [One-Page Summary](#9-one-page-summary)
10. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update & Scope Note

> [!IMPORTANT]
> **Standards Interaction (Through 2027)**  
> While there is **no single PFRS** titled *"Funds and Other Investments,"* these items are **not** outside PFRS!
> - **PFRS 9 (*Financial Instruments*):** Applies to the underlying cash, bonds, equity securities, and deposits held inside a **Bond Sinking Fund** or **Other Long-Term Funds** (classification at Amortized Cost, FVOCI, or FVPL; Expected Credit Loss impairment).
> - **PAS 1 → PFRS 18 (effective January 1, 2027):** Governs Statement of Financial Position classification (current vs. non-current based on the **related liability**). Under **PFRS 18**, investment income earned on a bond sinking fund or other non-operating long-term fund is classified in the **Investing category** of the Statement of Profit or Loss (outside Operating Profit).
> - **PFRS for SMEs Third Edition (effective January 1, 2027):** Follows the same balance-sheet classification principle based on the maturity of the related obligation.

---

## 2. Topic Overview Flowchart

```mermaid
flowchart TD
    A["Funds & Other Investments"] --> B["Cash Surrender Value (CSV)"]
    A --> C["Bond Sinking Fund"]
    A --> D["Other Long-Term Funds"]
    B --> B1["Whole Life Insurance ONLY<br/>Entity = Beneficiary"]
    B --> B2["Always Non-Current Asset<br/>(Other Long-Term Investment)"]
    C --> C1["Entity-Administered<br/>(Record every transaction)"]
    C --> C2["Trustee-Administered<br/>(Record contributions, income & settlement)"]
    C --> C3["Classification follows<br/>Bonds Payable maturity"]
    D --> D1["Preference Share Redemption Fund"]
    D --> D2["Asset Replacement / Expansion Fund"]
    D --> D3["Contingency Fund"]
```

---

## 3. Cash Surrender Value (CSV)

### What is Cash Surrender Value?
**Cash Surrender Value (CSV)** is the amount of cash an entity will receive from an insurance company if a **whole life insurance policy** insuring a key officer/employee is **canceled before the insured's death**. Part of the annual premiums builds up a savings component inside the policy.

> [!LAYMAN]
> **Think of Whole Life Insurance vs. Term Insurance like Renting vs. Rent-to-Own:**  
> - **Term Insurance** = Renting an apartment. If you move out (cancel the policy), you get **₱0 back**. Therefore, **no CSV** exists!  
> - **Whole Life Insurance** = Rent-to-own with a built-in piggy bank. Every year you pay premiums, a small slice goes into the piggy bank. If you cancel early, you smash the piggy bank and take home that cash — **that piggy bank is the Cash Surrender Value!**

### Strict Recognition Criteria (ALL Must Be Met)
1. **Whole life insurance policy only** — NOT term insurance.
2. **Entity is the designated beneficiary** — If the employee's family/estate (or anyone other than the entity) is the beneficiary, the entity gets **nothing** when the employee dies or the policy is canceled → **NO CSV is recognized** (100% of premiums are employee benefit / insurance expense).

### Accounting for CSV — Lifecycle & Journal Entries

| Stage | Accounting Rule | Journal Entry |
|---|---|---|
| **Annual Premium Payment** (before CSV vests, e.g., Years 1–2) | Entire premium is expensed (if paid annually) | Dr. Life Insurance Expense<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Cash |
| **Initial Recognition of CSV** *(typically end of Year 3)* | The first CSV balance is **attributed across the holding period** (prior years vs. current year). *(Note: It is NOT amortized like an expense — the prior-year share adjusts Retained Earnings, and the current-year share reduces current Life Insurance Expense.)* | Dr. Cash Surrender Value<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Life Insurance Expense *(current year share)*<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Retained Earnings *(prior years' share)* |
| **Subsequent Increase in CSV** | Annual increase stated in the policy **increases CSV** and **reduces** Life Insurance Expense | Dr. Cash Surrender Value<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Life Insurance Expense |
| **Cash Dividend from Insurer** | Not investment income! **Reduces** Life Insurance Expense (it is treated as a partial refund of overpaid premium) | Dr. Cash<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Life Insurance Expense |
| **Death of Insured Employee** | **Step 1:** Update CSV (and amortize unexpired premium) up to the **date of death**.<br>**Step 2:** Record insurance proceeds receivable & compute **Gain on Life Insurance Settlement**. | Dr. Cash / Insurance Receivable *(face amount)*<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Cash Surrender Value *(updated balance)*<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Prepaid / Unexpired Insurance *(if any)*<br>&nbsp;&nbsp;&nbsp;&nbsp;Cr. Gain on Life Insurance Settlement |

### Formula: Gain on Life Insurance Settlement

$$\text{Gain on Life Insurance Settlement} = \text{Face Proceeds Receivable} - \left(\text{Updated CSV at Death} + \text{Unexpired Premium}\right)$$

- **Why deduct Unexpired Premium?** If the company paid an annual premium on Jan 1 and the employee died on July 1, half a year's premium (`July 1 – Dec 31`) is still sitting in Prepaid Insurance (or must be removed from Life Insurance Expense). Once the employee dies, the policy terminates — that unexpired portion has no remaining coverage value and must be derecognized against the settlement!

### Statement of Financial Position Classification
- **Cash Surrender Value** is **always** presented as a **non-current asset** (*Other Long-Term Investments / Other Non-Current Assets*) because the entity intends to hold the policy long term as key-person protection, **not** to surrender it within 12 months.

---

## 4. Bond Sinking Fund

A **Bond Sinking Fund** is a segregated pool of cash and/or investments set aside specifically to **retire long-term obligations**, usually **bonds payable** upon maturity.

- **Mandatory:** Required by a bond indenture / debt covenant (e.g., to reassure bondholders the cash will be there at maturity).
- **Voluntary:** Created at management's discretion for disciplined cash management.

### Entity-Administered vs. Trustee-Administered

| Feature | Administered by the **Entity** | Administered by a **Trustee** |
|---|---|---|
| **Who makes investment decisions?** | The **Entity** (management) | The **Trustee** (e.g., a bank trust department) |
| **Recording frequency** | **Every individual transaction** (purchases, sales, interest, dividends, expenses) requires a journal entry | Entity records **only**: (1) periodic contributions, (2) net increase/decrease per trustee statement, and (3) final bond settlement |
| **Recognition of interest / investment income** | **When earned** (accrual basis) | **Upon receipt of Statement of Fund Balance** from the trustee |
| **Retained Earnings Appropriation** | Often appropriated equal to fund increases (to restrict dividends — **not** mandatory unless required by contract) | Same — depends on bond indenture/board resolution |

> [!TIP]
> **Formula: Work-Back Investment Income (Trustee-Administered Fund)**  
> Start from the standard T-account roll-forward:
> $$\text{Ending Fund Balance} = \text{Beginning Balance} + \text{Contributions} + \text{Investment Income} - \text{Expenses Paid}$$
> Rearranging to solve for **Investment Income**:
> $$\text{Investment Income} = \text{Ending Balance} - \text{Beginning Balance} + \text{Expenses Paid} - \text{Contributions}$$
> - **Why ADD Expenses Paid?** Expenses (e.g., trustee fees) *reduced* the ending balance. Adding them back reveals the true gross investment income earned before fees!
> - **Why SUBTRACT Contributions?** Contributions came from the company's own pocket, *not* from investment earnings.

### Classification in the Statement of Financial Position
**Rule:** A Bond Sinking Fund's classification **mirrors the maturity of the related Bonds Payable**:
- Bonds Payable is **non-current** (maturing > 12 months from reporting date) → Sinking Fund is **Non-Current Asset** (*Long-Term Investment*).
- Bonds Payable is **currently maturing** (≤ 12 months from reporting date) → Sinking Fund is **Current Asset** (note: even if funded by cash/investments, it is **NOT** Cash & Cash Equivalents — it is restricted for debt settlement!).

---

## 5. Time Value of Money (TVM) Formulas for Sinking Fund Contributions

To determine how much to deposit so the fund hits a target bond maturity amount $FV$:

| Deposit Pattern | Timing of Each Deposit | TVM Factor to Use | Formula |
|---|---|---|---|
| **Single lump-sum deposit** today | One-time deposit at $t = 0$ | **Future Value of 1** $(1+i)^n$ | $\text{Deposit} = \dfrac{FV}{(1+i)^n}$ |
| **Equal annual deposit — End of period** | First deposit at $t = 1$ (*ordinary annuity*) | **Future Value of Ordinary Annuity of 1** | $\text{Annual Deposit} = \dfrac{FV}{\dfrac{(1+i)^n - 1}{i}}$ |
| **Equal annual deposit — Beginning of period** | First deposit **today** at $t = 0$ (*annuity due / in advance*) | **Future Value of Annuity Due of 1** | $\text{Annual Deposit} = \dfrac{FV}{\dfrac{(1+i)^n - 1}{i} \times (1+i)}$ |

> [!TIP]
> **Why divide by $(1+i)$ for an Annuity Due?** Because depositing on **Day 1** gives every single contribution **one extra year of compound interest**! More interest earned = **smaller** required annual deposit.

---

## 6. Other Long-Term Funds

| Fund Type | Purpose | Typical Classification |
|---|---|---|
| **Preference Share Redemption Fund** | Retire redeemable/callable preference shares | Non-current asset (unless redemption is within 12 months) |
| **Asset Replacement / Expansion Fund** | Construct or purchase new plant, buildings, or equipment | **Always Non-Current Asset** (destined to become a non-current asset — PPE!) |
| **Contingency Fund** | Cover unforeseen losses or emergencies | Non-current asset (unless earmarked for a known current obligation) |

> **General Accounting Rule:**  
> - **Establish fund:** Dr. [Specific Fund Account] / Cr. Cash  
> - **Income earned by fund:** Dr. [Specific Fund Account] / Cr. Investment Income *(Investing category under PFRS 18)*  
> - **Expenses/fees paid from fund:** Dr. Fund Expense / Cr. [Specific Fund Account] *(or net against fund income depending on trustee reporting)*

---

## 7. Worked Examples (₱)

### Example 1: Cash Surrender Value — Initial Recognition, Dividend & Mid-Year Death
**Facts:** Cebu Holdings Corp. purchased a `₱2,000,000` whole life insurance policy on its CEO on **January 1, 2024** (Cebu Holdings is the beneficiary). Annual premium is `₱60,000` payable every **January 1**. Cash surrender value (CSV) vests at the end of Year 3:
- Dec 31, 2026 (end of Year 3): `₱90,000`
- Dec 31, 2027 (end of Year 4): `₱118,000`
- On July 1, 2027, Cebu Holdings receives a `₱4,000` cash dividend from the insurer.
- On **October 1, 2027**, the CEO unexpectedly passes away. Policy is settled on Nov 1, 2027 for `₱2,000,000`.

**Step-by-Step Solution:**
1. **Dec 31, 2026 (Initial recognition of CSV — allocated over 3 years):**
   - Current year share (2026): `₱90,000 × 1/3 = ₱30,000`
   - Prior years' share (2024 & 2025): `₱90,000 × 2/3 = ₱60,000`
   ```text
   Dr. Cash Surrender Value                    90,000
       Cr. Life Insurance Expense                           30,000
       Cr. Retained Earnings                                60,000
   ```
   *(Net 2026 Life Insurance Expense = `₱60,000 − ₱30,000 = ₱30,000`.)*

2. **Jan 1, 2027 (Annual premium payment):**
   ```text
   Dr. Life Insurance Expense                  60,000
       Cr. Cash                                             60,000
   ```

3. **July 1, 2027 (Cash dividend):**
   ```text
   Dr. Cash                                     4,000
       Cr. Life Insurance Expense                            4,000
   ```

4. **October 1, 2027 (Update CSV up to date of death — 9 months out of 12):**
   - Full-year 2027 CSV increase: `₱118,000 − ₱90,000 = ₱28,000`
   - 9-month share (Jan 1 – Oct 1): `₱28,000 × 9/12 = ₱21,000`
   - Updated CSV = `₱90,000 + ₱21,000 = ₱111,000`
   ```text
   Dr. Cash Surrender Value                    21,000
       Cr. Life Insurance Expense                           21,000
   ```

5. **October 1, 2027 (Unexpired premium — 3 months, Oct 1 – Dec 31):**
   - Unexpired premium = `₱60,000 × 3/12 = ₱15,000`
   - Gain on settlement = `₱2,000,000 − (₱111,000 + ₱15,000) = ₱1,874,000`
   ```text
   Dr. Life Insurance Claim Receivable      2,000,000
       Cr. Cash Surrender Value                            111,000
       Cr. Life Insurance Expense (unexpired)               15,000
       Cr. Gain on Life Insurance Settlement             1,874,000
   ```
   *(Check total 2027 Life Insurance Expense: `₱60,000 − ₱4,000 − ₱21,000 − ₱15,000 = ₱20,000` net expense for 9 months.)*

### Example 2: Trustee-Administered Bond Sinking Fund — Income Work-Back
**Facts:** Davao Power Corp. maintains a trustee-administered bond sinking fund for bonds maturing in 2030. During 2027:
- Sinking fund balance, Jan 1, 2027: `₱1,500,000`
- Annual contribution made by Davao Power: `₱400,000`
- Trustee management fees paid from the fund: `₱15,000`
- Sinking fund balance per trustee statement, Dec 31, 2027: `₱2,010,000`

**Solution:**
$$\text{Investment Income} = ₱2,010,000 - ₱1,500,000 + ₱15,000 - ₱400,000 = ₱125,000$$

**Journal Entries (2027):**
```text
(1) Annual contribution:
Dr. Bond Sinking Fund                      400,000
    Cr. Cash                                           400,000

(2) Upon receipt of trustee statement:
Dr. Bond Sinking Fund                      110,000   (₱125,000 income − ₱15,000 fees)
Dr. Trustee Fee Expense                     15,000
    Cr. Investment Income (Investing)                  125,000
```
*(Check Ending Fund Balance: `₱1,500,000 + ₱400,000 + ₱110,000 = ₱2,010,000`.)*  
**Classification:** Since bonds mature in 2030 (> 12 months), Bond Sinking Fund (`₱2,010,000`) is a **Non-Current Asset** on the Dec 31, 2027 Statement of Financial Position.

### Example 3: Required Annual Deposit (Ordinary Annuity vs. Annuity Due)
**Facts:** Iloilo Shipping Inc. wants to accumulate `₱5,000,000` in 4 years at an effective annual interest rate of `8%`.
- FV of ordinary annuity factor (`4 periods, 8%`): `(1.08^4 − 1) / 0.08 = 4.5061`
- FV of annuity due factor (`4 periods, 8%`): `4.5061 × 1.08 = 4.8666`

**Results:**
- **End-of-year deposits (ordinary annuity):** `₱5,000,000 / 4.5061 = ₱1,109,607` per year
- **Beginning-of-year deposits (annuity due):** `₱5,000,000 / 4.8666 = ₱1,027,411` per year *(lower because each deposit earns 1 extra year of interest!)*

---

## 8. CPALE Exam Traps, Tricks & Memory Hooks

1. **Trap — Treating Cash Dividend on Life Insurance as Dividend Income:** **WRONG!** Cash dividends from an insurance policy are treated as a **reduction of Life Insurance Expense**, NOT Investment/Dividend Income.
2. **Trap — Recognizing CSV on Term Insurance or Employee-Beneficiary Policy:** If the policy is **term insurance** OR the **employee's family** is the beneficiary, **CSV = ₱0**!
3. **Trap — Forgetting Unexpired Premium on Mid-Year Death:** Always prorate **both** the CSV increase **and** the prepaid/unexpired premium to the **exact date of death**!
4. **Trap — Sinking Fund as Cash & Cash Equivalents:** Even if a sinking fund is 100% cash held in a bank account and the bonds mature in 6 months, it is **NOT** Cash & Cash Equivalents — it is a **Current Asset (Current Bond Sinking Fund)** because it is **restricted** for settling bonds payable.
5. **Trap — "Ordinary Annuity Due":** That phrase does **NOT** exist!
   - End of period = **Ordinary Annuity**
   - Beginning of period ("today" / "in advance") = **Annuity Due**
6. **Trap — Asset Replacement Fund When Purchase Is Next Month:** Even if the company plans to spend the fund to buy a machine *next month*, the fund is **still classified as Non-Current Asset** because it is earmarked to acquire a **non-current asset** (PPE).

---

## 9. One-Page Summary

- **CSV:** Whole life insurance **only** + **Entity is beneficiary**. Always **non-current asset**. Initial CSV allocated to current-year Life Insurance Expense and prior-year Retained Earnings. Annual CSV increases and insurer cash dividends **credit Life Insurance Expense**. On death: update CSV + unexpired premium to death date; `Gain = Proceeds − (Updated CSV + Unexpired Premium)`.
- **Bond Sinking Fund:** Segregated fund to retire bonds.
  - **Entity-administered:** Record every transaction; income when earned.
  - **Trustee-administered:** Record contributions, net changes on trustee statement, and settlement. Work-back income: `End − Beg + Expenses − Contributions`.
  - **Classification:** Follows maturity of **Bonds Payable** (current if maturing ≤ 12 months; otherwise non-current).
- **TVM:** Lump sum → `FV of 1`; End of period → `FV of Ordinary Annuity`; Today/Advance → `FV of Annuity Due`.
- **Other Funds:** Preference share redemption, Asset replacement/expansion (always non-current), Contingency. Income flows to **Investing category** under PFRS 18 (Jan 1, 2027).

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Issue Found in Original Material | Correction / Enhancement Applied |
|---|---|---|
| Applicable PFRS | Stated `"APPLICABLE PFRS: NONE"` | Clarified interaction with **PFRS 9** (underlying fund financial assets), **PAS 1 / PFRS 18** (effective Jan 1, 2027 — classification & Investing category), and **PFRS for SMEs 3rd Ed.** |
| CSV Initial Recognition | Phrase `"allocated over the holding period"` sounded like amortization | Clarified that CSV is *attributed* across the vesting period (current-year share → credit Life Insurance Expense; prior years → credit Retained Earnings) |
| Bond Sinking Fund Table | Grammatical typo `"Investment Decisions is"` | Corrected to `"Who makes investment decisions?"` |
| TVM Notes | Contradictory term `"ordinary annuity due"` | Corrected to **`annuity due`** (or *annuity in advance*) vs. **`ordinary annuity`** |
| Other Long-Term Funds | Grammatical typo `"When funds are establish"` | Corrected to `"When funds are established"` |
| Entire Document | Zero worked examples (`₱`), zero journal entries for sinking funds/dividends/death settlement, zero TVM formulas, no PFRS 18 note | Added 3 full `₱` worked examples with journal entries, Mermaid topic flowchart, exact TVM formulas, layman analogies, traps, and One-Page Summary |
