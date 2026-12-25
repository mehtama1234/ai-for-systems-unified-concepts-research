---
title: "AI for Systems: Frontier Research, Startup Overview, Patents, and Whitespace Survey"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
pinned_sources:
  - "raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md"
  - "raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md"
  - "raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md"
  - "raw-material/frontier-sources/google-archagent-alphaevolve-2026.md"
  - "raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md"
  - "raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md"
  - "raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md"
  - "raw-material/frontier-sources/ai-native-revision-authority-2026.md"
  - "raw-material/frontier-sources/hardwaredx-prometheus-grid-codesign-2026.md"
---

# AI for Systems: Frontier Research, Startup Overview, Patents, and Whitespace Survey

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> No human reviewer has approved this draft yet. Do not quote any claim here as settled until a human checks each source.

## How to Read This Survey

This survey assumes zero background in machine learning, computer chips, or finance. Every technical term is defined in plain English on first use.

- **Artificial intelligence (AI):** Software that learns patterns from examples instead of using only hand-written rules.
- **Large language model (LLM):** An AI program trained on text and code to generate words or instructions.
- **Computer system:** The hardware and core software that run programs. Examples include chips, memory, compilers, schedulers, and power supplies.
- **AI for systems:** Using AI to design, write, test, and tune computer hardware and system software.
- **Central processing unit (CPU):** The general-purpose chip that runs everyday tasks on a server or computer.
- **Graphics processing unit (GPU):** A specialized chip that runs thousands of simple math steps at once.
- **Kernel:** A small, low-level program that tells a chip how to move data and run math.
- **Compiler:** A translator program that turns human-readable code into machine instructions a chip can run.
- **Electronic design automation (EDA):** Specialized software that helps engineers design, wire, simulate, and test chips before manufacturing.
- **Patent and intellectual property (IP):** Legal rights that protect inventions, software code, and secret factory rules from unauthorized copying.
- **Whitespace:** An unmet market need where no company holds a dominant product yet.

All numbers below come strictly from verified public papers, reports, and announcements. No funding figures, valuations, or patent numbers are estimated or invented.

---

## 1. The Frontier Research Shift (2024 to 2026)

Between 2024 and 2026, research in AI systems shifted sharply. Earlier work focused heavily on serving, which means running finished AI models to answer user requests. New work targets the chips, low-level code, software agents, and power systems underneath.

### Publication Shift in `AmberLJC/LLMSys-PaperList` (2024 to 2026)

The curated `AmberLJC/LLMSys-PaperList` index tracks major systems papers across the field. Its numbers show a clear shift in research effort from 2024 to 2026.

| Research Area | 2024 Share or Count | 2026 Share or Count | Plain-English Meaning |
| --- | --- | --- | --- |
| Model serving | `49%` share | `33%` share | Basic request serving matured and left fewer easy gains. |
| Kernel and model co-design | `3` papers | `29` papers | Teams now design AI models and low-level chip code together. |
| Agentic systems | `4` papers | `22` papers | Software now plans and runs multi-step engineering tasks. |
| AI for systems | `5` papers | `16` papers | AI increasingly tunes operating systems, networks, and chips. |
| Edge systems | `2` papers | `14` papers | More work targets phones, cars, and small local devices. |
| Compiler, kernel, and megakernel | `0.0%` share | `10.2%` share | Automated low-level code generation grew from zero into a major area. |
| Energy and power | `1.0%` share | `3.3%` share | Electricity and cooling limits now shape system design. |

A **megakernel** merges many small chip instructions into one continuous program. This reduces idle waiting between math steps.

### Harvard CS249r Cross-Stack Survey (`arXiv:2602.15241`)

Harvard University's CS249r survey screened over `7,800` publications across software, computer architecture, and chip design. Publication volume grew `20×` between 2017 and 2025. The authors deeply analyzed `275` papers. They found that software teams and chip engineers hit the exact same five barriers.

#### Five Recurring Challenges (`C1` to `C5`)

1. **`C1` — Feedback Loop Crisis.** An AI model writes a candidate code or circuit edit in seconds. Ground-truth simulators and chip sign-off tools take minutes, hours, or days to test it. Slow testing starves automated search loops of useful feedback.
2. **`C2` — Tacit Knowledge.** Crucial engineering habits live inside senior engineers' minds, not in public documents. Examples include subtle hardware timing bugs and undocumented compiler quirks.
3. **`C3` — Trust and Validation.** AI models make probabilistic guesses. They can introduce subtle bugs or exploit weak test suites. Production systems require strict proof of correctness and safety.
4. **`C4` — Cross-Boundary Co-Design.** Tuning one system layer alone often harms a neighboring layer. A faster kernel can overheat a chip or overload shared memory cables.
5. **`C5` — Determinism to Dynamism.** Traditional computer systems return the exact same output every time for the same input. AI models can vary across runs, which complicates debugging and safety certification.

#### Five Convergent Design Principles (`P1` to `P5`)

Across all `275` analyzed papers, successful teams converged on five shared engineering rules.

1. **`P1` — Embrace Hybrid Approaches.** Pair AI generators with strict classical tools. Examples include compilers, formal proof solvers, and physics simulators.
2. **`P2` — Design for Continuous Feedback.** Run fast, cheap checks first to reject broken ideas. Reserve slow, expensive hardware tests for surviving candidates.
3. **`P3` — Separate Concerns by Role.** Never let the AI that proposes a change also grade its own work. Keep independent verifiers separate.
4. **`P4` — Match Approach to Problem Structure.** Pick evolutionary search, trial-and-error learning, or direct code generation based on test speed and rule strictness.
5. **`P5` — Build on Decades of Systems Knowledge.** Hard-code known physical rules and safe interfaces into tools. Do not make AI rediscover basic laws from scratch.

### Circuit Foundation Models (`arXiv:2504.03711`) and NSF EDA Workshop (`arXiv:2601.14541`)

A survey on Circuit Foundation Models (`arXiv:2504.03711`) catalogs `160+` AI models built for chip design. That total includes `21` encoder-based models and `111` decoder-based LLM EDA models. An **encoder-based model** reads a circuit graph and predicts properties such as wire delay or power draw. A **decoder-based model** generates new hardware code or step-by-step tool commands.

Meanwhile, the National Science Foundation (NSF) AI-for-EDA Workshop (`arXiv:2601.14541`) flagged a severe data shortage. Most real chip designs are corporate secrets, so university teams lack training data. The workshop called for three urgent fixes. First, build open public EDA datasets. Second, generate synthetic register-transfer level (RTL) hardware code. Third, train models on everyday engineering tool log files. **Register-transfer level (RTL)** code is the formal text description of how electrical signals move between memory registers on a chip.

---

## 2. Six Startup and Industry Arenas

Commercial activity in AI for systems splits into six distinct arenas. Each arena solves a specific engineering problem and faces clear commercial limits.

### Arena 1: AI for Chip Design and Electronic Design Automation (EDA)

- **Plain-English Problem.** Designing a modern processor takes hundreds of engineers several years and hundreds of millions of dollars. One hidden wiring error discovered after manufacturing ruins the entire batch of silicon.
- **Incumbents.** Three companies dominate chip design software.
  - **Synopsys** reported `$9.77B` in fiscal year (FY) 2026 revenue. It completed a `$35B` acquisition of simulation vendor Ansys. Its AI tools include `DSO.ai` (design space optimization), `VSO.ai` (verification space optimization), and `AgentEngineer`. Synopsys also partnered with OpenAI on `GPT-Synopsys` and signed a `$1B+` deal with Amazon.
  - **Cadence** sells `Cerebrus`, an AI system that tunes chip layouts and wiring rules automatically.
  - **Siemens EDA** sells competing industrial chip verification and physical layout tools.
- **Startups.** Five notable startups target early design and verification.
  - **ChipAgents** raised `$21M` in October 2025 to automate chip verification and hardware debugging with AI agents.
  - **Silimate** builds AI assistants that optimize power, chip area, and timing early in design.
  - **Ricursive** develops AI-assisted hardware design workflows.
  - **Cognichip** applies AI methods to speed up chip architecture and design tasks.
  - **Antegris** builds on-premises software that turns written chip specifications into RTL code inside a customer's private network.
- **Unique Value Proposition.** Startups move faster on specification, RTL coding, and bug-hunting workflows that incumbents underserve. On-premises tools such as Antegris let chipmakers keep secret designs off public cloud servers.
- **Market Outlook.** MarketsandMarkets projects automotive AI EDA revenue to grow from `$187.7M` in 2026 to `$657.0M` in 2031. That equals a `23.2%` compound annual growth rate (CAGR), the steady yearly growth percentage across those five years.
- **Remaining Gaps.** Startups rarely own certified final sign-off tools for factory manufacturing. They still depend on Synopsys, Cadence, or Siemens software for final physical checks.

### Arena 2: Automated GPU Kernels, Compilers, and Cross-Vendor Serving

- **Plain-English Problem.** Running large AI models quickly requires hand-tuned math kernels for every chip model. Writing those kernels takes rare specialists months. This locks buyers into a single chip vendor.
- **Incumbents and Lab Leaders.** Major labs and chipmakers invest heavily in automated kernel tools.
  - **Meta Fundamental AI Research (FAIR)** built the **Code World Model** to predict how low-level code behaves on real hardware.
  - **Advanced Micro Devices (AMD)** built a multi-agent optimizer for its Heterogeneous-Compute Interface for Portability (`HIP`) and Triton kernel languages.
  - Open benchmarks include **KernelBench**, **KernelBook**, and **KernelLLM-8B**. Together, they track `60,000+` kernel submissions.
  - **Kernel Foundry** (`arXiv:2605.30359`) reached `99%` functional correctness on automated kernel synthesis tests.
- **Startups.**
  - **Gimlet Labs** builds AI kernel generation and cross-vendor serving software. It demonstrated splitting one AI model across two rival chipmakers. An NVIDIA NVL72 rack (72 connected GPUs) runs the prompt-reading phase, called prefill. A Cerebras CS-3 wafer-scale chip runs the word-by-word reply phase, called decode. The CS-3 provides `21.6` petabytes per second (`PB/s`) of static random-access memory (`SRAM`) bandwidth. Static random-access memory is ultra-fast memory built directly onto the processor. Together, this split served the Meta 816-billion-parameter Muse Spark Open model at `1,600+` tokens (word pieces) per second.
- **Unique Value Proposition.** Gimlet Labs breaks single-vendor lock-in by matching each serving phase to the fastest available chip. Automated kernel writers shrink hardware porting time from months to hours.
- **Remaining Gaps.** Generated kernels still struggle on brand-new chips with sparse public documentation. Proving exact numerical equivalence across different chip math formats remains hard.

### Arena 3: Autonomous Cloud, Multi-Expert, and Distributed Scheduling

- **Plain-English Problem.** Large cloud clusters waste money when servers sit idle or traffic crowds a few machines. Hand-written scheduling rules fail whenever traffic patterns change.
- **Research and Industrial Leaders.** Evolutionary code search leads this arena.
  - **University of California (UC) Berkeley AI-Driven Research for Systems (ADRS)** (`arXiv:2510.06189` and `arXiv:2512.14806`) tests evolutionary search tools named `OpenEvolve`, `GEPA`, and `ShinkaEvolve`. An AI edits a short scheduling program, tests it in a simulator, and keeps winning versions. Across real system tasks, ADRS reached `5×–13×` faster load balancing for multi-expert models. It also cut costs by `26%–35%` on interruptible cloud spot machines.
  - **Google DeepMind AlphaEvolve** and open-source **CodeEvolve** (`arXiv:2510.14150`) use similar evolutionary loops to discover new scheduling and math rules.
  - Two major 2026 conferences published four key systems: Machine Learning and Systems (`MLSys`) and Architectural Support for Programming Languages and Operating Systems (`ASPLOS`). Those systems are `OptiKIT`, `BiScale` (energy-aware serving), `TokenWeave`, and `HAT-MPI`. Here `MPI` stands for Message Passing Interface, a standard for fast communication between servers.
- **Unique Value Proposition.** Rather than tweaking fixed numeric settings, evolutionary AI writes new, human-readable scheduling rules tailored to exact cluster traces.
- **Remaining Gaps.** Most evolved rules run on offline simulators instead of live multi-customer clusters. Simulators often miss sudden network congestion spikes and unexpected hardware failures.

### Arena 4: Enterprise Code Efficiency and Framework Migration

- **Plain-English Problem.** Large companies maintain millions of lines of aging software. Moving old code to faster frameworks or removing wasted CPU work takes thousands of engineer hours each quarter.
- **Incumbents and Hyperscale Systems.** Google reported large-scale production results.
  - **Google ECO** (`arXiv:2605.16517`) is an automated code efficiency agent inside Google's production codebase. It landed `6,400+` code commits with a `>99.5%` production success rate. It saved `500,000` normalized CPU cores per quarter. In a large JUnit (Java testing tool) migration across `5,359` files, engineers accepted `87%` of AI edits unmodified.
  - **Google TensorFlow-to-JAX (TF→JAX) Multi-Agent** (`arXiv:2603.27296`) converts legacy TensorFlow AI programs into the newer JAX framework. It delivered `6.4×–8×` execution speedups.
  - **Google Mantis** is an automated security scanner achieving `92%` precision on real code vulnerabilities.
- **Startups.**
  - **Rockfish Data** generates realistic synthetic operational datasets. Enterprises use them to test system edits without exposing private customer logs.
  - **Conviva** analyzes real-time operational telemetry across large streaming and cloud fleets to catch performance regressions early.
- **Unique Value Proposition.** Production code agents pay for themselves through direct CPU savings and faster migrations. Synthetic data and telemetry startups give ordinary enterprises clean feedback loops to run agents safely.
- **Remaining Gaps.** Most companies outside Google lack unified build systems and automated canary rollouts. Without strict automated tests, code-editing agents overload human reviewers.

### Arena 5: Planetary Sensing, Energy, Grid, and Biological Infrastructure

- **Plain-English Problem.** Modern AI data centers consume electricity at city scale. At the same time, physical science needs faster models of weather, power grids, and biology.
- **Incumbents, Open Consortia, and Lab Systems.**
  - **WeatherNext 3** (`arXiv:2609.03582`), paired with open **SatWeave** and **PARDIG**, improves global weather forecasting. It delivers `5×` sharper spatial resolution and `50%` lower precipitation error.
  - **Google Prometheus** optimizes 15-year data-center cooling capacity planning. Operators avoid both costly overbuilding and risky underbuilding of cooling gear.
  - **Open Compute Project (OCP) 2026** standardized three physical infrastructure shifts. First is `1` gigawatt (`GW`) power-grid demand-response, where one gigawatt equals roughly one large nuclear reactor. Second is `800` volts direct current (`800 VDC`) solid-state transformers. Third is direct liquid cooling for high-heat AI racks.
  - **AlphaFold 2 and 3** predicted `200M+` three-dimensional protein structures. **AlphaGenome 2 and Atlas** cover `1` petabyte (`PB`) of data, `9` billion (`9B`) genetic variants, and `107M+` single-cell profiles.
- **Unique Value Proposition.** Physical-world AI connects weather forecasts, utility grid signals, liquid cooling, and biological databases into continuous operational software.
- **Remaining Gaps.** Linking cloud schedulers directly to electric utilities and liquid-cooling valves requires strict safety certification. Few startups combine electrical engineering expertise with cloud scheduling software.

### Arena 6: IP Provenance, Patents, Independent Verifiers, and AI-Native Safety Controls

- **Plain-English Problem.** When AI writes production code or chip layouts, companies face legal and operational risk. They must prove the output respects software licenses and will not crash live infrastructure.
- **Policy, Research, and Governance Frameworks.**
  - **Computing Community Consortium (CCC)** published its November 2026 *Beyond Code* brief. It warns that unclear code provenance creates serious IP, copyright, and licensing risks. **Provenance** is a verified record showing where every line of code came from.
  - **Cheng Tan's Level 1 to Level 4 (L1–L4) Revision Authority** (`arXiv:2607.21659`) defines four strict permission levels for AI system agents. Lower levels allow read-only advice. Higher levels permit bounded live edits only after automated proofs pass.
  - **Partha Ranganathan's four-stage adoption model** (*Replicate → Recombine → Reimagine → Reinvent*) tracks organizational maturity. Teams move from copying human workflows to designing entirely new AI-native computer systems.
- **Unique Value Proposition.** Independent verifiers and provenance trackers let cautious enterprises adopt AI systems without failing legal audits or causing outages.
- **Remaining Gaps.** No industry-wide standard yet signs AI-generated code and hardware changes with tamper-proof verification records.

---

## 3. Patents and Intellectual Property Analysis

A realistic startup plan separates areas protected by incumbent legal barriers from areas open to clean new patents. No specific patent numbers are claimed here. This analysis reflects structural control of data, hardware, and algorithms.

### Where Incumbents Hold Strong Patent and Data Barriers

1. **Closed EDA Place-and-Route Software.** Synopsys, Cadence, and Siemens hold decades of patents on physical chip placement, wiring, and timing sign-off. Rebuilding those tools from scratch takes years and risks patent disputes.
2. **Proprietary Netlists and Process Design Kits (PDKs).** A **netlist** is the exact wiring list of a real chip. A **Process Design Kit (PDK)** is the confidential file of factory physical rules. Both sit behind strict non-disclosure agreements, blocking unauthorized model training.
3. **Optical Circuit Switching Hardware.** Optical circuit switches steer light beams between server racks with tiny mirrors instead of converting light back into electricity. Google accounts for `95%` of optical circuit switch shipments. That scale gives Google deep operational data and hardware patents that newcomers cannot easily match.

### Where Startups Can Build Defensible IP Without Colliding With Incumbent Patents

1. **Clean-Room Provenance and Cryptographic Verification Ledgers.** Startups can patent methods that attach tamper-proof cryptographic receipts to every AI-generated commit or RTL block. Each receipt records the prompt, license scope, and exact tests passed.
2. **Cross-Vendor Kernel and Serving Compilers.** Chipmakers optimize compilers only for their own silicon. Independent startups can patent intermediate representations and split-phase schedulers that run workloads cleanly across NVIDIA, AMD, Cerebras, and custom chips.
3. **Fast Surrogate and Formal-Proof Hybrid Verifiers.** Combining fast learned predictors with mathematical formal-equivalence checkers directly addresses Harvard CS249r's `C1` and `C3` challenges. This software layer sits above closed factory tools rather than copying them.
4. **Site-Specific Energy, Cooling, and Grid Orchestration.** Every data center has unique utility tariffs, local weather, and liquid-cooling hardware. Software coordinating `800 VDC` power limits, `1 GW` grid demand-response, and GPU scheduling creates defensible operational IP.

---

## 4. Top 5 Unclaimed Whitespace Opportunities (2027–2031)

Each opportunity below carries the `[3–5 Year Outlook]` tag. Building verified, production-grade products in these five gaps will span 2027 through 2031.

### 1. `[3–5 Year Outlook]` Independent Cross-Stack Verification and Cryptographic Provenance Ledgers

- **Why It Is Open.** The CCC November 2026 *Beyond Code* brief flags major copyright and licensing exposure. Harvard CS249r (`P3`) also stresses that generators must never grade their own work. No dominant neutral auditor exists yet.
- **What a Startup Builds.** An independent verification service that runs formal checks on AI-generated software and RTL. It then issues a signed cryptographic certificate proving origin, license safety, and test results.
- **Target Buyer.** Chief information security officers, semiconductor design leads, and regulated automotive or defense suppliers.

### 2. `[3–5 Year Outlook]` Hardware-Agnostic Cross-Vendor Serving and Megakernel Compilers

- **Why It Is Open.** `AmberLJC/LLMSys-PaperList` shows compiler and megakernel work rising from `0.0%` to `10.2%`. Gimlet Labs also proved cross-vendor prefill-decode splitting reaches `1,600+` tokens per second. Yet most buyers still stay locked inside single-vendor software stacks.
- **What a Startup Builds.** An automated compiler that splits any AI model across mixed chips from multiple vendors while guaranteeing matching numerical outputs.
- **Target Buyer.** AI cloud providers, model labs, and large enterprises seeking lower serving costs and vendor independence.

### 3. `[3–5 Year Outlook]` Open Synthetic EDA Datasets and Everyday Tool-Log Trainers

- **Why It Is Open.** The NSF AI-for-EDA Workshop (`arXiv:2601.14541`) named missing public training data as a top blocker. Real customer netlists remain legally locked inside private chipmakers.
- **What a Startup Builds.** A clean-room pipeline that creates verified synthetic RTL circuits and captures anonymized everyday tool logs. It sells license-safe training data and fine-tuning workflows.
- **Target Buyer.** Chip startups, automotive silicon teams, and EDA vendors needing legal training datasets.

### 4. `[3–5 Year Outlook]` Joint Grid, Liquid-Cooling, and Workload Scheduling for Gigawatt Data Centers

- **Why It Is Open.** OCP 2026 standards (`1 GW` grid demand-response, `800 VDC` transformers, liquid cooling) and `BiScale` prove power now limits software design. Today, electric utilities, facility cooling operators, and GPU schedulers still use separate, disconnected tools.
- **What a Startup Builds.** One unified control system that shifts AI training and serving jobs in real time using weather forecasts, cooling temperatures, and electricity prices.
- **Target Buyer.** Colocation data-center operators, specialized AI clouds, and regional electric utilities.

### 5. `[3–5 Year Outlook]` Auditable L1–L4 Revision-Authority Gatekeepers for Autonomous Fleet Maintenance

- **Why It Is Open.** Google ECO saved `500,000` CPU cores per quarter at `>99.5%` production success. Outside hyperscalers, however, enterprises lack safe permission controls. Cheng Tan's `L1–L4` model (`arXiv:2607.21659`) defines the theory, not a packaged enterprise product.
- **What a Startup Builds.** A policy gatekeeper wrapping third-party code agents. It enforces `L1–L4` edit permissions, automatic canary rollbacks, and required human sign-off checks.
- **Target Buyer.** Large engineering leaders modernizing legacy codebases in banking, retail, and telecommunications.

---

## 5. Summary Comparison Matrix

| Arena | Core Technical Limit | Incumbent Advantage | Startup Entry Point | Primary Whitespace (`[3–5 Year Outlook]`) |
| --- | --- | --- | --- | --- |
| 1. Chip Design and EDA | Slow sign-off (`C1`) and secret PDKs | Closed place-and-route and factory sign-off | Early spec-to-RTL and bug-hunting agents | Clean-room synthetic EDA data and log trainers |
| 2. Kernels and Serving | Hand-coded chip-specific math | Single-vendor chip libraries | Cross-vendor split serving and auto-kernels | Hardware-agnostic megakernel compilers |
| 3. Cloud Scheduling | Simulator-to-reality gap | Large live production cluster telemetry | Evolutionary search on customer traces | Joint workload, cooling, and grid schedulers |
| 4. Enterprise Code | Missing unified test suites | Internal monorepos and canary systems | Synthetic logs and telemetry verification | Auditable `L1–L4` revision-authority gatekeepers |
| 5. Energy and Science | Physical power and cooling caps | Massive capital and custom hardware | Site-specific orchestration software | Gigawatt grid and liquid-cooling co-schedulers |
| 6. IP and Verifiers | Unclear code provenance (`C3`) | Legal teams and private audit trails | Neutral third-party proof checkers | Cryptographic provenance and verification ledgers |
