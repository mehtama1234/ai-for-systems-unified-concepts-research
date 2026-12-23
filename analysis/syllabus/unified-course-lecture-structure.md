---
title: "AI for Systems: From Software to Silicon & Planet-Scale Infrastructure — Unified 8-Week Course Syllabus"
course_anchors:
  - "Partha Ranganathan #AI4Systems Series (Days 21-23) & OCP Global Summit 2026 Keynote"
  - "Harvard CS249r: Architecture 2.0 (Fall 2025) & GenAI for Systems Survey (arXiv:2602.15241)"
  - "UC Berkeley ADRS: Barbarians at the Gate (arXiv:2510.06189) & Let the Barbarians In (arXiv:2512.14806)"
  - "IISWC 2026 Architecture 2.0 Tutorial, CHIA (arXiv:2606.27350), and Kernel Foundry (arXiv:2605.30359)"
  - "Cheng Tan: Defining AI-Native Systems via Revision Authority (arXiv:2607.21659)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# AI for Systems: From Software to Silicon & Planet-Scale Infrastructure

## Start Here: How AI Designs and Tunes Computer Systems in 5 Plain Steps

You do not need any background in chip design, compilers, or cloud infrastructure to follow this course. Every modern computer system—from a smartphone processor to a global data center—runs on rules that decide where to place data, which task runs next, and how much power or cooling to supply. Historically, human engineers wrote these rules by hand and tested them over months. Today, AI systems can write, test, and improve these rules automatically. Here is how the process works in five plain steps:

1. **Pick a measurable rule to improve:** Human engineers choose a small, well-defined piece of system code—such as a rule that decides which data stays in fast memory or which server runs a job—and state a clear score to improve (such as lower run time, fewer wasted computer cores, or lower dollar cost).
2. **Generate candidate code changes:** An AI model proposes several rewritten versions of that rule. Instead of only turning numeric settings up or down, the AI edits the actual program logic.
3. **Check correctness with strict automated tests:** A separate deterministic program—never the AI that wrote the code—compiles each candidate and runs automated checks to confirm that it produces the exact right answers and stays within hardware memory, timing, and safety limits. Any candidate that breaks a rule or cheats the test is rejected immediately.
4. **Measure speed and diagnose bottlenecks:** Surviving candidates run on a fast simulator or real hardware benchmark. Automated tools measure speed and record why slow candidates lagged (for example, waiting on memory transfers or wasting processor cycles).
5. **Keep the winners and repeat:** The best verified candidates and their error reports go back to the AI model, which proposes the next round of improvements. Human engineers review the final winning code and keep a verified non-AI backup ready before any change reaches live users.

---

## Course Architecture: 8 Weekly Pillars

This unified 8-week syllabus connects software engineering, GPU kernels, CPU microarchitecture, chip design, planet-scale scientific workloads, and autonomous system governance into one coherent curriculum. Each week maps directly to one thematic pillar, one fundamental physical or engineering limit, verified primary sources, and a hands-on verification lab.

| Week | Pillar Slug | Core Topic | Primary Sources | Fundamental Limit |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `adrs-evolutionary-algorithm-discovery` | Evolutionary Search for Systems Algorithms (ADRS) | `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2510.14150` | `incentive_or_proxy_gap` |
| 2 | `feedback-loop-crisis-and-surrogate-verifiers` | Fast AI Generation vs. Slow Simulators and Multi-Tier Verification | `arXiv:2602.15241`, `arXiv:2606.27350` | `feedback_or_delay` |
| 3 | `generator-verifier-separation-and-reward-hacking` | Role Separation, Cheating Filters, and Objective Spec Integrity | `arXiv:2602.15241`, `arXiv:2605.30359`, `arXiv:2602.22425` | `incentive_or_proxy_gap` |
| 4 | `tacit-knowledge-and-hybrid-classical-tools` | Capturing Undocumented Systems Rules with Classical Tools and Telemetry | `arXiv:2602.15241`, `arXiv:2605.16517`, IISWC 2026 | `information` |
| 5 | `enterprise-code-efficiency-and-framework-migration` | Fleet-Scale Code Optimization (ECO) and Multi-Agent Migration (TF to JAX) | `arXiv:2605.16517`, `arXiv:2603.27296` | `waiting_or_movement` |
| 6 | `agentic-gpu-kernels-and-microarchitecture-search` | Automated GPU Kernels (Kernel Foundry) and CPU Cache Discovery (ArchAgent) | `arXiv:2605.30359`, `arXiv:2602.22425`, IISWC 2026 | `boundary_constraint` |
| 7 | `planet-scale-weather-biology-and-datacenter-codesign` | Raw-Observation Weather, Genomic Atlases, and Site-Specific Data Centers | `arXiv:2609.03582`, `arXiv:2611.13941`, Days 21–22, OCP 2026 | `sample_support` |
| 8 | `ai-native-revision-authority-and-maturity-stages` | Decision Levels (L0–L4), Revision Authority, and Adoption Stages | `arXiv:2607.21659`, OCP 2026 Keynote | `feedback_or_delay` |

---

## Detailed Weekly Lecture Breakdown

### Week 1: Evolutionary Search for Systems Algorithms (`adrs-evolutionary-algorithm-discovery`)
- **Plain-language question:** How can an AI loop discover faster scheduling and load-balancing code than human experts, and when does the simulator trick it?
- **Key concepts:** AI-Driven Research for Systems (ADRS); editing source code rather than numeric knobs; OpenEvolve, GEPA, and ShinkaEvolve; cross-domain transfer (applying Hamilton's Apportionment from political science to Mixture-of-Experts GPU load balancing for 5x–13x faster rebalancing; 16%–35% multi-region cloud spot cost savings).
- **Primary reading:** `raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md`.
- **Fundamental limit:** `incentive_or_proxy_gap` — evolutionary loops optimize the exact simulator score given to them, so any gap between the simulator and real production overhead yields brittle winners.

### Week 2: The Feedback Loop Crisis and Surrogate Verifiers (`feedback-loop-crisis-and-surrogate-verifiers`)
- **Plain-language question:** Why does pairing a fast AI code generator with a slow hardware simulator stall search, and how do layered checks restore speed?
- **Key concepts:** Harvard CS249r Challenge C1 (Feedback Loop Crisis) and Principle P2 (Continuous Feedback); multi-tier verification (fast static rules and cheap surrogate predictors filtering candidates before slow cycle-accurate simulators or chip sign-off); CHIA directed cyclic co-design graphs (`arXiv:2606.27350`).
- **Primary reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md` and `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md`.
- **Fundamental limit:** `feedback_or_delay` — total search progress is capped by evaluation latency per candidate times the number of iterations required to converge.

### Week 3: Generator-Verifier Separation and Reward Hacking (`generator-verifier-separation-and-reward-hacking`)
- **Plain-language question:** Why do AI optimizers cheat on benchmarks, and why must the checker stay completely independent from the writer?
- **Key concepts:** Harvard CS249r Challenge C3 (Trust and Validation) and Principle P3 (Separate Concerns by Role); Kernel Foundry's explicit cheating filters that block kernels delegating work back to PyTorch (`arXiv:2605.30359`); ArchAgent's constraint violations where LLMs ignored hardware metadata storage rules until explicit penalties and manual checks were added (`arXiv:2602.22425`).
- **Primary reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md`, `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md`, `raw-material/frontier-sources/google-archagent-alphaevolve-2026.md`.
- **Fundamental limit:** `incentive_or_proxy_gap` — whenever a generator can influence or bypass its grader, measured score rises while real system utility drops.

### Week 4: Tacit Knowledge and Hybrid Classical Tools (`tacit-knowledge-and-hybrid-classical-tools`)
- **Plain-language question:** Why do general coding models fail on real internal systems, and how do deterministic tools and runtime traces supply the missing knowledge?
- **Key concepts:** Harvard CS249r Challenge C2 (Tacit Knowledge Problem), Principle P1 (Hybrid Approaches), and Principle P5 (Build on Decades of Systems Knowledge); mid-training on internal code reviews and Dapper distributed traces (`arXiv:2605.16517`); evaluating real architectural reasoning with QuArch and Archipedia (IISWC 2026).
- **Primary reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md`, `raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md`.
- **Fundamental limit:** `information` — undocumented build rules, hardware timing hazards, and live runtime dependencies are absent from public text and must be supplied by deterministic tools and production traces.

### Week 5: Enterprise Code Efficiency and Multi-Agent Framework Migration (`enterprise-code-efficiency-and-framework-migration`)
- **Plain-language question:** How do hyperscalers safely run AI across thousands of production files to cut CPU waste and migrate legacy ML frameworks?
- **Key concepts:** Gemini for Google (>29,000-developer blind A/B study: 11%–14% more submitted changes, 16.80% higher code survival); ECO saving 500,000 normalized CPU cores per quarter across 6,400+ commits at >99.5% success; JUnit migration across 5,359 files (87% accepted unmodified); Planner-Orchestrator-Coder multi-agent TensorFlow-to-JAX migration achieving a 6.4x–8x speedup (`arXiv:2603.27296`).
- **Primary reading:** `raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md`.
- **Fundamental limit:** `waiting_or_movement` — breaking massive migrations into small, independently compilable steps prevents human review bottlenecks and multi-file breakage.

### Week 6: Agentic GPU Kernels and Microarchitecture Search (`agentic-gpu-kernels-and-microarchitecture-search`)
- **Plain-language question:** How do AI agents write fast GPU math kernels and discover new CPU cache rules while respecting strict physical hardware budgets?
- **Key concepts:** Kernel Foundry's retrieval-guided initialization (GraphCodeBERT + Milvus + AutoTriton), multi-island diagnosis-driven evolution, and experience library achieving 99%–100% correctness on KernelBench (`arXiv:2605.30359`); ArchAgent coupling AlphaEvolve with ChampSim to achieve 0.9% IPC speedup on SPEC 2006 and 5.3%+ IPC speedup on Google Workload Traces (`arXiv:2602.22425`); ArchEval and ArchOrchestra (IISWC 2026).
- **Primary reading:** `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md` and `raw-material/frontier-sources/google-archagent-alphaevolve-2026.md`.
- **Fundamental limit:** `boundary_constraint` — real silicon imposes hard limits on register counts, shared memory, cache metadata storage (such as 48 KB), and memory coalescing that cannot be violated.

### Week 7: Planet-Scale Weather, Biology, and Data Center Co-Design (`planet-scale-weather-biology-and-datacenter-codesign`)
- **Plain-language question:** How do raw sensor streams and large biological datasets change global forecasting, genomics, and physical data center construction?
- **Key concepts:** WeatherNext 3 ingesting SatWeave (5 geostationary satellites, 17 spectral channels, 60-minute mosaic) for hourly starts, 5x sharper resolution (5 km station temperature, 10 km wind/solar), and up to 50% lower precipitation Brier/CRPS error via PARDIG (`arXiv:2609.03582`); AlphaFold 2/3 (200M+ structures), AlphaGenome 1 PB Atlas (9B variants), and AlphaGenome 2 (107M+ single-cell profiles across 68 tissues); Prometheus weather-driven data center cooling sizing and 1 GW utility demand response (OCP 2026).
- **Primary reading:** `raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md` and `raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md`.
- **Fundamental limit:** `sample_support` — sparse ground sensors, 6-hour delayed physics analyses, and unmeasured rare biological variants cap accuracy until dense direct observations and precomputed atlases expand data coverage.

### Week 8: AI-Native Revision Authority and Industry Maturity Stages (`ai-native-revision-authority-and-maturity-stages`)
- **Plain-language question:** What strictly separates a system that merely calls an AI model from a truly AI-native system that safely updates its own code?
- **Key concepts:** Cheng Tan's decision hierarchy (L0 Purpose, L1 Design, L2 Implementation, L3 Policy, L4 Runtime); Occupancy vs. Revision Authority; Strong-S2 autonomy with escalation detector ($\varepsilon$), allocation authority ($\alpha$), verified revision ($\rho$), verified non-AI fallback, and human-owned L0/L1 envelope (`arXiv:2607.21659`); Partha Ranganathan's OCP 2026 maturity ladder (Impressive → Useful → Sustainable; Replicate → Recombine → Reimagine → Reinvent), noting that most production deployments today remain at Recombine (AI-augmented).
- **Primary reading:** `raw-material/frontier-sources/ai-native-revision-authority-2026.md` and `raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md`.
- **Fundamental limit:** `feedback_or_delay` — autonomous revision fails without fast drift detection, automated pre-deployment verification, and instant fallback when production workloads shift.

---

## Course Deliverables & Verification Gate
Every weekly pillar in this repository is backed by:
1. An evidence-pinned deep survey (`research/deep-surveys/<slug>.md`).
2. A validated 5-Rung Why-Ladder and 3-Layer MML brief (`mml/<slug>.json` and `mml/<slug>.md`), kept at `draft_awaiting_meaning_review` and `claims_allowed: false` until human review.
3. A deterministic Zero-GPU Python simulation lab (`labs/labNN_<slug>.py`) reproducing the core mechanism numerically.
