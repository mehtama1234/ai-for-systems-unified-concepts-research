---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Tuning Chip Code and Chip Layout Together Beats Tuning Either Side Alone

For decades, software teams and chip teams worked apart. Software engineers tuned small math programs for fixed chips. Hardware designers tuned chip layouts for fixed test programs.

Both sides hit a hard physical wall set by the layer next to them.

## Why does small on-chip memory cap how fast a math program can run?

Moving numbers from outside memory onto a graphics chip takes far more time and energy than doing math. Many programs spend most of their time waiting for data to arrive.

To wait less, engineers split large tables of numbers into small blocks. The chip loads one block into its small, fast on-chip memory and reuses those numbers many times. Larger blocks reuse each loaded byte more, so memory waits drop.

That speedup stops at a hard physical wall. Every active block must fit inside the fixed on-chip memory. Working values must also fit inside each worker's fast local slots.

Push block size past either limit, and extra values spill into slow memory. Parallel workers also clash over the same memory lanes and must take turns. Past that wall, no software edit can gain more speed.

## Why do blind AI edits fail on graphics chips while measured edits reach 99% correctness?

Low-level graphics chip code requires exact worker bounds, exact waiting points, and exact rounding order. When an AI rewrites that code blindly, it often breaks memory bounds. It also edits parts that are not causing the wait.

A system called Kernel Foundry changes the order of work. First, it reads the chip's built-in hardware counters. Those counters report the exact cause of waiting, such as slow memory transfers, memory-lane clashes, or overflowing local slots.

Second, it proposes a targeted edit aimed straight at that measured cause. Third, it runs automatic answer checks against a trusted reference program.

Because every edit follows a real measurement and passes strict checks, Kernel Foundry reached 99 percent correctness across generated programs (Measured).

## Why do slow chip simulators stall automated hardware search?

On general processors, hardware rules decide which data stays in fast memory. Other rules decide which data to fetch early and which code path to guess next. Every rule must fit inside strict chip storage and timing limits.

An AI can propose a new hardware rule in seconds. Testing that rule in a step-by-step chip simulator such as ChampSim takes minutes. Final circuit checks take hours.

A system called ArchAgent pairs an evolving search loop with ChampSim. It drops rules that fail to build at once so zero simulator time is wasted.

It screens candidates with fast checks first. Only top rules run on full recorded program traces in ChampSim. Because the simulator stays strictly separate from the AI writer, made-up speed claims cannot survive.

## Why does changing software and chip layout together beat fixing either one?

When hardware is frozen, software tuning stops as soon as blocks fill the fixed on-chip memory. When software is frozen, hardware tweaks cannot fix poorly ordered memory reads.

Changing both layers together moves the wall itself. Designers can give up a tiny slice of math circuits and spend that chip area on extra fast on-chip memory. Re-blocking the software to use that extra memory reaches speeds neither side could reach alone.

## Why can a simulator winner still fail on real silicon?

A step-by-step simulator leaves out several physical realities of a real chip.

Recorded traces may skip memory crowding between cores and chip heat limits. A small math program can pass tidy square tables yet fail on odd real sizes.

A hardware rule that wins in ChampSim can also fail when turned into real wiring. Signals may arrive too late for the chip clock, or the circuit may exceed chip area limits.

## Why might this explanation be wrong, and how can we test it?

Compare two setups under the exact same total chip area and power budget. One tunes only software on a fixed chip. The other tunes software and on-chip memory budgets together.

If software-only tuning matches joint tuning's work per second, or if blind edits match the 99 percent correctness of measured edits, then this explanation is wrong.

## Pinned Sources

- Primary survey: `research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md` (SHA-256: `aeba16a0e72d2cf3...`).
- Primary papers: `arXiv:2602.22425` (ArchAgent), `arXiv:2605.30359` (Kernel Foundry), `arXiv:2602.15241`, and `arXiv:2609.03582`.
- Partha Ranganathan commentary: `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
- Verification lab: `labs/lab06_gpu_kernel_and_arch_search.py`.
- Limits of evidence: Simulator models do not prove circuit timing closure, heat safety, or factory yield on real silicon.
