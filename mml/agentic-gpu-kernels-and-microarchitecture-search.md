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
