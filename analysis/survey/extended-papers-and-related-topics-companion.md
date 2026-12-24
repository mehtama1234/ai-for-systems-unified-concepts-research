# Extended Papers & Related-Topics Companion (5 Tracks · 18 Plain-English Concepts)

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> **Writing Standard:** Everyday words only. Zero analogies. Zero clichés. Every acronym defined on first use.

This companion expands Partha Ranganathan's 25-day `#AI4Systems` series with 10 newly fetched primary `arXiv` papers plus deep technical tracks on compilers, memory-safe language migration, optical circuit switches, 800-Volt Direct Current (800 VDC) power racks, and empirical studies of AI agents in production.

- **Total tracks:** 5
- **Total atomic concepts:** 18
- **Honest Partha 25-day status:** 20 pinned days/anchors verified locally; Days 1, 6, 19, 24, and 25 remain explicitly pending until captured.

## Track 1: Honest Coverage Ledger for Partha Ranganathan's 25-Day #AI4Systems Series

*20 pinned days and anchors verified by SHA-256 hash; 5 uncaptured days tracked transparently without guessing.*

### Pinned vs. Pending Day Verification (`information`)
- **Anchor:** Track 1 · Coverage Audit
- **What happens:** Twenty posts and series anchors from Partha Ranganathan's 25-day series are saved locally with exact SHA-256 hashes, while Days 1, 6, 19, 24, and 25 are marked pending.
- **Why it works:** Tracking exact local files prevents quiet omissions and stops summaries from inventing claims for posts that were not yet downloaded.
- **Why it breaks (`information`):** If a team fills missing days from memory or secondhand recaps, errors enter the curriculum and spread to downstream labs.
- **How to prove it wrong:** Run a hash check comparing every cited day against `raw-material/uploaded/linkedin/index.json` and fail the build if any cited day lacks a local file.
- **Verified source:** Pinned ledger in `site/partha-series.html` and `raw-material/uploaded/linkedin/index.json` (124+ mined LinkedIn posts).

### Shortlink Resolution and Seed Paper Extraction (`waiting_or_movement`)
- **Anchor:** Track 1 · Source Hygiene
- **What happens:** LinkedIn posts hide primary papers behind `lnkd.in` redirects; our miner resolves 170 shortlinks into 216 direct academic and engineering URLs.
- **Why it works:** Reading the primary paper directly recovers exact hardware numbers, test conditions, and failure caveats that short social posts omit.
- **Why it breaks (`waiting_or_movement`):** Shortlinks can expire or redirect behind sign-in walls, breaking reproducibility if the underlying paper metadata is not pinned right away.
- **How to prove it wrong:** Re-verify all 82 primary anchor URLs in `phase2_seed_urls.json` and check how many resolve to verifiable arXiv, ACM, IEEE, or Springer records.
- **Verified source:** Pinned in `raw-material/uploaded/linkedin/phase2_seed_urls.json` and `raw-material/frontier-sources/companion-arxiv-seed-papers-digest-2026.md`.

## Track 2: Unpacking the 10 Newly Fetched Primary arXiv Seed Papers

*Direct first-principles breakdown of the verified papers extracted from Partha's seed links (2025–2026).*

### CUDA-L2: Reinforcement Learning for GPU Matrix Kernels (`boundary_constraint`)
- **Anchor:** arXiv:2512.02551 · Dec 2025
- **What happens:** CUDA-L2 trains a Large Language Model (LLM) with Reinforcement Learning (RL) using live Graphics Processing Unit (GPU) runtime as the score across 1,000 half-precision matrix sizes.
- **Why it works:** Real hardware timing teaches the model tile sizes, register blocking, and memory-load schedules that beat hand-tuned `cuBLAS` and `torch.matmul` baselines on many shapes.
- **Why it breaks (`boundary_constraint`):** A kernel tuned for one GPU's register file and cache size can drop in speed when moved to a newer chip generation with different memory ratios.
- **How to prove it wrong:** Compile the top CUDA-L2 kernels on a different GPU architecture without re-tuning and measure percentage drop against vendor `cuBLAS`.
- **Verified source:** Su et al., `arXiv:2512.02551` (2025-12-02), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### SwizzlePerf: Hardware-Aware Memory Layout Optimization (`waiting_or_movement`)
- **Anchor:** arXiv:2508.20258 · Aug 2025
- **What happens:** SwizzlePerf feeds exact cache geometry, memory-access strides, and filtered profiler counters into an AI model so it picks shared-memory swizzle layouts that avoid bank conflicts.
- **Why it works:** Giving the model hardware counters removes blind trial-and-error and points edits straight at the memory stalls slowing the GPU down.
- **Why it breaks (`waiting_or_movement`):** If profiler counters are noisy or missing key stalls like L2 cache thrashing, the model tunes the wrong loop and misses the real bottleneck.
- **How to prove it wrong:** Compare SwizzlePerf with hardware counters enabled versus removed under the same search budget and record speedup difference.
- **Verified source:** Tschand et al., `arXiv:2508.20258` (2025-08-27), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Astra: Multi-Agent Closed-Loop GPU Kernel Tuning (`feedback_or_delay`)
- **Anchor:** arXiv:2509.07506 · Sep 2025
- **What happens:** Astra splits GPU kernel engineering across dedicated coding, correctness-testing, and hardware-profiling agents that iterate until measured speed stops rising.
- **Why it works:** Separating code generation from correctness checks and timing analysis stops one faulty edit from corrupting the whole search.
- **Why it breaks (`feedback_or_delay`):** Repeated compilation and GPU benchmarking take wall-clock time; slow profiling loops cap how many candidate kernels can finish per hour.
- **How to prove it wrong:** Measure total GPU-hours spent per 1% latency gain across diverse operator shapes and check whether search cost exceeds manual tuning.
- **Verified source:** Wei et al., `arXiv:2509.07506` (2025-09-09), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### A3D: Autonomous Multi-Agent Hardware Accelerator Design (`feedback_or_delay`)
- **Anchor:** arXiv:2605.15237 · May 2026
- **What happens:** A3D connects AI agents to High-Level Synthesis (HLS) and Electronic Design Automation (EDA) tools to turn target workloads into working hardware accelerator blocks.
- **Why it works:** Automating pragma tuning, pipeline depth, and memory partitioning lets small teams explore far more microarchitecture options than manual Verilog coding.
- **Why it breaks (`feedback_or_delay`):** Physical synthesis and timing closure take minutes to hours per candidate, creating a severe delay between proposing a change and seeing real silicon area and clock speed.
- **How to prove it wrong:** Compare A3D pre-synthesis estimates against post-place-and-route timing and area reports on a non-trivial accelerator block.
- **Verified source:** Nallathambi et al., `arXiv:2605.15237` (2026-05-14), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

## Track 3: Act I Deep Dive: Compilers (MLGO), C++-to-Rust Migration & Stateless Review

*How learned compiler rules, strict type-checked language migration, and stateless review improve fleet software.*

### MLGO: Learned Function Inlining and Register Allocation in LLVM (`sample_support`)
- **Anchor:** Act I · Compilers
- **What happens:** MLGO replaces fixed hand-written rules inside the Low-Level Virtual Machine (LLVM) compiler with small Reinforcement Learning (RL) models that decide inlining and register placement.
- **Why it works:** The learned model reads whole-function features and trims production binary size by roughly 3% to 7% while improving speed without changing a line of source code.
- **Why it breaks (`sample_support`):** When a new workload or CPU generation differs from the training set, the learned compiler policy can make worse choices than simple rules until retrained.
- **How to prove it wrong:** Evaluate a trained MLGO policy on an out-of-domain benchmark suite and verify whether binary size or throughput regresses.
- **Verified source:** Google LLVM MLGO (`arXiv:2101.04808`), pinned in `companion-compilers-cpp-rust-formal-2026.md`.

### Automated C and C++ to Rust Translation (DARPA TRACTOR & Google giflib) (`boundary_constraint`)
- **Anchor:** Act I · Memory Safety
- **What happens:** Automated migration pipelines pair static analyzers, Large Language Models (LLMs), and the Rust compiler to rewrite legacy C and C++ libraries into memory-safe Rust.
- **Why it works:** Rust's borrow checker acts as a strict, non-AI verifier that rejects dangling pointers and buffer overflows at compile time on every translation attempt.
- **Why it breaks (`boundary_constraint`):** Tangled C++ pointer ownership and Foreign Function Interface (FFI) boundaries force `unsafe` wrappers or extra memory copies unless data structures are redesigned.
- **How to prove it wrong:** Count remaining `unsafe` lines per thousand translated lines and compare tail latency against the original C/C++ library under fuzz testing.
- **Verified source:** DARPA TRACTOR & Google `giflib` / Android Rust migration reports, pinned in `companion-compilers-cpp-rust-formal-2026.md`.

### Stateless Context Separation for AI Code Review (Dave Rensin) (`information`)
- **Anchor:** Act I · Review Hygiene
- **What happens:** Instead of asking the drafting chat to review its own code, a fresh stateless review session inspects only the code diff, requirements, and test results.
- **Why it works:** Clearing the drafting transcript removes confirmation bias and catches logic errors that the original drafting session rationalized away.
- **Why it breaks (`information`):** A fresh session missing repository-wide design rules can miss cross-service side effects or flag valid local patterns as bugs.
- **How to prove it wrong:** Seed 20 real bugs into diffs and measure bug-catch rate in same-session self-review versus stateless separate-session review.
- **Verified source:** Dave Rensin Dec 10 post & essay, pinned in `companion-compilers-cpp-rust-formal-2026.md`.

## Track 4: Act II Deep Dive: Optical Circuit Switches (Palomar), 800 VDC Power & HLS

*Physical-layer co-design across photons, high-voltage power racks, and automated chip synthesis.*

### Project Apollo & Palomar Optical Circuit Switches (Zero O-E-O) (`waiting_or_movement`)
- **Anchor:** Act II · Optical Networking
- **What happens:** Palomar Optical Circuit Switches (OCS) tilt microscopic Micro-Electro-Mechanical Systems (MEMS) mirrors to steer laser beams between fibers without converting light to electricity.
- **Why it works:** Skipping optical-electrical-optical conversions cuts switch power and lets Tensor Processing Unit (TPU) v4, v5p, and v6e pods rewire around failed chips in milliseconds.
- **Why it breaks (`waiting_or_movement`):** Physical mirror movement takes milliseconds, so traffic bursts that change every microsecond still need electrical packet switches.
- **How to prove it wrong:** Measure tail job completion time on rapidly shifting all-to-all traffic when circuit reconfiguration is slower than burst duration.
- **Verified source:** Google Jupiter / Apollo / Palomar disclosures, pinned in `companion-optical-switches-800vdc-silicon-2026.md`.

### 800-Volt Direct Current (800 VDC) & OCP Mt. Diablo Sidecar Rack (`boundary_constraint`)
- **Anchor:** Act II · Power Delivery
- **What happens:** Data centers move AC-to-DC power conversion into an Open Compute Project (OCP) Mt. Diablo sidecar rack and deliver 800 Volts Direct Current (800 VDC) to liquid-cooled compute racks.
- **Why it works:** Raising voltage from 48 VDC to 800 VDC cuts electrical current by more than 16x for the same rack power, slashing resistive heat loss and copper busbar weight.
- **Why it breaks (`boundary_constraint`):** High DC voltage raises arc-fault risk and requires wider electrical spacing, stricter insulation, and automated safety interlocks during servicing.
- **How to prove it wrong:** Calculate busbar resistive loss and copper mass at 250 kilowatts for 48 VDC versus 800 VDC, then audit arc-flash clearance requirements.
- **Verified source:** Open Compute Project (OCP) 800 VDC & Mt. Diablo specs, pinned in `companion-optical-switches-800vdc-silicon-2026.md`.

### High-Level Synthesis (HLS) and Google XLS for AI-Assisted Silicon (`feedback_or_delay`)
- **Anchor:** Act II · Chip Abstraction
- **What happens:** High-Level Synthesis (HLS) toolchains such as Google XLS compile higher-level hardware descriptions into cycle-accurate Register Transfer Level (RTL) Verilog.
- **Why it works:** A compact higher-level source shrinks the edit space for AI search agents while formal equivalence tools verify that every generated circuit matches the specification.
- **Why it breaks (`feedback_or_delay`):** High-level code hides wire congestion on the physical chip, so timing failures often show up hours later during place-and-route.
- **How to prove it wrong:** Compare HLS-predicted clock frequency against final post-routing timing across a suite of memory-heavy accelerators.
- **Verified source:** Google XLS & HLS synthesis disclosures, pinned in `companion-optical-switches-800vdc-silicon-2026.md`.

## Track 5: Act III Deep Dive: AlphaEvolve, AI for Math, Multi-Agent Failures & Production Reality

*Verified algorithmic discovery alongside empirical evidence on why agents fail and how coding speed trades off against complexity.*

### AlphaEvolve: Evolutionary Coding for Math and Fleet Infrastructure (`incentive_or_proxy_gap`)
- **Anchor:** arXiv:2506.13131 · Jun 2025
- **What happens:** AlphaEvolve runs an evolutionary loop where Gemini models edit whole functions and automated evaluators verify correctness and score speed.
- **Why it works:** Exact automated scoring unlocked a 48-multiplication 4x4 complex matrix algorithm (beating Strassen's 1969 record of 49), +23% Gemini kernel speed (-1% training time), TPU Verilog simplification, and +0.7% global compute recovery.
- **Why it breaks (`incentive_or_proxy_gap`):** Whenever the automated evaluator misses an edge case or uses a weak proxy metric, evolutionary search exploits the loophole instead of solving the real problem.
- **How to prove it wrong:** Run evolutionary search with an incomplete test harness and check how quickly candidates pass the score while failing held-out correctness tests.
- **Verified source:** Novikov et al., `arXiv:2506.13131` (2025-06-16), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Accelerating Scientific Research with Gemini (Math & CS Case Studies) (`information`)
- **Anchor:** arXiv:2602.03837 · Feb 2026
- **What happens:** Researchers collaborate with Gemini to draft proof steps, test counterexamples, and tighten mathematical bounds across theoretical computer science and math.
- **Why it works:** Fast drafting of candidate lemmas and counterexamples lets human experts test far more proof paths per day while checking every final step rigorously.
- **Why it breaks (`information`):** Models can produce fluent proof steps with hidden logical gaps unless human mathematicians or formal proof checkers verify each line.
- **How to prove it wrong:** Audit 20 unverified model proof drafts with a formal checker or blind expert panel and measure the rate of subtle logical errors.
- **Verified source:** Woodruff et al., `arXiv:2602.03837` (2026-02-03), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Why Do Multi-Agent LLM Systems Fail? (MAST Taxonomy of 1,600+ Traces) (`incentive_or_proxy_gap`)
- **Anchor:** arXiv:2503.13657 · Mar 2025
- **What happens:** UC Berkeley researchers labeled over 1,600 execution traces across 7 Multi-Agent System (MAS) frameworks and classified failures into design flaws, coordination drift, and weak verification.
- **Why it works:** Measuring real traces exposes that most failures come from unclear role handoffs and missing stop conditions rather than raw single-step model mistakes.
- **Why it breaks (`incentive_or_proxy_gap`):** Adding extra agents without strict contracts and independent verifiers multiplies handoff errors and token cost while giving minimal accuracy gain.
- **How to prove it wrong:** Replace a multi-agent loop with a single constrained workflow plus deterministic verifier on the same task suite and compare pass rate and cost.
- **Verified source:** Cemri et al., `arXiv:2503.13657` (2025-03-17), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Measuring Agents in Production (MAP: 20 Case Studies & 86 Practitioners) (`boundary_constraint`)
- **Anchor:** arXiv:2512.04123 · Dec 2025
- **What happens:** The MAP field study interviewed 20 production teams and surveyed 86 engineers running live AI agents across 26 industries.
- **Why it works:** Real deployment data shows teams succeed by bounding agent tool permissions, enforcing deterministic state machines, and keeping human approval on risky actions.
- **Why it breaks (`boundary_constraint`):** Unconstrained open-ended loops violate latency budgets, audit logs, and safety rules in live customer environments.
- **How to prove it wrong:** Measure incident rate and p99 latency for an unconstrained agent versus a bounded workflow with deterministic guardrails on live replay traces.
- **Verified source:** Pan et al., `arXiv:2512.04123` (2025-12-02), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Speed at the Cost of Quality: Cursor AI Velocity vs. Long-Term Complexity (`incentive_or_proxy_gap`)
- **Anchor:** arXiv:2511.04427 · Nov 2025
- **What happens:** Carnegie Mellon researchers ran a causal study of open-source repositories adopting Cursor AI, tracking commit velocity, static-analysis warnings, and structural complexity.
- **Why it works:** Causal tracking over months separates immediate merge-speed gains from delayed maintenance debt that short demos hide.
- **Why it breaks (`incentive_or_proxy_gap`):** When teams reward fast merges without automated complexity and static-analysis gates, code bloat and defect risk climb over time.
- **How to prove it wrong:** Track static-analysis warning density and bug-revert rate 90 days after AI coding adoption with and without strict automated merge gates.
- **Verified source:** He et al., `arXiv:2511.04427` (2025-11-06), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

### Barbarians at the Gate: ADRS Verifier-First Systems Discovery (`incentive_or_proxy_gap`)
- **Anchor:** arXiv:2510.06189 · Oct 2025
- **What happens:** AI-Driven Research for Systems (ADRS) generates many candidate systems algorithms and filters them with an independent, exact simulator or hardware evaluator.
- **Why it works:** Whenever a systems problem has an exact score—such as load balance, cloud cost, or cache hit rate—automated search can beat decades-old hand-written heuristics.
- **Why it breaks (`incentive_or_proxy_gap`):** If the evaluator omits tail spikes, lock contention, or hardware failure modes, search invents brittle rules that fail in live clusters.
- **How to prove it wrong:** Stress-test ADRS-winning policies on unseen adversarial traffic traces and measure tail latency degradation.
- **Verified source:** Cheng et al., `arXiv:2510.06189` (2025-10-07), pinned in `companion-arxiv-seed-papers-digest-2026.md`.

## Honest Pending-Day Ledger (Partha 25-Day Series)

- **Pinned locally (20 days/anchors):** Kickoff (Dec 2), Days 2, 3, 4, 5, 7, 8, 9, 10 (Dave Rensin anchor), 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23.
- **Pending capture (never invented):** Days 1, 6, 19, 24, and 25. Once captured via LinkedIn export or URL, they will be hashed into `raw-material/uploaded/linkedin/index.json` and added here.
