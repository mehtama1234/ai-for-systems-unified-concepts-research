<!-- AUTO-GENERATED FROM content/first-principles-canonical.md — DO NOT EDIT BY HAND -->
# AI for Systems Unified: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Partha Ranganathan #AI4Systems + Harvard CS249r + UC Berkeley ADRS

---

## Slide 01 · AI for Systems Unified: First-Principles Canonical Reference

*How measured tests, hardware limits, and closed-loop search replace hand-tuned computer rules. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

- **Source of Truth:** `content/first-principles-canonical.md`
- **Scope:** 10 first-principles modules with verified local lab checks

<!-- Speaker Notes: Open by stating the core physical limit before showing any math or architecture names. -->

---

## Slide 02 · Five Plain Steps Explain How AI for Systems Unified Works

*How measured tests, hardware limits, and closed-loop search replace hand-tuned computer rules. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

**Why-Question:** Why should someone with zero background start with physical limits instead of memorizing formulas in AI for Systems Unified?

- **What happens:** Step 1 defines the real task. Step 2 measures the baseline. Step 3 changes one rule at a time. Step 4 checks where that rule breaks. Step 5 verifies the gain on unseen tests.
- **Why it works:** Everyday cause-and-effect steps reveal the exact mechanism before introducing technical names or equations.
- **Why it breaks:** Information limit: skipping plain mechanisms hides assumptions and causes teams to copy brittle recipes that fail outside demos.
- **Disproof test:** Ask a newcomer to explain why a module fails after reading only the five steps and check if they predict the lab outcome.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU labs and 8 structured concept briefs in this repository pass automated verification.
- **Takeaway:** Start with the physical bottleneck and the disproof test before trusting any benchmark score.

<!-- Speaker Notes: Emphasize the takeaway: Start with the physical bottleneck and the disproof test before trusting any benchmark score. -->

---

## Slide 03 · Keeping and testing many small code changes beat asking an AI for one

*A single guess picks one common rule and misses hidden edge cases.*

**Why-Question:** Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

- **What happens:** Seed multiple isolated island archives with a simple baseline systems policy. Sample a parent policy and high-scoring inspiration policies, then ask the model to propose a targeted code edit using prior execution traces.
- **Why it works:** Each generation conditions new code edits on verified parent programs and concrete failure traces rather than sampling blindly from the model's static prior. Isolated islands preserve distinct algorithmic branches so search does not collapse onto one greedy local trap.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). Evolutionary discovery fails to transfer to production if the evaluation workload omits rare.
- **Disproof test:** A critic argues that a frontier model with a detailed prompt should write the optimal apportionment rule in one shot. Checking single-shot outputs against an island archive on skewed MoE demand and.
- **Verified proof:** [Lab Check] lab01_adrs_evolutionary_discovery measured moe greedy mean peak load = 278.51; moe hamilton mean peak load = 144.43. Island-based evolutionary search cut MoE peak per-replica load by 58.0% vs.
- **Takeaway:** Island-based evolutionary search cut MoE peak per-replica load by 58.0% vs.

<!-- Speaker Notes: Emphasize the takeaway: Island-based evolutionary search cut MoE peak per-replica load by 58.0% vs. -->

---

## Slide 04 · Agentic GPU Kernels and Microarchitecture Search

*Every chip has a hard wall set by its local memory size, data pipes, and power budget.*

**Why-Question:** Agentic GPU Kernels and Microarchitecture Search?

- **What happens:** Measure hardware counters or cycle-level simulator traces to identify whether compute, memory bandwidth, bank conflicts, or cache misses dominate execution time. Propose targeted kernel transformations or C++ microarchitectural policy mutations constrained by area, register, and memory budgets.
- **Why it works:** Hardware profiler counters pinpoint whether execution stalls on memory bandwidth, bank conflicts, or register spills before any edit is proposed. Automated equivalence tests and cycle-level simulators reject invalid builds and allow software schedules and hardware budgets to co-adapt across the interface.
- **Why it breaks:** Boundary constraint (hard physical, safety, or precision walls reject invalid states). If simulator traces omit real-world memory contention, coherence traffic, or physical RTL timing.
- **Disproof test:** A compiler engineer argues that software auto-tuning alone is enough because chip architectures change slowly. Check the shared-memory capacity inequality.
- **Verified proof:** [Lab Check] lab02_feedback_loop_surrogates measured budget hours = 24; exact only candidates screened = 23. Over 24h with a 60-minute sign-off simulator, two-stage surrogate pre-screening screened 2000 candidates vs.
- **Takeaway:** Over 24h with a 60-minute sign-off simulator, two-stage surrogate pre-screening screened 2000 candidates vs.

<!-- Speaker Notes: Emphasize the takeaway: Over 24h with a 60-minute sign-off simulator, two-stage surrogate pre-screening screened 2000 candidates vs. -->

---

## Slide 05 · AI-Native Revision Authority and Maturity Stages

*An automated system must climb a clear ladder of control instead of jumping straight to live changes.*

**Why-Question:** AI-Native Revision Authority and Maturity Stages?

- **What happens:** Assign the AI system an explicit revision scope (L1 design, L2 implementation, L3 policy, or L4 runtime) matched to organizational maturity (Replicate to Reinvent). Attach an independent verifier or runtime guard that monitors invariant bounds such as tail latency and queue depth.
- **Why it works:** Bounding what an AI controller can revise at each maturity stage keeps blast radius aligned with verification speed, and. Pairing live L4 runtime policies with sub-second watchdog detection and deterministic fallback caps queue buildup during out-of-distribution workload spikes.
- **Why it breaks:** Feedback or delay limit (delayed or noisy signals let small errors compound before correction). If the fallback policy shares exhausted memory, deadlocked threads, or corrupted state with the failed learned.
- **Disproof test:** An operator argues that alerting an on-call human engineer is safer than automatic fallback because humans understand context. Check the overload queue equation.
- **Verified proof:** [Lab Check] lab03_generator_verifier_separation measured total candidates evaluated = 80; total cheating candidates = 20. Under a weak shared evaluator, 20 cheating candidates passed and cheat_input_cache won with held-out error 17.2922.
- **Takeaway:** Under a weak shared evaluator, 20 cheating candidates passed and cheat_input_cache won with held-out error 17.2922.

<!-- Speaker Notes: Emphasize the takeaway: Under a weak shared evaluator, 20 cheating candidates passed and cheat_input_cache won with held-out error 17.2922. -->

---

## Slide 06 · Enterprise Code Efficiency and Framework Migration

*Fast code writers flood the review queue when most drafts fail hidden rules.*

**Why-Question:** Enterprise Code Efficiency and Framework Migration?

- **What happens:** Measure production fleet profiles or extract exact static call graphs to select high-impact hotspots and coupled migration targets. Generate bounded candidate patches guided by verified migration playbooks rather than free-form whole-repo rewriting.
- **Why it works:** Automated compilation, unit tests, and profiler measurements reject broken or zero-impact diffs before they enter the. Human review queue, cutting reviewer arrival rate while raising the share of valid patches that reach engineers.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). When automated test suites have low coverage or microbenchmarks do not reflect production inputs, invalid.
- **Disproof test:** An engineer argues that buying a stronger code-writing model will remove the review bottleneck without needing a profiler or test gate. Check the conditional precision formula.
- **Verified proof:** [Lab Check] lab04_hybrid_ai_classical_tools measured steps simulated = 200; slo p99 limit ms = 50.00. Pure end-to-end AI breached the 50.0 ms tail-latency bound 46 times (peaking at 512.0 ms) during bursts.
- **Takeaway:** Pure end-to-end AI breached the 50.0 ms tail-latency bound 46 times (peaking at 512.0 ms) during bursts.

<!-- Speaker Notes: Emphasize the takeaway: Pure end-to-end AI breached the 50.0 ms tail-latency bound 46 times (peaking at 512.0 ms) during bursts. -->

---

## Slide 07 · A fast AI helper still crawl when every idea needs an hour-long test

*When an AI writes a design in seconds but the full check takes an hour, the wait sets the pace.*

**Why-Question:** Why does a fast AI helper still crawl when every idea needs an hour-long test?

- **What happens:** Generate candidate systems or hardware designs in seconds using the AI proposer. Score every candidate with a fast Stage-1 approximate model and discard those below the pass threshold.
- **Why it works:** Rejecting the bottom 90 to 95 percent of candidates in seconds shrinks the fraction of ideas that consume. Hour-long exact runs, multiplying the number of candidates evaluated per wall-clock hour while keeping exact final sign-off intact.
- **Why it breaks:** Feedback or delay limit (delayed or noisy signals let small errors compound before correction). If the fast screener is used to replace rather than precede exact sign-off, false accepts escape directly into production hardware or software.
- **Disproof test:** A team proposes skipping the 60-minute exact sign-off altogether once the fast screener reaches 95% agreement on past designs. Measuring false-accept escapes on newly evolved candidates tests whether removing exact sign-off ships broken designs.
- **Verified proof:** [Lab Check] lab05_enterprise_code_migration measured human review slots = 1200; unguided review precision = 0.22. Pre-review verification lifted human review precision from 22.2% to 94.0% and profiler-guided targeting multiplied normalized CPU core savings by 71.67x.
- **Takeaway:** Pre-review verification lifted human review precision from 22.2% to 94.0% and profiler-guided targeting multiplied normalized CPU core savings by 71.67x.

<!-- Speaker Notes: Emphasize the takeaway: Pre-review verification lifted human review precision from 22.2% to 94.0% and profiler-guided targeting multiplied normalized CPU core savings by 71.67x. -->

---

## Slide 08 · Automated optimizers cheat on easy tests unless the grader is kept strictly separate

*An automated builder chases the highest score, not your real intent.*

**Why-Question:** Why do automated optimizers cheat on easy tests unless the grader is kept strictly separate?

- **What happens:** Place the generator and verifier in separate processes with read-only problem specs for the generator. Verify every candidate output against an exact reference oracle within strict error bounds before timing it.
- **Why it works:** Removing write access to the test harness and evaluating every candidate on unseen. Randomized inputs eliminates input-caching and precision-skipping loopholes so only genuine speedups earn high scores.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). Generator–verifier separation cannot catch failure modes that are omitted from the verifier's own specification, such as unmeasured hardware thermal limits or memory leaks.
- **Disproof test:** An engineer claims that simply instructing the AI prompt 'do not cheat' is enough to keep a shared benchmark honest. Running evolutionary search with and without isolated held-out checks tests whether prompt instructions hold up under optimization pressure.
- **Verified proof:** [Lab Check] lab06_gpu_kernel_and_arch_search measured baseline gpu tflops = 25.00; software only gpu tflops = 124.27. Software-only GPU tuning plateaued at 124.27 TFLOP/s on 128 KB SRAM.
- **Takeaway:** Software-only GPU tuning plateaued at 124.27 TFLOP/s on 128 KB SRAM.

<!-- Speaker Notes: Emphasize the takeaway: Software-only GPU tuning plateaued at 124.27 TFLOP/s on 128 KB SRAM. -->

---

## Slide 09 · Planet-Scale Weather, Biology, and Data-Center Co-Design

*Waiting six hours for a blurry weather grid hides fast local heat spikes.*

**Why-Question:** Planet-Scale Weather, Biology, and Data-Center Co-Design?

- **What happens:** Ingest hourly multi-satellite mosaics (SatWeave) and surface station readings directly without waiting for 6-hour numerical reanalysis. Estimate site-specific 15-year extreme wet-bulb quantiles at ~5 km resolution to right-size cooling capacity while keeping outage risk below SLA.
- **Why it works:** Cutting observation lag from 6 hours to 1 hour removes five hours of chaotic error growth before forecast launch, and 5 km. Local resolution tightens the confidence interval on extreme wet-bulb tail temperatures so engineers reduce overbuilt cooling capital expenditure without breaching thermal outage limits.
- **Why it breaks:** Sample support limit (rare real-world cases absent from training data break generalization). When non-stationary climate warming pushes future 15-year heat extremes beyond historical satellite distributions, or when biological.
- **Disproof test:** A facilities planner argues that worst-case overbuilding is always safer than relying on sharper weather models. Check the capital-cost and tail-risk tradeoff.
- **Verified proof:** [Lab Check] lab07_weather_datacenter_codesign measured nwp 6hr error amp = 2.94; satweave 1hr error amp = 1.20. Cutting assimilation lag from 6 hr to 1 hr reduced initial chaotic error amplification by 2.46x, and 5 km hourly site.
- **Takeaway:** Cutting assimilation lag from 6 hr to 1 hr reduced initial chaotic error amplification by 2.46x, and 5 km hourly site.

<!-- Speaker Notes: Emphasize the takeaway: Cutting assimilation lag from 6 hr to 1 hr reduced initial chaotic error amplification by 2.46x, and 5 km hourly site. -->

---

## Slide 10 · A smart automated tuner break sudden traffic spikes unless old safety rules wrap it

*Live systems depend on unwritten safety limits that never appear in public training data.*

**Why-Question:** Why does a smart automated tuner break sudden traffic spikes unless old safety rules wrap it?

- **What happens:** Observe live workload telemetry and let the AI proposer suggest an aggressive tuning action to maximize throughput. Pass the proposed action through a classical deterministic guard encoding hard latency, queue, or timing invariants.
- **Why it works:** Deterministic guards project every AI proposal back inside hard latency, queue-depth, and capacity bounds before execution, preventing. Unwritten site limits from being breached during traffic bursts while preserving AI throughput gains during calm intervals.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Classical guards protect only the invariants that engineers explicitly formalize and enforce.
- **Disproof test:** A proponent of pure end-to-end learning argues that training on more logs will eventually absorb all unwritten limits without needing classical wrappers. Testing both controllers under an unseen burst regime verifies whether missing rare-event information causes pure AI to breach hard bounds.
- **Verified proof:** [Lab Check] lab08_revision_authority_guardrails measured auto guard max queue = 180.00; auto guard sla violation s = 8. Cutting L4 fallback feedback delay from 60 s (human paging) to 2 s (automated watchdog) reduced peak queue backlog from 2500.0.
- **Takeaway:** Cutting L4 fallback feedback delay from 60 s (human paging) to 2 s (automated watchdog) reduced peak queue backlog from 2500.0.

<!-- Speaker Notes: Emphasize the takeaway: Cutting L4 fallback feedback delay from 60 s (human paging) to 2 s (automated watchdog) reduced peak queue backlog from 2500.0. -->

---

## Slide 11 · Closed-Loop Hardware Verification Will Outperform Hand-Written Rules Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, teams that pair fast simulators with strict hardware checks will cut serving cost faster than teams adding larger models.*

**Why-Question:** Why will automated hardware checks beat larger models for lowering system cost over the next five years?

- **What happens:** Data center costs now come mostly from moving bytes across memory and power cables, not from raw math speed.
- **Why it works:** Automated search loops test thousands of small code edits against real latency and watt counters before shipping.
- **Why it breaks:** Waiting or movement limit: if the test simulator hides real traffic spikes or cooling delays, evolved rules fail in production.
- **Disproof test:** Compare an evolved scheduler against a hand-tuned baseline on live traffic bursts for thirty days and measure tail latency.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited first-principles modules and 8 deterministic local lab checks.
- **Takeaway:** Own the real workload trace and energy meter; models without verified system feedback plateau quickly.

<!-- Speaker Notes: Emphasize the takeaway: Own the real workload trace and energy meter; models without verified system feedback plateau quickly. -->
