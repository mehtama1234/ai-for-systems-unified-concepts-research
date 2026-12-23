# Enterprise Code Efficiency and Framework Migration

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** queue, filter, hotspot, playbook, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can faster automatic code writing still slow down a software team, and what change keeps human reviewers from drowning in broken drafts?

Fast code writers flood the review queue when most drafts fail hidden rules. Putting an automatic check before human eyes acts as a filter that blocks broken edits early. Targeting a busy hotspot and following a clear playbook keeps each edit small and safe. This answer changes if the automatic check misses real errors, because faulty edits then slip straight back into the human queue.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Engineering teams replaced unguided single-agent rewrites with profiler-guided targeting (Google ECO, arXiv:2605.16517) and multi-agent static-analysis plus playbook migration (arXiv:2603.27296), inserting automated build, test, and benchmark gates before human code review.
2. **Why it helps:** Automated compilation, unit tests, and profiler measurements reject broken or zero-impact diffs before they enter the human review queue, cutting reviewer arrival rate while raising the share of valid patches that reach engineers; static call graphs and explicit migration playbooks shrink per-file edit error rates so multi-file changes pass without manual rework.
3. **Why that matters:** Human review capacity is a hard queueing bottleneck; filtering noisy drafts before review removes wasted waiting and inspection work, allowing fleets to land normalized CPU core savings and high unmodified commit rates (87% on JUnit, 6.4x-8x speedups on TensorFlow-to-JAX).
4. **Simple picture:** A busy restaurant kitchen stops sending unbaked dishes to the head chef to taste; a line timer and thermometer reject undercooked plates first so the chef only inspects plates ready to serve.
5. **What would disprove it:** If an unguided single-agent rewriter without pre-review build/test/profiler gating matches or exceeds the merged normalized CPU core savings and unmodified commit rate of gated ECO and playbook pipelines under identical human reviewer hours, this explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A city permit office receives five times more building plans after a drafting tool speeds up drawing. Adding an automatic checklist that rejects missing signatures and wrong dimensions before a human inspector opens the folder clears the backlog and raises approval speed.
- **Where the analogy breaks:** A permit checklist only verifies static form rules, whereas production code edits must preserve dynamic runtime behavior, concurrency invariants, and fleet-wide CPU profiles under live traffic.
- **Boundary / counterexample:** When automated test suites have low coverage or microbenchmarks do not reflect production inputs, invalid or regressing patches pass the automated filter and force human engineers back into manual debugging.
- **Transfer puzzle:** A hospital deploys an automated system that drafts insurance appeal letters ten times faster than staff nurses, who must sign every letter before mailing. Most drafts cite outdated policy codes, so nurses spend all day rejecting letters and fewer appeals get sent than before. *Why did total approved appeals drop despite faster drafting, and what concrete guard fixes the bottleneck?*
  - *Strong answer:* Identifies nurse sign-off capacity as a finite queue flooded by low-precision drafts, and proposes an automated policy-code lookup and completeness check before nurses inspect any letter, prioritizing high-value claims.
  - *Common misconception:* Assumes generating even more draft letters per hour will eventually raise the number of mailed appeals.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Google ECO (Warehouse-Scale Code Optimizer)** (profiling-guided hotspot targeting paired with pre-review build, test, and benchmark filtering (arXiv:2605.16517)), **Generator-Verifier Separation** (the rule that the model writing a draft never certifies its own check (arXiv:2602.15241)), **Static-Analysis + Playbook Migration** (extracting exact code structure and applying verified translation rules before testing (arXiv:2603.27296)), **Normalized CPU Core Savings** (fleet-wide compute capacity freed by speeding up a verified hotspot)
- **Source:** `research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md` (SHA-256: `141e728738eed25d…`)
- **What proof does not establish:** The simulation and cited results do not prove that automated gates eliminate the need for human architectural review or catch semantic bugs absent from existing test suites.
