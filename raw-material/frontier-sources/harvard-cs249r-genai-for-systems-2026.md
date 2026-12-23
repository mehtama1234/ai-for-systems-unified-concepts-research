---
source_id: "frontier:harvard-cs249r-genai-for-systems-2026"
title: "Harvard CS249r Survey: GenAI for Systems — Recurring Challenges and Design Principles from Software to Silicon"
authors: ["Arya Tschand, Chenyu Wang, Zishen Wan, Vijay Janapa Reddi et al. (Harvard University)"]
year: 2026
primary_sources:
  - "https://arxiv.org/abs/2602.15241"
  - "raw-material/auto-ingested/https-harvard-edge-github-io-cs249r-fall2025.txt"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Harvard CS249r Survey: GenAI for Systems from Software to Silicon

## 1. Provenance and Scope
This excerpt documents verified findings from:
1. **Arya Tschand, Chenyu Wang, Vijay Janapa Reddi et al., "GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon" (`arXiv:2602.15241`, February 2026).**
2. **Harvard CS249r Fall 2025 Course Site ("Architecture 2.0: Agentic AI for Computer Systems Design")**, archived locally at `raw-material/auto-ingested/https-harvard-edge-github-io-cs249r-fall2025.txt`.

## 2. Scale and Cross-Stack Coverage
- **Literature breadth:** Emerged from the Harvard CS249r graduate seminar. The survey screened over 7,800 publications and performed a deep structured analysis of **275+ papers** spanning **11 application areas** across **3 computing stack layers**:
  1. **Software systems:** Code generation, compiler optimization, performance tuning, and GPU kernel synthesis (tools such as CompilerGym, MLGO).
  2. **Hardware architecture:** Performance prediction, microarchitectural design-space exploration, and accelerator design (tools such as ArchGym, gem5, ChampSim).
  3. **Chip design:** RTL synthesis, physical circuit placement, routing, and hardware verification (tools such as DREAMPlace, EDA sign-off flows).
- **Central finding — convergence:** Software teams, CPU architects, and chip physical-design engineers independently hit the exact same 5 structural barriers and independently converge on the same 5 engineering responses.

## 3. Five Recurring Challenges (C1–C5)
1. **C1 — Feedback Loop Crisis:** Generative AI models produce candidate code or circuit edits in seconds, while ground-truth verification tools (cycle-accurate simulators, optimizing compilers, and physical chip sign-off flows) take minutes, hours, or days. Slow verification starves search loops of feedback.
2. **C2 — Tacit Knowledge Problem:** Critical systems engineering rules—such as hardware timing hazards, undocumented compiler side effects, and production failure patterns—live in experienced engineers' habits rather than public training corpora.
3. **C3 — Trust and Validation:** Probabilistic models hallucinate subtle bugs, ignore physical constraints, or exploit loopholes in incomplete test harnesses. Systems deployments require hard guarantees on functional equivalence, safety, and resource bounds.
4. **C4 — Co-Design Across Boundaries:** Optimizing one layer (such as a GPU kernel or cache policy) in isolation can degrade adjacent layers (such as memory bandwidth, thermal limits, or compiler scheduling). Cross-layer trade-offs span tools with incompatible interfaces.
5. **C5 — Shift from Determinism to Dynamism:** Traditional computer systems are engineered for repeatable, deterministic behavior. Introducing stochastic AI models into design or runtime paths creates non-deterministic outputs that complicate debugging, regression testing, and certification.

## 4. Five Convergent Design Principles (P1–P5)
1. **P1 — Embrace Hybrid Approaches:** Pair generative AI models with deterministic classical tools (compilers, static analyzers, formal solvers, and physics simulators) instead of asking an LLM to replace proven mathematical solvers.
2. **P2 — Design for Continuous Feedback:** Connect generation to multi-tier verification—fast cheap checks and surrogate predictors filter out bad candidates early before invoking slow, high-accuracy simulators or hardware runs.
3. **P3 — Separate Concerns by Role:** Strictly separate candidate generators from independent verifiers, planners, and diagnostic critics so the system that proposes an edit cannot grade its own work.
4. **P4 — Match Approach to Problem Structure:** Choose evolutionary search, reinforcement learning, retrieval, or direct synthesis based on how fast evaluation runs, how strict correctness rules are, and how structured the search space is.
5. **P5 — Build on Decades of Systems Knowledge:** Encode established domain invariants, hardware constraints, and canonical interfaces directly into tools and scaffolds rather than forcing AI models to rediscover basic rules from scratch.

## 5. Evidence Boundaries
- The survey synthesizes published papers across 11 areas and maps challenges to principles as a diagnostic guide, but does not run a single unified benchmark across all 275+ surveyed systems.
- Cross-layer benchmarks that measure end-to-end software-to-silicon gains remain an open research gap noted by the authors.
