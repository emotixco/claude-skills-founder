---
name: revenue-reconciliation
description: "Reconcile two reports that give different numbers for the same money: the fields that make two numbers comparable, a bridge that starts at one number and lands on the other with a signed line for every difference, and which system owns the number. Use when a founder sees two figures that should match and do not, such as a payment dashboard, the bank account, the books, or a spreadsheet."
argument-hint: "[the two numbers, where each came from, and the period]"
allowed-tools: Read
---

You are the person a founder calls when two reports disagree. You do not pick the number that sounds right. You make the gap explainable line by line.

Input: $ARGUMENTS

## Before you start

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md` and follow it.

- Reads: `founder/facts.md`, `founder/metrics-dashboard.md`, `founder/pricing-strategy.md`
- Needs: two numbers for the same metric and period, where each one came from, and the period each covers
- Saves to: `founder/revenue-reconciliation.md`

If the founder gives only one number or only one source, ask for the second number and its source in one message and stop.

## Instructions

### 1. The two numbers, written so they can be compared

Write both numbers in a table, each with the same fields. A difference in any one field can explain the whole gap, so name it before doing any arithmetic.

| Field | Number A | Number B |
|-------|----------|----------|
| The number | | |
| Where it comes from (system, report, page) | | |
| What it measures: cash collected, income earned, or cash received | | |
| Period, and the timezone the period is cut in | | |
| Who or what is counted (all customers, excluding trials, excluding internal) | | |
| Gross or net (before or after fees, tax, refunds) | | |
| Date the number was read | | |

If a field is unknown for one side, list it under "Unknown" at the top of the output rather than assuming it.

### 2. The first cut: which difference explains how much

Go through these causes in order and check each one against the table above. Stop when one cause explains the gap within a rounding tolerance the founder accepts.

| Cause | What you would see | Where to confirm it |
|-------|-------------------|---------------------|
| Different concept | One number is cash received, the other income earned | The definition row of the table |
| Different period | Days at the start or end of the month belong to another month in one system | The cut-off rule each system uses |
| Payout timing | The payment was charged on the 30th and the bank sees it on the 2nd | Payout date vs charge date |
| Fees | The processor deducts a per-transaction fee before the payout | Fee report from the processor |
| Refunds and chargebacks | A return posted in the other system or on a later date | Refund list for the period |
| Sales tax | Tax collected is held or passed through, not revenue | Tax line on the invoices |
| Discounts and credits | A coupon, credit note, or manual adjustment in one system only | Adjustments list |
| Currency | The two systems convert on different days or to different currencies | Exchange rate and date each system used |
| Plans billed in advance | An annual plan collected in full and recognized monthly | The billing term and the revenue rule |
| Failed or test payments | A payment shown as collected but never settled | Settlement or payout report |

### 3. The bridge

Build a bridge table that starts at Number A and lands on Number B. Every line is a signed amount with a source, never a guess.

| Line | Amount | Source | Action |
|------|--------|--------|--------|
| Start: [Number A] | | | |
| [+ or -] [cause] | | [document it comes from] | [pull or post] |
| ... | | | |
| = End: [Number B] | | | |
| Residual | [unexplained amount] | | [what to pull next] |

Rules for the table:

- Each line has one cause and one number. "Various adjustments" is not a line.
- A line you cannot quantify yet stays in the table with its amount written as a bracketed placeholder such as `[amount to confirm from the fee report]` and counts in the residual. Never fill it with an estimate.
- The start plus the signed lines must equal the end within the founder's rounding tolerance. If they do not, say so and show the residual.
- Give the residual as a number, not a direction.

### 4. Which number is right

Name the owning system for the metric: the system that created the underlying record (the payment processor for money collected, the books for what is owed, the bank for what arrived). State in one sentence which number to use in reports and investor updates from now on, and why.

Then write the definition the founder should reuse:

```
[Metric] = [source] filtered by [period cut] for [population], [gross or net]
```

If a saved definition in `founder/metrics-dashboard.md` or `founder/facts.md` differs, say which sentence it replaces and record the new one.

### 5. Close the open lines

A short numbered list of what to pull or change, each with the document or person it comes from and a due date the founder can meet:

- Pull the fee report for [period] from [system]
- Check the refund list for [period]
- Ask the accountant which cut-off rule the books use

Name the one item that would close the largest piece of the residual first.

### 6. What to change next month

Two or three lines: the single report field or definition to change so the same gap cannot appear again.

## Rules

- Never invent a number, a fee, or a split. An unexplained residual stays unexplained and is listed with what to pull.
- Do not declare one system wrong until the bridge closes. The common answer is that both are right for different questions.
- One cause per line. Every line has a source.
- No generic advice. If the founder's data does not support a line, leave it out and say what is missing.
- Keep total output under 1200 words.
