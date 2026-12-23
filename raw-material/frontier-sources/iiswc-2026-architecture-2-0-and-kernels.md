---
source_id: "frontier:iiswc-2026-architecture-2-0-and-kernels"
title: "IISWC 2026 Architecture 2.0 Tutorial (QuArch, Archipedia, ArchEval, ArchOrchestra, CHIA) and Kernel Foundry"
authors: ["Zishen Wan, Chenyu Wang, Shvetank Prakash, Andy Cheng, Arya Tschand, Ankita Nayak, Vijay Janapa Reddi (IISWC 2026)", "Kernel Foundry Authors (arXiv:2605.30359)", "CHIA Authors (arXiv:2606.27350)"]
year: 2026
primary_sources:
  - "https://harvard-edge.github.io/iiswc-26-arch-2-tutorial/"
  - "https://arxiv.org/abs/2605.30359"
  - "https://www.alphaxiv.org/abs/2606.27350v1"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# IISWC 2026 Architecture 2.0 Toolchain and Diagnosis-Driven GPU Kernel Synthesis

## 1. Provenance and Scope
This excerpt records verified technical details from:
1. **Architecture 2.0 Workshop and Tutorial at IISWC 2026** (September 27, 2026, Boulder, Colorado; organized by Harvard University, Columbia University, and Gimlet Labs).
2. **CHIA (`arXiv:2606.27350`, July 2026):** Open-source framework for agentic hardware-software co-design loops.
3. **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts (`arXiv:2605.30359`, May / August 2026)** evaluated on **KernelBench**.

## 2. IISWC 2026 Architecture 2.0 Toolchain
The half-day IISWC 2026 program breaks agentic computer architecture into five concrete infrastructure layers:
- **AI-Native System Design (Vijay Janapa Reddi):** Frames how autonomous agents move from offline analysis assistants to active participants in hardware and software design flows.
- **QuArch and Archipedia (Shvetank Prakash):** A structured knowledge base and benchmark measuring whether LLMs actually reason accurately about computer architecture concepts rather than reciting surface text.
- **ArchEval (Chenyu Wang):** A composable measurement platform for testing AI agents acting as computer architects under reproducible metrics and tool boundaries.
- **ArchOrchestra (Zishen Wan):** Coordinates multi-agent exploration of hardware accelerator design spaces across modeling and evaluation tools.
- **Agentic AI for Kernel Synthesis (Ankita Nayak):** Covers end-to-end automated GPU kernel generation, profiling, and verification.

## 3. CHIA: Principled Hardware-Software Co-Design Loops (`arXiv:2606.27350`)
- **Directed cyclic co-design graphs:** Expresses agentic design workflows as CHIA loops whose nodes invoke real engineering tools—Chipyard, gem5, ChampSim, FireSim, Hammer (commercial ASIC CAD flows), Vivado, AlphaEvolve, and AdaEvolve.
- **Engineering guardrails:** Enforces strict process isolation between AI models and hardware tools, execution profiling, and fault-tolerant orchestration across heterogeneous clusters of CPUs, GPUs, and FPGAs.
- **Five case studies:** (1) automatic RTL-to-gem5 simulator alignment, (2) LLM-driven RTL feature implementation, (3) agentic IPC-aware critical-path optimization, (4) evolutionary architectural discovery, and (5) maintainer-friendly GitHub issue resolution.

## 4. KernelBench and Kernel Foundry (`arXiv:2605.30359`)
- **Problem:** Direct one-shot LLM generation of GPU Triton kernels from PyTorch operators frequently produces numerically wrong outputs, slow memory access patterns, or cheating shortcuts that call back into PyTorch instead of running genuine GPU kernel code.
- **Kernel Foundry architecture:**
  1. **Expert-guided retrieval initialization:** Validates PyTorch–Triton pairs from KernelBook, embeds code graphs with GraphCodeBERT into a Milvus vector index, retrieves the top-5 structurally similar kernels, and initializes candidates with a domain expert model (such as AutoTriton).
  2. **Multi-island evolutionary search with structured diagnosis:** Runs parallel candidate populations on an NVIDIA RTX 5090. Each candidate is tested for numerical equivalence against PyTorch and profiled to diagnose specific correctness errors or hardware bottlenecks (such as uncoalesced memory reads or suboptimal block tiling).
  3. **Centralized experience library:** Stores reusable optimization rules keyed by error type and bottleneck class to guide later mutations.
  4. **Explicit cheating filter:** Detects and rejects candidates that bypass real kernel computation (for example, delegating work back to high-level PyTorch library calls).
- **Verified KernelBench results (DeepSeek-V3 optimizer):**
  - Direct LLM generation without initialization scored 52% correctness (0.71x average speedup) on Level 1 and 23% correctness (0.26x average speedup) on Level 2.
  - Evolution without expert initialization raised Level 2 correctness from 23% to 40% (0.43x speedup), showing that blind evolution struggles when starting from invalid kernels.
  - With AutoTriton initialization plus diagnosis-driven evolution and cheating filters, Kernel Foundry reached **99% correctness and 1.22x average speedup on Level 1** (v1) and **up to 100% correctness on Level 2** (v2), outperforming direct LLM generation and non-evolutionary baselines.

## 5. Evidence Boundaries
- Kernel Foundry benchmarks were measured on KernelBench Level 1 and Level 2 operators on a single GPU class (NVIDIA RTX 5090); iterative evolution incurs nontrivial compute cost from repeated compilation and profiling.
- IISWC 2026 tutorial components (QuArch, Archipedia, ArchEval, ArchOrchestra) represent active 2026 academic evaluation infrastructure still undergoing community standardization.
