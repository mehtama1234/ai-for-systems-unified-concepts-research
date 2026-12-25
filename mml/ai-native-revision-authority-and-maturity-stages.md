---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Automated Systems Must Earn Live Control in Clear Stages With Fast Backup Rules

Putting AI inside a live computer system is not an all-or-nothing switch. Different parts of a system change at different speeds. A mistake in each part also causes a different size of outage.

## Why must each level of AI control match a different checking speed?

Cheng Tan's four-level permission framework splits what an AI may change into four ordered stages.

Level 1 covers overall system design. Mistakes take weeks or months to undo, so changes rely on written proofs and human design review.

Level 2 covers code and settings files. Checks take minutes to hours using code builders, tests, and timing tools.

Level 3 covers scheduling and routing rules. Checks take seconds to minutes by replaying recorded traffic or testing on a tiny slice of live traffic.

Level 4 covers live changes while the system serves real users. Checks must happen in milliseconds to seconds through live monitors and instant backup rules.

Giving an AI Level 4 live control while relying only on offline Level 2 tests is unsafe. The running servers stay unprotected when live traffic shifts.

## Why does a slow switch to a backup rule turn a short surge into a long outage?

During normal traffic, a learned live controller can keep wait times shorter than a cautious fixed rule. Then a sudden, unseen surge arrives outside anything in its training history.

Suppose the learned controller puts servers in the wrong place. Requests arrive faster than servers finish them. Every second, the waiting line grows by arrivals minus completions.

Two delays pass before a safe fixed backup rule takes over. First is the time to spot the overload. Second is the time to switch rules. Peak waiting-line length equals the overload growth rate times that total delay.

Once the safe backup rule starts, it must clear the piled-up line using its spare speed. That clearing time also grows in direct proportion to the switch delay. Double the switch delay, and the total outage lasts twice as long.

Paging an on-call human takes minutes. Thousands of requests pile up, memory fills, timeouts spread, and the whole service collapses.

An automatic live monitor detects overload in under a second. It switches to a tested fixed backup rule before the line grows out of control.

## Why does climbing the four-stage adoption ladder fail if switch delay stays slow?

Partha Ranganathan maps system maturity into four stages: Replicate, Recombine, Reimagine, and Reinvent.

At Replicate, AI assists routine code and tests checked by existing build tools. At Recombine, it mixes known scheduling rules checked on recorded traffic with writer and grader kept apart.

At Reimagine, it tunes live rules inside strict monitors with automatic backup rules ready. At Reinvent, teams redesign hardware and software together around independent checkers and self-repairing live loops.

Jumping straight to live control without shrinking detection and switch delay makes the running loop unstable whenever unseen traffic hits.

## Why can even a fast automatic backup rule still fail?

Fast switching solves delay, but three real-world faults can still break recovery.

First, the backup rule may share drained memory, stuck locks, or a flood of retries with the failed AI rule. Switching rules then cannot restore service.

Second, turning the AI rule back on too soon causes rapid back-and-forth swings. Safe monitors wait through a fixed quiet period and require clear stability before handing control back.

Third, live monitors catch growing waiting lines fast, but they cannot see silent data errors that happen at normal speed. Catching silent corruption still requires earlier code proofs and strict answer checks.

## Why might this explanation be wrong, and how can we test it?

Run a sudden, unseen traffic surge against two live setups. One uses an unguarded learned controller with human-only paging. The other uses an independent sub-second monitor paired with a tested fixed backup rule.

If the unguarded controller produces no larger waiting-line peak and no longer speed-limit breach, then fast automatic backup rules are not needed.

## Pinned Sources

- Primary survey: `research/deep-surveys/ai-native-revision-authority-and-maturity-stages.md` (SHA-256: `00c41ac297c39e7e...`).
- Primary papers: `arXiv:2607.21659` (Cheng Tan), `arXiv:2602.15241`, and `arXiv:2609.03582`.
- Partha Ranganathan Day 23 screenshots: `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`, `115501`, and `115505`.
- Verification lab: `labs/lab08_revision_authority_guardrails.py`.
- Limits of evidence: Wait-time monitors and backup rules do not catch silent data corruption or logic bugs that never lengthen queues.
