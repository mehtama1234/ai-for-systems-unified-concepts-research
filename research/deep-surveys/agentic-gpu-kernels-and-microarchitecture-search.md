---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Agentic GPU Kernels and Internal Chip Layout Search

## Sources this survey pins

- `arXiv:2602.22425` (ArchAgent).
- `arXiv:2605.30359` (Kernel Foundry).
- `arXiv:2602.15241`.
- `arXiv:2609.03582`.
- Local file `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425982cb5dc37bbd1e99dcf433ea39d0b49950f9f25f46a7e2c`.

**Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. The SHA-256 value is a fingerprint of the screenshot file. If even one byte changes, the fingerprint changes. No person has reviewed this draft yet.

## Why does tuning software alone or chip layout alone hit a hard physical ceiling?

Computer speed depends on four layers. Each layer sets physical limits on the others.

- **Software schedules** set the order in which a program runs its work.
- A **compiler** turns human code into raw chip instructions.
- **Internal chip layout** sets where a chip puts its memories, predictors, and data paths.
- **Silicon area** is the physical space on the chip. **Power budget** is its electricity cap.

In the past, software teams and chip teams worked apart. Software engineers tuned **kernels** for fixed chips. A kernel is a small, heavily used program, such as multiplying two number tables. Chip designers tuned hardware rules for fixed test programs called **benchmarks**.

Why does tuning just one side stall? Because the frozen layer sets a hard physical wall.

- A **GPU (graphics processing unit)** runs thousands of math steps at once. A GPU kernel writer cannot beat three fixed chip limits. First is **SRAM (static random-access memory)**, the tiny fast memory on the chip. Second is the **register file**, the tiny set of storage slots per worker. Third is **memory bandwidth**, how many bytes per second flow from outside memory.
- A **CPU (central processing unit)** runs general computer tasks. A CPU designer may improve **branch prediction** (guessing which way code goes). They may improve **cache replacement** (choosing which data to drop when fast memory fills). They may improve **hardware prefetching** (fetching data early). Yet none of these can recover **instruction-level parallelism**—running several instructions at once—if the compiler orders memory reads poorly.

Recent **agentic** systems tackle both layers. An agentic system is an AI that writes code, runs tools, reads results, and retries. Two methods stand out:

- **Diagnosis-driven GPU kernel tuning** (`arXiv:2605.30359`) measures the exact slowdown first.
- **Automated try-test-keep loops in cycle-level simulators** (`arXiv:2602.22425`) test many hardware rules. A cycle-level simulator models a chip one clock tick at a time.

## Why does chip memory size cap how fast a math program can run?

A kernel runs $W$ **floating-point operations** (decimal math steps). It moves $Q$ bytes between outside **DRAM (dynamic random-access memory)** and on-chip math units. Its **operational intensity** is $I = W / Q$ (math steps per byte moved).

The top speed the kernel can reach obeys the **roofline** limit:

$$P_{\text{att}} = \min\!\left(P_{\text{peak}},\; I \cdot B_{\text{HBM}}\right)$$

In plain words: reachable speed $P_{\text{att}}$ is the smaller of two numbers. $P_{\text{peak}}$ is the chip's top math speed. $I \cdot B_{\text{HBM}}$ is how fast outside memory feeds it. Here $B_{\text{HBM}}$ is the speed of **HBM (high-bandwidth memory)**, the outside memory on AI chips.

Why do many kernels run far below top chip speed? Moving bytes from outside memory takes far more time and energy than doing math. A kernel that moves many bytes per math step waits on memory.

**Tiling** fights this physical limit. It splits large number tables into small square blocks called **tiles**. It loads each tile into on-chip SRAM once and reuses it many times. This powers matrix multiplication and **attention**, a core step in language models.

With tile side $T$, reuse grows roughly with $T$: $I(T) \propto T$. Double the tile side, and each byte does roughly twice as much math.

Why can you not make tiles infinitely large? Every tile must fit inside on-chip memory $C_{\text{SRAM}}$. Working values must also fit inside each worker's register limit $R_{\text{max}}$:

$$c_1 T^2 \cdot s_{\text{elem}} \le C_{\text{SRAM}}, \qquad r(T) \le R_{\text{max}}$$

In plain words: the left rule keeps tile memory inside on-chip SRAM. Here $T^2$ is the entries per tile, $s_{\text{elem}}$ is bytes per entry, and $c_1$ is the number of active tiles. The right rule keeps registers used, $r(T)$, inside the hardware limit $R_{\text{max}}$.

Push $T$ past either physical wall, and speed drops fast. Values **spill** out of fast registers into slow local memory. Groups of GPU workers, called **warps**, also hit **bank conflicts**. A bank conflict happens when workers read the same memory slice at once and must take turns.

## Why do blind AI code edits fail on graphics chips while measured edits reach 99% correctness?

Total GPU kernel run time splits into four physical parts:

$$t_{\text{exec}} = \max\!\left(t_{\text{compute}},\; t_{\text{mem}}\right) + t_{\text{conflict}} + t_{\text{spill}}$$

In plain words: math time ($t_{\text{compute}}$) and memory-wait time ($t_{\text{mem}}$) overlap. The slower one sets the base time. Bank conflicts ($t_{\text{conflict}}$) and spilled registers ($t_{\text{spill}}$) add extra wasted time on top.

Why do blind edits from a **large language model (LLM)** fail so often? GPU code demands exact worker index bounds. It demands exact **barriers** (points where workers wait for each other). Rounding order also matters. Blind rewrites break these rules or edit code that is not causing the delay.

**Kernel Foundry** (`arXiv:2605.30359`) replaces blind guessing with a measure-first loop:

- It reads **hardware profiler counters** first. These record bandwidth use, bank conflicts, register counts, and warp stalls.
- It finds which term in $t_{\text{exec}}$ takes the most time.
- It picks targeted fixes for that exact cause. **Memory coalescing** lines up neighboring reads into one trip. **Vectorized loads** read several values at once. **Padding** spaces data apart to stop bank conflicts. Other edits cut register use.
- It checks every edit against a trusted reference. The numbers must match, and memory reads must stay in bounds.

Every edit targets a measured physical cause and passes automatic checks. Kernel Foundry reports **`99%` correctness** across generated GPU kernels (Measured, the paper reports). It also removes memory stalls and bank conflicts.

## Why do slow chip simulators stall AI hardware design, and how does an automated try-test-keep loop break the stall?

In CPU design, a key score is **instructions per cycle (IPC)**. IPC is the average instructions finished per clock tick. It depends on hardware rules $\theta_h$ for prefetching, cache replacement, and branch prediction. These rules must fit chip storage $S_{\text{max}}$ and lookup time $L_{\text{max}}$:

$$\max_{\theta_h} \; \text{IPC}(\theta_h; \mathcal{T}) \quad \text{subject to} \quad S(\theta_h) \le S_{\text{max}},\; L(\theta_h) \le L_{\text{max}}$$

In plain words: choose hardware rules with the highest IPC across recorded program runs (**execution traces** $\mathcal{T}$). The rules must stay inside physical storage and timing limits.

Why does AI chip design stall here? The survey `arXiv:2602.15241` calls this the **feedback loop crisis**. An LLM writes a new hardware rule in seconds. Testing it in a **cycle-accurate simulator** like ChampSim takes $T_{\text{sim}}$ minutes. Final **silicon sign-off** checks take hours.

**ArchAgent** (`arXiv:2602.22425`) pairs AlphaEvolve with ChampSim in an automated try-test-keep loop:

- It keeps a varied pool of valid C++ hardware rules that compile and pass checks.
- It drops rules that fail to compile at once, wasting zero simulator time.
- It runs slow full traces only on rules that pass fast **proxy checks**.
- ChampSim acts as an independent checker. It measures IPC and **miss rate** (how often data is missing from fast memory).

Keeping the writer separate from the simulator stops made-up speed claims from surviving.

## Why does designing software and internal chip layout together beat tuning either one alone?

Let $\theta_s$ be the software schedule and $\theta_h$ be the hardware layout. Joint design solves:

$$P^*_{\text{co-design}} = \max_{(\theta_s, \theta_h) \in \mathcal{F}} P(\theta_s, \theta_h)$$

In plain words: $P^*_{\text{co-design}}$ is the top speed from choosing software and hardware together. Here $\mathcal{F}$ is the set of allowed pairs.

The allowed set ties both layers together. Software registers must fit hardware registers: $R(\theta_s) \le R_{\text{max}}(\theta_h)$. Software tiles must fit on-chip memory: $M(\theta_s) \le C_{\text{SRAM}}(\theta_h)$.

Fixing either layer traps you below that joint peak:

$$\max_{\theta_s} P(\theta_s, \theta_h^{(0)}) \le P^*_{\text{co-design}}, \qquad \max_{\theta_h} P(\theta_s^{(0)}, \theta_h) \le P^*_{\text{co-design}}$$

In plain words: tuning software on fixed hardware $\theta_h^{(0)}$ cannot beat joint design. Tuning hardware for fixed software $\theta_s^{(0)}$ cannot beat it either.

Consider a concrete trade. Designers give up a tiny slice of **ALUs (arithmetic logic units)**, the math circuits. They spend that chip area on extra SRAM or registers. Re-tiling the kernel to use that extra memory reaches speeds neither side could reach alone.

Both `arXiv:2602.15241` (inspected in `Screenshot_20261223_115501_LinkedIn.jpg`) and `arXiv:2609.03582` draw the same lesson. Key hardware details rarely appear in public text. Examples include memory bank layouts, **instruction-order stalls**, and hidden compiler steps. This is the **tacit knowledge problem**. Agents overcome it only by pairing AI with classical compilers, profilers, and cycle-level simulators.

## Why can a winning design in a simulator still fail on real silicon?

The root limit here is **`boundary_constraint`**. Physical SRAM size, register counts, memory bandwidth, chip area, and power budgets cap every single-layer fix.

Even strong simulator wins break in three real ways:

- **Simulator gaps:** Fast traces often skip real chip effects. They may omit shared memory contention, cross-core sync traffic, and heat throttling. Rules tuned to a simple simulator can run slower on real chips.
- **Incomplete kernel tests:** A GPU kernel may pass clean table sizes yet fail on odd real sizes. It can read past memory bounds or hit **race conditions** (timing bugs when two workers edit one value at once).
- **Unbuildable circuits:** A hardware rule raising IPC in ChampSim can still fail on silicon. Its **RTL (register-transfer level)** circuit may fail **timing closure** (run too slow for the clock) or exceed chip area limits.

## Pinned evidence table

| Source or file | What it adds here | How it was checked |
| --- | --- | --- |
| `arXiv:2602.22425` | ArchAgent: AlphaEvolve plus ChampSim automated try-test-keep loop for CPU design rules | Cited empirical framework |
| `arXiv:2605.30359` | Kernel Foundry: measure-then-edit GPU kernel tuning (`99%` correctness, Measured, the paper reports) | Cited empirical framework |
| `arXiv:2602.15241` | Feedback loop crisis, tacit knowledge problem, hybrid AI plus classical tools | Inspected via `Screenshot_20261223_115501_LinkedIn.jpg` (`9f054f03343e7425...`) |
| `arXiv:2609.03582` | Context on AI systems spanning hardware and software layers | Cited empirical framework |
| `labs/lab06_gpu_kernel_and_arch_search.py` | Local simulation of the roofline limit, measure-then-edit kernel tuning, and joint design; repeatable with no GPU | Run locally |
