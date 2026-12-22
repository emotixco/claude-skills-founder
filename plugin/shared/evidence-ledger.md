# The evidence ledger

`founder/evidence.md` records what the founder believed, the result they said would settle it, and what happened. It is the one file in `founder/` that is never replaced. Skills add to it, so a pass mark set in March can still be read in June.

## Format

The first line is the usual header comment, with the date of the latest change. The second is the heading `# Evidence ledger`. Then one block per assumption, built from these lines in this order:

1. A heading: `## A1 · ` and the assumption in one sentence. For example: `## A1 · Owners of small gyms will prepay for a year`
2. `- Set: ` the date and the skill that set it. For example: `- Set: 2026-01-20 · validate-idea`
3. `- Test: ` what will be done. For example: `- Test: offer an annual plan to 20 owners by phone`
4. `- Pass: ` the result that confirms it. For example: `- Pass: 8 of 20 pay`
5. `- Fail: ` the result that refutes it. For example: `- Fail: fewer than 4 of 20 pay`
6. `- Status: ` one word from the list below. For example: `- Status: refuted`
7. A line that says `Log:`, then one line per result, oldest first: the date, the skill, the grade, what happened and where it came from. For example: `- 2026-03-14 · evidence · refuted · 2 of 20 paid. Source: the founder's message`

Leave a blank line between blocks. A block with no result yet ends at `Log:`.

`Status` is one of: untested, confirmed, refuted, mixed, no mark, replaced.

## Rules for writing to it

- Add, never erase. Keep every block, every log line, and the Set, Test, Pass and Fail lines exactly as they were written. `Status` and the header comment are the only lines that change.
- Number new assumptions after the highest number in the file. Don't reuse a number.
- If an assumption is already in the file, don't add it twice. Same belief with a new test or a new pass mark: add a new block and write `Replaces: A1` under its Set line. The old block stays. If it had no result yet, its status becomes replaced, so it isn't counted as open twice.
- Write a pass mark only before the result is known. If there was no mark when the result came in, write `Pass: none set before the result`.
- Leave people's names, emails and phone numbers out. Use a role and a number, such as "owner 3".
