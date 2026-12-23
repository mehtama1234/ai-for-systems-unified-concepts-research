# ai-for-systems-unified-concepts-research — Agentic GPU Kernels and Microarchitecture Search

# Agentic GPU Kernels and Microarchitecture Search

> **Evidence Status:** Draft synthesis grounded in verified arXiv preprints (`arXiv:2602.22425`, `arXiv:2605.30359`, `arXiv:2602.15241`, `arXiv:2609.03582`) and inspected local primary artifacts (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425982cb5dc37bbd1e99dcf433ea39d0b49950f9f25f46a7e2c`).

## 1. The Core Systems Problem

Modern compute performance is governed by tight physical boundaries between software schedules, compiler code generation, CPU/GPU microarchitecture, and silicon area and power budgets. Historically, software engineers tuned kernels for fixed hardware while computer architects tuned hardware structures for fixed benchmark binaries.

Optimizing a single layer in isolation hits a hard ceiling:
- A GPU kernel author cannot exceed on-chip SRAM capacity, register file width, or global memory bandwidth fixed by the silicon.
- A CPU microarchitect optimizing branch prediction, cache replacement, or hardware prefetching cannot recover lost instruction-level parallelism when the compiler emits poorly scheduled memory streams.

Recent agentic systems attack both layers—and the boundary between them—using two distinct mechanisms: diagnosis-driven GPU kernel optimization (`arXiv:2605.30359`) and evolutionary microarchitecture search inside cycle-level simulators (`arXiv:2602.22425`).

## 2. First-Principles Physics and Performance Models

### 2.1 The Roofline and On-Chip Capacity Boundary

For any compute kernel performing $W$ floating-point operations while moving $Q$ bytes between off-chip DRAM and on-chip compute units, operational intensity is $I = W / Q$ (FLOPs/byte). Attainable throughput is strictly bounded by:
$$P_{\text{att}} = \min\!\left(P_{\text{peak}},\; I \cdot B_{\text{HBM}}\right)$$
where $P_{\text{peak}}$ is peak compute throughput and $B_{\text{HBM}}$ is off-chip memory bandwidth.

Tiling a matrix multiplication or attention kernel of tile size $T$ raises operational intensity approximately as $I(T) \propto T$, because data reuse inside on-chip SRAM scales with tile dimension. However, the tile must fit within on-chip shared memory $C_{\text{SRAM}}$ and the per-thread register file $R_{\text{max}}$:
$$c_1 T^2 \cdot s_{\text{elem}} \le C_{\text{SRAM}}, \qquad r(T) \le R_{\text{max}}$$
Once $T$ hits either constraint, further software-only tuning cannot increase $I(T)$ without spilling registers to local memory or stalling warps on bank conflicts.

### 2.2 Hardware-Counter Diagnosis vs. Blind Kernel Search

Let a GPU kernel have execution time $t_{\text{exec}}$ decomposed into compute cycles, memory-stall cycles, and synchronization/bank-conflict overhead:
$$t_{\text{exec}} = \max\!\left(t_{\text{compute}},\; t_{\text{mem}}\right) + t_{\text{conflict}} + t_{\text{spill}}$$

An unguided LLM performing blind code edits perturbs syntax across a huge space of invalid or neutral transformations. Because GPU kernels require exact thread-index bounds, barrier placement, and floating-point accumulation order, blind edits exhibit low correctness rates and waste evaluations on transformations that do not target the active bottleneck.

Diagnosis-driven optimization inspects hardware profiler counters first (e.g., memory throughput utilization, shared-memory bank conflict counts, register count per thread, warp stall reasons). Knowing which term dominates $t_{\text{exec}}$ restricts candidate edits to the specific transformation class (memory coalescing, vectorized loads, padding to remove bank conflicts, or register-pressure reduction) and pairs every edit with automated numerical equivalence verification.

### 2.3 Evolutionary Microarchitecture Search Under Simulator Latency

In CPU microarchitecture design, instructions per cycle ($\text{IPC}$) depends on a vector of hardware policies $\theta_h$ (prefetcher, cache replacement, branch predictor) subject to on-chip storage budget $S(\theta_h) \le S_{\text{max}}$ and lookup latency $L(\theta_h) \le L_{\text{max}}$:
$$\max_{\theta_h} \; \text{IPC}(\theta_h; \mathcal{T}) \quad \text{subject to} \quad S(\theta_h) \le S_{\text{max}},\; L(\theta_h) \le L_{\text{max}}$$
where $\mathcal{T}$ is a suite of execution traces.

Evaluating a candidate policy inside a cycle-accurate simulator like ChampSim takes time $T_{\text{sim}}$ per trace, creating what `arXiv:2602.15241` calls the **feedback loop crisis**: LLM generation takes seconds, while cycle-level simulation and silicon sign-off take minutes to hours. Evolutionary search loops (such as AlphaEvolve + ChampSim in ArchAgent) mitigate this bottleneck by maintaining a diverse population of compiled, verified C++ policies, filtering invalid builds immediately, and allocating full trace evaluations only to candidates that pass fast proxy checks.

### 2.4 Cross-Boundary Co-Design Gain

Consider joint optimization over software schedule $\theta_s$ and hardware parameters $\theta_h$:
$$P^*_{\text{co-design}} = \max_{(\theta_s, \theta_h) \in \mathcal{F}} P(\theta_s, \theta_h)$$
Because the feasible region $\mathcal{F}$ couples software resource demands to hardware capacities ($R(\theta_s) \le R_{\text{max}}(\theta_h)$ and $M(\theta_s) \le C_{\text{SRAM}}(\theta_h)$), coordinate-wise single-layer optimization gets trapped on the boundary:
$$\max_{\theta_s} P(\theta_s, \theta_h^{(0)}) \le P^*_{\text{co-design}}, \qquad \max_{\theta_h} P(\theta_s^{(0)}, \theta_h) \le P^*_{\text{co-design}}$$
Jointly shifting silicon allocation (for example, trading marginal ALU area for larger SRAM or register file capacity) while re-tiling the kernel reaches operating points strictly infeasible to either layer alone.

## 3. Verified Empirical Evidence

### 3.1 ArchAgent: Evolutionary CPU Microarchitecture Search (`arXiv:2602.22425`)

ArchAgent (`arXiv:2602.22425`) combines an AlphaEvolve-style evolutionary LLM loop with the ChampSim CPU microarchitecture simulator:
- The agent synthesizes and mutates concrete C++ implementations of microarchitectural policies (such as cache replacement and prefetching logic).
- ChampSim serves as an objective, deterministic verifier measuring IPC and miss-rate metrics across standardized execution traces.
- Strict separation between candidate generation and simulator verification prevents hallucinated speedups from surviving selection.

### 3.2 Kernel Foundry: Diagnosis-Driven GPU Kernel Optimization (`arXiv:2605.30359`)

Kernel Foundry (`arXiv:2605.30359`) replaces blind LLM kernel rewriting with a diagnosis-driven loop:
- Hardware profiler telemetry identifies the exact active bottleneck before generating a kernel transformation.
- Automated correctness tests validate numerical and memory-safety equivalence against reference implementations at every iteration.
- This disciplined diagnosis-and-verification loop achieves **`99%` correctness** across generated GPU kernels while systematically eliminating memory stalls and bank conflicts.

### 3.3 Cross-Layer Design Principles (`arXiv:2602.15241`, `arXiv:2609.03582`)

Both `arXiv:2602.15241` (inspected in `Screenshot_20261223_115501_LinkedIn.jpg`) and `arXiv:2609.03582` emphasize that software and hardware teams hit identical structural walls:
- **Feedback loop crisis:** Fast generative search outpaces slow compilers, simulators, and RTL sign-off.
- **Tacit knowledge problem:** Hardware quirks (bank layouts, pipeline hazards, undocumented compiler passes) rarely appear cleanly in training corpora and must be surfaced via direct profiler or simulator feedback.
- **Hybrid AI + classical tools:** Evolutionary or diagnosis-driven agents succeed when coupled to deterministic compilers, profilers, and cycle-level simulators.

## 4. Fundamental Limit and Failure Boundaries

- **Fundamental limit:** `boundary_constraint` — hard physical and architectural limits (on-chip SRAM capacity, register file size, memory bandwidth, silicon area/power budgets, and hardware-software interface boundaries) that cap isolated single-layer tuning.
- **Where the approach breaks:**
  1. **Proxy-simulator mismatch:** If a fast simulator trace omits real-world memory contention, coherence traffic, or power throttling, an evolved microarchitecture policy can overfit the simulator and regress on real silicon.
  2. **Incomplete correctness tests:** A GPU kernel passing unit tests on aligned tensor shapes can still trigger out-of-bounds memory accesses or race conditions on unaligned production shapes.
  3. **Area and timing closure:** A microarchitectural policy that improves IPC in ChampSim is unusable if its combinational logic fails clock-frequency timing closure or exceeds silicon area budgets during physical RTL synthesis.

## 5. Pinned Evidence Table

| Artifact / Citation | Role in Synthesis | Verification Scope |
| --- | --- | --- |
| `arXiv:2602.22425` | ArchAgent: AlphaEvolve + ChampSim CPU microarchitecture search | Cited empirical framework |
| `arXiv:2605.30359` | Kernel Foundry: diagnosis-driven GPU kernel optimization (`99%` correctness) | Cited empirical framework |
| `arXiv:2602.15241` | Feedback loop crisis, tacit knowledge problem, hybrid AI + classical tools | Inspected via `Screenshot_20261223_115501_LinkedIn.jpg` (`9f054f03343e7425...`) |
| `arXiv:2609.03582` | Cross-layer hardware-software AI systems context | Cited empirical framework |
| `labs/lab06_gpu_kernel_and_arch_search.py` | Deterministic Zero-GPU roofline, diagnosis-driven kernel, and co-design lab | Local executable verification |

---

# Agentic GPU Kernels and Microarchitecture Search

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wall, meter, budget, boundary, test

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does tuning software alone or chip hardware alone hit a wall, and how do targeted measurements let search agents cross that wall safely?

Every chip has a hard wall set by its local memory size, data pipes, and power budget. Tuning only software or only hardware gets stuck against that boundary. Reading a live meter shows which limit is active, and running a strict test rejects broken code before moving on. This answer changes if the test simulator omits real chip limits, because winning designs then fail on real silicon.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Systems such as ArchAgent (arXiv:2602.22425) and Kernel Foundry (arXiv:2605.30359) replaced blind trial-and-error tuning with diagnosis-driven GPU kernel optimization (99% correctness) and evolutionary CPU microarchitecture search verified inside ChampSim, enabling joint software-architecture-silicon co-design.
2. **Why it helps:** Hardware profiler counters pinpoint whether execution stalls on memory bandwidth, bank conflicts, or register spills before any edit is proposed, while automated equivalence tests and cycle-level simulators reject invalid builds and allow software schedules and hardware budgets to co-adapt across the interface.
3. **Why that matters:** Isolated single-layer tuning cannot exceed the fixed on-chip memory, register, or bandwidth ceiling imposed by the adjacent layer; cross-boundary co-design moves the active physical constraint itself while keeping area, power, and correctness within hard limits.
4. **Simple picture:** A delivery truck stuck under a low bridge cannot go faster by tuning its engine alone; only by measuring the exact clearance and adjusting both the cargo rack height and the loading plan together can the truck pass at full speed.
5. **What would disprove it:** If software-only kernel tuning on fixed silicon achieves identical throughput to joint software-and-SRAM-budget co-design under the same total silicon area and power budget, or if blind unguided GPU kernel edits match diagnosis-driven 99% correctness, this explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A commercial bakery hits an output ceiling because its dough mixer outpaces its small oven. Tuning mixer speed alone adds zero extra loaves until the owner measures oven wait time and rebalances floor space between mixer capacity and oven racks together.
- **Where the analogy breaks:** Kitchen appliances do not suffer from non-linear thread-indexing race conditions, floating-point rounding drift, or clock-frequency timing closure failures when resized.
- **Boundary / counterexample:** If simulator traces omit real-world memory contention, coherence traffic, or physical RTL timing closure, candidates that score well in simulation regress or fail tape-out on real silicon.
- **Transfer puzzle:** A warehouse robotics team wants faster parcel sorting. Their routing software is already maxed out because the conveyor belt width only fits two lanes, while the hardware team only upgrades motor speed without changing how software batches parcels. *Why do both teams stall when working separately, and what measurement-backed co-design step breaks the ceiling?*
  - *Strong answer:* Identifies the conveyor lane width and batching interface as a shared boundary constraint, and proposes measuring where parcels stall so floor-space budget and batching rules are redesigned jointly and verified in simulation.
  - *Common misconception:* Assumes buying faster motors alone will double sorting throughput even when lane width blocks parcel flow.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **ArchAgent (AlphaEvolve + ChampSim)** (evolutionary search over C++ CPU microarchitecture policies verified by cycle-level trace tests (arXiv:2602.22425)), **Kernel Foundry** (meter-guided GPU kernel rewriting with automated equivalence tests reaching 99% correctness (arXiv:2605.30359)), **Roofline & On-Chip SRAM Constraint** (the hard wall set by peak compute, memory bandwidth, and local chip memory budget), **Feedback Loop Crisis** (fast candidate generation colliding with slow simulators, compilers, and chip sign-off (arXiv:2602.15241))
- **Source:** `research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md` (SHA-256: `3f9af8f2111023d7…`)
- **What proof does not establish:** Analytical roofline and simulator-level co-design models do not establish full physical RTL timing closure, thermal hot-spot safety, or manufacturing yield on fabricated silicon.
