# Investment in Equity Securities

> **Subject:** FAR (Financial Accounting and Reporting) — Topic 23  
> **Applicable Standards:** **PFRS 9** (*Financial Instruments*) | **PFRS 13** (*Fair Value Measurement*) | **PFRS 18** *(effective January 1, 2027)* | **PFRS for SMEs Third Edition, Section 11 & 12** *(effective January 1, 2027)*  
> **Edition:** Updated as of December 2026 *(with January 1, 2027 PFRS 18 & SME 3rd Ed. alignment)*

---

## Table of Contents

1. [2026–2027 Standards Update](#1-20262027-standards-update)
2. [Basic Concepts & Ownership Map](#2-basic-concepts--ownership-map)
3. [Classification, Measurement & Presentation (PFRS 9)](#3-classification-measurement--presentation-pfrs-9)
4. [Sale / Derecognition of Equity Investments](#4-sale--derecognition-of-equity-investments)
5. [Accounting for Dividends](#5-accounting-for-dividends)
6. [Share Splits & Special Assessments](#6-share-splits--special-assessments)
7. [Accounting for Stock Rights](#7-accounting-for-stock-rights)
8. [Reclassifications & Impairment](#8-reclassifications--impairment)
9. [Side-by-Side: Full PFRS (PFRS 9) vs. PFRS for SMEs (Sec. 11)](#9-side-by-side-full-pfrs-pfrs-9-vs-pfrs-for-smes-sec-11)
10. [Worked Examples (₱)](#10-worked-examples-)
11. [CPALE Exam Traps, Tricks & Memory Hooks](#11-cpale-exam-traps-tricks--memory-hooks)
12. [One-Page Summary](#12-one-page-summary)
13. [Appendix: Index of Errors, Outdated & Missing Items](#appendix-index-of-errors-outdated--missing-items)

---

## 1. 2026–2027 Standards Update

> [!IMPORTANT]
> **Key 2026–2027 Philippine Standard Alignment**  
> - **PFRS 7 Amendments (effective January 1, 2026):** Enhanced disclosures for **equity instruments designated at FVOCI** — entities must now disclose the fair value gain or loss presented in OCI during the period separately for (a) investments **derecognized** during the period and (b) investments **held at the end** of the reporting period, plus any transfers of cumulative gain/loss within equity.  
> - **PFRS 18 (effective January 1, 2027):** Dividend income, fair value gains/losses (for FVPL), and disposal gains/losses on non-core equity securities are presented in the **Investing category** (unless investing in assets is a specified main business activity, in which case they move to Operating Profit).  
> - **PFRS for SMEs Third Edition — Section 11 & new Section 12 (effective January 1, 2027):** Publicly traded or reliably measurable equity shares are measured at **fair value through profit or loss** (new Section 12 governs fair value measurement); all other equity investments are measured at **cost less impairment** (incurred-loss model).

---

## 2. Basic Concepts & Ownership Map

An **equity security** is a contract evidencing a **residual interest** in the assets of an entity after deducting all its liabilities.
- **Excluded from equity securities:** Redeemable preference shares *(debt security — mandatory redemption)*, treasury shares *(issuer's equity, not an asset)*, and convertible debt *(debt security, usually FVPL)*.

| Type of Share | Ownership % | Classification | Governing Standard | Accounting Method |
|---|---|---|---|---|
| **Ordinary Shares** | **< 20%** *(no sig. influence)* | Investment in Equity Securities | **PFRS 9** | Fair Value (**FVPL** or **FVOCI**) |
| **Ordinary Shares** | **20% – 50%** *(sig. influence)* | Investment in Associate | **PAS 28** | **Equity Method** |
| **Ordinary Shares** | **> 50%** *(control)* | Investment in Subsidiary | **PFRS 10** *(cons.)* / **PFRS 3** *(acq.)* / **PAS 27** *(sep.)* | **Consolidation** (Acquisition Method on date of control) |
| **Preference Shares** *(non-redeemable)* | **Any %** *(no voting power)* | Investment in Equity Securities | **PFRS 9** | Fair Value (**FVPL** or **FVOCI**) |

---

## 3. Classification, Measurement & Presentation (PFRS 9)

```mermaid
flowchart TD
    A["Equity Security (Non-controlling, No Sig. Influence)"] --> B{"Held for Trading? (short-term profit / derivative)"}
    B -- "Yes" --> C["FVPL (Mandatory — NO FVOCI election allowed!)"]
    B -- "No" --> D{"Irrevocable election at initial recognition to use OCI?"}
    D -- "Yes (share-by-share choice)" --> E["FVOCI (Non-recycling! Transfer to RE on sale)"]
    D -- "No (DEFAULT / residual)" --> C
```

> [!LAYMAN]
> **Two doors only for equity shares under PFRS 9:**  
> - **FVPL (Default door):** Every stock price swing goes straight into **Profit or Loss**. Short-term trading stocks are *locked* in this door.  
> - **FVOCI (VIP Irrevocable Election):** Only allowed for **long-term strategic shares** *not* held for trading. Pick it on Day 1 (share by share) and you can **never switch back**. Price swings park in **OCI** and move to **Retained Earnings** when sold — **never** hitting P/L!

### Held for Trading (PFRS 9 Appendix A)
A financial asset is held for trading if it is:
1. Acquired principally for selling or repurchasing in the **near term**;
2. Part of a portfolio of identified financial instruments managed together with a recent actual pattern of **short-term profit-taking**; or
3. A **derivative** *(except financial guarantee contracts or designated effective hedging instruments)*.

### Measurement & Presentation Summary

| Feature | **FVPL (Default / Residual)** | **FVOCI (Irrevocable Election)** |
|---|---|---|
| **Initial Measurement** | **Fair Value** *(exclude dividends if dividend-on)* | **Fair Value + Transaction Costs** |
| **Transaction Costs** | **Expensed** outright (P/L) | **Capitalized** into investment |
| **Subsequent Measurement** | **Fair Value** *(PFRS 13 hierarchy)* | **Fair Value** *(PFRS 13 hierarchy)* |
| **Unrealized FV Changes** | **Profit or Loss** | **OCI** *(net of deferred tax)* |
| **Dividends Received** | **Dividend Income (P/L)** | **Dividend Income (P/L)** *(unless recovery of cost!)* |
| **Disposal Recycling to P/L?** | N/A | **NO — transfer directly to Retained Earnings** |
| **BS Presentation** | Current Asset | Non-current Asset *(typically)* |

> [!WARNING]
> **Outdated PAS 39 Concept Corrected — Unquoted Shares!**  
> The source notes listed an `"Unquoted Shares (Cost Model)"` row. Under **PFRS 9.B5.2.3**, **ALL** investments in equity instruments (quoted *and* unquoted) **must be measured at fair value**. Cost may only be used as an **estimate of fair value** in limited circumstances (insufficient recent information or a wide range of possible fair value measurements).

### Fair Value Adjustment Journal Entries *(Corrected)*

| Event | FVPL (Traditional Method) | FVOCI (Traditional Method) |
|---|---|---|
| **FV Gain** | `Dr Investment in FVPL` / `Cr Unrealized Gain – P/L` | `Dr Investment in FVOCI` / `Cr Deferred Tax Liability` / `Cr Unrealized Gain – OCI (net of tax)` |
| **FV Loss** | `Dr Unrealized Loss – P/L` / `Cr Investment in FVPL` | `Dr Unrealized Loss – OCI (net of tax)` / `Dr Deferred Tax Asset` / `Cr Investment in FVOCI` |

*(Under the **Contemporary Method**, substitute `FV Adjustment / Market Adjustment` for the investment account.)*

---

## 4. Sale / Derecognition of Equity Investments

Derecognize a financial asset when contractual rights to cash flows expire, OR when transferred with substantially all risks and rewards of ownership.

- **FVPL:** `Realized Gain/(Loss) in P/L = Net Proceeds (excl. dividend if dividend-on) − Carrying Amount`.
- **FVOCI (Equity):**
  1. First **remeasure** to the **net selling price** (fair value on disposal date), recognizing the final gain/loss in **OCI**.
  2. Therefore, **Gain/Loss on Sale in P/L = ₱0!**
  3. Transfer the **entire cumulative OCI balance** directly to **Retained Earnings** *(never recycled to P/L)*.

---

## 5. Accounting for Dividends

**Three Key Dates:**
1. **Date of Declaration:** BOD approves dividend → **recognize Dividend Income** *(except if acquired dividend-on, or liquidating/share dividend)*.
2. **Date of Record:** Stock and transfer book closes; determines *who* receives the dividend (between declaration and ex-dividend, shares sell **dividend-on**).
3. **Date of Payment:** Dividend is actually paid (`Dr Cash / Cr Dividend Receivable`).

| Type of Dividend | Dividend Income? | Accounting Treatment |
|---|---|---|
| **Cash dividend** | **Yes** | `Dr Cash/Dividend Receivable / Cr Dividend Income` (at cash amount) |
| **Property dividend** | **Yes** | Recognize at **fair value of the property** received |
| **Share dividend (same class)** | **No** | **Memorandum entry only** — shares ↑, cost per share ↓, total cost unchanged |
| **Share dividend (different class)** | **No** | Allocate original carrying amount based on **relative fair values** of old and new shares |
| **Shares received in lieu of cash** | **Yes** | Measure income at: **(1) FV of shares received**, or **(2) Cash dividend amount** only if FV of shares is unavailable |
| **Cash received in lieu of shares** | **No** | Treat as **partial sale** of the share dividend received ("as if" shares were received and immediately sold) |
| **Liquidating dividend** | **No** | Return of capital — `Dr Cash / Cr Investment` (reduces carrying amount) |

---

## 6. Share Splits & Special Assessments

| Event | No. of Shares | Cost per Share | Total Cost | Entry |
|---|---|---|---|---|
| **Split-up** (e.g., 2-for-1) | **↑** | **↓** | No effect | Memorandum entry only |
| **Split-down / Reverse split** (e.g., 1-for-2) | **↓** | **↑** | No effect | Memorandum entry only |
| **Special Assessment** *(additional contribution required during financial difficulty)* | No effect | **↑** | **↑** | `Dr Investment / Cr Cash` |

---

## 7. Accounting for Stock Rights

A **stock right (preemptive right)** grants existing shareholders the legal right to subscribe for new shares at a specified subscription price during a definite period (**1 right per share owned**).

- **If NOT accounted for separately (embedded):** Most commonly under PFRS 9, the combined host financial asset is accounted for as a whole at FVPL/FVOCI.
- **If accounted for separately (stand-alone derivative at FVPL):** Measure the **theoretical value of one right** using:

**1. Residual Approach:**
$$\text{Value of Rights} = \text{FV of Shares (Right-On)} - \text{FV of Shares (Ex-Right)}$$

**2. Direct Approach *(Corrected)*:**
- **When shares sell Right-On:**
  $$\text{Value of 1 Right} = \frac{\text{Market Value}_{\text{right-on}} - \text{Subscription Price}}{(\text{Rights needed to buy 1 share}) + 1}$$
- **When shares sell Ex-Right:**
  $$\text{Value of 1 Right} = \frac{\text{Market Value}_{\mathbf{ex\text{-}right}} - \text{Subscription Price}}{\text{Rights needed to buy 1 share}}$$

*(Note: The source notes mistakenly wrote "right-on" in the numerator of the **ex-right** formula! Always use **ex-right** market value when the share is already trading ex-right.)*

---

## 8. Reclassifications & Impairment

- **Reclassifications:** **NOT ALLOWED** for equity investments! The FVOCI election at initial recognition is **irrevocable**. Transferring into or out of FVPL or FVOCI is strictly prohibited under PFRS 9.
- **Impairment & Reversal:** **NOT APPLICABLE** to equity investments under PFRS 9! Because all equity investments are measured at **fair value**, decreases and subsequent increases in fair value flow directly through **P/L (FVPL)** or **OCI (FVOCI)**.

---

## 9. Side-by-Side: Full PFRS (PFRS 9) vs. PFRS for SMEs (Sec. 11)

| Feature | Full PFRS (PFRS 9) | PFRS for SMEs 3rd Ed. (Sec. 11 & 12 — Jan 1, 2027) |
|---|---|---|
| **Quoted / Publicly Traded Shares** | FVPL (default) or irrevocable **FVOCI** | **FVPL** (no FVOCI election!) |
| **Unquoted Shares** | **Fair Value** (cost only as rare estimate) | **Cost less impairment** if FV cannot be reliably measured without undue cost/effort |
| **Impairment** | **None** (FV already reflects value) | **Incurred-loss impairment** on shares measured at cost |
| **Reclassification** | Prohibited | Move to FVPL if FV becomes reliably measurable |

---

## 10. Worked Examples (₱)

### Example 1 — Dividend-On Purchase, Transaction Costs, Year-End FV & Disposal (FVPL vs. FVOCI)
On **March 1, 2026**, Orion Corp. buys **10,000 ordinary shares** (not held for trading) for **₱52/share** (**₱520,000**) *dividend-on* (a **₱2/share** cash dividend was already declared; payment pending). Broker fees = **₱15,000**. Year-end FV (Dec 31, 2026) = **₱56/share** (**₱560,000**). Sold on **February 1, 2027** for **₱580,000** net cash. *(Ignore deferred tax for simplicity.)*

- Ex-dividend Fair Value = `(₱52 − ₱2) × 10,000` = **₱500,000**
- Dividend Receivable = `₱2 × 10,000` = **₱20,000**

| Event | **FVPL** | **FVOCI (Irrevocable)** |
|---|---|---|
| **Mar 1, 2026 Purchase** | `Dr Inv-FVPL 500,000` <br> `Dr Div. Rec. 20,000` <br> `Dr Expense (P/L) 15,000` <br> `Cr Cash 535,000` | `Dr Inv-FVOCI 515,000` <br> `Dr Div. Rec. 20,000` <br> `Cr Cash 535,000` |
| **Dec 31, 2026 FV = ₱560,000** | Unrealized Gain **(P/L)** = **₱60,000** (`560k − 500k`) | Unrealized Gain **(OCI)** = **₱45,000** (`560k − 515k`) |
| **Feb 1, 2027 Sale @ ₱580,000** | Realized Gain **(P/L)** = **₱20,000** (`580k − 560k`) | Remeasure **+₱20,000 OCI**; **₱0 P/L**; transfer total **₱65,000 OCI → Retained Earnings** |

---

### Example 2 — Stock Rights (Right-On vs. Ex-Right Theoretical Value)
Luna Corp. owns **10,000 shares** and receives **10,000 stock rights**. **4 rights** entitle the holder to buy 1 new share at a subscription price of **₱40**. Market value **right-on** = **₱50**.

- **Right-On Formula:**
  $$\text{Value of 1 Right} = \frac{₱50 - ₱40}{4 + 1} = \frac{₱10}{5} = \mathbf{₱2.00}$$
- **Theoretical Ex-Right Share Price:** `₱50 − ₱2 =` **₱48.00**
- **Ex-Right Formula Verification:**
  $$\text{Value of 1 Right} = \frac{₱48 - ₱40}{4} = \frac{₱8}{4} = \mathbf{₱2.00}$$

---

## 11. CPALE Exam Traps, Tricks & Memory Hooks

1. **Residual classification trap:** **FVPL** (the *first* classification) is the default/residual — *not* FVOCI!
2. **Held for trading + FVOCI:** **Strictly forbidden!** Trading shares must always be FVPL.
3. **Dividend-on purchase:** Strip the declared dividend from the purchase price (`Dr Dividend Receivable`) — do *not* recognize it as Dividend Income later!
4. **FVOCI equity disposal:** **Zero** realized gain/loss in P/L; transfer cumulative OCI directly to **Retained Earnings**.
5. **Stock rights denominator:** Remember **`+ 1`** ONLY when selling **right-on** (because the share price still contains the right!).
6. **Memory Hook — "S-D-L":** **S**hare dividend (same class), **D**ividend-on prior to purchase, **L**iquidating dividend → **NO Dividend Income!**

---

## 12. One-Page Summary

| Area | Rule / Formula |
|---|---|
| **Ownership Map** | <20%: PFRS 9 \| 20–50%: PAS 28 \| >50%: PFRS 10/3/27 |
| **FVPL vs. FVOCI** | FVPL = default (expense TC, P/L) \| FVOCI = irrevocable, non-trading (capitalize TC, OCI → RE) |
| **Impairment / Reclass.** | **Neither** applies to equity investments under PFRS 9 |
| **Dividends** | Income on declaration date (cash, property, shares in lieu of cash); memo only for same-class share div. |
| **Stock Rights** | Right-On: `(MV − Sub) / (N + 1)` \| Ex-Right: `(MV − Sub) / N` |

---

## Appendix: Index of Errors, Outdated & Missing Items

| Location in Source Notes | Error / Outdated / Missing Item | Resolution in This Master Note |
|---|---|---|
| Ownership Table | Listed only **PFRS 3** for subsidiaries (>50%). | Clarified **PFRS 10** (consolidation), **PFRS 3** (acquisition date), and **PAS 27** (separate FS). |
| Classification Text | Wrote `"the second classification is the residual classification"` immediately before stating FVPL is default. | Fixed to **FVPL** (the default/residual classification). |
| Classification Table | Header said `"two classifications"` for 3 rows; included outdated PAS 39 `"Unquoted Shares (Cost Model)"`. | Removed cost-model row and clarified **PFRS 9.B5.2.3** (all equity shares at FV; cost only as rare estimate). |
| FVOCI Journal Entries | **CRITICAL COPY-PASTE ERROR:** Traditional-method **FVOCI** gain and loss entries wrote **`Investments in FVPL`** instead of **`Investments in FVOCI`**! | Corrected both gain and loss entries. |
| Dividends Table | Minor typo `"where cash received"` instead of `"were received"`; clarified priority rule for shares in lieu of cash. | Cleaned up wording and clarified priority order. |
| Share Splits Section | Entire Share Splits section was **duplicated verbatim** across two consecutive blocks. | Removed duplicate section. |
| Stock Rights Formula | **CRITICAL ERROR:** Ex-right direct approach numerator wrote **`Market value of share right-on`** instead of **`ex-right`**. | Fixed formula and added verified peso example. |
| 2026–2027 Standards | Omitted **2026 PFRS 7 FVOCI equity disclosures**, **PFRS 18** (Jan 1, 2027), and **PFRS for SMEs 3rd Ed. Sec. 11/12**. | Added Section 1 callout and Section 9 side-by-side comparison table. |
| Learning Aids | Missing Mermaid decision tree, worked peso examples, layman analogies, traps, and One-Page Summary. | Added all editorial master-note components. |
