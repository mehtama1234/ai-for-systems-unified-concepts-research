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
- **Mechanism:** Higher-level hardware abstractions and automated synthesis verification flows reduce code length and catch timing or structural errors earlier.
