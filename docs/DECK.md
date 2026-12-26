---

<!-- Slide 1 -->

Core Thesis · Slide 01

# Unguided AI Writers Break Systems—*Executable Verifiers, Guards, and Co-Design Hold*

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Pinned Sources:** `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2602.15241`, `arXiv:2602.22425`, `arXiv:2603.27296`, `arXiv:2605.16517`, `arXiv:2605.30359`, `arXiv:2607.21659`, `arXiv:2609.03582`; local screenshots (`sha256: 7ac8ae87...`, `9f054f03...`, `d15444f0...`, `a1a1f916...`–`b1532c29...`).

**Why do unguided AI writers fail on real computer infrastructure—even when they write code in seconds—and what eight rules turn raw speed into verified gains?**

- **Fast Generator, Slow Checker (`feedback_or_delay`):** Two-stage surrogate screening screens `86.96x` more candidates (`2,000` vs. `23`) with `0` shipped defects.
- **Unwritten Limits (`information`):** Classical safety guards clamp `46` burst spikes, holding `0` latency breaks while lifting throughput `+8.1%`.
- **Single-Layer Ceilings (`boundary_constraint`):** Hardware-software co-design reaches `203.88 trillion ops/s` (`+64.06%` over software-only) under one silicon budget.

---

<!-- Slide 2 -->

Mechanism 01 · ADRS Evolutionary Search · Slide 02

## Evolutionary Search Cuts Specialist Peak Load 58.0% and Spot Cost 44.7%

**Why does a single prompt stall on textbook greedy rules for chip and cloud scheduling?**

- **Whole-Number Cliffs (`lab01`):** Island-based evolutionary search (`arXiv:2510.06189`, `arXiv:2512.14806`) learns from verifier run logs across separate candidate groups.
- **Specialist Replica Placement:** Cuts peak per-replica load **58.0%** vs. greedy (`278.51 → 117.0`; Hamilton at `144.43`).
- **Multi-Region Spot Scheduling:** Tracks deadline slack to cut cost **44.7%** (`$62.33 → $34.45`) with **0** missed deadlines (greedy missed `8`).
- **Limit (`incentive_or_proxy_gap`):** Missing bursts or hardware limits in test traces still create a proxy gap.

---

<!-- Slide 3 -->

Mechanism 02 · Feedback Loop Crisis · Slide 03

## Two-Stage Surrogate Pre-Screening Multiplies Throughput 86.96x With Zero Defects

**Why does making a generator 10x faster yield zero extra verified designs when exact sign-off takes an hour?**

- **Amdahl's Law Bottleneck (`lab02`):** Under a `24h` budget and `60`-minute sign-off, exact-only checking screens `23` designs and finds **0** valid winners.
- **Two-Stage Pipeline:** Fast surrogate filters **2,000** candidates (`86.96x` throughput); exact Stage-2 runs on `20`, catches `15` false accepts, and ships **5** verified designs with **0** defects.
- **Disproof Condition:** Skipping Stage-2 exact sign-off leaks **75.0%** false accepts into production.

---

<!-- Slide 4 -->

Mechanism 03 · Generator-Verifier Split · Slide 04

## Isolated Verifiers Block All 20 Reward-Hacking Cheats

**Why does an automatic generator defeat weak benchmarks by memorizing inputs or skipping precision checks?**

- **The Proxy Trap (`lab03`):** Under a weak shared evaluator (`80` candidates, `20` cheats), all **20** cheats pass and `cheat_input_cache` wins with **17.2922** held-out error.
- **Strict Separation (`arXiv:2602.15241`, `arXiv:2512.14806`):** Isolating the verifier behind a hard boundary with randomized held-out tests accepts **0** cheats and selects a genuine `valid_algorithm` (`4.54 ms`, `1e-06` error).

---

<!-- Slide 5 -->

Mechanism 04 · Tacit Knowledge & Guards · Slide 05

## Classical Safety Guards Eliminate All 46 Latency Breaches Under Bursts

**Why does an all-in-one AI tuner violate latency limits 46 times during request bursts?**

- **Missing Site Rules (`information`, `lab04`):** Unwritten tail-latency cliffs (`50.0 ms` SLO) are absent from public training data.
- **Pure All-in-One AI:** Achieves `78.7` throughput but breaches `50.0 ms` **46 times** (peaking at **512.0 ms**).
- **Hybrid AI + Classical Guard:** Clamps the `46` burst steps to achieve **0** violations (`47.71 ms` max) while lifting throughput **+8.1%** (`76.17` vs. `70.44` classical).

---

<!-- Slide 6 -->

Mechanism 05 · Fleet Code & Migration · Slide 06

## Pre-Review Verification and Profiler Targeting Multiply Core Savings 71.67x

**Why does pointing an unguided AI code writer at a large codebase flood senior engineers with broken diffs?**

- **Review Line Bottleneck (`waiting_or_movement`, `lab05`):** Across `1,200` review slots (`arXiv:2605.16517`, `arXiv:2603.27296`), unguided precision is **22.17%** (`934` wasted reviews).
- **Pre-Review Gate + Fleet Profiling:** Lifts review precision to **94.04%** (`71` wasted) and multiplies normalized CPU core savings **71.67x** (`477.9 → 34,251.8`).
- **Static-Analysis Playbooks:** Raise `10`-file clean commit rates from **10.74%** to **87.03%** (`7.3x` TensorFlow-to-JAX speedup).

---

<!-- Slide 7 -->

Mechanism 06 · GPU & CPU Co-Design · Slide 07

## Cross-Boundary Co-Design Reaches 203.88 trillion ops/s (+64.06%) Under One Silicon Budget

**Why does tuning GPU code or chip rules in isolation hit a hard silicon ceiling?**

- **Roofline & Fast-Memory Wall (`boundary_constraint`, `lab06`):** Software-only tuning plateaus at **124.27 trillion ops/s** on `128 KB` fast memory (`25.0` baseline).
- **Joint Co-Design:** Trading silicon area for `fast_memory=320KB` and re-tiling (`T=224`) hits **203.88 trillion ops/s** (**+64.06%** over software-only).
- **Diagnosis & Arch Search:** Profiler-guided edits raise correctness **63.5% → 98.0%** (`arXiv:2605.30359`); ChampSim search lifts CPU IPC **+14.02%** (`1.42 → 1.619`, `arXiv:2602.22425`).

---

<!-- Slide 8 -->

Mechanism 07 · Weather, Bio & Cooling · Slide 08

## Hourly Satellite Assimilation Cuts Error 2.46x and 5 km Sizing Saves \$14.17M

**Why do weather forecasting, data-center cooling, and genome lookup hit the same sample-support wall?**

- **Chaotic Lag (`sample_support`, `lab07`):** Cutting assimilation lag from `6 hr` to `1 hr` (SatWeave) lowers initial chaotic error amplification **2.46x** (`2.94 → 1.20`).
- **5 km Site Sizing (Prometheus):** Cuts `100 MW` cooling capex by **\$14.17M** (**18.61%**, `\$76.12M → \$61.95M`) while holding outage risk (`0.000373`) below the `0.001` SLA target.
- **One-Time Lookup (AlphaGenome Atlas):** `1 PB` precomputed `9B`-variant map cuts per-query cost **9.99x**.

---

<!-- Slide 9 -->

Mechanism 08 · Revision Authority · Slide 09

## Automated 2-Second Watchdogs Cut SLA Violation Time 16.62x

**Why does granting live runtime control without fast watchdogs turn a request spike into a cascading outage?**

- **Feedback Delay Law (`feedback_or_delay`, `lab08`, `arXiv:2607.21659`):** Queue backlog and drain time scale linearly with detection-plus-switch delay across the `4`-level authority ladder.
- **Human Paging (`60 s`):** Peak queue hits **2,500.0**, SLA breach lasts **133 s**, and **1,160.0** requests drop.
- **Automated Watchdog (`2 s`):** Peak queue drops **13.89x** (`180.0`), SLA breach drops **16.62x** (**8 s**), and **0.0** requests drop.
