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
Tan's formal threshold aligns with Partha Ranganathan's OCP 2026 four-step adoption ladder (Replicate → Recombine → Reimagine → Reinvent): most production systems today sit at Recombine (AI-augmented offline code generation with human review), not yet at Strong-S2 AI-native autonomous revision.

## 7. Evidence Boundaries
- `arXiv:2607.21659` is a formal conceptual and architectural framework classifying existing systems rather than a benchmark evaluating a single deployed Strong-S2 production cluster.
- Practical deployment of S1 self-architecting remains unsolved due to self-referential verification and external interface contracts.
