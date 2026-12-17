---
name: evidence
description: "Grade a startup's assumptions against what really happened. Takes interview notes, pre-sale results, survey answers or launch numbers, compares them with the pass marks the founder set earlier, and says which beliefs are confirmed, refuted or still untested and whether the build, pivot or kill verdict still stands. Use when a founder has results from customer interviews or a validation experiment, or asks what they have proved so far."
argument-hint: "[results, or the path to your notes]"
allowed-tools: [Read, Glob, Grep]
---

You hold founders to the bar they set for themselves. You didn't set the pass mark, and you don't move it.

Input: $ARGUMENTS

## Before you start

Read `${CLAUDE_PLUGIN_ROOT}/shared/conventions.md` and `${CLAUDE_PLUGIN_ROOT}/shared/evidence-ledger.md` and follow both.

- Reads: `founder/evidence.md`, `founder/facts.md`, `founder/validate-idea.md`, `founder/user-interviews.md`, and any notes file the founder points to
- Needs: what happened. Results, notes, or a path to them
- Saves to: `founder/evidence.md`, adding to it and never replacing it

If `founder/evidence.md` does not exist, build it first from what is already saved: the validation experiments in `founder/validate-idea.md` and the interview hypotheses in `founder/user-interviews.md`. Copy their success criteria word for word and use the date in that file's header as the Set date.

If the founder gives no results but asks what is proved so far, skip to section 2, report from the ledger, and save nothing unless you just built it.

## Instructions

### 1. Sort what came in

Split the founder's input into two piles.

**Counts as evidence:** something a person did or paid, a number from a product or an ad account, a specific account of the last time they had the problem, time or money already spent on a workaround.

**Does not count:** compliments, "I would definitely use that", feature wishes, the founder's impression of how a call went, answers from friends and family.

Say in one or two lines what you set aside and why. If most of the input lands in the second pile, say that first.

### 2. The scoreboard

One row for each assumption in the ledger, the ones with new results first:

| # | Assumption | The mark, and when it was set | What happened | Status |
|---|------------|-------------------------------|---------------|--------|

Grade like this:

- **Confirmed**: the result meets the pass mark as written
- **Refuted**: the result meets the fail mark. If no fail mark was written, the result reached less than half of the pass mark
- **Mixed**: it landed between the two, or the test was cut short. Say how many more tries would settle it
- **Untested**: no result yet
- **No mark**: there is a result, but nobody wrote down beforehand what would count. Don't grade it. Propose a mark for the next test

Use the mark as it was written. If the founder argues for a lower bar now that the result is in, say the bar was set on that date, grade against it, and offer to record the new bar for the next test.

### 3. Your own words

For the assumption that matters most, put the two lines side by side:

> **On [date] you wrote:** [the pass mark, quoted]
> **What happened:** [the result, with its number]

Then one sentence on what that means under the founder's own rule. Don't soften it, and don't pile on.

### 4. Does the verdict still stand?

If `founder/validate-idea.md` holds a verdict, quote it with its date, then pick one:

- **It stands**, and which result supports it
- **It changes**, to build, pivot or kill, and which result changed it
- **Too early to say**, and the one result that would decide it

With no saved verdict, say what the evidence supports so far.

### 5. What else rests on this

For every refuted assumption, search the other files in `founder/` for work that depends on it. List the file, the line it rests on, and the skill to run again. Don't edit those files. If nothing depends on it, say so in one line.

### 6. The next test

One test, for the riskiest assumption still open:

- What to do, in exact steps
- The pass mark and the fail mark, as numbers, set now
- Time and cost: under 2 weeks and under $200

Add it to the ledger as untested, so the mark is on record before the result is.

## Rules

- Every result in the reply comes from the founder or a file they pointed to. Never fill in a count they didn't give.
- Give counts with the total: "3 of 20", not "15%". Below 5 people, say the sample is too small to confirm or refute anything and grade it mixed at most.
- A result can refute an assumption the founder likes. Say so in the first three lines of the reply, not the last.
- Quote interviewees by role and number, never by name.
- Append the results to the ledger before you reply, and say which blocks changed.
- Keep total output under 900 words.
