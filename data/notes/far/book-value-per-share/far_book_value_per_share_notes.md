# FAR — Book Value Per Share (BVPS)

**Subject:** Financial Accounting and Reporting (FAR)  
**Topic:** Topic 41 — Book Value Per Share  
**Applicable Standard:** None (Non-PFRS financial metric; draws on equity components under PAS 32 / PFRS 18 and Philippine Corporation Law)  
**Updated as of December 2026** *(incorporating 2026–2027 FSRSC-adopted PFRS presentation updates)*

---

## Table of Contents

1. [Basic Concepts & Core Formulas](#1-basic-concepts--core-formulas)
2. [Treatment of Special Equity Items](#2-treatment-of-special-equity-items)
3. [Residual Equity Theory & Allocation Rules](#3-residual-equity-theory--allocation-rules)
4. [Types of Preference Shares & Dividend Rules](#4-types-of-preference-shares--dividend-rules)
5. [Special Scenarios (Two Preference Classes & Deficits)](#5-special-scenarios-two-preference-classes--deficits)
6. [Worked Example (₱)](#6-worked-example-)
7. [One-Page Summary](#7-one-page-summary)
8. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

> [!IMPORTANT]
> **2026–2027 Context & Standard Reference**
> - **BVPS itself is NOT mandated by any specific PFRS** (no standard requires its disclosure on the face of the financial statements).
> - **PFRS 18 (*Presentation and Disclosure in Financial Statements*, effective January 1, 2027)** replaces PAS 1 for statement presentation, but does **not** alter the underlying equity components or the residual equity computation of BVPS.
> - **Subscription Receivable nuance:** For **BVPS computation** under standard Philippine CPALE practice, subscription receivable is **not deducted** from total shareholders' equity (shares subscribed are included in outstanding shares). For **statement of financial position presentation**, however, PAS 32 / Philippine SEC rules require deducting subscription receivable as a contra-equity item unless it is collectible within 12 months.

---

## 1. Basic Concepts & Core Formulas

**Book value per share (BVPS)** is the amount that would be paid on each share (preference or ordinary) assuming the entity is liquidated and the net assets available to shareholders equal the exact amount reported as total shareholders' equity.

> [!LAYMAN]
> Imagine closing the business today, selling every asset for its exact book value, and paying off every debt. BVPS simply answers: *"How many pesos of equity are left behind each share?"*

### One Class of Shares Only

$$\text{BVPS} = \frac{\text{Total Shareholders' Equity}}{\text{Number of Outstanding Shares}}$$

### Two or More Classes of Shares

$$\text{BVPS (Preference Shares)} = \frac{\text{Preference Shareholders' Equity}}{\text{Number of Preference Outstanding Shares}}$$

$$\text{BVPS (Ordinary Shares)} = \frac{\text{Ordinary Shareholders' Equity}}{\text{Number of Ordinary Outstanding Shares}}$$

---

## 2. Treatment of Special Equity Items

| Item | Treatment in BVPS Computation |
|---|---|
| **Subscription Receivable** | **NOT deducted** from shareholders' equity for BVPS purposes (treated as if collected). |
| **Subscribed Share Capital** | **Included** in both the numerator (equity) and the denominator (outstanding shares). |
| **Treasury Shares** | **Considered retired** — already deducted from equity and **excluded** from outstanding shares in the denominator. |
| **Dividends in Arrears** | Deducted from equity only when **applicable** (cumulative preference shares; none deducted if there are no arrears). |

---

## 3. Residual Equity Theory & Allocation Rules

When there are both preference and ordinary shares, the **residual equity theory** applies: **preference shareholders** receive their priority claims first (liquidation value and applicable dividends), and **ordinary shareholders** receive the residual equity balance.

```mermaid
flowchart TD
    A["Total Shareholders' Equity (adjusted)"] --> B["Step 1: Allocate Par / Stated Value<br/>(Issued + Subscribed − Treasury)"]
    B --> C["Step 2: Excess Over Par<br/>(Share Premium + Retained Earnings + OCI/OCL)"]
    C --> D["Assign to Preference:<br/>• Liquidation Premium (if any)<br/>• Dividends in Arrears (if cumulative)<br/>• Current-year Preference Dividend"]
    D --> E{"Are Preference Shares Participating?"}
    E -->|"No"| F["All remaining Excess → Ordinary Shares"]
    E -->|"Yes"| G["Give Ordinary Basic Dividend<br/>(% rate × Ordinary Aggregate Par)"]
    G --> H["Split Remaining Balance Pro Rata<br/>by Aggregate Par Values"]
```

**Components of "Excess Over Par":**
- Share premium (Additional Paid-In Capital)
- Retained earnings (appropriated and unappropriated)
- Other comprehensive income and losses (OCI / OCL)

> [!TIP]
> **Liquidation Value Rule:** **Liquidation value** is the amount preference shareholders normally receive upon liquidation (may exceed par/stated value). If **no liquidation value** is stated, use **par or stated value**. *(Note: If a call price is given without a liquidation value, use par value — call price is for issuer redemption, not liquidation.)*

---

## 4. Types of Preference Shares & Dividend Rules

| Preference Feature | Rule for BVPS Allocation |
|---|---|
| **Non-Cumulative** | Undeclared dividends from prior years are **forfeited**. Only current-year dividends apply *(if declared or per problem assumptions)*. |
| **Cumulative** | Any undeclared dividends **accumulate** year by year until paid. Deduct all dividends in arrears plus the current year. |
| **Non-Participating** | Entitled **only** to the fixed/basic preference dividend rate. All remaining excess goes to ordinary shares. |
| **Participating** | Entitled to the fixed dividend **plus** a share in remaining excess earnings **pro rata based on aggregate par values**, *after* ordinary shares receive an amount equal to the basic preference rate applied to ordinary aggregate par value. |

---

## 5. Special Scenarios (Two Preference Classes & Deficits)

1. **Two classes of participating preference shares:** Use the **lower dividend rate** to compute the basic dividend given to ordinary shares before both preference classes and ordinary shares participate in the remaining balance.
2. **Pro rata participation basis:** Always allocate the remaining balance for participation based on **aggregate par values** (never on number of shares when par values differ).
3. **Deficit (Negative Retained Earnings / OCL):** If there is a deficit, **preference shareholders share in the deficit on a pro rata basis** with ordinary shareholders *(unless the preference shares have a specific preference as to assets upon liquidation)*.

---

## 6. Worked Example (₱)

**Given:** Mabini Corp. has the following shareholders' equity on December 31, 2026:
- 10% Preference Share Capital, ₱100 par, 10,000 shares (liquidation value ₱105/share; **cumulative & fully participating**): **₱1,000,000**
- Ordinary Share Capital, ₱50 par, 40,000 shares: **₱2,000,000**
- Share Premium: **₱400,000**
- Retained Earnings: **₱800,000**
- **Total Shareholders' Equity:** **₱4,200,000**
- Dividends are in arrears for **1 year** (2025); no dividends declared for **2026** (total **2 years** unpaid).

**Step 1 — Allocate Total Equity:**

| Line Item | Total | Preference (10,000 sh) | Ordinary (40,000 sh) |
|---|---:|---:|---:|
| Balances (Par Value) | ₱3,000,000 | ₱1,000,000 | ₱2,000,000 |
| **Excess over par** (`₱400k + ₱800k`) | **₱1,200,000** | — | — |
| Liquidation premium (`10,000 × ₱5`) | (₱50,000) | ₱50,000 | — |
| Preference dividends — 2 years (`10% × ₱1M × 2`) | (₱200,000) | ₱200,000 | — |
| Ordinary basic dividend — 1 year (`10% × ₱2M`) | (₱200,000) | — | ₱200,000 |
| **Balance for participation** | **₱750,000** | — | — |
| Participation — Pref (`1/3 × ₱750,000`) | (₱250,000) | ₱250,000 | — |
| Participation — Ord (`2/3 × ₱750,000`) | (₱500,000) | — | ₱500,000 |
| **Allocated Equity** | **₱4,200,000** | **₱1,500,000** | **₱2,700,000** |

**Step 2 — Compute BVPS:**
- **Preference BVPS** = `₱1,500,000 ÷ 10,000 shares` = **₱150.00 per share**
- **Ordinary BVPS** = `₱2,700,000 ÷ 40,000 shares` = **₱67.50 per share**

*(Check: `10,000 × ₱150 + 40,000 × ₱67.50 = ₱1,500,000 + ₱2,700,000 = ₱4,200,000` ✓)*

---

## 7. One-Page Summary

- **Single class:** `Total Equity ÷ Outstanding Shares`.
- **Multiple classes:** Use **residual equity theory** — preference claims first, ordinary gets the remainder.
- **Subscription Receivable:** Do **not** deduct for BVPS. **Treasury Shares:** Treated as retired (excluded from both equity and shares).
- **Cumulative:** Arrears + current year. **Non-cumulative:** Prior undeclared dividends forfeited.
- **Participating:** Give ordinary basic dividend first (using **lower rate** if two participating preference classes exist), then split remainder pro rata by **aggregate par value**.
- **Deficit:** Shared pro rata between preference and ordinary shareholders.

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location | Original Content / Issue | Classification | Resolution Applied |
|---|---|---|---|
| Computation (first paragraph) | `"after deducting preference shareholders. Equity from total shareholders' equity."` | Grammar / Punctuation | Corrected to `"after deducting preference shareholders' equity from total shareholders' equity."` |
| Computation (formula line) | Wrote `Preference Shareholders' Equity = ... + Share in Excess over par` without clarifying priority rules | Imprecise wording | Replaced with a step-by-step Mermaid flowchart and table showing liquidation value, dividend priority, and residual allocation. |
| Special Items Note | Did not contrast BVPS treatment of subscription receivable with PAS 32 / SEC balance sheet presentation | Missing nuance | Added `> [!IMPORTANT]` note explaining both treatments plus PFRS 18 (2027) context. |
| Call Price vs. Liquidation Value | No guidance when call price is given without liquidation value | Missing nuance | Added `> [!TIP]` clarifying to use par value when no liquidation value is stated. |
| Worked Examples | No numerical BVPS computation | Missing | Added a complete ₱ worked example covering cumulative, participating preference shares with liquidation premium and dividends in arrears. |
