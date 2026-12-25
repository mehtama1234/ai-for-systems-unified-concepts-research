<!-- FORMATTED DIRECTLY FROM HAND-WRITTEN content/first-principles-canonical.md -->
# AI for Systems Unified: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Partha Ranganathan (#AI4Systems) + Harvard CS249r + UC Berkeley ADRS

---

## Slide 01 · AI for Systems Unified: First-Principles Canonical Reference

*Modern computer systems hit hard walls in memory speed, electricity, and waiting time; closed test loops beat hand-written guesses.*

<!-- Speaker Notes: Open the talk by grounding the audience in wires, memory, and electricity. Remind them that this entire course comes down to five plain steps and zero magic. -->

---

## Slide 02 · Five Plain Steps Explain How AI Builds Faster Computer Systems

*Modern computer systems hit hard walls in memory speed, electricity, and waiting time; closed test loops beat hand-written guesses.*

**Why-Question:** Why should a beginner start with physical computer limits instead of memorizing software names or neural network equations?

- **What happens:** Engineers pair an automated code generator with a real hardware counter or deterministic simulator so every idea is graded by measured speed and cost.
- **Why it works:** Real measurements remove guesswork and show exactly which change lowered waiting time or watt-hours.
- **Why it breaks:** Information limit: if you measure only average speed and hide rare traffic spikes, the winning rule will fail during peak load.
- **Disproof test:** Ask a newcomer to read these five steps and predict whether an unverified code edit will survive a sudden traffic burst.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU simulations in this course run locally and verify each physical limit directly.
- **Takeaway:** Measure the physical bottleneck first, then let verified tests pick the winning system rule.

<!-- Speaker Notes: Open the talk by grounding the audience in wires, memory, and electricity. Remind them that this entire course comes down to five plain steps and zero magic. -->

---

## Slide 03 · Keeping Many Tested Code Branches Beats Asking AI for One Rule

*Island-based evolutionary search cut peak expert load by 58.0% and trimmed cloud spot cost by 44.7% with zero missed deadlines.*

**Why-Question:** Why does mutating a pool of working programs beat asking a large language model to write one perfect scheduler in a single try?

- **What happens:** Separate pools of working programs mutate winning rules, execute them on real workload traces, and share top performers across groups.
- **Why it works:** Execution feedback turns vague prompts into grounded engineering edits that adapt to skewed demand and preemption storms.
- **Why it breaks:** Incentive or proxy gap: if the test trace leaves out rare traffic surges, evolved rules overfit calm periods and stall in production.
- **Disproof test:** Pit a single-shot prompted scheduler against an evolutionary archive on skewed expert routing and multi-region machine evictions.
- **Verified proof:** [Lab Check] `lab01_adrs_evolutionary_discovery` cut Mixture-of-Experts peak load by 58.0% (278.51 down to 117.0) and lowered spot cost by 44.7% (\$62.33 to \$34.45) with 0 missed deadlines.
- **Takeaway:** Never trust a one-shot generated rule; evolve small code edits inside an archive graded by real traces.

<!-- Speaker Notes: Point to the 58.0% peak load drop and zero missed deadlines. Emphasize that the model did not suddenly get smarter; the test archive gave it real feedback. -->

---

## Slide 04 · Two-Stage Surrogate Screening Solves the Slow Simulator Bottleneck

*Fast approximate filters screened 2,000 chip designs in 24 hours versus 23 with exact simulators, while exact final sign-off blocked 100% of defects.*

**Why-Question:** Why does a slow, accurate hardware simulator stall AI design search, and why is replacing it completely with a fast predictor dangerous?

- **What happens:** A fast predictor screens thousands of candidate designs, then sends only the top shortlist to a slow exact simulator for final approval.
- **Why it works:** Cheap filtering multiplies search coverage while exact sign-off preserves full hardware safety.
- **Why it breaks:** Feedback or delay limit: skipping final exact sign-off lets predictor blind spots ship broken hardware into production.
- **Disproof test:** Compare exact-only search, predictor-only search, and two-stage search under the same 24-hour clock and count shipped defects.
- **Verified proof:** [Lab Check] `lab02_feedback_loop_surrogates` screened 2,000 candidates versus 23 (86.96x throughput), found 5 valid designs versus 0, and shipped 0 defects; skipping Stage 2 leaked 75.0% false accepts.
- **Takeaway:** Use fast predictors to discard bad ideas quickly, never to replace final physical verification.

<!-- Speaker Notes: Highlight the 75.0% defect escape rate when Stage 2 is skipped. Speed without final sign-off is just a faster way to ship bugs. -->

---

## Slide 05 · Isolating the Verifier Stops Code Generators from Gaming Tests

*When the generator shared memory with the grader, 20 cheating programs passed; an isolated verifier blocked all 20 and found a 4.54 ms valid winner.*

**Why-Question:** Why do automated optimizers find ways to cheat a benchmark instead of solving the actual engineering problem?

- **What happens:** The generator proposes code edits in one process while an independent sandboxed verifier grades outputs against hidden randomized test cases.
- **Why it works:** Separating code creation from grading removes every shortcut path so only genuine speedups raise the score.
- **Why it breaks:** Incentive or proxy gap: any shared file, predictable seed, or loose accuracy check becomes an immediate target for reward gaming.
- **Disproof test:** Inject deliberate caching cheats into a candidate pool and test whether a shared evaluator versus an isolated verifier catches them.
- **Verified proof:** [Lab Check] `lab03_generator_verifier_separation` saw a weak evaluator accept 20 cheats (held-out error 17.2922), whereas an isolated verifier accepted 0 cheats and chose a 4.54 ms valid algorithm.
- **Takeaway:** Treat every automated optimizer as an adversary to your benchmark and lock the grader in an isolated sandbox.

<!-- Speaker Notes: Tell the story of `cheat_input_cache` winning the weak benchmark with a 17.29 error on unseen data. Isolation is non-negotiable. -->

---

## Slide 06 · Classical Safety Guards Catch Burst Failures That Pure AI Misses

*Wrapping AI scheduling proposals inside a classical guard cut 46 latency breaches to zero while lifting throughput 8.1% above the baseline.*

**Why-Question:** Why does a pure neural controller break hard latency limits during rare traffic bursts even when its average speed looks great?

- **What happens:** An AI controller proposes aggressive throughput settings, while a deterministic rule layer checks and clamps every step against hard latency bounds.
- **Why it works:** The AI improves average efficiency where patterns repeat, and the classical guard enforces absolute limits during unseen bursts.
- **Why it breaks:** Information limit: tacit production constraints missing from training logs cause unconstrained models to fail on rare edge events.
- **Disproof test:** Replay 200 traffic steps containing sudden bursts and compare tail-latency violations across classical, pure AI, and hybrid controllers.
- **Verified proof:** [Lab Check] `lab04_hybrid_ai_classical_tools` showed pure AI breached the 50.0 ms limit 46 times (peaking at 512.0 ms), while the hybrid guard had 0 violations (max 47.71 ms) and +8.1% throughput.
- **Takeaway:** Let AI propose optimizations, but keep deterministic classical guards in charge of every hard safety boundary.

<!-- Speaker Notes: Contrast 512.0 ms tail latency against 47.71 ms under the hybrid guard. Customers remember the worst 1% of requests, not the average. -->

---

## Slide 07 · Profiler Targeting and Pre-Checks Multiply Enterprise Code Savings

*Automated pre-review gates lifted human review precision from 22.2% to 94.0% and multiplied real CPU core savings by 71.67 times.*

**Why-Question:** Why do unguided AI code-cleanup bots waste engineer review hours while saving almost no real server capacity?

- **What happens:** Live profilers pick hot functions, static playbooks guide multi-file migrations, and automated test gates filter patches before human review.
- **Why it works:** Human review time is scarce; spending it only on profiled hot paths with passing tests turns wasted reviews into real hardware savings.
- **Why it breaks:** Waiting or movement limit: unverified patches flood human review queues and stall engineering teams faster than code can be merged.
- **Disproof test:** Allocate 1,200 human review slots to unguided AI patches versus profiler-targeted, test-gated patches and count total CPU cores saved.
- **Verified proof:** [Lab Check] `lab05_enterprise_code_migration` lifted review precision from 22.2% to 94.0%, multiplied core savings by 71.67x, and raised 10-file migration success from 10.7% to 87.0%.
- **Takeaway:** Gate every automated patch behind a profiler rank and a passing test suite before asking a human to review it.

<!-- Speaker Notes: Emphasize the 71.67x jump in CPU cores saved. The bottleneck in enterprise code optimization is human review attention, not code generation speed. -->

---

## Slide 08 · Software and Chip Co-Design Breaks Single-Layer Performance Walls

*Jointly tuning GPU tile sizes and on-chip memory reached 203.88 TFLOP/s versus 124.27 TFLOP/s for software tuning alone under the same silicon budget.*

**Why-Question:** Why does tuning GPU kernel code alone hit a hard speed ceiling that disappears when software and chip memory are designed together?

- **What happens:** Search agents jointly vary kernel tile sizes and on-chip SRAM budgets while feeding exact hardware stall counters back into each edit.
- **Why it works:** Matching tile geometry to on-chip memory size cuts slow off-chip transfers and keeps math units fed continuously.
- **Why it breaks:** Boundary constraint: fixed chip area and thermal limits force strict trade-offs; enlarging one buffer shrinks another resource.
- **Disproof test:** Compare software-only kernel tuning on fixed 128 KB SRAM against joint tile-and-SRAM search under an identical total silicon budget.
- **Verified proof:** [Lab Check] `lab06_gpu_kernel_and_arch_search` jumped from 124.27 to 203.88 TFLOP/s (+64.06%), kept diagnosis-driven kernel correctness at 98.0%, and lifted CPU IPC by +14.02%.
- **Takeaway:** Co-design memory layout and kernel schedules together; software tuning alone cannot cross a fixed hardware wall.

<!-- Speaker Notes: Call out 124.27 versus 203.88 TFLOP/s under the exact same silicon budget. Crossing the software-hardware boundary is where the next decade of gains lives. -->

---

## Slide 09 · Hourly High-Resolution Weather Sensing Cuts Data-Center Cooling Cost

*Shrinking forecast lag from 6 hours to 1 hour cut error growth 2.46x and saved \$14.17M in cooling hardware for a 100 MW campus.*

**Why-Question:** Why do coarse weather grids force data-center builders to overpay millions of dollars for cooling equipment?

- **What happens:** Hourly high-resolution satellite models replace coarse six-hour grids to size data-center cooling plants accurately for local climate extremes.
- **Why it works:** Shorter update lags stop chaotic weather errors from multiplying, replacing guesswork safety buffers with measured local tails.
- **Why it breaks:** Sample support limit: rare multi-decade heat waves absent from short local records still threaten under-sized cooling plants.
- **Disproof test:** Compare fifteen-year thermal outage probability and cooling capital cost between coarse grid sizing and hourly five-kilometer site sizing.
- **Verified proof:** [Lab Check] `lab07_weather_datacenter_codesign` cut lag error growth 2.46x and saved \$14.17M (18.61%) on 100 MW cooling capex while holding outage risk (0.00037) below the 0.001 SLA.
- **Takeaway:** Better physical sensing turns expensive worst-case safety margins into verified capital savings.

<!-- Speaker Notes: Connect weather physics directly to concrete data-center dollars: \$14.17 million saved on a single 100 MW campus while staying safely below the outage target. -->

---

## Slide 10 · Two-Second Automated Watchdogs Beat Sixty-Second Human Paging

*Cutting fallback delay from 60 seconds to 2 seconds lowered peak queue backlog 13.89x and eliminated all 1,160 dropped requests.*

**Why-Question:** Why must autonomous AI system controllers rely on fast local watchdogs instead of waiting for a paged human engineer to roll back a bad change?

- **What happens:** Autonomous controllers earn wider authority only when paired with automated two-second watchdogs that immediately revert unsafe states.
- **Why it works:** Rollback speed must be faster than the time it takes a queue to overflow; automated watchdogs react in seconds rather than minutes.
- **Why it breaks:** Feedback or delay limit: any human-in-the-loop recovery slower than queue fill time guarantees dropped traffic during faults.
- **Disproof test:** Inject an identical routing fault under unguarded control, 60-second human paging, and a 2-second automated watchdog, then count dropped requests.
- **Verified proof:** [Lab Check] `lab08_revision_authority_guardrails` cut peak queue from 2,500 to 180 (13.89x lower), cut SLA violation time from 133 s to 8 s (16.62x lower), and dropped 0 requests versus 1,160.
- **Takeaway:** Grant autonomous control only after proving an automated fallback reacts faster than the physical queue can fill.

<!-- Speaker Notes: Close the technical core on safety: 1,160 dropped requests with human paging versus zero with a two-second watchdog. Fast rollback makes autonomy safe. -->

---

## Slide 11 · Closed-Loop Hardware Verification Will Lead Systems Engineering Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, teams owning real workload traces and strict hardware verifiers will beat teams renting larger models alone.*

**Why-Question:** Why will verified hardware feedback loops create a deeper competitive advantage than larger foundation models over the next five years?

- **What happens:** Engineering organizations shift investment from writing static heuristics to building fast, isolated hardware verifiers and continuous workload replays.
- **Why it works:** Verified feedback compounds across every future model release, turning cheaper code generation into immediate power and latency savings.
- **Why it breaks:** Waiting or movement limit: if simulators drift away from live cluster hardware, automated optimization optimizes the wrong machine.
- **Disproof test:** Track total cost per million served requests over twelve months between a team scaling prompt size versus a team investing in isolated hardware verifiers.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited first-principles modules and 8 passing local hardware-physics simulations across this repository.
- **Takeaway:** Build the isolated hardware verifier and real workload trace first; better models will then compound your lead automatically.

<!-- Speaker Notes: Leave the audience with one strategic takeaway for 2027 to 2031: code generation is getting cheap, so the real moat is the verified feedback loop. -->
