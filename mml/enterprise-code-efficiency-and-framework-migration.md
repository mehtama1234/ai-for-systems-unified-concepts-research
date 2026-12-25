---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Faster AI Code Writing Stalls Large Teams Unless Automatic Checks Come First

Large software companies run hundreds of millions of lines of code across huge server fleets. Pointing an unguided AI writer at that code can slow a team down instead of speeding it up.

## Why does writing code faster bury human reviewers in broken drafts?

Every code change must be read and approved by a human engineer before it ships. Human review time is a hard physical limit.

An unguided AI writes drafts far faster than people can read them. Many drafts break hidden build rules or fail tests. Others edit quiet code that barely runs.

Suppose only 20 percent of unguided drafts are safe and useful (Assumed). Then four out of every five human reviews add zero value to the fleet.

Senior engineers spend all day rejecting broken edits. Fewer real fixes ship than before.

## Why does an automatic pre-review check multiply human output?

Computer checks are fast and repeatable, while human attention is scarce. Putting an independent automatic gate before human reviewers blocks broken drafts early.

Google's ECO system runs four automatic steps in strict order. First, it builds the code so basic code errors stop at once. Second, it runs small and full system tests to confirm identical behavior.

Third, it reads code structure without running it to flag known mistakes. Fourth, it times the code on small tests to confirm real savings.

Consider an illustrative case (Assumed). Suppose 25 percent of raw drafts are valid, the gate keeps 95 percent of good drafts, and 3 percent of bad drafts slip past (Assumed).

The share of valid drafts reaching engineers jumps from 25 percent to 91.3 percent (Assumed). Engineers read only 26 percent as many drafts. They approve over 3.6 times as many good changes per hour (Assumed).

## Why does blind code scanning waste effort on the wrong functions?

In a huge code base, machine time is never spread evenly. A tiny handful of busy functions burn most of the fleet's electricity and processor cores. Most functions barely run at all.

Picking code at random lands almost every edit on quiet functions. Even a huge local speedup there frees almost zero fleet capacity.

Google ECO avoids this waste by measuring live servers continuously. It ranks every function by the exact share of fleet processor cores it consumes. Automated editing targets only the busiest functions, so every approved change frees real server capacity.

## Why do multi-file framework upgrades collapse without exact structure maps?

Moving software from an older shared library to a newer one rarely touches one file. Suppose an upgrade spans 10 linked files, and each single file edit has a 20 percent chance of error (Assumed).

Every file must succeed for the upgrade to build. The chance all 10 files pass cleanly drops to 10.7 percent (Assumed). Roughly nine out of ten upgrades fail and dump messy repairs onto engineers.

A structured migration system fixes this by splitting exact analysis from AI editing. First, fixed tools map exactly which function calls which across every file. Second, engineers supply a written rule sheet of checked translation steps.

Third, the AI edits only inside those strict boundaries, and automatic tests check every file.

In the cited study, this structured process delivered strong measured results. Across JUnit testing upgrades, 87 percent of generated change bundles landed with zero manual edits (Measured). Across TensorFlow-to-JAX upgrades, migrated programs ran 6.4x to 8x faster (Measured).

## Why can checked code still fail in live data centers?

Automatic gates catch only the errors their tests actually cover.

If tests miss an edge case, subtle bugs slip past the gate and return to engineers later. If small timing tests use tidy inputs unlike real fleet traffic, a change can look fast in testing and burn more cores in live use. Old libraries can also hide unwritten side effects missing from rule sheets.

## Why might this explanation be wrong, and how can we test it?

Give an unguided single AI writer and the checked ECO-plus-rule-sheet setup the exact same number of human reviewer hours. Measure total processor cores saved across the fleet and the share of changes that land with zero rework.

If the unguided writer matches or beats the checked setup on both numbers, then pre-review automatic gates are not needed.

## Pinned Sources

- Primary survey: `research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md` (SHA-256: `ddb04e0240b66d3c...`).
- Primary papers: `arXiv:2605.16517` (Google ECO), `arXiv:2603.27296` (structured framework migration), and `arXiv:2602.15241`.
- Partha Ranganathan commentary: `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
- Verification lab: `labs/lab05_enterprise_code_migration.py`.
- Limits of evidence: Automatic checks do not replace human design review or catch logic errors missing from existing tests.
