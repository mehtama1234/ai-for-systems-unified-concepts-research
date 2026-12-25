---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Fast AI Design Tools Still Stall Behind Slow Exact Checks

An AI helper can write a new software rule or chip circuit in two seconds. Checking whether that circuit truly works can take an hour or longer.

Making the AI writer faster barely changes how many checked designs a team finishes in a day.

## Why does exact checking take hours instead of seconds?

A modern computer chip holds billions of tiny switches and wires. An exact checker must place every part and route every wire.

It must trace electrical signals one clock tick at a time. It also confirms that every signal arrives on time and that heat stays safe.

Skipping those physical checks hides fatal faults. Those faults only show up after the chip is built.

A Harvard survey of more than 275 research papers (Measured) found this same wall across software, code builders, and chip circuits. Fast design writing collides with slow exact checking.

## Why does a ten times faster AI writer produce zero extra checked designs?

Count how many designs finish a full check inside a fixed 24-hour run. Suppose an AI takes 2 seconds to write a design (Assumed). Suppose the exact chip check takes 60 minutes, or 3,600 seconds (Assumed).

In 24 hours, a one-by-one loop finishes at most 23 checked designs (Assumed).

Now make the AI writer ten times faster, down to 0.2 seconds per design (Assumed). The number of checked designs in 24 hours stays stuck at 23.

The slowest step controls the pace of the whole loop. When exact checking takes 1,800 times longer than writing (Assumed), the checker eats almost every second of real clock time.

## Why does a fast rough screen multiply search speed safely?

Teams break the wait by splitting checking into two steps.

First, a fast rough screen scores every proposed design in about 1 second (Assumed). This screen is a small model trained on past exact test results. It drops the weakest 90 to 95 percent of ideas (Assumed) early.

Second, only the top-scoring share enters the slow exact checker. Every design that moves forward still passes the full physical check.

Plug in those same assumed times: 2 seconds to write, 1 second to screen, and 3,600 seconds for the exact check (Assumed). Let 5 percent of ideas pass the rough screen (Assumed).

Average time per proposed design drops from 3,602 seconds to 183 seconds (Assumed). The team screens nearly 19.7 times more designs per hour (Assumed) while keeping full final safety.

## Why must the fast rough screen never replace the final exact check?

A fast rough screen always makes prediction mistakes. Those mistakes split into two opposite kinds.

A missed winner happens when a strong design gets a low rough score and is dropped early. Tightening the cutoff screens more ideas per hour, but it drops more good designs.

A bad pass happens when a broken design gets a high rough score. As long as the exact second check stays required, a bad pass only wastes one simulator slot. Zero broken designs reach real hardware.

Suppose a team skips the final exact check and trusts a 95 percent accurate screen alone (Assumed). The remaining 5 percent of mistakes go straight to the factory. That ships chips with late signals, damaged data, or overheating circuits.

## Why does the rough screen lose accuracy during long searches?

A search loop keeps editing and combining designs round after round. Soon it invents circuit shapes that look nothing like the screen's past training examples.

In that new territory, the rough screen's guesses drift away from the truth.

Teams fix this by retraining the screen regularly. Every time the slow exact check finishes, its true score feeds back into the rough screen to keep it aligned.

## Why might this explanation be wrong, and how can we test it?

Replace the trained rough screen with a random filter whose scores have no link to the exact checker. Count how many true passing designs each setup finds per hour.

If the random filter finds just as many checked good designs per hour as the trained two-step setup, then the rough screen's accuracy is not causing the speedup.

## Pinned Sources

- Primary survey: `research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md` (SHA-256: `265a8553cbddc636...`).
- Harvard survey: `arXiv:2602.15241` (Feb 2026), reviewing over 275 papers across software and silicon.
- UC Berkeley paper: `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan commentary: `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
- Limits of evidence: A fast screen can never confirm physical correctness on its own or stay accurate without steady retraining.
