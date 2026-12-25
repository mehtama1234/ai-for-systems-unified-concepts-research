---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Two-Stage Checking and the Feedback Loop Crisis in AI System Design

This draft brief draws from `arXiv:2602.15241` (Harvard systems survey, February 2026), `arXiv:2512.14806` (UC Berkeley, December 2025), and Partha Ranganathan's Day 23 notes (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`). No human reviewer has approved it yet.

## Why does exact checking physically take hours instead of seconds?

An AI code writer can propose a fresh computer design in a few seconds. That proposal might be distributed server software, a code-translation pass, an internal chip layout, or a written circuit description.

Confirming whether that design actually works takes minutes, hours, or even days. Why does exact checking take so long?

Physical hardware contains billions of tiny switches and wires. An exact hardware checker cannot guess.

It must trace electrical flow, heat generation, and signal timing one clock tick at a time. It must place every circuit element, route every connecting wire, and prove that every signal arrives before the next clock tick.

Skipping those physical checks hides fatal faults that break real chips. In `arXiv:2602.15241`, Tschand et al. survey more than **275 papers** across **11 areas** and **3 computing layers** (measured, reported by the paper).

They name this gap the feedback loop crisis. Partha Ranganathan highlights the same delay in his Day 23 note (`Screenshot_20261223_115501_LinkedIn.jpg`).

## Why does making an AI ten times faster produce zero extra checked designs?

Simple arithmetic reveals why faster AI writers cannot fix a slow checker. In a one-by-one search loop, each design requires AI write time plus exact check time.

The total number of checked designs inside a fixed clock-time budget equals total time divided by that sum, rounded down.

Consider a concrete worked example using assumed inputs, not lab measurements:

- AI write time is 2 seconds per design (assumed).
- Exact hardware check time is 3,600 seconds, or 60 minutes (assumed).
- Checking runs 1,800 times slower than writing (assumed).
- Total search budget is 24 hours, or 86,400 seconds (assumed).

This single-stage loop finishes at most **23 checked designs** in 24 hours (assumed). Now make the AI 10 times faster, cutting write time to 0.2 seconds per design (assumed).

The finished count stays stuck at **23** (assumed). Why did a 10x faster AI yield zero extra checked designs?

Amdahl's Law explains the exact physical cause. The slowest unshared step caps total speed. Whenever exact check time far exceeds write time, the checker consumes almost every second of real clock time.

## Why does adding a fast rough checker multiply search speed without losing safety?

Harvard's survey (`arXiv:2602.15241`) recommends building continuous feedback through two-stage checking. A fast rough checker estimates the exact checker's score in about a second using a small learned predictor or a simple math rule.

The two-stage loop executes in strict order:

1. **Stage 1 (fast rough pre-screen):** The rough checker scores every proposed design in roughly 1 second (assumed). Only designs scoring above a chosen cutoff advance.
2. **Stage 2 (mandatory exact check):** The slow exact tool computes the true physical score only for designs that pass Stage 1.

Why does this multiply speed while preserving safety? Stage 1 discards weak designs cheaply in seconds. Stage 2 still inspects every candidate before real deployment, blocking every unsafe design.

Average time spent per proposed design equals write time plus rough check time plus the passing fraction multiplied by exact check time.

Plug in assumed inputs: 2-second write time, 1-second rough check, 3,600-second exact check, and a 5% Stage 1 pass rate (assumed). Average time per design drops from 3,602 seconds to **183 seconds** (assumed).

That produces a **19.7x** increase in designs screened per hour (assumed), without lowering the final safety bar.

## Why must a fast rough checker never replace the final exact check?

Every fast rough checker makes prediction errors. Its score equals the true exact score plus an error term with some typical spread.

That error creates two opposite risks:

- **False rejects (missed winners):** A strong design has a high true score, yet the rough checker scores it below the cutoff and discards it. Raising the cutoff shrinks the passing fraction and speeds up screening, yet it misses more genuine winners.
- **False passes (escaped bad designs):** An unsafe design has a low true score, yet the rough checker scores it above the cutoff.

Why must Stage 2 remain mandatory? When the rough checker acts solely as a pre-screen, a false pass merely spends one exact-check slot and fails Stage 2 immediately.

Zero broken designs reach hardware. If a team deletes Stage 2 and deploys designs directly from the rough checker, false passes hit live silicon and live servers.

That produces late chip signals, corrupted memory data, and missed customer speed promises.

## Why does a fast rough checker lose accuracy during long search runs?

An automated try-test-keep loop (`arXiv:2512.14806`) edits and combines top designs round after round. Quickly, the search moves into unfamiliar design regions far from the rough checker's original training data.

Why does accuracy drop there? Because the rough checker has never seen those new shapes before, its prediction error widens.

Continuous retraining solves this directly. Every Stage 2 run yields a fresh exact pair of design and true score.

Feeding every exact Stage 2 result back into the rough checker keeps its estimates calibrated to the active search region.

## Why can checking delay never drop to zero?

The fundamental physical limit here is feedback delay. Exact checking carries an irreducible minimum runtime greater than zero.

A checker must still compute signal travel times, memory traffic clashes, and switch transitions. When design writing runs a thousand times faster than exact checking, search stalls unless checking splits into a fast early filter and an exact final gate.

## What this establishes and how to prove it wrong

This evidence establishes that pairing a calibrated fast rough checker with a mandatory exact final check finds more verified designs per hour while letting zero broken designs pass.

It does not prove that a rough checker alone can guarantee physical or logical safety. Removing Stage 2 guarantees escaped faults.

To prove this explanation wrong, measure how closely the rough checker's rankings agree with the exact simulator across a search run.

If ranking agreement drops near zero (no better than random filtering) and the two-stage loop fails to beat exact-only search in verified good designs per hour, the rough checker provides no benefit.
