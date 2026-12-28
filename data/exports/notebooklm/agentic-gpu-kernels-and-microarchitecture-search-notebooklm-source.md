# ai-for-systems-unified-concepts-research — Agentic GPU kernels and microarchitecture search: tuning chip code and chip design together

# Diagnosis-Driven GPU Compute Routines and Microarchitecture Co-Design

## Sources this survey pins

- `arXiv:2602.22425` (ArchAgent).
- `arXiv:2605.30359` (diagnosis-driven GPU compute routine optimizer).
- `arXiv:2602.15241`.
- `arXiv:2609.03582`.
- Local file `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425982cb5dc37bbd1e99dcf433ea39d0b49950f9f25f46a7e2c`.

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. The SHA-256 value is a fingerprint of the screenshot file. If the file changed by even one byte, the fingerprint would change. This is a draft; no person has reviewed it yet.

**Why does tuning GPU code or chip rules in isolation hit a hard silicon ceiling, and how do diagnosis-driven edits plus hardware-software co-design raise throughput under the same chip budget?**

## The core problem

A computer's speed depends on several layers that must fit together.

- **Software schedules** decide the order in which a program does its work.
- A **compiler** is the program that turns code people write into instructions a chip can run.
- **Microarchitecture** is the internal design of a chip: its memories, its prediction units, and how it moves data.
- **Silicon area** is the physical space on the chip. **Power budget** is how much electricity the chip may use.

These layers set hard limits on each other. In the past, two groups worked apart. Software engineers tuned **compute routines** for hardware that was already fixed. A compute routine is a small, heavily used program that runs on a chip, such as one that multiplies two tables of numbers. Chip designers, called **computer architects**, tuned hardware parts for fixed test programs, called **benchmarks**.

Tuning one layer alone hits a ceiling.

- A **GPU (graphics processing unit)** is a chip that does many calculations at once. A GPU compute routine writer cannot go past three limits fixed by the chip. The first is the size of **on-chip fast memory (static random-access memory)**, the small fast memory on the chip itself. The second is the size of the **register file**, the tiny set of storage slots each worker on the chip uses. The third is **memory bandwidth**, how many bytes per second can flow from the large memory outside the chip.
- A **CPU (central processing unit)** is the general-purpose chip in every computer. A CPU designer may improve three parts. **Branch prediction** guesses which way a program will go at a choice point. **Cache replacement** decides which data to drop from fast memory when it is full. **Hardware prefetching** fetches data before the program asks for it. None of these can recover lost **instruction-level parallelism** if the compiler orders memory reads badly. Instruction-level parallelism means the chip running several instructions at the same moment.

Recent **agentic** systems work on both layers and on the line between them. An agentic system is an AI program that takes steps on its own: it writes code, runs tools, reads results, and tries again. Two methods stand out.

- **Diagnosis-driven GPU compute routine optimization** (`arXiv:2605.30359`) measures what slows a compute routine before changing it.
- **Evolutionary microarchitecture search inside cycle-level simulators** (`arXiv:2602.22425`) breeds many candidate hardware rules and keeps the best. A cycle-level simulator is a program that copies a chip's behavior one clock tick at a time.

## The physical limits, step by step

### The roofline limit and the size of on-chip memory

A compute routine does $W$ **floating-point operations**. A floating-point operation (FLOP) is one arithmetic step on a number with a decimal point. The compute routine also moves $Q$ bytes between the large memory outside the chip and the compute units on it. That outside memory is called **DRAM (dynamic random-access memory)**.

The **operational intensity** is $I = W / Q$ (FLOPs/byte). In words: how many arithmetic steps the compute routine does for each byte it moves.

The highest speed the compute routine can reach is capped, as shown below.

$$P_{\text{att}} = \min\!\left(P_{\text{peak}},\; I \cdot B_{\text{mem}}\right)$$

In words: the reachable speed $P_{\text{att}}$ is the smaller of two numbers. $P_{\text{peak}}$ is the most arithmetic the chip can do per second. $B_{\text{mem}}$ is how many bytes per second the outside memory can deliver. **off-chip main memory (high-bandwidth memory)** is the kind of outside memory used on AI chips. $I \cdot B_{\text{mem}}$ is how much arithmetic per second the memory can keep fed. This cap is called the **roofline** limit.

So a compute routine that moves many bytes per step waits on memory. A compute routine that reuses each byte many times waits on arithmetic.

**Tiling** raises operational intensity. Tiling splits a large table of numbers into small square blocks, called **tiles**. Each tile is loaded into on-chip on-chip fast memory once and reused many times. This is used for matrix multiplication and for **attention**, a core step in modern AI language models.

With tile size $T$, intensity grows roughly in step with $T$: $I(T) \propto T$. In words: double the tile side and you roughly double the reuse of each byte.

But the tile must fit. It must fit in on-chip shared memory $C_{\text{fast}}$. Its working values must fit in each worker's register file $R_{\text{max}}$, as shown below.

$$c_1 T^2 \cdot s_{\text{elem}} \le C_{\text{fast}}, \qquad r(T) \le R_{\text{max}}$$

In words: the left part says the tile's memory use must not exceed the on-chip memory size. $T^2$ is the number of entries in a square tile. $s_{\text{elem}}$ is the bytes per entry. $c_1$ is a fixed multiplier for how many such tiles are held at once. The right part says the registers the compute routine needs at tile size $T$, written $r(T)$, must not exceed the register limit.

Once $T$ hits either limit, software tuning alone cannot raise $I(T)$. Two things go wrong past that point. Values **spill** from registers to slower local memory. Or groups of GPU workers, called **warps**, stall on **bank conflicts**. A bank conflict happens when several workers try to read the same section of shared memory at once and must take turns.

### Measuring the slowdown first versus blind code edits

The time a GPU compute routine takes can be split into parts, as shown below.

$$t_{\text{exec}} = \max\!\left(t_{\text{compute}},\; t_{\text{mem}}\right) + t_{\text{conflict}} + t_{\text{spill}}$$

In words: total run time $t_{\text{exec}}$ is the larger of arithmetic time $t_{\text{compute}}$ and memory-wait time $t_{\text{mem}}$. Arithmetic and memory reads and writes can overlap, so only the larger one counts. Then add time lost to waiting and bank conflicts, $t_{\text{conflict}}$, and time lost to spilled registers, $t_{\text{spill}}$.

A **large language model (LLM)** is an AI program trained on large amounts of text and code. An LLM making blind code edits changes the code in many ways. Most of those changes break the compute routine or do nothing.

GPU compute routines need exact details to be right. Worker index limits must be exact. **Barriers**, the points where workers wait for each other, must be in the right places. The order of adding numbers must be kept, because rounding depends on order. So blind edits are often wrong. They also waste test runs on changes that do not touch the actual slowdown.

Diagnosis-driven optimization works in a different order.

1. It first reads **hardware profiler counters**. A profiler is a tool that records what the chip did. Its counters include how much memory bandwidth was used, how many bank conflicts happened, how many registers each worker used, and why warps stalled.
2. From these, it finds which part of $t_{\text{exec}}$ is largest.
3. It limits edits to the kind that fixes that part. Options include **memory coalescing**, which arranges reads so neighboring workers read neighboring bytes in one trip. Another is **vectorized loads**, which read several values in one instruction. Another is **padding**, which adds unused space so workers hit different memory sections. Another is lowering how many registers the compute routine needs.
4. It checks every edit automatically. The check confirms the new compute routine gives the same numbers as the old one.

This matters because each edit targets the measured cause. Each edit is also checked before it is kept.

### Searching for hardware rules when the simulator is slow

In CPU design, a key score is **instructions per cycle (IPC)**. IPC is how many instructions the chip finishes in each clock tick, on average. It depends on a set of hardware rules $\theta_h$: the prefetcher, the cache replacement rule, and the branch predictor. These rules must fit two limits. Their on-chip storage $S(\theta_h)$ must stay within $S_{\text{max}}$. Their lookup time $L(\theta_h)$ must stay within $L_{\text{max}}$.

$$\max_{\theta_h} \; \text{IPC}(\theta_h; \mathcal{T}) \quad \text{subject to} \quad S(\theta_h) \le S_{\text{max}},\; L(\theta_h) \le L_{\text{max}}$$

In words: choose the hardware rules that give the highest IPC across the test programs, while staying inside the storage and lookup-time limits. $\mathcal{T}$ is a set of **execution traces**, which are recordings of real programs running.

Each candidate rule is tested in a **cycle-accurate simulator** such as ChampSim. Each trace takes time $T_{\text{sim}}$ to simulate. The paper `arXiv:2602.15241` calls the result the **feedback loop crisis**. An LLM writes a candidate in seconds. Cycle-level simulation and **silicon sign-off**, the final checks before a chip is made, take minutes to hours.

Evolutionary search loops reduce this delay. ArchAgent is one example. It pairs AlphaEvolve, an evolutionary search system that uses an LLM to write code, with ChampSim. The loop does three things.

1. It keeps a varied set of candidate rules written in the C++ programming language. Each one compiles and has passed checks.
2. It throws out candidates that fail to build at once.
3. It runs full trace tests only on candidates that pass fast early checks, called **proxy checks**.

This matters because simulator time is scarce. Spending it only on promising candidates means more useful tests per day.

### The gain from designing both layers together

Now tune software and hardware together. $\theta_s$ is the software schedule. $\theta_h$ is the set of hardware settings.

$$P^*_{\text{co-design}} = \max_{(\theta_s, \theta_h) \in \mathcal{F}} P(\theta_s, \theta_h)$$

In words: $P^*_{\text{co-design}}$ is the best speed you can get by choosing both together. $P$ is the speed for a given pair. $\mathcal{F}$ is the set of pairs that are allowed.

The allowed set ties the two layers together. The software's register needs $R(\theta_s)$ must fit the hardware's registers, $R(\theta_s) \le R_{\text{max}}(\theta_h)$. The software's memory needs $M(\theta_s)$ must fit the hardware's on-chip memory, $M(\theta_s) \le C_{\text{fast}}(\theta_h)$.

Tuning one layer while the other stays fixed gets stuck at that layer's limit, as shown below.

$$\max_{\theta_s} P(\theta_s, \theta_h^{(0)}) \le P^*_{\text{co-design}}, \qquad \max_{\theta_h} P(\theta_s^{(0)}, \theta_h) \le P^*_{\text{co-design}}$$

In words: the left part is the best speed from tuning software alone, with hardware fixed at its starting design $\theta_h^{(0)}$. The right part is the best speed from tuning hardware alone, with software fixed at its starting version $\theta_s^{(0)}$. Neither can beat tuning both together.

Here is a concrete case. The designers give up a little chip area used by **ALUs (arithmetic logic units)**, the circuits that do arithmetic. They use that area for more on-chip fast memory or more registers. At the same time, the compute routine is re-tiled to use the larger memory. That pair reaches speeds that neither layer could reach alone.

## What the papers report

### ArchAgent: evolutionary CPU design search (`arXiv:2602.22425`)

ArchAgent (`arXiv:2602.22425`) joins an AlphaEvolve-style evolutionary LLM loop with the ChampSim CPU simulator.

- The agent writes and changes real C++ code for hardware rules, such as cache replacement and prefetching.
- ChampSim acts as the checker. It gives the same result every time for the same input. It measures IPC and how often data is missing from fast memory, called the **miss rate**, across standard traces.
- The part that writes candidates is kept apart from the part that checks them. This stops made-up speed claims from surviving selection.

### Diagnosis-driven GPU compute routine tuning (`arXiv:2605.30359`)

The framework in `arXiv:2605.30359` replaces blind LLM compute routine rewriting with a measure-then-edit loop.

- Profiler readings find the actual slowdown before any code change is written.
- Automatic tests at every step check two things against a trusted reference version. The numbers must match. The compute routine must not read or write memory it should not touch.
- The paper reports **`99%` correctness** across generated GPU compute routines (Measured, the paper reports). It also reports that the loop removes memory stalls and bank conflicts.

### Lessons that cross layers (`arXiv:2602.15241`, `arXiv:2609.03582`)

Two sources make the same point. One is `arXiv:2602.15241`, inspected in `Screenshot_20261223_115501_LinkedIn.jpg`. The other is `arXiv:2609.03582`. Both say software and hardware teams hit the same kinds of walls.

- **Feedback loop crisis:** AI writes candidates faster than compilers, simulators, and **RTL (register-transfer level)** sign-off can check them. RTL is the detailed circuit description a chip is built from.
- **Tacit knowledge problem:** Many hardware details rarely appear clearly in the text AI models learn from. Examples are memory section layouts, **pipeline hazards** (cases where one instruction must wait for another), and undocumented compiler steps. These must be found by reading profiler or simulator output directly.
- **Hybrid AI plus classical tools:** Evolutionary or diagnosis-driven agents succeed when joined to compilers, profilers, and cycle-level simulators that give the same answer every time.

## The basic limit and where the approach breaks

- **Basic limit:** `boundary_constraint`. Hard physical and design limits cap what tuning one layer alone can do. These include on-chip on-chip fast memory size, register file size, memory bandwidth, chip area and power budgets, and the fixed line between hardware and software.
- **Where it breaks, case 1: the simulator differs from the real chip.** A fast simulator trace may leave out real effects. Examples are many parts competing for memory, messages that keep copies of data in step across cores, and the chip slowing itself to save power. An evolved hardware rule can then fit the simulator and run slower on the real chip.
- **Where it breaks, case 2: tests are incomplete.** A GPU compute routine may pass tests on tidy table sizes. It can still read past the end of memory on odd sizes seen in real use. It can also hit **race conditions**, where two workers change the same value at once and the result depends on timing.
- **Where it breaks, case 3: the circuit cannot be built to spec.** A hardware rule may raise IPC in ChampSim. It is still unusable if its circuit is too slow for the target clock speed. Passing that test is called **timing closure**. It is also unusable if it takes more chip area than allowed when the RTL is turned into real circuits.

## Pinned evidence table

| Source or file | What it adds here | How it was checked |
| --- | --- | --- |
| `arXiv:2602.22425` | ArchAgent: AlphaEvolve plus ChampSim search over CPU design rules | Cited empirical framework |
| `arXiv:2605.30359` | Diagnosis-driven GPU compute routine tuning: measure-then-edit GPU compute routine tuning (`99%` correctness, Measured, the paper reports) | Cited empirical framework |
| `arXiv:2602.15241` | Feedback loop crisis, tacit knowledge problem, hybrid AI plus classical tools | Inspected via `Screenshot_20261223_115501_LinkedIn.jpg` (`9f054f03343e7425...`) |
| `arXiv:2609.03582` | Context on AI systems that span hardware and software layers | Cited empirical framework |
| `labs/lab06_gpu_kernel_and_arch_search.py` | Simulation in this repo of the roofline limit, measure-then-edit compute routine tuning, and joint design; it gives the same result every run and needs no GPU | Run locally |

---

# Agentic GPU kernels and microarchitecture search: tuning chip code and chip design together

> Why does tuning only the software, or only the chip, stop gaining speed? How do exact measurements let search programs get past that limit safely?

## The Core Answer

Every chip has a hard limit. Its small fast memory, its data paths, and its power supply set that limit. Tuning only the software or only the hardware gets stuck at this boundary. A live counter shows which limit is holding things back. A strict test rejects broken code before the next step. The answer changes if the test leaves out real chip limits. Then winning designs fail on real chips.

## Five Steps Down to the Root Limit (Boundary Constraint)
1. **What changed:** Two research systems changed how this tuning is done. A GPU kernel is a small program that runs on a graphics processing unit (GPU), a chip that does many calculations at once. Kernel Foundry (arXiv:2605.30359) first finds why a kernel is slow, and only then edits it. The paper reports 99% (Measured) correctness for the kernels it produced. ArchAgent (arXiv:2602.22425) searches over CPU microarchitecture, the internal design of a processor. It checks each design in ChampSim, a program that imitates a processor step by step. Together they let people tune the software and the chip design at the same time. This is called co-design.
2. **Why it helps:** Hardware counters show where the program waits before any edit is proposed. A counter is a built-in tally that the chip keeps. It can show waits on memory bandwidth, the rate at which data moves from memory. It can show bank conflicts, when two requests hit the same memory section at once. It can show register spills, when working values do not fit in the fastest storage. Automatic equivalence tests check that new code gives the same answers as the old code. Cycle-level simulators replay the chip one clock tick at a time. Both reject invalid builds. This lets software plans and hardware budgets change together across the boundary.
3. **Why that matters:** Tuning one layer alone cannot pass the fixed limits set by the layer next to it. These limits are on-chip memory size, register count, and data rate. Changing both layers together moves the limit itself. Chip area, power, and correctness still stay inside hard bounds.
4. **Concrete picture:** A performance engineer tunes a matrix-multiply kernel on a GPU. The kernel splits the work into tiles, small blocks of numbers loaded into on-chip memory. The engineer reads the profiler, the tool that reports the chip's counters. It shows the kernel waiting on memory. Bigger tiles reuse loaded data more, so the waits drop. Then the tiles fill the fixed on-chip memory. Past that point, no software change helps. Only a chip design with more on-chip memory moves the limit.
5. **What would disprove it:** Compare two setups under the same total chip area and power budget. One tunes only the kernel software on a fixed chip. The other tunes the software and the static random-access memory (SRAM) budget together. SRAM is the fast memory on the chip. If software-only tuning reaches the same throughput, meaning work done per second, this explanation is wrong. It is also wrong if blind, unguided kernel edits match the 99% correctness of diagnosis-first editing.

## Where This Applies — and Where It Stops
- **Familiar situation:** A CPU design team uses ArchAgent to improve a cache replacement policy. A cache is the processor's small fast memory. The policy decides which data stays in the cache and which data leaves. ArchAgent writes changes to the policy's C++ code. Each change runs in ChampSim on recorded program traces. The team reads instructions per cycle and cache misses for each change. Changes that break correctness or exceed the storage budget are dropped.
- **Where this stops matching:** This example stops at the simulator. It does not show whether the circuit meets its clock-speed target when it is built. It does not show memory traffic between cores that the traces leave out. It does not show heat or manufacturing yield on a real chip.
- **Boundary / counterexample:** Simulator traces may leave out real memory crowding or traffic between cores. They may also leave out circuit timing checks done at the register-transfer level (RTL), the detailed circuit description. Then designs that score well in simulation get slower, or fail when the chip is built.
- **Transfer check:** A database team wants faster queries on one server. Their query software is already tuned, but each query waits on the memory data rate. The hardware team buys processors with more cores. They do not change how the software groups data in memory. *Why do both teams stop gaining speed when working separately, and what measurement-backed step gets past the limit?*
  - *Strong answer:* Names the memory data rate and the data layout as a shared boundary limit. Proposes reading counters to find where queries wait. Then redesigns the hardware budget and the data grouping together, and checks the result in tests.
  - *Common misconception:* Thinks more processor cores alone will speed up queries even when every query waits on memory.

## Technical Terms & Sources
- **Technical terms:** **ArchAgent (AlphaEvolve + ChampSim)** (an evolving search over C++ processor design rules, each checked by step-by-step trace tests (arXiv:2602.22425)), **Kernel Foundry** (counter-guided rewriting of GPU kernels with automatic answer checks, reaching 99% (Measured) correctness (arXiv:2605.30359)), **Roofline & On-Chip SRAM Constraint** (the hard limit set by peak math speed, memory data rate, and the on-chip memory budget), **Feedback Loop Crisis** (fast creation of candidate designs that then waits on slow simulators, compilers, and final chip checks (arXiv:2602.15241))
- **Source:** `research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md` (SHA-256: `aeba16a0e72d2cf3…`)
- **Scope limits:** The math models and simulator-level co-design models do not show that the circuit meets its timing target when built. They do not show safety from hot spots on the chip. They do not show manufacturing yield on real chips.

*Draft under human review.*
