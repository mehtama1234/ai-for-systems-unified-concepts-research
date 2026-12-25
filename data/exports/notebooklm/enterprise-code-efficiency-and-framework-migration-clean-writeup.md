---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Fast AI Code Writing Stalls Large Software Fleets Without Automatic Pre-Checks

Large technology companies run hundreds of millions of lines of code across thousands of data center machines. Engineers repeat two costly jobs across these fleets.

First, they cut processor and memory use in busy code sections. Second, they move live services from older shared libraries onto newer ones.

Pointing an unguided AI language model at these jobs backfires. The AI writes code edits far faster than human engineers can read them.

Instead of speeding up delivery, the human review queue clogs and progress stalls.

## Why does fast AI code writing stall human review?

Human code review has a fixed physical speed limit. An unguided AI produces many neat-looking edits that break hidden build rules or subtle program behavior.

Many other edits change quiet code that barely runs. Those edits save almost zero machine time.

Waiting-line math shows the exact cost. When AI edits arrive faster than people can review them, the review line grows without end.

Even when arrivals stay below human speed, merged good edits equal reviewed edits times the valid share. If only 20% of AI edits are valid (assumed), four out of five human reviews add zero value.

## Why does an automatic pre-review filter multiply human review output?

Human attention is scarce and slow. Computer checking is fast and repeatable.

Placing a four-step automatic filter before human review removes most broken edits before any engineer sees them.

The filter runs four checks in order. First, it turns code into a runnable program. Second, it runs small and multi-part automated tests.

Third, it scans code structure without running it. Fourth, it times a speed test to confirm real savings.

Consider a worked example using assumed inputs. Suppose 25% of raw edits are valid, the filter keeps 95% of good edits, and 3% of bad edits slip past (assumed).

The valid share reaching engineers jumps from 25% to **91.3%** (assumed). Engineers read only 26% as many edits and approve over **3.6 times** as many good changes per hour (assumed).

## Why does blind code scanning waste machine time on the wrong functions?

Processor use across millions of functions is heavily uneven. A tiny handful of busy functions burn almost all fleet electricity and processor cycles. Most functions barely run.

Processor cores saved equal total fleet cores times a function's work share times the fraction cut. Speeding up a quiet function saves almost nothing.

Google's ECO system (`arXiv:2605.16517`) measures live machines continuously to rank functions by real processor share. It then writes, builds, tests, and times edits only on the busiest code before any human sees an edit bundle.

## Why do multi-file library upgrades collapse without fixed structure checks?

Upgrading a shared library touches many linked files. Every file must succeed for the upgrade to build cleanly.

If one edit fails with a 20% chance across 10 linked files (assumed), clean-run odds drop to **10.7%** (assumed). Nine out of ten upgrades break.

The multi-agent migration paper (`arXiv:2603.27296`) cuts errors by separating fixed structure analysis from AI editing. Classical tools extract exact function-call maps and data types first.

Checked rule sheets list proven mappings. The AI edits only inside scoped boundaries, followed by automatic tests.

The paper reports two measured results. Migrated TensorFlow-to-JAX programs ran **6.4x to 8x faster** (measured). In JUnit upgrades, **87%** of generated commits were accepted with zero human edits (measured).

## Why can checked code still fail in live data centers?

Three failure points remain even with automatic pre-checks. Weak tests let subtle bugs slip into live services.

Tidy timing tests can miss messy live traffic and burn more real processor cores. Finally, old libraries often rely on unwritten side effects that engineers must document before automated upgrades are safe.

## What would prove this explanation wrong?

Send unguided AI edits directly to human reviewers and compare merged processor savings per reviewer hour against a profiled, test-gated pipeline.

If unguided edits match or beat the gated pipeline on merged savings and clean multi-file upgrades, pre-review filtering adds no value.
