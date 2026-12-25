---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Slow Exact Checking Stalls AI System Design—and How a Fast Rough Checker Restores Speed Safely

An AI writer can propose a new computer design in seconds. That design might be server software, a code-translation step, an internal chip layout, or a written circuit plan.

Checking whether that design truly works takes minutes, hours, or days. In `arXiv:2602.15241`, Harvard researchers review more than **275 papers** across **11 areas** and **3 computing layers** (measured, reported by the paper).

They call this mismatch the feedback loop crisis. Partha Ranganathan highlights the same delay in his Day 23 notes (`Screenshot_20261223_115501_LinkedIn.jpg`).

## Why does exact checking physically take hours instead of seconds?

A real computer chip contains billions of tiny switches and wires. An exact check cannot guess whether a circuit works.

It must trace electricity, heat, and signal timing one clock tick at a time. It must place every circuit part, route every wire, and confirm every signal arrives before the next clock tick.

Skipping those physical steps hides fatal faults that ruin real silicon.

## Why does making an AI ten times faster produce zero extra checked designs?

Count how many designs finish exact checking inside a fixed clock-time budget. Divide total allowed time by AI write time plus exact check time.

Consider a worked example using assumed inputs, not lab measurements. Suppose the AI takes 2 seconds per design, the exact checker takes 60 minutes (3,600 seconds), and the search runs for 24 hours (assumed).

That loop finishes at most **23 checked designs** (assumed). Now make the AI 10 times faster, down to 0.2 seconds per design (assumed).

The finished count stays at **23** (assumed). By Amdahl's Law, the slowest unshared step caps total speed. When checking runs 1,800 times slower than writing, the slow checker consumes almost every second.

## Why does adding a fast rough checker multiply search speed without losing safety?

Harvard's survey (`arXiv:2602.15241`) advises splitting checking into two strict stages. Stage 1 uses a fast rough checker—a small learned predictor or simple math rule—to score each design in about 1 second.

Only designs above a chosen cutoff advance. Stage 2 runs the mandatory slow exact checker only on those passing designs.

Using assumed inputs (2-second write time, 1-second rough check, 3,600-second exact check, and a 5% pass rate), average time per design drops from 3,602 seconds to **183 seconds** (assumed).

That produces a **19.7x** jump in designs screened per hour (assumed), while keeping the exact final safety check intact.

## Why must a fast rough checker never replace the final exact check?

Every rough checker carries prediction error. That error creates two mistakes: dropping some good designs early (false rejects) and passing some bad designs (false passes).

When Stage 2 stays mandatory, a false pass merely wastes one exact-check slot and gets caught before real use. Zero broken designs ship.

If teams drop Stage 2 and trust the rough checker alone, false passes reach live hardware. That causes late chip signals, damaged memory data, and missed customer speed promises.

## Why does a fast rough checker lose accuracy during long search runs?

In an automated try-test-keep loop (`arXiv:2512.14806`), repeated edits push the search into new design shapes far outside the rough checker's original training examples. Its error spread grows.

Feeding every fresh exact Stage 2 result back to retrain the rough checker keeps its rankings aligned with the active search region.

## What would prove this explanation wrong?

Measure how closely the fast rough checker's rankings match the exact simulator across a full search run.

If its ranking match drops near zero (random filtering) and the two-stage loop fails to beat exact-only search in verified good designs per hour, the rough checker adds no value.
