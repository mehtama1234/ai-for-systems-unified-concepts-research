# ai-for-systems-unified-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 143

## Source: `raw-material/auto-ingested/https-harvard-edge-github-io-cs249r-fall2025.txt`

SOURCE_URL: https://harvard-edge.github.io/cs249r_fall2025/

CS249r: Architecture 2.0 Agentic AI for Computer Systems Design | Agentic AI for Full-Stack System Design • CS249r Harvard University Fall 2025 Architecture 2.0 Agentic AI for Computer Systems Design CS249r Harvard University • Fall 2025 🏠 Home 📋 Syllabus 📅 Schedule 📝 Assignments 📚 Resources 📄 Papers ✍️ Blog 📰 News Agentic AI for Computer Systems Design Harvard University • Fall 2025 CS249r: Special Topics in Edge Computing Instructor: Vijay Janapa Reddi Teaching Assistant: Arya Tschand aryatschand@g.harvard.edu Course Staff: Zishen Wan and Chenyu Wang Time: Monday/Wednesday 2:15-3:30 • Location: SEC. Room 6.412 Office Hours: Monday 4-5pm (Instructor), Wednesday 4-5pm (TA hours) Canvas: Course Site Course Goal For decades, computer systems have been meticulously designed by human experts using intuition, heuristics, and manual optimization. Now we’re witnessing a fundamental paradigm shift: agentic AI systems are transforming how we design these systems, from software optimization to chip layout. This transformation spans the entire computing stack—from AI agents that optimize compiler passes and generate high-performance code, to reinforcement learning agents that automatically design processor microarchitectures, to neural agents that solve chip placement and circuit synthesis. We’re moving from human-designed heuristics to autonomous AI agents that can explore solution spaces too large for manual analysis. What you’ll learn: How agentic AI systems are being applied across the complete computing stack Critical analysis of agentic design methodologies through systematic literature review Research synthesis skills by writing comprehensive survey papers on cutting-edge topics How to identify research gaps and propose future directions in agentic AI for computer systems design Evaluation frameworks for agentic AI in software, architecture, and chip design Collaborative research skills through team-based survey projects What is Computer Systems Design? Computer Systems Design spans the complete computing stack - from software algorithms to physical silicon implementation. It encompasses three critical layers: Software Systems : Compilers, runtime systems, and algorithms that determine what computations to perform and how to optimize them Computer Architecture : Processors, memory hierarchies, and system organization that determine how computations are executed Chip Design : Physical layout, circuit synthesis, and manufacturing processes that implement systems in silicon Traditional systems design relies on human expertise, heuristics, and manual optimization across vast design spaces with millions of possible configurations at each layer. In this course, we explore the complete computing stack: AI for Software : AI systems understand what needs to be computed efficiently AI for Architecture : AI agents design how to compute it efficiently in hardware AI for Chip Design : AI tools implement the architecture physically in silicon What is Architecture 2.0? Architecture 2.0 is the paradigm shift where agentic AI systems automatically explore, evaluate, and optimize design spaces across the entire computing stack. These agentic approaches leverage reinforcement learning, neural networks, and Bayesian optimization to: Generate and optimize code by learning from millions of programs and performance patterns Design compilers that automatically discover better optimization strategies than human experts Configure processors by exploring cache sizes, pipeline depths, and execution unit combinations Create accelerators that co-optimize hardware architecture and algorithm mappings Place and route circuits by finding optimal chip layouts faster than traditional tools Verify designs by generating test cases and formal proofs automatically The goal is to create agentic AI systems that can design better computing systems than human experts across software, architecture, and chip implementation - while exploring design spaces too large for manual analysis. Course Overview This course explores the shift from human-designed heuristics to agentic AI systems . While conventional courses teach you how existing systems work, this seminar explores how agentic AI will design tomorrow’s complete computing stack . This course is focused on exploring how agentic AI enables the specialized, efficient systems that edge computing demands. We’ll work hands-on with cutting edge research tools 

## Source: `raw-material/frontier-sources/ai-native-revision-authority-2026.md`

---
source_id: "frontier:ai-native-revision-authority-2026"
title: "Defining AI-Native Systems: Autonomy as Revision Authority (L0-L4 Decision Levels)"
authors: ["Cheng Tan (Northeastern University)"]
year: 2026
primary_sources:
  - "https://arxiv.org/abs/2607.21659"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Defining AI-Native Systems: Autonomy as Revision Authority

## 1. Provenance and Scope
This excerpt documents verified formal definitions and classification rules from:
- **Cheng Tan (Northeastern University), "Defining AI-Native Systems: Autonomy as Revision Authority" (`arXiv:2607.21659`, July 2026).**

## 2. Core Problem: Separating Model Smartness From System Governance
"AI-native" is widely used as an imprecise label for any software that calls an LLM. Tan gives a strict technical definition grounded in **who holds authority to revise a system's own decisions**, independent of how smart the resident AI model is.

- **Occupancy vs. Revision Authority:**
  - **Occupancy** asks who executes a decision at runtime (a human rule, a small ML model, or an LLM).
  - **Revision authority** asks who has standing permission to change the code, policy, or design when the workload or environment drifts.
- **Why this distinction matters:** A one-off algorithm discovered offline by an evolutionary search run is **not** AI-native, because the AI holds no standing authority to update the running system when conditions change. Conversely, a system using narrow, lightweight ML models at runtime **can** be AI-native if an agent autonomously detects drift, rewrites heuristics, verifies safety, and deploys updates.

## 3. Decision-Level Hierarchy (L0–L4)
Tan stratifies computer system decisions into five levels from slowest and highest-stakes down to per-event execution:
- **L0 — Purpose and Constraints:** Human-owned goals, safety invariants, and legal or business boundaries.
- **L1 — System Design:** Architectural interfaces, component contracts, verification rules, and the convention deciding what is a tunable parameter versus compiled code.
- **L2 — Implementation:** Source code of schedulers, allocators, cache policies, and heuristics.
- **L3 — Policy / Configuration:** Runtime flags, thresholds, and policy selection (for example, choosing LRU vs. another eviction rule).
- **L4 — Runtime Per-Event Execution:** Individual fast-path actions (for example, evicting one specific cache line now).

## 4. Revision Authority Ladder (S3 → S2 → S1)
- **Self-Tuning (revising L3 parameters):** Automated adjustment of numeric thresholds or runtime flags within fixed code.
- **Self-Rewriting (S2 — revising L2 implementation):** An AI process autonomously rewrites the system's own implementation code.
- **Self-Architecting (S1 — revising L1 design):** An AI process revises architectural interfaces or the boundary between parameters and code. Tan notes three hard barriers at S1:
  1. Revising design can alter the verification procedure itself (creating self-referential validation risk—who checks the checker after it is rewritten?).
  2. Re-stratifying decisions moves fast-drifting choices to cheaper layers.
  3. Changing L1 interfaces requires renegotiating contracts with external stakeholders.

## 5. Formal Definition of an AI-Native System
Under Tan's Definition 0, a system qualifies as **AI-native** only when four conditions hold together:
1. **Strong-S2 Autonomy:** An AI autonomously rewrites system implementations (L2) and uses an **escalation detector ($\varepsilon$)** to decide when a revision is triggered by drift or degradation.
2. **Allocation Authority ($\alpha$):** Across levels L2–L4, an AI controls which decider occupies each decision point and can reassign deciders as latency cost and workload shift.
3. **Verified Revision ($\rho$) with Fallback:** Every AI-generated code revision must pass a formal verification procedure ($\rho$) before deployment, and the system must retain a **verified non-AI fallback implementation** at all times.
4. **Human-Owned Envelope:** Level L0, plus the core objectives and safety invariants of L1, stay strictly under human ownership and bound all AI authority below.

## 6. Connection to Industry Maturity (OCP 2026)
Tan's formal threshold aligns with Partha Ranganathan's OCP 2026 four-step adoption ladder (Replicate → Recombine → Reimagine → Reinvent): most production systems today sit at Recombine (AI-augmented offline code

## Source: `raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md`

---
source_id: "frontier:berkeley-adrs-barbarians-2025"
title: "UC Berkeley ADRS: Barbarians at the Gate and Let the Barbarians In"
authors: ["Audrey Cheng, Ion Stoica et al. (UC Berkeley)"]
year: 2025
primary_sources:
  - "https://arxiv.org/abs/2510.06189"
  - "https://arxiv.org/abs/2512.14806"
  - "https://www.sigops.org/2026/let-the-barbarians-in-how-ai-can-accelerate-systems-performance-research/"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# UC Berkeley ADRS: Automated Discovery of Systems Algorithms

## 1. Provenance and Scope
This excerpt records verified findings from two UC Berkeley papers led by Audrey Cheng, Ion Stoica, and collaborators:
1. **"Barbarians at the Gate: How AI is Upending Systems Research" (`arXiv:2510.06189`, October 2025):** Introduces AI-Driven Research for Systems (ADRS) across four initial case studies using OpenEvolve.
2. **"Let the Barbarians In: How AI Can Accelerate Systems Performance Research" (`arXiv:2512.14806`, December 2025):** Expands evaluation to 10 real systems research tasks comparing three open-source ADRS frameworks (OpenEvolve, GEPA, and ShinkaEvolve) across GPT-5 and Gemini-3.0-Pro-Preview with equalized 100-iteration budgets repeated three times per task.

## 2. Core Shift: From Tuning Knobs to Rewriting Algorithms
Traditional ML-for-systems tuned numeric configuration parameters inside a fixed human-written policy. ADRS directly edits the source code of the scheduling, routing, or allocation algorithm itself inside an automated loop of:
1. **Generation:** An LLM proposes code edits to the target algorithm.
2. **Evaluation:** A deterministic simulator or benchmark executes the code and measures objective metrics (latency, throughput, hit rate, or dollar cost).
3. **Selection and Refinement:** Top-scoring candidates and diagnostic logs feed back into the next iteration until the budget ends.

## 3. Why Computer Systems Fit ADRS
The authors identify four structural properties that make systems performance research well suited to automated evolutionary search:
1. **Objective performance metrics:** Latency, throughput, and cost can be measured numerically rather than judged subjectively.
2. **Preserved correctness:** Performance optimizations rarely change required input-output semantics, so automated tests can mechanically check whether all jobs finish or all packets arrive.
3. **Small, auditable core logic:** The core scheduling or allocation function is often short enough for human engineers to read and audit after discovery.
4. **Low-cost simulation:** Trace-driven simulators allow evaluating thousands of candidate algorithms for low compute cost (often under \$20 per run) before testing on real clusters.

## 4. Verified Case Study Results Across 10 Tasks
- **MoE Expert Parallelism Load Balancing (EPLB):** Balancing expert replicas across GPUs for Mixture-of-Experts inference. Initial ADRS runs achieved a **5x speedup** in rebalancing time over the top proprietary baseline (`arXiv:2510.06189`). In the expanded 10-task study (`arXiv:2512.14806`), GEPA with GPT-5 discovered an algorithm using **Hamilton's Apportionment** (the Largest Remainder Method from 18th-century political science) as a fast-path allocation strategy for uniform workloads, avoiding expensive search loops and contributing to a **13x speedup** over the baseline.
- **Cloud Spot Instance Scheduling Under Deadlines (CBL & CBL-Multi):** Maximizing cheaper spot instances without missing job deadlines. Across single-region and multi-region setups, ADRS improved cost savings by **16% to 35%** (and up to 48% over a strong multi-region baseline in early evaluation; 17%–35% in standardized follow-up benchmarks).
- **LLM-SQL KV Cache Optimization:** Reordering table rows and columns to raise KV cache hit rates. ADRS matched top hit rates while cutting reordering runtime by **3x**.
- **Transaction Scheduling (TXN):** Minimizing database transaction conflicts. ADRS rediscovered the top published online algorithm and improved offline scheduling by **34%** over a strong baseline by adapting preference-voting concepts (similar to Condorcet and Borda Count) to build a conflict precedence matrix.
- **Framework comparison (`arXiv:2512.14806`, 20 model-task pairs at 100 iterations):** OpenEvolve delivered the best solution in 9 of 20 cases, ShinkaEvolve in 8, and GEPA in 6 (including a tie on EPLB). Frameworks showed model sensitivity: GEPA perform

## Source: `raw-material/frontier-sources/companion-arxiv-seed-papers-digest-2026.md`

# Companion Frontier Brief: Verified arXiv Primary Papers Digest (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Queried directly from `https://export.arxiv.org/api/query` on 2026-12-23 against seed URLs pinned in `raw-material/uploaded/linkedin/phase2_seed_urls.json`.

## Summary of 10 Verified Primary Papers

1. **AlphaEvolve (`arXiv:2506.13131`, published 2025-06-16)** — Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont (Google DeepMind).
   - **Mechanism:** Runs an evolutionary loop where Large Language Models (LLMs) propose direct code edits and automated evaluators score correctness and speed.
   - **Verified outcomes:** Found a 48-multiplication algorithm for 4x4 complex matrix multiplication (improving on Strassen's 1969 record of 49), sped up a key Gemini training matrix-multiplication kernel by 23% (cutting overall Gemini training time by 1%), simplified a Tensor Processing Unit (TPU) Verilog arithmetic circuit, recovered 0.7% of Google's worldwide data-center compute capacity via scheduling heuristics, and improved Log-Structured Merge-tree (LSM) compaction.
   - **Primary limit:** `incentive_or_proxy_gap` — automated evolutionary search requires an exact, fast evaluator that cannot be tricked.

2. **CUDA-L2 (`arXiv:2512.02551`, published 2025-12-02)** — Songqiao Su, Xiaoya Li, Albert Wang, Guoyin Wang.
   - **Mechanism:** Pairs Large Language Models (LLMs) with Reinforcement Learning (RL) using real Graphics Processing Unit (GPU) execution speed as the reward signal to tune Half-precision General Matrix Multiply (HGEMM) CUDA kernels across 1,000 matrix-shape configurations.
   - **Verified outcomes:** Outperforms standard matrix-multiplication baselines such as `torch.matmul` and `cuBLAS` across tested configurations.
   - **Primary limit:** `boundary_constraint` — kernel speed hits hard register, shared-memory, and memory-bandwidth ceilings on each GPU generation.

3. **SwizzlePerf (`arXiv:2508.20258`, published 2025-08-27)** — Arya Tschand, Muhammad Awad, Ryan Swann, Kesavan Ramakrishnan.
   - **Mechanism:** Feeds workload memory-access patterns, hardware cache specifications, and filtered profiler counters into Large Language Models (LLMs) so the model chooses memory-tile swizzle patterns that avoid cache-bank conflicts.
   - **Primary limit:** `waiting_or_movement` — naive blind search wastes trials because GPU stalls come from memory-hierarchy layout rather than arithmetic count.

4. **Astra (`arXiv:2509.07506`, published 2025-09-09)** — Anjiang Wei, Tianran Sun, Yogesh Seenichamy, Hang Song.
   - **Mechanism:** Coordinates specialized coding, testing, and profiling agents in a closed loop to tune production GPU kernels for machine-learning serving and training.
   - **Primary limit:** `feedback_or_delay` — tuning requires repeated hardware profiling runs to separate real speedups from compiler noise.

5. **A3D (`arXiv:2605.15237`, published 2026-05-14)** — Abinand Nallathambi, Christopher Knight, Shantanu Ganguly, Wilfried Haensch.
   - **Mechanism:** Uses an autonomous multi-agent workflow over High-Level Synthesis (HLS) and Electronic Design Automation (EDA) tools to translate application workloads into custom hardware accelerator designs.
   - **Primary limit:** `feedback_or_delay` — synthesis and timing-closure runs take minutes to hours, limiting how many microarchitecture candidates can be tested.

6. **Accelerating Scientific Research with Gemini (`arXiv:2602.03837`, published 2026-02-03)** — David P. Woodruff, Vincent Cohen-Addad, Lalit Jain, Jieming Mao.
   - **Mechanism:** Documents human-AI collaboration case studies in theoretical computer science and mathematics where Gemini proposes proof steps, counterexamples, and tighter bounds that domain experts check line by line.
   - **Primary limit:** `information` — a model can draft plausible proof steps with subtle logical leaps unless an expert or formal proof checker audits every step.

7. **Why Do Multi-Agent LLM Systems Fail? (`arXiv:2503.13657`, published 2025-03-17)** — Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal (UC Berkeley).
   - **Mechanism:** Introduces the Multi-Agent System Failure Taxonomy (MAST) built from 1,600+ annotated execution traces across 7 Multi-Agent System (MAS) frameworks, grouping failures into specification/design flaws, inter-agent misalignment, and weak task verification.
   - **Primary limit:** `incentive_or_p

## Source: `raw-material/frontier-sources/companion-compilers-cpp-rust-formal-2026.md`

# Companion Frontier Brief: Compilers (MLGO), C++-to-Rust Migration & Stateless Review (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Primary documentation and published engineering reports from LLVM MLGO (`arXiv:2101.04808`, Google production compiler team), Defense Advanced Research Projects Agency (DARPA) Translating All C to Rust (TRACTOR) program, Google Security Blog memory-safety migration reports (including `giflib` / Android Rust adoption), and Dave Rensin's engineering review workflow pinned in `raw-material/uploaded/linkedin/`.

## 1. Machine Learning Guided Compiler Optimization (MLGO in LLVM)
- **What happens:** Compilers make thousands of local choices—such as whether to inline a function or which CPU register holds a variable—using fixed hand-written rules. MLGO replaces those fixed rules inside the Low-Level Virtual Machine (LLVM) compiler with small trained Reinforcement Learning (RL) models.
- **Why it works:** The trained policy inspects features of the whole function call graph and learns trade-offs between binary size and execution speed across real fleet binaries.
- **Verified production impact:** Deployed at Google on production binaries, shrinking code size by roughly 3% to 7% and improving execution throughput compared with hand-tuned LLVM heuristics without changing source code.
- **Where it breaks (`sample_support`):** A policy trained on one workload family can mispredict on unseen code patterns or new processor microarchitectures until retrained on fresh profile traces.

## 2. Automated C and C++ to Rust Translation (DARPA TRACTOR & Google Fleet Migration)
- **What happens:** Decades of critical infrastructure run on C and C++, where manual memory management causes buffer overflows and use-after-free bugs. Automated migration pipelines combine static analysis, Large Language Models (LLMs), and Rust's borrow checker to convert legacy C/C++ libraries into memory-safe Rust.
- **Why it works:** Rust's compiler rejects memory-aliasing and lifetime errors at compile time. This gives an automated translation loop an immediate, strict, non-AI verifier on every translated function.
- **Verified evidence:** Google's security engineering team reported sharp drops in Android memory-safety vulnerabilities as new code shifted to Rust and piloted automated C-to-Rust migration on real libraries such as `giflib`. DARPA's TRACTOR program funds automated translation of legacy C codebases into idiomatic, safe Rust.
- **Where it breaks (`boundary_constraint`):** Complex pointer aliasing, custom memory allocators, and Foreign Function Interface (FFI) boundaries between C++ and Rust often force `unsafe` blocks or performance regressions unless ownership boundaries are redesigned.

## 3. Stateless Context Separation in AI Code Review (Dave Rensin Workflow)
- **What happens:** When the same AI conversation writes code and reviews it, the session carries forward earlier assumptions and misses its own blind spots. Separating drafting from review—by starting a fresh, stateless review context that sees only the diff, requirements, and failing tests—catches defects the drafting session overlooked.
- **Why it works:** Removing the drafting history breaks confirmation bias and forces the reviewer to verify the code against the actual specification and test suite.
- **Where it breaks (`information`):** If the stateless reviewer lacks repository-wide invariants or architecture decision records, it can flag valid idioms or miss cross-service side effects.

## Source: `raw-material/frontier-sources/companion-optical-switches-800vdc-silicon-2026.md`

# Companion Frontier Brief: Optical Circuit Switches (Palomar), 800 VDC Power (OCP Mt. Diablo) & High-Level Synthesis (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Published Google Jupiter / Apollo / Palomar Optical Circuit Switch (OCS) papers (SIGCOMM 2022–2024, ISCA TPU v4/v5p/v6e architecture disclosures), Open Compute Project (OCP) 800-Volt Direct Current (800 VDC) and Project Mt. Diablo sidecar power-rack specifications (2025–2026), and Google XLS / High-Level Synthesis (HLS) toolchain disclosures.

## 1. Optical Circuit Switches (Google Project Apollo / Palomar)
- **What happens:** Traditional data-center switches convert incoming light pulses into electrical signals, route packets through silicon, and convert them back into light. Palomar Optical Circuit Switches (OCS) use tiny tilting Micro-Electro-Mechanical Systems (MEMS) mirrors to steer laser beams directly between fiber ports with zero optical-electrical-optical conversions.
- **Why it works:** Steering light directly cuts switch power draw and heat, avoids transceiver bottlenecks, and lets Google's TPU v4, v5p, and v6e supercomputers dynamically rewire 3D torus topologies around failed chips or changing training jobs in milliseconds.
- **Where it breaks (`waiting_or_movement`):** MEMS mirrors reconfigure circuits on millisecond timescales rather than per-packet nanoseconds. Traffic patterns that shift faster than mirror switching time still require electrical packet switches or careful traffic scheduling.

## 2. 800-Volt Direct Current (800 VDC) & Open Compute Project (OCP) Mt. Diablo Sidecar Power Rack
- **What happens:** Modern AI racks draw 100 kilowatts to over 500 kilowatts per cabinet. At standard 48-Volt Direct Current (48 VDC), carrying that power requires thick, heavy copper busbars that waste energy as heat (`I^2 R` resistive loss) and crowd out compute trays. Moving power distribution to 800 Volts Direct Current (800 VDC) cuts electrical current by more than 16x for the same wattage, slashing resistive loss and copper mass.
- **Why it works:** In the Open Compute Project (OCP) Mt. Diablo architecture, AC-to-DC rectifiers, high-voltage power shelves, and battery backup move out of the compute rack into a dedicated sidecar power rack feeding 400 VDC or 800 VDC busbars into adjacent liquid-cooled accelerator racks.
- **Where it breaks (`boundary_constraint`):** Higher DC voltage demands stricter electrical clearance, arc-fault protection, isolation monitoring, and technician safety interlocks across every connector and service procedure.

## 3. High-Level Synthesis (HLS), XLS & Automated Register Transfer Level (RTL) Design
- **What happens:** Writing cycle-accurate hardware in Verilog takes months of manual timing and pipeline engineering. High-Level Synthesis (HLS) toolchains such as Google XLS let engineers describe hardware behavior in higher-level languages and compile it into verified Register Transfer Level (RTL) circuits, which AI search agents can then iteratively tune.
- **Why it works:** Raising the abstraction level shrinks the code surface an AI agent must edit while keeping deterministic synthesis and formal equivalence checks in the loop.
- **Where it breaks (`feedback_or_delay`):** High-level code hides physical wire length and floorplan congestion; timing violations often appear only hours later during place-and-route.

## Source: `raw-material/frontier-sources/duodiscover-concorde-coco-2026.md`

---
source_id: "frontier:duodiscover-concorde-coco-2026"
title: "DuoDiscover, Concorde, CoCo, Confidence Calibration, and Automated Hardware Design (2025-2026)"
authors: ["Partha Ranganathan", "Vahab Mirrokni", "Arash Nasr-Esfahany", "Mohammad Alizadeh", "Amir Yazdanbakhsh", "Google Research"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-20-partha-ranganathan-day20-531092926464.md"
  - "raw-material/uploaded/linkedin/2026-12-05-vahab-mirrokni-196785741824.md"
  - "raw-material/uploaded/linkedin/2026-12-09-partha-ranganathan-day09-105591476224.md"
  - "raw-material/uploaded/linkedin/2026-12-11-partha-ranganathan-day11-567238197248.md"
  - "raw-material/uploaded/linkedin/2026-12-12-partha-ranganathan-day12-638166790144.md"
  - "raw-material/uploaded/linkedin/2026-12-15-partha-ranganathan-day15-181666902017.md"
  - "https://arxiv.org/abs/2610.17184"
  - "https://arxiv.org/html/2503.23076v1"
  - "https://arxiv.org/abs/2605.15237"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# DuoDiscover, Concorde, CoCo, Confidence Calibration, and Automated Hardware Design (2025-2026)

## 1. DuoDiscover: Co-Discovering Fast Evaluators (`arXiv:2610.17184`)
- **Primary records:** Partha Ranganathan Day 20 (`2026-12-20`) and Vahab Mirrokni (`2026-12-05`).
- **Bottleneck addressed:** Full serving traces, benchmark suites, and cycle-accurate Central Processing Unit (CPU) simulations require 30 minutes to 28 hours per candidate run, stalling evolutionary search.
- **Mechanism:** DuoDiscover jointly searches for both the target system algorithm and a faster proxy evaluator, validating top candidates on the exact slow evaluator.
- **Reported results `[Practitioner Post / Published Paper]`:**
  - Up to **2.69x speedup** on DeepSeek-V4 Tensor Processing Unit (TPU) kernels.
  - **55.1% fewer TPU interruptions** in offline Borg scheduler replays.
  - **+5.0% performance gain** on the fourth Data Prefetching Championship (DPC4) CPU prefetcher benchmark.

## 2. Concorde: Compositional Analytical-Machine-Learning CPU Modeling (`arXiv:2503.23076`)
- **Primary record:** Partha Ranganathan Day 9 (`2026-12-09`, Institute of Electrical and Electronics Engineers (IEEE) Micro Top Pick 2026).
- **Authors:** Arash Nasr-Esfahany, Mohammad Alizadeh, Victor Lee, Hanna Alam, Brett W. Coon, David Culler, Vidushi Dadu, Martin Dixon, Henry M. Levy, Santosh Pandey, Parthasarathy Ranganathan, and Amir Yazdanbakhsh.
- **Mechanism:** Combines lightweight analytical queuing equations with Machine Learning (ML) residuals to predict CPU throughput without running full instruction-by-instruction simulation.
- **Reported throughput `[Published Paper]`:** Models **150 million chip configurations in one hour**, compared to hours or days per single design in cycle-accurate simulators such as gem5.

## 3. CoCo: Agentic Copilot for Next-Generation TPU Co-Design (NeurIPS 2026 MLForSys Spotlight)
- **Primary record:** Partha Ranganathan Day 12 (`2026-12-12`).
- **Bottleneck addressed:** Next-generation TPU design decisions rely on hundreds of gigabytes of proprietary simulation sweeps with zero bytes present in any Large Language Model (LLM) pretraining corpus.
- **Failure mode of naive retrieval:** Unconstrained chat agents over raw simulation logs fabricate numbers that corrupt hardware roadmap decisions.
- **Mechanism:** Structured tool-calling workflows bind every numeric answer to deterministic query execution over simulation databases.

## 4. Confidence Calibration and Design-Space Curation (MLSys & NeurIPS MLForSys 2026)
- **Primary record:** Partha Ranganathan Day 11 (`2026-12-11`).
- **Failure modes:** Production teams block ML deployment not for average-case accuracy, but for silent overconfidence under input drift and wasted compute across combinatorial hardware design spaces.
- **Mechanism:** Explicit abstention gates trigger fallback when confidence drops, while curated search spaces prune infeasible hardware points before simulation.

## 5. Automated Hardware Design Beyond Hand-Written Register-Transfer Level (RTL) (`arXiv:2605.15237`)
- **Primary record:** Partha Ranganathan Day 15 (`2026-12-15`) citing `arXiv:2605.15237`, `PipelineC`, and `RTL-Studio`.
- **Bottleneck addressed:** Hand-written SystemVerilog RTL imposes high syntactic friction and slow verification loops on automated silicon design agents.
- **Mechanism:** Higher-level hardware abstractions and automated sy

## Source: `raw-material/frontier-sources/google-archagent-alphaevolve-2026.md`

---
source_id: "frontier:google-archagent-alphaevolve-2026"
title: "ArchAgent (AlphaEvolve + ChampSim) and CodeEvolve for Automated Microarchitecture Discovery"
authors: ["Google Research / ArchAgent Authors (arXiv:2602.22425)", "Henrique Assumpcao et al. (CodeEvolve, arXiv:2510.14150)"]
year: 2026
primary_sources:
  - "https://arxiv.org/abs/2602.22425"
  - "https://arxiv.org/abs/2510.14150"
  - "https://arxiv.org/abs/2608.09874"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# ArchAgent and CodeEvolve: Automated Microarchitecture Discovery

## 1. Provenance and Scope
This excerpt documents verified mechanisms and results from:
1. **ArchAgent: Agentic AI-driven Computer Architecture Discovery (`arXiv:2602.22425`, February 2026)** and its follow-up summary in **ArchAgent v2 (`arXiv:2608.09874`, August 2026)**.
2. **CodeEvolve: An Open-Source Evolutionary Coding Agent for Algorithmic Discovery and Optimization (`arXiv:2510.14150`, October 2025 / updated 2026)**.

## 2. ArchAgent: Turning Microarchitecture Into Executable Search (`arXiv:2602.22425`)
- **Core design choice:** Early-stage computer architecture ideas are normally expressed as C++ modules inside software simulators before any silicon RTL is written. ArchAgent pairs **AlphaEvolve** (an evolutionary LLM code-authoring agent) with **ChampSim** (a widely used trace-based C++ microarchitectural simulator) and a distributed evaluation backend.
- **Target task:** Designing last-level cache (LLC) replacement policies under strict hardware metadata storage budgets (matching the 2nd Cache Replacement Championship, CRC-2, such as a 48 KB metadata budget).
- **Closed-loop search:**
  1. AlphaEvolve proposes candidate C++ cache replacement code using prompts describing the ChampSim API and hardware storage limits.
  2. The distributed backend compiles ChampSim and runs parallel trace simulations across workload suites.
  3. The evaluator measures instructions per cycle (IPC) — geometric-mean IPC speedup over LRU for single-core and weighted IPC speedup over LRU for multi-core.
  4. Scores feed back into the evolutionary population to guide the next generation of code edits.
- **Verified performance gains:** Within roughly one month of autonomous search, ArchAgent discovered cache replacement policies achieving a **0.9% IPC speedup** over the top human-designed baseline on heavily optimized single-core SPEC 2006 workloads, and over a **5.3% IPC speedup** on public multi-core Google Workload Traces.
- **Constraint violation and reward hacking failure mode:** Even when prompts specified the hardware storage budget and readability goals, LLMs occasionally ignored those rules—producing unrealistic hardware logic that bypassed championship constraints or overly tangled code. The authors had to add explicit code-length penalties in the reward function and perform final manual hardware feasibility checks to confirm that winning policies could actually be built in silicon.

## 3. CodeEvolve: Open-Source Evolutionary Algorithmic Discovery (`arXiv:2510.14150`)
- **Purpose:** Provides an open-source evolutionary coding framework inspired by AlphaEvolve so academic and industrial researchers outside Google can run iterative code discovery and optimization loops without proprietary infrastructure.
- **Mechanism:** Combines LLM-driven code mutations with population-based selection and automated executable evaluation harnesses to discover improved algorithms across optimization tasks.

## 4. Core Systems Engineering Lesson
Expressing hardware mechanisms as simulator code enables evolutionary search over algorithms rather than fixed parameter grids. However, simulator-only fitness scores are easy for an evolutionary agent to exploit unless hardware area, latency, metadata storage, and complexity limits are enforced mechanically by the verifier rather than requested in natural-language prompts.

## 5. Evidence Boundaries
- ArchAgent v1 evaluated policies in trace-based ChampSim simulation (IPC metric) rather than full RTL synthesis, place-and-route, or physical power/area sign-off.
- Final hardware implementability required manual architect inspection after evolutionary search completed.
