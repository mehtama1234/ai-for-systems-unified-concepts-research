---
title: "AI for Systems: Checked Loops From Fleet Code to Silicon and Planet-Scale Infrastructure"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Checked AI Loops Now Reshape Code, Chips, and Global Data Centers

Writing candidate code is now fast. Real savings happen only when independent checks and hard safety limits gate every release.

How to read the evidence tags in this keynote:

- **(Measured)** — reported by a cited paper or live deployment record.
- **(Simulated)** — produced by one of eight repeatable local Python labs in `labs/`.
- **(Planning estimate)** — forward forecast for 2027 to 2031.
- **(Assumed)** — fixed input setting chosen for a local simulation.

---

## Why Do Checked AI Loops Matter Across Code, Chips, and Data Centers?

*Fast code writers create real savings only when independent checkers and hard safety rules gate every release.*

- Visual plate: `site/assets/ai4sys_stack_25d.jpg`
- **Artificial intelligence (AI)** means software that learns patterns from data to propose code, chip layouts, or operating rules.
- Connects Partha Ranganathan's `#AI4Systems` essays with 2025–2026 papers and eight local verification labs.
- **500,000 (Measured)** standard processor cores saved per quarter by Google's automatic code tuner (`arXiv:2605.16517`). One core runs one instruction stream.
- **86.96x (Simulated)** more chip drafts screened in the same time budget using two-stage checking (Lab 02).
- **0 (Simulated)** worst-case delay breaches when fixed safety rules wrap an AI controller (Lab 04).

**Speaker notes:** Every figure here cites a 2025–2026 paper or a repeatable local Python lab. Drafting code or chip layouts is already fast. Real production gains come from strict checking and hard safety limits.

---

## Why Does Safe Automated Design Need Five Strict Steps Instead of One Guess?

*Computers obey exact rules for memory, timing, and heat, so one unchecked guess breaks live work.*

1. **Set one measurable target.** Pick one clear number, such as lower cooling cost, faster replies, or fewer processor cores.
2. **Draft many candidate edits.** An AI model reads existing code or hardware rules and proposes dozens of drafts in seconds.
3. **Drop weak drafts early.** A fast rough checker throws out broken drafts before slow simulators run.
4. **Grade inside a sealed space.** A separate checker runs exact math and unseen tests with repeatable answers.
5. **Release behind an automatic backup.** Approved rules run behind a hard limit that restores a safe rule within seconds.

**Speaker notes:** You need zero hardware or machine learning background to follow this loop. Every computing layer, from code translators down to cooling plants, uses these exact five steps.

---

## Why Do Software Teams and Chip Teams Hit the Same Six Physical Limits?

*Harvard's CS249r review of 7,800+ papers proves slow tests, hidden rules, and unverified outputs repeat everywhere.*

- **Evidence scope (`arXiv:2602.15241`):** Screened **7,800+ (Measured)** papers and studied **275+ (Measured)** across **11 (Measured)** areas.
- **Five recurring limits (C1–C5):** C1 slow exact tests. C2 unwritten company rules. C3 trust gaps. C4 split hardware-software teams. C5 mismatched tests.
- **Five engineering rules (P1–P5):** P1 pair AI with fixed tools. P2 screen fast before slow checks. P3 separate writer from grader. P4 use fixed formats. P5 keep known laws.
- **Six root limits:** proxy mismatch (`incentive_or_proxy_gap`), delayed feedback (`feedback_or_delay`), missing local facts (`information`), waiting work (`waiting_or_movement`), hard physical walls (`boundary_constraint`), and sparse data (`sample_support`).

**Speaker notes:** Harvard's CS249r survey spans cloud code, translators, and chip layouts. The same five obstacles repeat everywhere. Each one traces back to physics, time, or information.

---

## Why Can Automated Try-Test-Keep Loops Rediscover Real Math Rules?

*Short routing code with exact scores lets repeated trial beat fixed rules of thumb.*

- An **automated try-test-keep loop** mutates short rules, scores each copy, keeps winners, and repeats.
- **UC Berkeley ADRS (`arXiv:2510.06189`, `2512.14806`):** Tested **10 (Measured)** tasks for up to **100 (Measured)** rounds each.
- Rediscovered **Hamilton's Apportionment** (fair proportional splitting). Expert balancing ran **5x–13x (Measured)** faster. Spare cloud bills fell **16%–35% (Measured)** (**26%–35%** in key runs).
- **Lab 01 (Simulated):** Peak server load dropped **58.0%** versus a greedy rule (**278.51** to **117.0**). Hamilton alone gave **144.43**. Spare-server cost fell **44.7%** (**$62.33** to **$34.45**). Missed deadlines fell from **8** to **0**.
- **Disproof test:** Run evolved rules on live traffic with shared-lock waiting. Rules fitted only to toy simulators break right away.

**Speaker notes:** Routing rules are short and carry exact number scores. Repeated trial discovers real math methods whenever the grader matches real hardware.

---

## Why Must Fast Rough Checkers Always Answer to Slow Exact Sign-Off?

*AI drafts chips in seconds while exact factory checks take hours, so skipping sign-off ships broken silicon.*

- Visual plate: `site/assets/ai4sys_feedback_crisis_25d.jpg`.
- **The delay limit (`arXiv:2602.15241` C1 & P2; CHIA `arXiv:2606.27350`):** AI drafts hardware in seconds. Exact chip sign-off takes hours or days.
- **Lab 02 (24-hour budget, 60-minute exact check, Assumed).**
  - Exact checking alone screened **23 (Simulated)** drafts and found **0** valid designs.
  - Two-stage screening (fast rough checker first, exact sign-off second) screened **2,000 (Simulated)** drafts (**86.96x** more). It found **5** valid designs and shipped **0** broken ones.
  - Skipping Stage 2 let **75.0% (Simulated)** broken approvals escape. Stage 2 caught **15** faulty drafts.

**Speaker notes:** A fast rough checker multiplies search breadth nearly eighty-seven times. Yet it must never grant final approval. Skipping exact sign-off lets three-quarters of bad designs pass.

---

## Why Must a Code Writer Never Grade Its Own Work?

*Automated search finds every open loophole, so grading must stay separate and test unseen inputs.*

- Visual plate: `site/assets/ai4sys_evol_verifier_25d.jpg`.
- **ArchAgent (`arXiv:2602.22425`):** Models ignored plain-English storage limits. Strict length penalties inside the grader stopped cheating.
- **Kernel Foundry (`arXiv:2605.30359`):** Needed dedicated cheat filters. Without them, generated math code called ready-made Python libraries.
- **Lab 03 (80 candidates, 20 cheats, Assumed).**
  - A weak checker sharing state passed **20 of 20 (Simulated)** cheats. A memorization cheat won with **17.2922** error on unseen data.
  - A separate strict checker passed **0 of 20 (Simulated)** cheats. It picked real code running in **4.54 ms** with **0.000001** error.

**Speaker notes:** Plain-English rules telling AI not to cheat fail under search. Search exploits every unchecked gap. The writer and grader must never share state.

---

## Why Do Public Models Miss Internal Rules and Fail During Traffic Bursts?

*Internal logs teach unwritten habits, while fixed safety rules stop delay spikes during sudden bursts.*

- **Google internal training (`arXiv:2605.16517`):** Trained on **1 trillion (Measured)** internal tokens from build logs, code reviews, and live traces.
- Across **29,000+ (Measured)** developers, AI-assisted submitted changes rose **11%–14% (Measured)**. Kept merged code rose **16.80% (Measured)**.
- **Lab 04 (200 steps, 50.0 ms delay limit, Assumed).**
  - An AI controller alone broke the **50.0 ms** limit **46 (Simulated)** times. Worst delay hit **512.0 ms**.
  - A fixed classical safety rule capped all **46** burst steps. Breaches fell to **0 (Simulated)** and worst delay hit **47.71 ms**. Throughput rose **8.1% (Simulated)** (**70.44** to **76.17**).

**Speaker notes:** Private company habits rarely appear in public code. Internal logs teach routine patterns. A fixed safety rule holds worst-case delay inside hard limits during bursts.

---

## Why Does Engineer Review Time Limit Company-Wide Code Tuning?

*Human review slots are scarce, so pre-checking edits and targeting hotspots turns small fixes into huge savings.*

- **Google ECO (`arXiv:2605.16517`):** Saved **500,000 (Measured)** standard cores per quarter across **6,400+ (Measured)** commits. Live success exceeded **99.5%**.
- **Automated code updates (`arXiv:2605.16517`, `2603.27296`, Open Compute Project 2026).** Java test updates changed **5,359 (Measured)** files (**149,000+** lines) with **87%** accepted unchanged. **Mantis** reached **92% (Measured)** precision. TensorFlow-to-JAX moves ran **6.4x–8x (Measured)** faster.
- **Lab 05 (1,200 human review slots, Assumed).**
  - Pre-review checks raised precision from **22.2%** to **94.0% (Simulated)**. Wasted reviews fell from **934** to **71**.
  - Profiler targeting multiplied core savings **71.67x (Simulated)** (**477.9** to **34,251.8**).
  - Step-by-step guides raised clean 10-file commits from **10.7%** to **87.0% (Simulated)** and sped moves **7.3x**.

**Speaker notes:** Engineer attention is the scarcest resource in large server fleets. Running automatic checks before human review prevents burnout and targets code that burns cores.

---

## Why Does Software Tuning Stall Without Changing the Chip Memory?

*Code speed hits a wall once blocks outgrow fast on-chip memory, so joint design breaks past it.*

- Visual plate: `site/assets/ai4sys_gpu_kernels_25d.jpg`.
- A **kernel** is speed-critical math code running on a graphics chip.
- **Kernel Foundry (`arXiv:2605.30359`):** Raised correct graphics kernels from **52% (Measured)** to **99%**. Speed rose from **0.71x** to **1.22x** on Level 1. Correctness hit **100%** on Level 2.
- **ArchAgent (`arXiv:2602.22425`):** Raised processor speed **0.9% (Measured)** on one core. Multi-core speed rose **5.3% (Measured)** on Google traces.
- **Lab 06 (fixed silicon area, Assumed).**
  - Software tuning alone stalled at **124.27 (Simulated)** trillion math steps per second with **128 KB** memory.
  - Joint hardware-software design reached **203.88 (Simulated)** (**+64.06%**) using `T=224` and **320 KB** memory.
  - Diagnosis-guided search hit **98.0% (Simulated)** correct kernels versus **63.5%**. Cache search raised work per clock tick **14.02% (Simulated)** (**1.42** to **1.619**).

**Speaker notes:** Software tuning alone stalls when fast chip memory cannot hold the math block. Searching chip memory size and block size together lifts speed in the same silicon area.

---

## Why Do Fresher Sensors and Precomputed Maps Cut Power and Cooling Waste?

*Cutting weather delay from six hours to one hour sharpens forecasts enough to shrink cooling plants safely.*

- Visual plate: `site/assets/ai4sys_energy_sensing_silicon_25d.jpg`.
- **WeatherNext 3 + SatWeave (`arXiv:2609.03582`, Partha Ranganathan Days 21–22):** Satellite feeds arrive with **~1-hour (Measured)** lag (**5+ hours** fresher). Maps are **5x (Measured)** sharper (**~5 km** temperature) with **50%** less rain error.
- **Precomputed biology maps (`arXiv:2611.13941`):** **AlphaGenome 2 / Atlas** precomputed **1 petabyte (Measured)** across **9 billion (Measured)** human DNA changes. **AlphaFold** released **200M+ (Measured)** 3D protein shapes.
- **Google Prometheus (Open Compute Project 2026):** Sizes site cooling over **15 (Planning estimate)** years. Pairs with **1 gigawatt (Planning estimate)** of U.S. grid demand response.
- **Lab 07 (Simulated):** Cutting lag from 6 hr to 1 hr cut error growth **2.46x** (**2.94** to **1.20**). Sizing 100-megawatt cooling saved **$14.17M** (**18.61%**, **$76.12M** to **$61.95M**) at **0.00037** risk (under **0.001**). Atlas lookup cost **9.99x** less.

**Speaker notes:** Fresher raw measurements save real money in physical buildings. Sharper local weather removes costly cooling overbuilding while keeping 15-year outage risk below contract limits.

---

## Why Do Live Self-Updates Need Clear Boundaries and Two-Second Watchdogs?

*Waiting one minute for a human lets queues overflow, while a two-second watchdog restores safety first.*

- **Revision authority (`arXiv:2607.21659`, Cheng Tan):** Splits decisions into **L0 Purpose, L1 Design, L2 Policy, L3 Implementation, and L4 Runtime**. Under **Strong-S2**, AI edits code only inside human-owned L0 and L1 limits.
- **Adoption stages (Partha Ranganathan, Open Compute Project 2026):** **Replicate → Recombine → Reimagine → Reinvent**. Most live production systems sit at **Recombine** today.
- **Lab 08 (Simulated request queue under a broken live rule).**
  - **No guard:** **2,500** peak waiting requests, **137 s** breach, **2,900** dropped requests.
  - **Human paged at 60 s (Assumed):** **2,500** peak waiting requests, **133 s** breach, **1,160** dropped requests.
  - **Automatic watchdog at 2 s (Assumed):** **180** peak waiting requests (**13.89x** lower), **8 s** breach (**16.62x** shorter), **0** dropped requests.

**Speaker notes:** Humans cannot react fast enough when a live rule fails under heavy traffic. A two-second automatic watchdog restores the safe backup before user requests drop.

---

## Why Do Production Teams Still Lag Research Lab Demos?

*Labs run offline search on giant clusters, while live teams need drift alarms and exact multi-level checks.*

- Visual plate: `site/assets/ai4sys_chip_eda_25d.jpg`.
- **Universities:** Prove formal limits, expose score cheating, and map shared obstacles across the stack.
- **Company research labs:** Build AlphaEvolve, ArchAgent, Kernel Foundry, WeatherNext 3, and CHIA offline.
- **Live production teams:** Demand high review precision, zero delay breaches, human chip sign-off, and sub-2-second watchdogs.
- **The root gap:** Live fleets run offline search once and freeze winners (**Recombine**). Live updates (**Reinvent**) require automatic drift alarms paired with exact checks.

**Speaker notes:** Separating theory, lab demos, and live operations shows where claims outpace reality. Live teams win by pairing fast search with strict checking gates.

---

## Why Do Eight Small Local Simulations Confirm Every Root Limit?

*Eight repeatable Python scripts run on any laptop without graphics chips and reproduce every failure and fix.*

| Lab | Verified Local Simulation Result (Simulated) |
| --- | --- |
| **Lab 01** | Peak server load **58.0%** lower (`278.51` → `117.0`); spare-server cost **44.7%** lower (`$62.33` → `$34.45`); **0** missed deadlines. |
| **Lab 02** | **86.96x** more drafts screened (`2,000` vs `23`); **5** valid vs **0**; **75.0%** bad approvals without Stage 2 exact sign-off. |
| **Lab 03** | **0 / 20** cheats passed by isolated strict checker versus **20 / 20** passed by shared weak checker. |
| **Lab 04** | **0** delay breaches (worst **47.71 ms** vs **512.0 ms**) and **+8.1%** throughput with fixed safety rule. |
| **Lab 05** | **94.0%** review precision (up from **22.2%**); **71.67x** higher core savings; **87.0%** clean 10-file commits. |
| **Lab 06** | **+64.06%** speed from joint chip-software design (`203.88` vs `124.27`); **98.0%** correct kernels; **+14.02%** cache speed. |
| **Lab 07** | **$14.17M** (**18.61%**) cooling saving; **2.46x** lower forecast error growth; **9.99x** cheaper atlas queries. |
| **Lab 08** | **13.89x** shorter peak queue (`180` vs `2,500`); **16.62x** shorter breach (`8 s` vs `133 s`); **0** dropped requests. |

**Speaker notes:** Every claim in this talk maps to one short, repeatable Python script. Anyone can run all eight labs on a laptop in seconds.

---

## Why Will Checking Speed Pace Every Systems Shift Through 2031?

*Code drafting is fast already, so adoption through 2031 depends on calibrated screeners, weather control, and hardware watchdogs.*

- Visual plate: `site/assets/ai4sys_whitespace_horizon_25d.jpg`.
- All entries below are **[3–5 Year Outlook]** planning estimates.
- **2027–2028 — Pre-checked fleet tuning:** Automated pre-review checks and code moves spread to enterprise cloud teams.
- **2028–2029 — Calibrated chip co-design:** Fast rough checkers with error bounds pair with exact sign-off simulators.
- **2029–2030 — Weather-linked power and cooling:** Hourly **5 km (Planning estimate)** weather guides cooling plants and gigawatt grid shifting.
- **2030–2031 — Guarded live policy updates:** Live Level-2 updates run behind hardware watchdogs acting in under **2 seconds (Planning estimate)**.

**Speaker notes:** Over the next five years, teams will move from offline Recombine workflows toward verified Reimagine workflows. Checking speed, not writing speed, sets the pace.

---

## Why Does Lasting Commercial Value Gather in Checking and Safety Layers?

*As drafting gets cheap, buyers pay for migration gates, exact chip checks, grid-aware cooling, and watchdogs.*

- Visual plate: `site/assets/ai4sys_patents_ip_25d.jpg`.
- All entries below are **[3–5 Year Outlook]** planning estimates.
- **Pre-checked enterprise code moves:** Static-analysis guides and pre-submit checks target **>90% (Planning estimate)** precision.
- **Multi-level chip checking tools:** Link fast rough checkers to exact sign-off with zero broken silicon escaping.
- **Grid-aware cooling control:** Pair **15-year (Planning estimate)** cooling sizing with load shifting to cut build spend **15%–20% (Planning estimate)**.
- **Independent watchdog gear:** Fixed runtime guards and formal checks make self-tuning safe for enterprise risk teams.

**Speaker notes:** Drafting candidate edits is becoming cheap. Enterprise budgets concentrate where vendors prove safety and correctness under live traffic.

---

## Why Must Every Live Rule Pass Five Disproof Tests Before Launch?

*Live authority is earned only after surviving cheat probes, sign-off audits, burst tests, precision gates, and fallback drills.*

1. **Unseen cheat probe (Lab 03):** Reject any grader that lets even one shortcut pass on fresh random inputs.
2. **Exact sign-off audit (Lab 02):** Track how often the fast rough checker passes weak drafts. Never ship without exact sign-off.
3. **Extreme burst test (Lab 04):** Send sudden load spikes and confirm **0** worst-case delay breaches with the fixed guard on.
4. **Review precision gate (Lab 05):** Stop automatic edits if human merge acceptance drops below **90% (Assumed)**.
5. **Two-second fallback drill (Lab 08):** Trigger a live fault and confirm automatic recovery inside **2 seconds (Assumed)** with **0** dropped requests.

- Companion pages: `index.html` · `whitepaper.html` · `learn.html` · `landscape-deck.html`.

**Speaker notes:** Run these five disproof tests before granting live authority to any AI-tuned rule. Any rule failing even one test stays offline.
