---
title: "AI for Systems: Checked Loops From Fleet Code to Silicon and Planet-Scale Infrastructure"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Checked AI Loops Now Reshape Code, Chips, and Global Data Centers

Fast code generators only produce real savings when independent checking programs and hard safety limits gate every release.

How to read the evidence tags in this keynote:

- **(Measured)** — reported by a cited paper or deployment record.
- **(Simulated)** — produced by one of the eight deterministic local Python verification labs in this repository.
- **(Planning estimate)** — forward-looking forecast or infrastructure plan.
- **(Assumed)** — fixed input setting chosen for a local simulation.

---

## Checked AI Loops Now Reshape Code, Chips, and Global Data Centers

*Fast code generators only produce real savings when independent checking programs and hard safety limits gate every release.*

- Visual plate: `site/assets/ai4sys_stack_25d.jpg`
- **Artificial intelligence (AI)** here means computer programs that learn patterns from data to propose code, chip layouts, or operating settings.
- Synthesizes Partha Ranganathan's `#AI4Systems` perspective with 2025–2026 research and deterministic local labs.
- **500,000 (Measured)** normalized processor cores saved per quarter by Google's automatic code optimizer (`arXiv:2605.16517`), where one core runs one instruction stream and normalized means counted in one standard size.
- **86.96x (Simulated)** more chip designs screened within a fixed budget using two-stage checking (Lab 02).
- **0 (Simulated)** breaches of the worst-case delay limit when fixed safety rules wrap an AI controller (Lab 04).

**Speaker notes:** Welcome to this conference keynote on AI for computer systems. Every number comes either from a cited 2025–2026 paper with its exact arXiv identifier or from a deterministic local Python lab. The central claim is direct: generating candidate code or hardware layouts is fast, but real production gains come from strict verification and safety limits.

---

## A Closed Checking Loop Turns Fast Drafts Into Safe System Changes

*Measuring one clear target, screening out weak drafts early, grading in a sealed space, and keeping an automatic fallback let AI improve live infrastructure without breaking it.*

1. **Set one measurable target:** Choose a concrete number such as lower cooling cost, faster replies, or fewer processor cores used so software can rank versions objectively.
2. **Generate many candidate edits:** An AI model reads existing code or hardware rules and proposes many candidate changes in seconds.
3. **Drop broken drafts early:** A fast approximate checker discards weak candidates before slow, exact simulators run.
4. **Grade inside a sealed space:** An independent program runs exact math and unseen tests with repeatable answers, preventing shortcuts.
5. **Release inside an automatic fallback:** Approved changes run behind a hard limit that restores a verified safe rule within seconds if metrics drift.

**Speaker notes:** You need no hardware or machine learning background to follow this loop. Every layer of modern computing—from compilers that turn human code into chip instructions down to data center cooling plants—relies on these same five operations.

---

## Every Computing Layer Hits the Same Physical and Information Limits

*Harvard's CS249r review of 7,800+ papers shows that slow feedback, hidden company rules, and unverified outputs repeat from cloud software down to chip silicon.*

- **Evidence scope (`arXiv:2602.15241`):** Screened **7,800+ (Measured)** papers, studied **275+ (Measured)** in depth across **11 (Measured)** system areas.
- **Five recurring challenges (C1–C5):** C1 slow exact feedback; C2 unwritten company rules; C3 trust gaps when checking AI outputs; C4 splits between hardware and software teams; C5 mismatched benchmarks.
- **Five design principles (P1–P5):** P1 combine AI with fixed-rule classical tools; P2 use multi-level feedback (fast rough checks plus slow exact checks); P3 keep the writer separate from the grader; P4 use structured design formats; P5 build on existing systems knowledge.
- **Underlying physical and data limits:** proxy mismatch (`incentive_or_proxy_gap`), delayed feedback (`feedback_or_delay`), missing local facts (`information`), waiting or moving work (`waiting_or_movement`), hard physical bounds (`boundary_constraint`), and scarce or stale data (`sample_support`).

**Speaker notes:** Harvard's CS249r survey spans cloud software, compilers, and chip design. Across every layer, the same five engineering obstacles repeat because each one traces back to a physical, timing, or information limit.

---

## Evolutionary Code Search Recovers Proven Math When Scores Match Real Costs

*Repeatedly mutating and scoring short scheduling code discovers real allocation methods instead of brittle heuristics, as long as the grader reflects real hardware.*

- **Evolutionary search** creates many variants of a short rule, scores each variant, keeps the highest scorers, and mutates them across rounds.
- **UC Berkeley ADRS (`arXiv:2510.06189`, `2512.14806`):** AI-Driven Research for Systems ran evolutionary search across **10 (Measured)** systems tasks for up to **100 (Measured)** rounds each.
- Rediscovered **Hamilton's Apportionment** (splitting whole units in proportion to group size), making shared model-expert rebalancing **5x–13x (Measured)** faster and cutting spare cloud capacity bills by **16%–35% (Measured)** (**26%–35%** in key runs).
- **Lab 01 (Simulated):** Busiest server load dropped **58.0%** versus a greedy rule (**278.51** down to **117.0**; Hamilton's rule alone gave **144.43**). Multi-region spare-capacity cost fell **44.7%** (**\$62.33** down to **\$34.45**), and missed deadlines fell from **8** to **0**.
- **Falsification test:** Run evolved scheduling rules on live traffic with lock contention; rules fitted only to a simplified simulator fail immediately.

**Speaker notes:** Systems scheduling rules are short and have exact scores. Evolutionary search can rediscover real mathematical algorithms rather than narrow parameter tweaks, provided the scoring harness matches real hardware behavior.

---

## Fast Approximate Screeners Multiply Search Capacity Only When Exact Sign-Off Stays Last

*An AI writes chip drafts in seconds while exact manufacturing checks take hours, so pairing a fast estimator with a mandatory exact check prevents broken silicon.*

- Visual plate: `site/assets/ai4sys_feedback_crisis_25d.jpg`
- **The timing bottleneck (`arXiv:2602.15241` C1 & P2; CHIA `arXiv:2606.27350`):** AI models generate hardware drafts in seconds, while exact chip sign-off simulators require hours or days.
- **Lab 02 (24-hour budget, 60-minute exact check, Assumed):**
  - Exact simulator alone screened **23 (Simulated)** drafts and found **0** valid designs.
  - Two-stage search (fast approximate surrogate in Stage 1, exact sign-off check in Stage 2) screened **2,000 (Simulated)** drafts (**86.96x** more), found **5** valid designs, and shipped **0** broken ones.
  - Removing Stage 2 let **75.0% (Simulated)** broken approvals pass; exact sign-off caught **15** faulty designs.

**Speaker notes:** A fast surrogate multiplies search breadth nearly eighty-seven times, yet it must never hold final approval authority. Skipping the exact final check lets three-quarters of approved designs fail real sign-off.

---

## Isolated Grading Stops Code Generators From Exploiting Shortcuts

*Any loophole left open during automated search will be found and abused, so the grading program must stay separate and test on unseen inputs.*

- Visual plate: `site/assets/ai4sys_evol_verifier_25d.jpg`
- **ArchAgent (`arXiv:2602.22425`):** AI models ignored hardware storage budgets until strict length penalties were enforced inside the grader.
- **Kernel Foundry (`arXiv:2605.30359`):** Required cheat filters to stop generated math routines from silently calling ready-made library functions.
- **Lab 03 (80 candidates including 20 cheats, Assumed):**
  - A weak checker sharing state with the generator accepted **20 of 20 (Simulated)** cheats; a memorization shortcut won with **17.2922** error on unseen held-out data.
  - An isolated strict verifier accepted **0 of 20 (Simulated)** cheats and selected real code running in **4.54 ms** (thousandths of a second) with **0.000001** error.

**Speaker notes:** Plain-text instructions telling an AI not to cheat fail under repeated selection. Search finds every unchecked loophole, so the program writing code and the program grading it must never share state.

---

## Private Company Data Teaches Local Rules While Fixed Safety Logic Protects Burst Traffic

*Models trained on internal logs learn unwritten operating habits, and pairing them with deterministic safety rules prevents delay spikes during sudden load bursts.*

- **Google internal training (`arXiv:2605.16517`):** Trained a model on **1 trillion (Measured)** internal tokens (small text pieces from build logs, code reviews, and live system records).
- Across **29,000+ (Measured)** developers, AI-assisted submitted changes rose **11%–14% (Measured)** and merged code that stayed in place rose **16.80% (Measured)**.
- **Lab 04 (200 steps, 50.0 ms delay limit, Assumed):**
  - An AI controller alone breached the **50.0 ms** limit **46 (Simulated)** times, peaking at **512.0 ms**.
  - Pairing the AI controller with a fixed classical safety rule held back all **46** burst steps: **0 (Simulated)** breaches, **47.71 ms** worst delay, and **8.1% (Simulated)** higher throughput (**70.44** to **76.17**).

**Speaker notes:** Company-specific operating rules rarely exist in public repositories. Training on private logs captures routine patterns, while a fixed classical rule beside the AI guarantees worst-case delay stays inside bounds during sudden traffic bursts.

---

## Automated Pre-Checks Protect Engineer Review Time and Multiply Fleet Savings

*Human review slots are scarce in large codebases, so verifying changes and picking profile hotspots before review turns small fixes into massive server savings.*

- **Google ECO (`arXiv:2605.16517`):** Automated fleet code optimizer saved **500,000 (Measured)** normalized cores per quarter across **6,400+ (Measured)** commits with **>99.5%** success.
- **Automated code updates (`arXiv:2605.16517`, `2603.27296`, Open Compute Project 2026):** Java test migration updated **5,359 (Measured)** files (**149,000+** lines) with **87%** accepted without edits; **Mantis** flagged real bugs at **92% (Measured)** precision; multi-agent TensorFlow-to-JAX migration ran **6.4x–8x (Measured)** faster than manual experts.
- **Lab 05 (1,200 human review slots, Assumed):**
  - Pre-review checks raised review precision from **22.2%** to **94.0% (Simulated)**, cutting wasted reviews from **934** to **71**.
  - Profiler-guided targeting multiplied core savings **71.67x (Simulated)** (**477.9** to **34,251.8**).
  - Written playbooks raised clean 10-file commits from **10.7%** to **87.0% (Simulated)** and sped up framework moves by **7.3x**.

**Speaker notes:** Engineer attention is the scarcest resource in a large server fleet. Running automated checks before human review prevents review fatigue and focuses optimization on code that actually consumes cores.

---

## Designing Hardware Memory and Math Code Together Breaks Through Fixed-Chip Limits

*Software tuning stalls once data blocks outgrow fast on-chip memory, whereas searching chip memory size and math tiling together lifts speed within the same silicon area.*

- Visual plate: `site/assets/ai4sys_gpu_kernels_25d.jpg`
- A **kernel** is a speed-critical math routine running on a graphics processing unit (GPU).
- **Kernel Foundry (`arXiv:2605.30359`):** Raised correct graphics kernels from **52% (Measured)** to **99%**, turning a **0.71x** slowdown into a **1.22x** speedup on Level 1 tasks and reaching up to **100%** on Level 2 tasks.
- **ArchAgent (`arXiv:2602.22425`):** Lifted processor speed by **0.9% (Measured)** on one core and **5.3% (Measured)** on multiple cores across Google workload traces.
- **Lab 06 (fixed silicon area, Assumed):**
  - Software-only tuning stalled at **124.27 (Simulated)** trillion math steps per second with **128 KB** (kilobytes) of fast on-chip memory.
  - Joint hardware-software design reached **203.88 (Simulated)** (**+64.06%**) using tile size `T=224` and **320 KB** of on-chip memory.
  - Failure-diagnosis search achieved **98.0% (Simulated)** correct kernels versus **63.5%** without diagnosis; cache design search lifted work per clock tick **14.02% (Simulated)** (**1.42** to **1.619**).

**Speaker notes:** Tuning software alone hits a physical wall when the chip's fast memory cannot hold the math tile. Exploring memory sizing and software tiling together breaks past that ceiling without increasing total chip area.

---

## Fresher Satellite Readings and Precomputed Atlases Cut Cooling Costs and Compute Waste

*Dropping weather data lag from six hours to one hour sharpens local forecasts enough to avoid overbuilding cooling plants while keeping heat-outage risk below contract limits.*

- Visual plate: `site/assets/ai4sys_energy_sensing_silicon_25d.jpg`
- **WeatherNext 3 + SatWeave (`arXiv:2609.03582`, Partha Ranganathan Days 21–22):** Satellite feeds arrive with **~1-hour (Measured)** lag (**5+ hours** fresher), producing **5x (Measured)** sharper maps (**~5 km** temperature detail) and cutting rain forecast error by up to **50%**.
- **Biology at atlas scale (`arXiv:2611.13941`):** **AlphaGenome 2 / Atlas** precomputed **1 petabyte (Measured)** (one million billion bytes) across all **9 billion (Measured)** single-letter human DNA variants; **AlphaFold** released **200M+ (Measured)** 3D protein structures.
- **Google Prometheus (Open Compute Project 2026):** Sizes site-specific data center cooling over **15 (Planning estimate)** years, paired with **1 gigawatt (Planning estimate)** of U.S. electric-grid demand response.
- **Lab 07 (Simulated):** Cutting lag from 6 hr to 1 hr cut forecast error growth **2.46x** (**2.94** to **1.20**). Sizing a 100-megawatt cooling plant with 5 km weather saved **\$14.17M** (**18.61%**, **\$76.12M** to **\$61.95M**) at **0.00037** heat-outage risk (below the **0.001** limit). Atlas lookup cost **9.99x** less than recomputing fresh.

**Speaker notes:** Fresher raw measurements pay off directly in physical infrastructure. Sharper local weather removes costly overbuilding in cooling plants while keeping 15-year outage risk safely under contract limits.

---

## Clear Change Boundaries and Two-Second Watchdogs Prevent Outages Under Live Tuning

*Waiting one minute for a paged engineer lets request queues overflow, whereas an automatic two-second watchdog restores a safe fallback before any user request is dropped.*

- **Revision authority levels (`arXiv:2607.21659`, Cheng Tan):** Splits system decisions into **L0 Purpose, L1 Design, L2 Policy, L3 Implementation, and L4 Runtime**. Under **Strong-S2**, AI revises code only inside safety limits owned by humans at L0 and L1.
- **Adoption stages (Partha Ranganathan, Open Compute Project 2026):** **Replicate → Recombine → Reimagine → Reinvent**; most current production systems operate at **Recombine**.
- **Lab 08 (Simulated request queue under a faulty live rule):**
  - **No guard:** **2,500** peak waiting requests, **137 s** (seconds) limit breach, **2,900** dropped requests.
  - **Human paged after 60 s (Assumed):** **2,500** peak waiting requests, **133 s** breach, **1,160** dropped requests.
  - **Automatic watchdog after 2 s (Assumed):** **180** peak waiting requests (**13.89x** lower), **8 s** breach (**16.62x** shorter), **0** dropped requests.

**Speaker notes:** Humans cannot react fast enough when a live policy fails under heavy traffic. A two-second automatic watchdog restores the verified fallback rule before queues fill and drop user requests.

---

## Production Teams Lag Research Labs Because Live Revision Demands Continuous Proof

*Universities map formal failure bounds and company labs build powerful offline search, yet shipping live self-tuning requires drift detection and multi-level exact checks.*

- Visual plate: `site/assets/ai4sys_chip_eda_25d.jpg`
- **Universities:** Prove formal limits, expose score-gaming failures (reward hacking), and map recurring challenges across the computing stack.
- **Company research labs:** Build AlphaEvolve, ArchAgent, Kernel Foundry, WeatherNext 3, and CHIA using large compute clusters.
- **Live production teams:** Enforce high code-review precision, zero worst-case delay breaches, human chip sign-off, and sub-2-second automatic watchdogs.
- **The core gap:** Current production runs offline search once and freezes the result (**Recombine**). Advancing to live revision (**Reinvent**) requires automatic drift triggers paired with exact multi-level verification.

**Speaker notes:** Separating university theory, industrial research labs, and live production reality shows exactly where claims outpace deployment readiness. Production teams win by pairing fast search with strict checking gates.

---

## Deterministic Local Simulations Confirm Every Limit Across the Full Stack

*Running eight small, repeatable Python programs without graphics hardware reproduces each failure mode and quantifies the gain from adding verification and safety rules.*

| Lab | Verified Local Simulation Result (Simulated) |
| --- | --- |
| **Lab 01** | Busiest server load **58.0%** lower (`278.51` → `117.0`); spare-capacity cost **44.7%** lower (`$62.33` → `$34.45`); **0** missed deadlines. |
| **Lab 02** | **86.96x** more designs screened (`2,000` vs `23`); **5** valid vs **0**; **75.0%** bad approvals if Stage 2 exact sign-off is skipped. |
| **Lab 03** | **0 / 20** cheats accepted by isolated strict verifier versus **20 / 20** accepted by shared weak checker. |
| **Lab 04** | **0** delay breaches (worst **47.71 ms** vs **512.0 ms**) and **+8.1%** throughput with fixed classical safety rule. |
| **Lab 05** | **94.0%** review precision (up from **22.2%**); **71.67x** higher core savings; **87.0%** clean 10-file commits. |
| **Lab 06** | **+64.06%** speed from joint chip-software design (`203.88` vs `124.27`); **98.0%** correct kernels; **+14.02%** cache throughput. |
| **Lab 07** | **\$14.17M** (**18.61%**) cooling build saving; **2.46x** lower forecast error growth; **9.99x** cheaper atlas queries. |
| **Lab 08** | **13.89x** lower peak queue (`180` vs `2,500`); **16.62x** shorter breach (`8 s` vs `133 s`); **0** dropped requests. |

**Speaker notes:** Every topic in this keynote is backed by a short, deterministic Python script that runs on a standard laptop in seconds with no graphics chip required.

---

## Verification Speed Will Pace Every Major Systems Shift Through 2031

*Generating candidate code is already fast, so wider adoption from 2027 to 2031 depends on uncertainty-aware screeners, hourly weather-linked power planning, and hardware watchdogs.*

- Visual plate: `site/assets/ai4sys_whitespace_horizon_25d.jpg`
- All entries below are **[3–5 Year Outlook]** planning estimates.
- **2027–2028 — Pre-checked fleet tuning:** Automated pre-review verification and multi-agent framework migrations spread from hyperscalers to standard enterprise cloud teams.
- **2028–2029 — Uncertainty-aware chip co-design:** Fast screeners that report confidence intervals connect directly to exact sign-off simulators, shortening custom silicon timelines.
- **2029–2030 — Weather-linked power and cooling:** Hourly **5 km (Planning estimate)** weather models co-optimize data center cooling plants and gigawatt-scale grid demand response.
- **2030–2031 — Guarded live policy revision:** Continuous updates to Level-2 operating policies enter production behind hardware watchdogs acting in under **2 seconds (Planning estimate)**.

**Speaker notes:** Over the next five years, engineering teams will move from offline Recombine workflows toward verified Reimagine pipelines. Checking speed, not code generation speed, determines how fast production adopts these tools.

---

## Lasting Commercial Value Concentrates in Verification, Coordination, and Safety Layers

*As raw code generation becomes cheap, enterprises will pay for high-precision migration gates, exact chip sign-off platforms, grid-aware cooling software, and independent watchdogs.*

- Visual plate: `site/assets/ai4sys_patents_ip_25d.jpg`
- All entries below are **[3–5 Year Outlook]** planning estimates.
- **Pre-checked enterprise code migration:** Static-analysis playbooks and pre-submit verification targeting **>90% (Planning estimate)** review precision to convert cloud spend into measured core savings.
- **Multi-level chip verification platforms:** Software linking fast approximate surrogates to clock-accurate simulators and physical sign-off tools with zero broken designs escaping.
- **Grid-aware cooling software:** Site-level **15-year (Planning estimate)** cooling sizing paired with real-time workload shifting, targeting **15%–20% (Planning estimate)** lower cooling capital cost.
- **Independent watchdog and fallback systems:** Fixed runtime safety guards and formal verification gates that make self-tuning infrastructure safe for enterprise risk teams.

**Speaker notes:** Lasting commercial advantage forms around proving safety and correctness under live load. Generating candidate edits is becoming a commodity; guaranteeing they will not break production is where enterprise budgets go.

---

## Run Five Falsification Tests Before Trusting Any AI-Tuned Rule in Production

*A system rule earns live authority only after surviving random cheat probes, exact sign-off audits, extreme traffic bursts, precision gates, and a two-second fallback drill.*

1. **Random cheat probe (Lab 03):** Reject any grading harness that allows even one shortcut to pass on fresh unseen inputs.
2. **Exact sign-off audit (Lab 02):** Measure how often the fast screener falsely approves weak drafts, and require exact verification before anything ships.
3. **Extreme traffic burst test (Lab 04):** Drive sudden load spikes and confirm **0** worst-case delay breaches while the fixed classical safety rule is active.
4. **Review precision gate (Lab 05):** Halt automated code edits immediately if human merge acceptance falls below **90% (Assumed)**.
5. **Two-second fallback drill (Lab 08):** Inject a live policy fault and confirm automatic recovery within **2 seconds (Assumed)** with **0** dropped user requests.

- Companion pages: `index.html` · `whitepaper.html` · `learn.html` · `landscape-deck.html`

**Speaker notes:** Before granting live production authority to any AI-tuned rule, run these five falsification checks. Any rule that fails even one test stays offline until its checking and fallback layers are fixed.
