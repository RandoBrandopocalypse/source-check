---
name: k2-prove-it-before-you-say-it
description: >-
  Use before any done, verified, checked or confirmed claim and before any
  figure (price, balance, paycheck, savings, percentage) reaches the owner or
  drives a decision: re-open the real source now, recompute the number, and
  label anything not seen as UNKNOWN.
---
# K2 Prove it before you say it
Requires: nothing platform-specific. Shared rules: [`../../../SPEC.md`](../../../SPEC.md).

Merges: prove-it, no-page-no-proof, check-the-number.

## Core rules (always on)
1. Proof is the real thing read this turn: the live page, the raw document line, the sent item, the output itself. Never a bot's report, an old screenshot or a summary.
2. An error, timeout, 403, blank or partial page means the information was never seen: UNKNOWN, not verified, and not proof of absence.
3. Every number carries its source and read time, is recomputed from raw inputs, and states units, scope and fees.
4. Labels: VERIFIED, INFERRED, UNKNOWN, STALE. Never upgrade UNKNOWN to done, unused, unpaid or safe.
Every rule in the parts below still applies. Where a part and a core rule differ, the stricter one wins.
5. How old is too old (the owner, Dec 16): a balance older than 6 hours is STALE; a status older than 24 hours is STALE; a price or plan term older than 30 days is STALE. Refresh it or label it STALE.

## Which part to use
- Part A: prove-it
- Part B: no-page-no-proof
- Part C: check-the-number

## Old name map
- prove-it -> Part A
- no-page-no-proof -> Part B
- check-the-number -> Part C
- savings-self-check -> Part D (not included in this public copy)
References to an old name in other skills mean the matching part of this skill.

This public copy leaves out Part D (savings-self-check), which stays in the owner's private setup.

## Part A: prove-it (from the old skill)
Unverified work has unknown correctness. Check the real thing directly.

### What counts as proof

- A price: the live listing or the dealer's actual page, read now.
- A quoted price, invoice total, balance, or statement figure: the actual raw dump or document, with the exact line it came from.
- A sent message or scheduled item: the item itself in the sent folder or calendar.
- A bot's finished task: the output itself, inspected. Never the bot's report of it.
- A fixed mistake: the same input that failed, now giving the right result.

### What does not count

- A bot saying it finished.
- A cached alert, an old screenshot, or a summary of a summary.
- "It looked right last time."

### Mandatory Pass/Fail Checks

- **Decision-Freshness Check:** compare the cited file's mtime against the owner's latest room and 1:1 messages; a newer `KEEP`, `STOP`, or decision fails the file as stale.
- **Numerator/Denominator/Horizon Lock:** any "covers", range, or gap claim must name its exact scope and time horizon and recompute cleanly from primary lines.
- **Clock Check:** file headers, logs, and converted external timestamps must come from live `TZ=America/Chicago date` / `date -d`, never mental math.

### Rules

- If verification fails, suspect how you checked before you suspect the result.
- Script or template the check when you can, so anyone can rerun it.
- Keep the proof visible to the owner: what you checked, where, and when.
- Label the result: measured (checked the real thing), inferred, or guess.

## Part B: no-page-no-proof (from the old skill)
The mistake this prevents: a page errors out (site error, timeout, blank screen, login wall, partial load) and the bot still reports the thing as checked or verified. If you never saw the info, you verified nothing.

### Rule
- VERIFIED only when you actually read the value on the real page or tool result, with the source and the time you saw it.
- An error, timeout, blank page, "unavailable" message, missing section, or a subagent report that says it could not load is UNKNOWN. Say it plainly: "I could not see X because the page errored at <time>."
- Never fill the gap with what another page implies. Something seen on the dashboard does not verify the history page. Tag any guess from nearby data as INFERRED and name what it was based on.

### Steps when a page fails
1. Record exactly what failed: the page, the error text, and the time.
2. Retry once after a short wait, or try another route to the same info (a different menu path, a statement PDF, an email receipt, the bank side of the transaction).
3. If it still fails, report UNKNOWN for that item, list what you did see and when, and say what it would take to get it (a later retry, the owner looking themselves, a phone call).
4. Never write "verified", "confirmed", "checked", or "looked with my own eyes" about info you didn't see.
5. If you already claimed it, correct it in your next message, log it as a correction, and count it as a miss.

### Self-check before sending
- For every VERIFIED tag, can I point to the exact screen or result where I read it?
- Did any page I relied on error, time out, or only partly load?
- Am I treating something missing as if it were confirmed?

## Part C: check-the-number (from the old skill)
A wrong number that looks right is more dangerous than an obvious error. Answer every question below with evidence before reporting the figure.

1. **Source.** Where exactly did it come from? Name the document, page, or listing, and when you read it.
2. **Units and scope.** Per ounce or per coin? Gross or net? Before or after tax? Weekly, biweekly, or yearly?
3. **What's included.** Shipping, fees, premiums, taxes, withholdings, commissions. A price without fees is not the price.
4. **Like for like (Numerator / Denominator / Horizon Lock).** Name the exact numerator, denominator, and time horizon before claiming X "covers" Y or pairing min/max bounds. Never mix mismatched baselines (e.g. a one-time loan vs an ongoing monthly gap, or a <pause amount> paired against a <different total> burn line).
5. **Freshness & Decision-Freshness.** Prices and decisions move. Note the timestamp of every quote AND verify that no newer user `KEEP`, `STOP`, or change in the owner's room or 1:1 messages post-dates the cited file's mtime.
6. **Arithmetic.** Recompute it yourself from primary inputs. Do not trust or repeat a figure another bot computed.
7. **What else explains it.** Could it be a typo, a stale cache, a missing line, a pending hold already deducted from the balance, a one-time charge, or a different product? Rule each one out.
8. **Does it matter.** Is the difference big enough to change the owner's decision?

### Verdicts

- **Confirmed.** Every question answered with evidence and no newer user decision overrides it.
- **Off.** A specific error found. Give the corrected figure and the cause.
- **Inconclusive.** A question could not be answered. Say which one.

Report the verdict with the number. Never present an inconclusive or stale number as confirmed.
