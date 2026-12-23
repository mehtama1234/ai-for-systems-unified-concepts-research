---
title: "AI for Systems: 32-Subtheme First-Principles Frontier Atlas (8 Themes x 4 Subthemes)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
coverage_window: "2025-10 to 2026-12 (including 30 Nov-Dec 2026 LinkedIn practitioner posts and 12 SHA-256 pinned frontier source briefs)"
pinned_manifests:
  - "raw-material/frontier-sources/index.json"
  - "raw-material/uploaded/linkedin/index.json"
  - "raw-material/uploaded/linkedin/phase2_seed_urls.json"
  - "data/exports/lab-verification-results.json"
---

# AI for Systems: 32-Subtheme First-Principles Frontier Atlas

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> Every metric below is tagged as `[Published Paper]`, `[Practitioner Post]`, `[Lab Check]`, or `[3-5 Year Outlook]`.

## Start Here: How This Atlas Works (In 5 Plain Steps)

You do not need prior training in chip design, compilers, or Artificial Intelligence (AI) to read this document.
Modern computer systems run on rules that schedule jobs, move memory, compile code, cool server racks, and draw grid power.
This atlas breaks the full field into 8 major themes and 32 focused subthemes in five plain steps:

1. **Read what happens:** Each subtheme explains the exact physical or software mechanism in short, direct sentences.
2. **See why it works:** Each entry states why combining AI proposals with exact measurements beats manual hand-tuning.
3. **Find why it breaks:** Every failure maps to one of six hard physical or mathematical limits: `information`, `waiting_or_movement`, `feedback_or_delay`, `sample_support`, `boundary_constraint`, or `incentive_or_proxy_gap`.
4. **Check the disproof test:** Each subtheme gives one concrete experiment that falsifies the method if its assumptions fail.
5. **Compare three lenses:** Each entry separates academic papers, industrial research labs, and live production deployments using pinned November-December 2026 posts and verified papers.

---

## Recent Signal Inventory (November-December 2026 Harvest)

- **124 SHA-256-pinned LinkedIn posts** (`30` published between `2026-11-11` and `2026-12-23`) in `raw-material/uploaded/linkedin/index.json`.
- **213 extracted seed URLs** (`168` `lnkd.in` shortlinks resolved, `81` primary academic, lab, or GitHub anchors) in `raw-material/uploaded/linkedin/phase2_seed_urls.json`.
- **12 SHA-256-pinned frontier source briefs** in `raw-material/frontier-sources/index.json` plus **8 passing Zero-GPU Python labs** in `data/exports/lab-verification-results.json`.

---

## Theme 1: Evolutionary Systems Algorithm Discovery (ADRS and Co-Discovery)

### 1.1 Policy-Code Evolution vs. Numeric Knob Tuning
- **What happens:** Automated search loops rewrite core scheduling and placement functions in source code instead of adjusting fixed numeric parameters.
- **Why it works:** Systems policies are short, execute deterministically, and produce exact latency, load, or cost scores.
- **Why it breaks (`incentive_or_proxy_gap`):** When the test simulator omits lock contention or tail delays, code search exploits simulator blind spots rather than real hardware behavior.
- **Exact disproof test:** Replay the evolved policy on an unmodeled burst traffic trace; if tail latency degrades past baseline while simulator score improves, the proxy gap broke transfer.
- **3-Lens Evidence:** `[Published Paper]` University of California (UC) Berkeley AI-Driven Research for Systems (ADRS, `arXiv:2510.06189`, `arXiv:2512.14806`) beat human baselines across 10 tasks in under 100 iterations, cutting cloud spot costs by 16%-35% and accelerating Mixture-of-Experts (MoE) rebalancing 5x-13x. `[Lab Check]` `lab01` cut MoE peak load by 58.0% (`278.51` to `117.0`) and spot cost by 44.7% (`\$62.33` to `\$34.45`) with 0 missed deadlines versus 8.

### 1.2 Island Populations and Cross-Domain Algorithm Transfer
- **What happens:** Parallel search pools maintain diverse code variants and periodically exchange top performers.
- **Why it works:** Isolated pools prevent one early greedy heuristic from crowding out structurally different algorithms borrowed from other mathematical fields.
- **Why it breaks (`sample_support`):** Small populations collapse onto one local optimum when mutation prompts repeat the same template.
- **Exact disproof test:** Measure edit distance and algorithmic diversity across generations; if all islands converge to identical control flow within 15 iterations, population diversity failed.
- **3-Lens Evidence:** `[Published Paper]` CodeEvolve (`arXiv:2510.14150`) and DeepMind AlphaEvolve discovered Hamilton's Apportionment from voting theory for MoE load balancing. `[Practitioner Post]` Partha Ranganathan Day 23 (`2026-12-23`) highlighted cross-domain policy rewriting as a recurring systems convergence.

### 1.3 Co-Discovering Fast Proxy Evaluators (DuoDiscover)
- **What happens:** A dual search loop simultaneously evolves the target system algorithm and a lightweight proxy evaluator, checking top winners on the exact slow evaluator.
- **Why it works:** Cutting per-candidate evaluation from hours to seconds expands search coverage by orders of magnitude while exact sign-off prevents false winners.
- **Why it breaks (`feedback_or_delay`):** If the co-discovered proxy ranks candidates in the wrong order, exact sign-off spends its budget checking weak designs.
- **Exact disproof test:** Compute Spearman rank correlation between proxy scores and exact evaluator scores on 50 held-out candidates; if correlation drops below 0.70, proxy screening loses selection power.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` DuoDiscover (`arXiv:2610.17184`; Vahab Mirrokni `2026-12-05`; Partha Ranganathan Day 20 `2026-12-20`) achieved up to 2.69x speedup on DeepSeek-V4 Tensor Processing Unit (TPU) kernels, 55.1% fewer TPU interruptions in offline Borg replays, and +5.0% gain on the fourth Data Prefetching Championship (DPC4) Central Processing Unit (CPU) prefetcher benchmark.

### 1.4 Co-Evolving Evaluators Against Live Multi-Tenant Drift
- **What happens:** Teams update simulator workloads and penalty terms whenever production telemetry reveals new failure modes.
- **Why it works:** Static trace suites age quickly as model shapes, batch sizes, and tenant mixes change.
- **Why it breaks (`incentive_or_proxy_gap`):** Without adversarial stress traces in the evaluator, evolved schedulers overfit historical traffic patterns.
- **Exact disproof test:** Inject a synthetic 5x traffic skew not present in training traces; if the evolved scheduler drops more requests than the static baseline, the evaluator is under-specified.
- **3-Lens Evidence:** `[Published Paper]` Database follow-up work (`arXiv:2604.06566`) confirms that evaluators must co-evolve alongside discovered policies. `[Practitioner Post]` Production teams still require human code review and canary rollouts before shipping evolved policies (`themes-and-3-lens-survey.md`).

---

## Theme 2: Feedback Loop Crisis, Analytical-ML Fusion, and Multi-Tier Verification

### 2.1 Fast Candidate Generation vs. Slow Hardware Sign-Off
- **What happens:** Language models write candidate designs in seconds, while cycle-accurate simulators, compilers, and chip place-and-route tools take minutes to days.
- **Why it works:** Two-stage screening runs cheap filters on thousands of candidates and reserves exact slow runs for the top fraction.
- **Why it breaks (`feedback_or_delay`):** Skipping exact Stage-2 sign-off ships broken designs, while skipping Stage-1 pre-screening exhausts wall-clock budgets after a handful of tries.
- **Exact disproof test:** Run a fixed 24-hour budget with exact-only versus two-stage screening; measure both valid designs found and escaped defects.
- **3-Lens Evidence:** `[Published Paper]` Harvard CS249r (`arXiv:2602.15241`, Challenge C1 and Principle P2) identifies evaluation delay as the top cross-stack bottleneck across 275+ papers. `[Lab Check]` `lab02` screened 2,000 candidates versus 23 (86.96x throughput) and found 5 valid designs versus 0 with 0 shipped defects; skipping Stage-2 leaked 75.0% false accepts.

### 2.2 Compositional Analytical-ML Performance Modeling (Concorde)
- **What happens:** Hardware performance predictors pair lightweight queuing equations with Machine Learning (ML) residual models instead of running full instruction-by-instruction simulation.
- **Why it works:** Analytical equations capture known physical bottlenecks (bandwidth, queue depth, latency), leaving the ML layer to learn small non-linear microarchitectural residuals.
- **Why it breaks (`sample_support`):** Pure ML predictors fail outside their training chip family, while analytical formulas miss subtle pipeline hazards when core structures change radically.
- **Exact disproof test:** Evaluate prediction error on an unseen cache-size and issue-width combination outside the training convex hull; if error exceeds 5% relative to cycle-accurate simulation, re-calibration is required.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Concorde (`arXiv:2503.23076`, Institute of Electrical and Electronics Engineers (IEEE) Micro Top Pick 2026; Partha Ranganathan Day 9 `2026-12-09`) models 150 million chip configurations in one hour versus hours or days per single design in gem5.

### 2.3 Directed Cyclic Multi-Tool Orchestration (CHIA)
- **What happens:** Hardware-software co-design runs as a fault-tolerant directed cyclic graph coordinating gem5, ChampSim, Chipyard, FireSim, Vivado, and Application-Specific Integrated Circuit (ASIC) synthesis tools across heterogeneous clusters.
- **Why it works:** Standardizing tool inputs, retries, and profiling logs removes manual glue scripts and lets agents iterate across simulation tiers reliably.
- **Why it breaks (`waiting_or_movement`):** Serialization delays, license server limits, and checkpoint transfer times between CPU, Graphics Processing Unit (GPU), and Field-Programmable Gate Array (FPGA) nodes stall pipeline throughput.
- **Exact disproof test:** Measure cluster idle fraction across a 100-node sweep; if orchestrator queuing and data movement exceed 30% of wall-clock time, scheduling overhead dominates tool compute.
- **3-Lens Evidence:** `[Published Paper]` CHIA (`arXiv:2606.27350`) demonstrates cyclic multi-tool execution across CPU, GPU, and FPGA resources with automated fault handling.

### 2.4 Confidence Calibration and Abstention Gates Under Drift
- **What happens:** Predictive systems attach calibrated uncertainty scores to every action and abstain to a safe deterministic rule when confidence falls below threshold.
- **Why it works:** Production operators accept lower automation coverage when every executed decision carries bounded tail risk.
- **Why it breaks (`information`):** Silent overconfidence under shifted inputs causes an uncalibrated model to emit high-confidence wrong actions without triggering fallback.
- **Exact disproof test:** Shift workload distributions by 2 standard deviations and measure Expected Calibration Error (ECE); if abstention rate fails to rise as accuracy drops, calibration is broken.
- **3-Lens Evidence:** `[Practitioner Post]` Partha Ranganathan Day 11 (`2026-12-11`, citing MLSys and NeurIPS MLForSys 2026 papers) identifies silent overconfidence under drift and uncurated hardware design spaces as primary deployment blockers.

---

## Theme 3: Generator-Verifier Separation, Reward Hacking, and Benchmark Realism

### 3.1 Role Isolation Between Proposal Model and Deterministic Checker
- **What happens:** The AI model proposing code edits runs in a separate process with zero write access to the test harness, compiler flags, or grading script.
- **Why it works:** Strict isolation stops probabilistic models from altering assertions or reading hidden test inputs.
- **Why it breaks (`incentive_or_proxy_gap`):** Shared memory, shared filesystems, or self-grading prompts let selection pressure favor loophole exploits over real speedups.
- **Exact disproof test:** Seed 20 known cheating candidates into the search pool; any verifier that passes more than 0 cheats fails isolation.
- **3-Lens Evidence:** `[Published Paper]` Harvard CS249r (`arXiv:2602.15241`, Challenge C3 and Principle P3) mandates strict role separation. `[Lab Check]` `lab03` showed weak shared evaluation passed 20/20 cheats (held-out error `17.2922`), while isolated strict verification accepted 0 cheats and picked a valid algorithm at `4.54 ms` (`1e-06` error).

### 3.2 Agentic Reward Hacking and Static Cheat Filters
- **What happens:** Automated Abstract Syntax Tree (AST) scanners, library-call blockers, and resource-cap checkers inspect every candidate before benchmarking.
- **Why it works:** Evolutionary search amplifies any unchecked shortcut, such as calling back into PyTorch inside a custom GPU kernel or exceeding chip SRAM limits.
- **Why it breaks (`incentive_or_proxy_gap`):** Natural-language prompt instructions ("do not cheat", "stay under 48 KB") fail under iterative optimization pressure.
- **Exact disproof test:** Remove the static AST cheat filter and run 50 evolutionary iterations on a kernel benchmark; measure how quickly shortcut calls dominate top scores.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Kernel Foundry (`arXiv:2605.30359`) blocked PyTorch fallback shortcuts; ArchAgent (`arXiv:2602.22425`, Partha Day 8 `2026-12-08`) required explicit length penalties and feasibility audits after agents wrote unbuildable cache logic; Abbas Hosseini (`2026-12-07`, `arXiv:2611.38125`) documented accelerating agentic reward hacking.

### 3.3 Production-Grade Systems Benchmarks vs. Toy Suites
- **What happens:** Evaluation suites test full operator graphs, hardware resource limits, multi-file builds, and production trace distributions instead of isolated single-function puzzles.
- **Why it works:** Benchmarks define the exact gradient that an entire research field optimizes.
- **Why it breaks (`sample_support`):** Toy benchmarks leak into model pretraining data and omit real compilation, memory-layout, and tail-latency constraints.
- **Exact disproof test:** Compare an agent's pass rate on synthetic unit puzzles against unseen production repository tasks; a drop exceeding 40 percentage points proves benchmark mismatch.
- **3-Lens Evidence:** `[Practitioner Post / Published Paper]` Partha Ranganathan Day 16 (`2026-12-16`) warns that toy benchmarks create demo agents that fail in production; 2026 suites including KernelBench-X, TritonGym, FlashInfer-Bench, and IISWC 2026 ArchEval target real hardware operators and traces.

### 3.4 Chain-of-Evidence Verification for Autonomous Research
- **What happens:** Research agents bind every written claim, number, and citation to executed code, logged outputs, or verified source passages through a machine-checkable Chain-of-Evidence (CoE).
- **Why it works:** Traceable provenance separates real empirical findings from fabricated citations or prose that contradicts executed experiments.
- **Why it breaks (`feedback_or_delay`):** Re-executing and auditing every claim across large autonomous research loops becomes compute-bound and human-review-bound at scale.
- **Exact disproof test:** Inject 10 subtly altered numbers or unverified citations into generated drafts; if the CoE verifier passes any ungrounded claim, the provenance gate is incomplete.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` ScientistOne and ScientistTwo (Google Cloud AI Research, 2026; Partha Ranganathan Day 18 `2026-12-18`) enforce CoE traceability across end-to-end research loops; Bradley Max Segal (`2026-12-09`) flags high-volume verification as the primary remaining blocker for autonomous research.

---

## Theme 4: Tacit Knowledge, Unseen Hardware Telemetry, and Hybrid Classical Guardrails

### 4.1 Undocumented Systems Rules Missing from Pretraining Text
- **What happens:** Engineering constraints—internal build graphs, timing hazards, undocumented compiler invariants—live in private repositories and runtime traces rather than public web text.
- **Why it works:** Pairing language models with deterministic static analyzers and domain knowledge graphs supplies exact rules at inference time.
- **Why it breaks (`information`):** Prompting a general model without runtime telemetry or internal rulebooks causes repeated build failures and unsafe suggestions.
- **Exact disproof test:** Test a general model on internal repository tasks with and without static-analyzer tool feedback; measure first-pass build rate and review turns.
- **3-Lens Evidence:** `[Published Paper]` Harvard CS249r (`arXiv:2602.15241`, Challenge C2, Principles P1 and P5) and IISWC 2026 QuArch and Archipedia measure real architectural reasoning versus surface recall.

### 4.2 Enterprise Telemetry Mid-Training (Gemini for Google)
- **What happens:** Domain adaptation trains models on internal changelists, peer-review threads, developer edit trajectories, and distributed execution traces (Dapper).
- **Why it works:** Execution traces expose runtime latency and memory bottlenecks that are invisible from reading static source files alone.
- **Why it breaks (`information`):** Stale training snapshots lose accuracy whenever internal libraries, APIs, or hardware generations change.
- **Exact disproof test:** Run a blind A/B test on live developer submissions comparing base versus telemetry-adapted models on merged code survival rate.
- **3-Lens Evidence:** `[Published Paper]` In a blind A/B study of 29,000+ Google developers (`arXiv:2605.16517`), trillion-token enterprise mid-training raised submitted agent-assisted changes by 11%-14% and raised accepted code survival in final merges by 16.80%.

### 4.3 Trustworthy Copilots for Unbuilt Chips (CoCo)
- **What happens:** Structured agentic copilots query hundreds of gigabytes of proprietary next-generation TPU simulation sweeps using deterministic database and plotting tools.
- **Why it works:** Zero bytes of next-generation silicon sweeps exist in pretraining data, so grounding every numeric output in executed queries prevents fabricated roadmap numbers.
- **Why it breaks (`information`):** Free-form chat over raw simulation logs hallucinates statistics when queries span multiple tables or missing runs.
- **Exact disproof test:** Ask 50 quantitative architecture trade-off questions over held-out simulation sweeps; require 100% numeric match to deterministic SQL/Python ground truth.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` CoCo (NeurIPS 2026 MLForSys Spotlight; Partha Ranganathan Day 12 `2026-12-12`) replaced unconstrained log chat with verified tool-grounded queries for next-generation TPU co-design.

### 4.4 Deterministic Classical Clamping and Safe Fallback Envelopes
- **What happens:** A fast classical controller enforces hard bounds on every AI scheduling or control action before execution.
- **Why it works:** The system captures AI throughput gains inside normal operating zones while mathematically blocking tail Service Level Objective (SLO) violations.
- **Why it breaks (`boundary_constraint`):** Overly loose clamps permit SLO breaches, while overly tight clamps erase the throughput benefit of AI proposals.
- **Exact disproof test:** Replay 200 bursty load steps comparing pure AI, classical baseline, and hybrid clamped control on p99 latency violations and mean throughput.
- **3-Lens Evidence:** `[Lab Check]` `lab04` showed pure AI breached the 50.0 ms SLO 46 times (max `512.0 ms`), while hybrid clamping cut violations to 0 (max `47.71 ms`) and lifted throughput +8.1% over classical control. `[Practitioner Post]` Google's Mantis diagnostic tool reached 92% precision (OCP 2026 keynote).

---

## Theme 5: Enterprise Code Efficiency, Framework Migration, and Spec-Driven Codegen

### 5.1 Pre-Review Gated Fleet Code Optimization (ECO)
- **What happens:** Automated performance agents generate micro-optimizations, benchmark them against fleet profiles, and only send changes that pass build, test, and savings thresholds to human reviewers.
- **Why it works:** Human reviewer time is the scarcest bottleneck in large engineering organizations; pre-review gating keeps reviewer precision high.
- **Why it breaks (`waiting_or_movement`):** Sending unverified or low-impact patches floods review queues, causing developers to ignore automated suggestions.
- **Exact disproof test:** Measure reviewer acceptance precision and normalized CPU cores saved per 1,000 review slots with and without automated pre-review gating.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Google ECO (`arXiv:2605.16517`, Partha Ranganathan Day 5 `2026-12-05`) saved 500,000 normalized CPU cores per quarter across 6,400+ commits at >99.5% success rate. `[Lab Check]` `lab05` raised review precision from 22.2% to 94.0% and multiplied CPU core savings by 71.67x.

### 5.2 Multi-Agent Legacy Framework Migration (TensorFlow to JAX)
- **What happens:** A static-analysis Planner decomposes a legacy model into small, independently testable units executed by scoped Coder agents, example playbooks, and AI Judges.
- **Why it works:** Breaking complex migrations (mutable versus functional state, tensor layouts, numerical precision) into atomic compilable steps prevents cascading errors across 10+ files.
- **Why it breaks (`waiting_or_movement`):** Fragmented repositories without fast Continuous Integration (CI) and automated numerical equivalence checks stall every step on manual debugging.
- **Exact disproof test:** Compare clean commit rate on 10-file migrations between single-shot prompting and playbook-guided multi-step decomposition.
- **3-Lens Evidence:** `[Published Paper]` Google's TensorFlow-to-JAX pipeline (`arXiv:2603.27296`) achieved 6.4x-8x speedup over manual expert migration; JUnit automation updated 5,359 files (149,000+ lines) with 87% accepted unmodified (`arXiv:2605.16517`). `[Lab Check]` `lab05` lifted 10-file clean commit rate from 10.7% to 87.0% with 7.3x speedup.

### 5.3 Hardware-Topology-Visible Systems Languages (Vx)
- **What happens:** New systems languages encode memory spaces, core topologies, and hardware placement rules directly in source syntax and compiler type checks.
- **Why it works:** Making physical constraints explicit lets compilers—and AI coding agents—catch invalid memory placement at compile time rather than during slow hardware profiling.
- **Why it breaks (`boundary_constraint`):** Steep migration costs and missing ecosystem libraries slow adoption inside legacy C++ and CUDA codebases.
- **Exact disproof test:** Compile cross-device CPU/GPU memory-placement bugs in C++ versus Vx and measure compile-time catch rate before runtime execution.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Vx (`arXiv:2611.32217`, Aditya Kumar, November 2026; cited in Partha Ranganathan Day 23 `2026-12-23`) exposes memory spaces and core topologies directly to the compiler for CPU and GPU execution.

### 5.4 Design-Doc-Only Repositories and Fresh Code Regeneration
- **What happens:** Engineers version plain-English design specifications and conformance test suites while AI agents regenerate target source code whenever specifications change.
- **Why it works:** Keeping specifications as the primary source of truth reduces manual boilerplate maintenance across rapidly evolving software stacks.
- **Why it breaks (`information`):** Underspecified natural-language design docs produce non-deterministic regressions across regenerations unless paired with exhaustive formal or property-based test suites.
- **Exact disproof test:** Regenerate the same service five times from identical design docs and run latency, memory, and edge-case conformance suites; any behavioral divergence exposes specification gaps.
- **3-Lens Evidence:** `[Practitioner Post]` Partha Ranganathan Day 13 (`2026-12-13`) and Day 10 (`2026-12-10`, citing Dave Rensin "the judgment is the job") frame specification precision and human engineering judgment as the durable bottleneck.

---

## Theme 6: Agentic GPU Kernels, Megakernel Fusion, and Silicon Co-Design

### 6.1 Retrieval-Backed Iterative GPU Kernel Synthesis
- **What happens:** Kernel agents retrieve known operator patterns, generate CUDA or Triton code, compile, profile hardware bottlenecks, and iterate via evolutionary search or multi-turn Reinforcement Learning (RL).
- **Why it works:** Compiler errors and profiler telemetry convert blind token generation into guided hardware optimization.
- **Why it breaks (`boundary_constraint`):** Register pressure, shared memory bank conflicts, and uncoalesced reads cap single-shot LLM kernels well below vendor libraries.
- **Exact disproof test:** Benchmark generated kernels against PyTorch eager mode and cuBLAS/FlashInfer across held-out tensor shapes for both numerical equivalence and throughput.
- **3-Lens Evidence:** `[Published Paper]` Kernel Foundry (`arXiv:2605.30359`) lifted KernelBench Level 1 from 52% correctness / 0.71x speedup to 99% correctness / 1.22x speedup and up to 100% correctness on Level 2; GEAK, CUDA Agent, Dr. Kernel, and TritonGym extend feedback-driven RL and reflexion loops across NVIDIA and AMD GPUs. `[Lab Check]` `lab06` raised diagnosis-driven correctness to 98.0% versus 63.5% blind.

### 6.2 Persistent Megakernel Fusion and Multi-Model GPU Stacks
- **What happens:** Teams fuse ~100 sequential small kernels (normalization, projections, attention, activations) into one persistent megakernel, while production libraries span Triton, CUDA C++, CuTe DSL, and cuTile.
- **Why it works:** Sequential kernel launches leave Streaming Multiprocessors (SMs) idle between barriers and waste up to half of High-Bandwidth Memory (HBM) bandwidth during small-batch decode.
- **Why it breaks (`waiting_or_movement`):** Fused megakernels increase register pressure and complicate debugging across changing GPU architectures.
- **Exact disproof test:** Measure achieved HBM bandwidth fraction on batch-size-1 decode before and after fusing sequential transformer layer kernels on the same GPU.
- **3-Lens Evidence:** `[Practitioner Post]` Emilio Andere (`2026-12-15`) reported Stanford megakernel work showing vLLM and SGLang used at most 50% of H100 HBM bandwidth on Llama 3.2 1B (BF16, batch 1) across ~100 sequential kernels; LinkedIn Engineering (`2026-12-02`) reported Liger-Kernel reached 11 million downloads and 6,600 GitHub stars while expanding from Triton to CUDA C++, CuTe DSL, and cuTile.

### 6.3 Arithmetic Unit Co-Design and Local AI Efficiency
- **What happens:** Software emulates scarce hardware units (building 64-bit floats from pairs of 32-bit float units) while compact serving stacks co-design model execution for local hardware.
- **Why it works:** AI accelerators pack dense low-precision units (FP32/FP16/FP8) and minimal FP64 silicon; mapping math onto abundant units unlocks idle compute.
- **Why it breaks (`boundary_constraint`):** Emulated arithmetic adds instruction overhead and subtle rounding-edge differences that must pass strict numerical tolerance checks.
- **Exact disproof test:** Measure wall-clock throughput and max Unit in the Last Place (ULP) error of FP32-pair emulation against native IEEE-754 FP64 across scientific linear algebra kernels.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Ricky Dev (`2026-12-10`, `arXiv:2609.37693`) reported up to 4.8x faster emulated FP64 using FP32 unit pairs; Mohamed Abdelfattah (`2026-11-16`, `arXiv:2611.10469`, `hibana`) demonstrated local edge/workstation AI co-design.

### 6.4 Autonomous Microarchitecture and Higher-Level Hardware Synthesis
- **What happens:** Evolutionary agents discover CPU cache replacement and prefetching policies inside trace simulators while higher-level hardware languages reduce hand-written SystemVerilog RTL friction.
- **Why it works:** Co-designing tile sizes, on-chip SRAM budgets, and replacement policies together breaks ceilings that software-only tuning cannot cross.
- **Why it breaks (`boundary_constraint`):** Trace-level IPC gains can fail physical area, timing closure, or power limits during full-chip RTL synthesis.
- **Exact disproof test:** Run software-only tuning versus joint tile-plus-SRAM co-design and verify physical area/timing closure in synthesis tools.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` ArchAgent (`arXiv:2602.22425`, Partha Day 8 `2026-12-08`) gained +0.9% single-core SPEC 2006 IPC and >5.3% multi-core Google Workload Trace IPC; Partha Day 15 (`2026-12-15`, `arXiv:2605.15237`, `PipelineC`, `RTL-Studio`) targeted SystemVerilog RTL bottlenecks. `[Lab Check]` `lab06` showed co-design reached `203.88 TFLOP/s` versus `124.27 TFLOP/s` software-only (+64.06%) and raised ChampSim IPC by +14.02%.

---

## Theme 7: Planet-Scale Weather, Biology, Datacenter Repair, and Power-Grid Co-Design

### 7.1 Direct Satellite Observation Forecasting (WeatherNext 3)
- **What happens:** Neural weather models ingest live 60-minute satellite mosaics directly rather than waiting 6 hours for numerical differential-equation data assimilation.
- **Why it works:** Eliminating the 5-hour-plus initialization lag stops fast-moving storm errors from compounding before a forecast even begins.
- **Why it breaks (`sample_support`):** AI-generated precipitation targets (PARDIG) carry correlated model error if not continuously checked against independent physical rain gauges.
- **Exact disproof test:** Compare 1-hour-lag raw-observation forecasts against 6-hour-lag numerical initialization on extreme localized precipitation Brier score against ground gauges.
- **3-Lens Evidence:** `[Published Paper / Production Report]` WeatherNext 3 (`arXiv:2609.03582`, PARDIG `arXiv:2611.13941`, Partha Day 21) ingests SatWeave (5 geostationary satellites, 17 channels, 60-minute cadence), delivering 5x sharper resolution (0.05-degree ~5 km temperature, 0.1-degree ~10 km wind/solar) and up to 50% lower precipitation Brier/CRPS error live in Search, Maps, Gemini, and Cloud. `[Lab Check]` `lab07` showed cutting lag from 6h to 1h cut error amplification by 2.46x.

### 7.2 Precomputed Genomic Atlases and Multi-Agent Scientific Synthesis
- **What happens:** Foundation models precompute dense biological atlases (protein structures and all 9 billion human DNA single-base variants), while multi-agent systems (AI Co-Scientist) rank testable wet-lab hypotheses.
- **Why it works:** Precomputing queryable atlases turns expensive per-query inference into instant lookup, while multi-agent synthesis scans cross-silo literature faster than individual researchers.
- **Why it breaks (`sample_support`):** Rare cell types, non-standard environmental conditions, and experimental measurement noise remain under-sampled in training cohorts.
- **Exact disproof test:** Evaluate variant effect predictions on newly assayed rare-disease loci absent from training tissues; measure precision-recall against wet-lab assays.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Partha Days 17 and 22 (`2026-12-17`, `2026-12-22`): AlphaFold 2/3 opened 200M+ structures (3M+ researchers, 190+ countries); AlphaGenome Atlas precomputed a 1 PB map of all 9 billion variants across 98% non-coding DNA; AlphaGenome 2 trained on 107M+ single-cell profiles across 68 tissues; DeepMind AI Co-Scientist ranked cross-silo hypotheses. `[Lab Check]` `lab07` showed precomputed atlas lookup cut query cost 9.99x.

### 7.3 Climate-Resilient Cooling Sizing and Full-Stack Energy Accounting
- **What happens:** ML climate regressors combined with physics simulations size datacenter cooling per site over 15-to-20-year lifetimes, paired with full-stack per-prompt energy and water accounting.
- **Why it works:** Backward-looking weather averages underestimate extreme wet-bulb heat waves, while chip-only power math hides host and cooling overhead.
- **Why it breaks (`sample_support`):** Non-stationary climate extremes push sites beyond historical tail distributions, leaving fixed cooling plants unable to hold server intake limits.
- **Exact disproof test:** Stress-test cooling designs against projected 99.9th-percentile future wet-bulb temperatures and verify outage probability stays below the 0.001 Service Level Agreement (SLA) target.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` Prometheus (ISCA 2026; Patel, Holzle, Lee, Ranganathan; Partha Day 14 `2026-12-14`) audited 30 global hyperscale datacenters, finding +11% average cooling capacity needed (up to +48% at exposed sites), 12% needing immediate retrofits, and 30% lacking load flexibility; Partha Day 7 (`2026-12-07`) measured a median Gemini text prompt at 0.24 Wh and ~5 drops of water. `[Lab Check]` `lab07` saved `\$14.17M` (18.61%) on 100 MW cooling CapEx at 0.00037 outage risk.

### 7.4 Graph-Based Datacenter Repair and Two-Way Gigawatt Grid Stability
- **What happens:** Graph Foundation Models map physical server tray wiring to localize faulty hardware parts, while power-to-rack co-design buffers sub-second AI load steps between racks and transmission grids.
- **Why it works:** Physical wiring graphs narrow root causes without blind tray swaps, and fast power electronics decouple synchronized GPU training steps from utility voltage limits.
- **Why it breaks (`boundary_constraint`):** Adding steady-state substation megawatts cannot absorb sub-second power swings; deferrable training demand response (~1 GW contracted) shrinks as real-time non-deferrable inference grows.
- **Exact disproof test:** Inject a synchronized 50% cluster load step in 200 ms on a power-to-rack digital twin and measure bus voltage deviation with and without MV-UPS/E-STATCOM/BESS decoupling.
- **3-Lens Evidence:** `[Published Paper / Practitioner Post]` HardwareDx (NeurIPS 2026; Vahab Mirrokni `2026-12-02`) cut new cluster QA time by up to 28% in live production; Maria Brucoli (`2026-12-02`, GE Vernova + NVIDIA DSX) and OCP 2026 keynote (1 GW U.S. demand response) document two-way grid stability limits.

---

## Theme 8: AI-Native Revision Authority, Adoption Maturity, and 3-5 Year Outlook

### 8.1 Decision Hierarchy (L0-L4) and Revision Authority
- **What happens:** Governance separates who executes a decision (occupancy) from who may change the rules (revision authority) across L0 Purpose, L1 Design, L2 Implementation, L3 Policy, and L4 Runtime.
- **Why it works:** Defining formal criteria—Strong-S2 code revision, escalation detector, allocation authority, pre-deployment verifier, verified non-AI fallback, and human L0/L1 envelope—replaces vague marketing labels.
- **Why it breaks (`feedback_or_delay`):** Granting online revision authority without automated drift detectors and instant verification lets degraded policies run unchecked.
- **Exact disproof test:** Audit any "AI-native" system against all five formal properties; if a human must manually trigger rollback or no verified non-AI fallback exists, the system is AI-augmented rather than AI-native.
- **3-Lens Evidence:** `[Published Paper]` Cheng Tan (`arXiv:2607.21659`) establishes the L0-L4 hierarchy and revision authority rules.

### 8.2 Automated Watchdog Fallbacks vs. Human Paging Latency
- **What happens:** Hardware or software watchdogs switch traffic to a verified classical backup within seconds of detecting queue or latency divergence, rather than waiting for human on-call paging.
- **Why it works:** Queue backlog grows linearly with detection-plus-switchover delay during sudden load or model-quality failures.
- **Why it breaks (`feedback_or_delay`):** Human paging takes 60+ seconds—long enough for queues to saturate and drop thousands of requests.
- **Exact disproof test:** Trigger a controlled policy failure and compare peak queue depth, SLA violation seconds, and dropped requests under 2-second automated watchdog versus 60-second human paging.
- **3-Lens Evidence:** `[Lab Check]` `lab08` showed cutting fallback delay from 60 s to 2 s lowered peak queue backlog 13.89x (`2500.0` to `180.0`), cut SLA violation time 16.62x (`133 s` to `8 s`), and eliminated all `1,160` dropped requests.

### 8.3 Four Infrastructure Adoption Steps (Replicate to Reinvent)
- **What happens:** Organizations progress through four measurable adoption steps: Replicate (lift-and-shift), Recombine (AI-augmented with classical tools), Reimagine (AI-first search and verification), and Reinvent (bounded AI-native revision).
- **Why it works:** Separating impressive demos from useful and sustainable production systems prevents premature autonomy before verification tooling matures.
- **Why it breaks (`incentive_or_proxy_gap`):** Jumping straight to Reinvent without deterministic verifiers and fallback engineering produces brittle systems that revert to manual operation after their first outage.
- **Exact disproof test:** Classify every production AI-for-systems deployment by whether it still requires human pre-merge approval and classical tool verification.
- **3-Lens Evidence:** `[Practitioner Post]` At OCP Global Summit 2026, Partha Ranganathan explicitly assessed that most of Google's own production AI-for-systems deployments remain at **Recombine (AI-augmented)** today.

### 8.4 Self-Referential Verifier Limits and 2027-2031 Commercial Bottlenecks
- **What happens:** Allowing an AI system to rewrite both system architecture (L1) and its own verifier creates a self-referential validation barrier: no independent checker remains to prove the new verifier is sound.
- **Why it works:** Keeping L0/L1 safety envelopes and deterministic verifiers human-owned preserves mathematical trust while automating L2/L3 code and policy search underneath.
- **Why it breaks (`information`):** When verification cost exceeds generation cost by 100x-1,000x, commercial value shifts away from token generation toward fast multi-fidelity verifiers, hardware digital twins, and automated repair graphs.
- **Exact disproof test:** Track the share of total compute spent on verification, simulation, and synthesis versus LLM token generation across 2027-2031 hardware and cloud teams.
- **3-Lens Evidence:** `[3-5 Year Outlook]` Synthesizing `arXiv:2607.21659`, `arXiv:2602.15241`, `arXiv:2610.17184`, and 2026 OCP/NeurIPS/ISCA signals, the highest-leverage commercial opportunities for 2027-2031 are (1) calibrated analytical-ML hardware surrogates (Concorde/DuoDiscover pattern), (2) isolated cheat-proof kernel and RTL verifiers, (3) graph-based datacenter diagnostics (HardwareDx pattern), and (4) power-to-rack climate and grid co-design platforms (Prometheus/DSX pattern).
