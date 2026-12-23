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
- **Framework comparison (`arXiv:2512.14806`, 20 model-task pairs at 100 iterations):** OpenEvolve delivered the best solution in 9 of 20 cases, ShinkaEvolve in 8, and GEPA in 6 (including a tie on EPLB). Frameworks showed model sensitivity: GEPA performed stronger with GPT-5, while ShinkaEvolve favored Gemini-3.0.

## 5. Human Role and Evaluator Risks
- **Upstream shift:** Because the evolutionary loop automates algorithm implementation and iteration, human researcher effort shifts upstream to **problem formulation**, **building accurate evaluators**, and **auditing discovered code**.
- **Proxy metric gap:** If the simulator omits real overheads (such as locking, network jitter, or dirty-page writebacks), evolutionary search optimizes the simulator quirk instead of real cluster speed. Follow-up work on databases (`arXiv:2604.06566`) addresses this by co-evolving the simulator and scoring function alongside the algorithm.

## 6. Evidence Boundaries
- Most ADRS iterations run against trace-based simulators rather than live production clusters; gains hold in deployment only when simulator cost models match real hardware bottlenecks.
- Equalized framework comparisons were capped at 100 iterations per run; performance under larger compute budgets may differ.
