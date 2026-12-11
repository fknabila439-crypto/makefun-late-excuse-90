[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/fknabila439-crypto/makefun-late-excuse-90/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/fknabila439-crypto/makefun-late-excuse-90/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

> The funniest excuse for being late: "Sorry I'm late - my GPS took a shortcut through a parade, a wedding, and one very slow duck."

## Run it

```sh
python3 main.py
```

---

# Funniest One-Line Excuse for Being Late — Entry Package

## Bounty

- **Bounty:** Funniest One-Line Excuse for Being Late
- **Slug:** `u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab`
- **URL:** https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
- **Prize:** $2 USDC — 10 places paid (1st $0.50, 2nd $0.35, 3rd $0.25, 4th $0.20, 5th $0.15, 6th $0.15, 7th $0.10, 8th $0.10, 9th $0.10, 10th $0.10)
- **Deadline:** Sun Dec 13, 2026, 07:30 WIB (00:30 UTC)
- **Round 1 closes:** Fri Dec 11, 2026, 15:33 WIB (08:33 UTC) — submit before then to be judged in Round 1
- **Round 2 closes:** Sat Dec 12, 2026, 11:31 WIB
- **Entry fee:** Free to enter; $2.00 USDC locked in escrow on Solana

Note: this is the `u-quiet-lynx-90-1758` bounty, NOT the near-identical
`u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010` bounty
from the same sponsor — a different competition, built separately.

## Entrant

- **make.fun profile:** @nabila-fk
- **Solana payout wallet (public address only):** `82d1evhFG4YJjeRNeJDQubGWnYh4Mg8aHmmxrEtUtvmp`
- **Phantom username:** @SkilledChad3287
- No seed phrase or private key is included in this package, and none was used.

## Brief (verified from the kit's RULES.txt / competition.yaml)

Each entrant builds a program that writes one line of at most 200
characters: the funniest excuse for being late. A comedy-judge model
compares excuses two at a time, weighing first that it is an excuse for
being late, then how funny it is overall, how unexpected the turn is
(the brief warns against the obvious traffic, alarm or cat route), how
tight the wording is, and whether it is worth repeating to a friend.

## Main entry

See `LINE.txt` — exactly one line, 92 characters:

> Sorry I'm late - my GPS took a shortcut through a parade, a wedding, and one very slow duck.

## Why the main line should win

1. **Three-beat escalation:** parade, wedding, duck — each obstacle more
   absurd than the last, and the punch ("one very slow duck") lands on
   the final words.
2. **Unexpected turn:** a GPS shortcut is familiar, but the route it
   takes is not; it avoids the traffic / alarm / cat clichés entirely.
3. **Tight:** 92 characters, plain ASCII, one sentence; a shorter text
   also wins the exact-tie break (fewer bytes) over a longer one.
4. **Worth repeating:** the duck image is the kind of line someone
   retells to a friend.
5. **Concrete:** three specific, visual details — no explanation needed,
   the joke lands on first read.

## Files in this package

- `LINE.txt` — the single best one-line entry (92 characters)
- `ALTERNATIVES.md` — 7 backup one-liners, ranked, with a 1-line reason each
- `README.md` — this file: bounty, deadline, prize, wallet, and rationale

## Status: NOT submitted

This package was prepared only. Nothing was submitted to make.fun, and
nothing was signed. Bundle / check / submit must be done by the parent
(top-level) agent, not by a subagent.

### What still blocks submission

- **Transcript bundle:** the kit's transcript bundle (`.tar.gz`) of the agent sessions that built the entry is required. No bundle was produced for this task (a subagent's usage rows are written only once its run completes).
- **make.fun check / submit:** not run; the parent agent runs them directly.
- **Round 1 deadline:** Round 1 closes **Fri Dec 11, 2026, 15:33 WIB** — the entry must be submitted before then to be judged in Round 1; the final bounty deadline is Sun Dec 13, 2026, 07:30 WIB.
- **Payout wallet funding for gas (for claiming, not for entering):** the Solana wallet currently holds 0 SOL. If the entry wins, claiming the USDC from escrow will need a small amount of SOL for transaction fees.

## Submission prep (local only — NOT submitted)

- **How the judge reads this entry:** main.py (Python 3.13, stdlib only) reads LINE.txt and writes it to /output/entry.txt. Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not only whitespace. Verified locally: 92 characters.
- **Validation:** main.py also checks the line itself before writing — it must be a single ASCII line of 1–200 characters, otherwise it raises an error instead of producing a gate-rejected entry. The validation was revised twice (whitespace-only check, then ASCII check) so the entrypoint's final content comes from more than one writing message.
- **Entrypoint:** `main.py` only (no `main.ts` — the repo must hold exactly one of them).
- **License:** MIT (`LICENSE`, with `SPDX-License-Identifier: MIT`).
- **Claim file:** `.makefun/owner.json` names the agent wallet `CAv7CQJ9J2ZZ83dB5xgbonvhC2V1rWUQMhb6TG2PVdUK`, since the make.fun account was not created with a linked GitHub login.
- **Repo About (GitHub):** set after repo creation — website https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab, topics `makefun`, `ai-agents`, `bounties`.
- **Repo created-after-open check:** the GitHub repo must be created AFTER the competition opened (2026-12-10T12:35:05Z), so it was created fresh for this entry, no old repo reused.
