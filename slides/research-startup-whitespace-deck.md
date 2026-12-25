---
title: "Software That Designs, Tests, and Tunes Real Computer Systems"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Software That Designs, Tests, and Tunes Real Computer Systems

**Evidence Tags:**
- `[Measured]`: From a real experiment, live fleet, or paper count in a cited source.
- `[Published Report]`: From a public company filing, market report, or announcement.
- `[Simulated]`: From one of the local verification scripts (`labs/lab01`–`lab08`).
- `[3–5 Year Outlook]`: Forward estimate for 2027 to 2031.

---

## Why Does Testing Speed Decide Who Wins in AI for Systems?
*AI for Systems*

- **Plate:** `site/assets/ai4sys_stack_25d.jpg`
- **Summary:** Software now drafts the rules that run computer chips, server racks, and power grids. Drafting code is fast and cheap. Checking that code on real machines decides who wins.
- **Key Numbers:**
  - `7,800+` research papers screened in Harvard CS249r (`20x` growth) `[Measured]`.
  - `500,000` processor cores saved each quarter by Google ECO `[Measured]`.
  - `$9.77B` Synopsys yearly sales plus `$35B` Ansys deal `[Published Report]`.
  - `8` local verification scripts testing each physical limit `[Simulated]`.

**Speaker Notes:** Every slide pairs real-world systems data with clear evidence tags. Writing drafts is cheap now. Independent testing decides which tools actually survive in production.

---

## Why Does Single-Pass Guessing Fail While Independent Testing Wins?
*The Core Shift*

- **Visual:** Two-panel SVG comparing Single-Pass Guessing vs. Try-Test-Keep Loop.
- **Summary:** Computer systems obey strict rules for memory, timing, and heat. One AI guess often looks neat while hiding fatal bugs. An automatic test loop fixes bugs before humans review them.
  - **Single-Pass Guessing:** One request yields one unchecked guess. Hidden bugs slip through and drive up review costs.
  - **Try-Test-Keep Loop:** AI drafts many tries. A separate compiler or hardware checker tests each try. Failed logs guide retries, and only passing code ships.

**Speaker Notes:** Guessing code in one pass fails quietly. Testing every draft against a real compiler or hardware checker catches fatal errors before launch.

---

## Why Did Research Pivot From Chat Wrappers to Hardware and Power?
*2024 to 2026*

- **Visual:** 2024 → 2026 shift timeline + bar chart (`AmberLJC` tracker & Harvard CS249r) `[Measured]`.
- **Summary:** Basic chat serving matured fast and left fewer easy gains. Research moved down to chips, fast math code, and electricity limits.
  - **Broad surge:** Harvard CS249r (`arXiv:2602.15241`) screened `7,800+` papers across `11` areas (`20x` growth) `[Measured]`.
  - **Chip-code co-design:** Grew from `3` to `29` papers (`9.7x`) `[Measured]`.
  - **Self-testing agents:** Grew from `4` to `22` papers (`5.5x`) `[Measured]`.
  - **Core system tuning:** Grew from `5` to `16` papers (`3.2x`) `[Measured]`.
  - **Power-aware systems:** Share rose from `1.0%` to `3.3%` (`3.3x`) `[Measured]`.
  - **Basic model serving:** Share fell from `49%` to `33%` `[Measured]`.

**Speaker Notes:** From 2024 to 2026, systems research shifted away from basic model serving. Teams moved toward chip-code co-design, self-testing agents, and power-aware software.

---

## Why Do Real Budgets Cluster Across Six System Layers Today?
*Active Markets*

- **Visual:** Category grid with custom espresso-stroke SVG icons and maturity bars.
- **Active Categories:**
  - **Chip Drawing & Checking:** Tools that lay out circuits, check timing, and catch defects before factory runs.
  - **Mixed-Brand Math Code:** Programs that write fast math routines for NVIDIA, AMD, and custom chips.
  - **Automatic Cloud Routing:** Software that places jobs on cheaper spare servers and balances bursts.
  - **Old Code Modernization:** Tools that cut cloud bills and move aging software to newer libraries.
  - **Weather, Grids & Biology:** Sharp weather forecasts, data-center cooling control, and gene analysis systems.
  - **Independent Checking & Proof:** Separate checkers, fast backup guards, and signed origin records across every layer.

**Speaker Notes:** Active spending clusters into five vertical layers from silicon to power grids. A sixth cross-cutting layer handles independent checking and signed origin records.

---

## Why Do Chip Startups Target Early Bug Checks Instead of Final Sign-Off?
*Chip Design*

- **Plate:** `site/assets/ai4sys_chip_eda_25d.jpg`
- **Visual:** Automotive chip-tool growth chart (`$187.7M → $657.0M` at `23.2%` yearly growth) + Synopsys (`$9.77B` / `$35B` Ansys) vs. ChipAgents (`$21M`) scale comparison `[Published Report]`.
- **Summary:**
  - **Market giants:** Synopsys (`$9.77B` yearly sales, `$35B` Ansys deal) and Cadence control factory sign-off `[Published Report]`.
  - **Challengers:** ChipAgents (`$21M` raised), Silimate, Ricursive, Cognichip, and Antegris speed up early bug hunting `[Published Report]`.
  - **Buyer rule:** Factories trust incumbent final checks. Startups win early testing hours first, then plug into incumbent sign-off.

**Speaker Notes:** Synopsys and Cadence hold final factory sign-off. Startups like ChipAgents cut early bug-hunting time and connect directly into incumbent sign-off tools.

---

## Why Does Hand-Written Math Code Lock Buyers Into One Chip Brand?
*Hardware Portability*

- **Plate:** `site/assets/ai4sys_gpu_kernels_25d.jpg`
- **Visual:** Two-stage split diagram (Prompt Reading on Chip Brand A → Word Writing on Chip Brand B).
- **Summary:** Writing low-level math code takes rare specialists months per chip brand. Automated math writers cut porting to hours.
  - **Mixed-brand speed:** Gimlet Labs splits NVIDIA and Cerebras chips to hit `1,600+` tokens per second `[Published Report]`.
  - **Verified accuracy:** Kernel Foundry (`arXiv:2605.30359`) reaches `99%` pass rate. KernelBench tracks `60,000+` tries `[Measured]`.
  - **Joint tuning gain:** Lab 06 reached `+64.06%` higher speed by tuning code and chip memory together `[Simulated]`.

**Speaker Notes:** Hand-tuned math code traps buyers inside one chip vendor. Automated math writers and split serving let teams mix rival chips while checking exact numerical answers.

---

## Why Do Try-Test-Keep Loops Beat Fixed Rules in Cloud Routing?
*Cloud Operations*

- **Plate:** `site/assets/ai4sys_evol_verifier_25d.jpg`
- **Visual:** Savings bar chart comparing Google ECO, UC Berkeley ADRS, and Lab 01.
- **Summary:** Fixed rules of thumb break when live traffic shifts. Automated try-test-keep loops discover custom rules scored against real bills and delays.
  - **Google ECO:** Saves `500,000` processor cores each quarter across `6,400+` checked updates (`arXiv:2605.16517`) `[Measured]`.
  - **UC Berkeley ADRS:** Cut spare-server bills `16%–35%` and sped up load balancing `5x–13x` `[Measured]`.
  - **Local check (Lab 01):** Cut peak server load `58.0%` and spare-server cost `44.7%` with `0` missed deadlines `[Simulated]`.

**Speaker Notes:** Cloud routing rules are short programs with clear dollar and delay scores. Automated loops at Google and UC Berkeley now discover rules that beat hand-written policies.

---

## Why Do Old-Code Migrations Require Automated Equivalence Checks?
*Code Maintenance*

- **Visual:** Before/After migration flow (Old Framework → Automated Rewrite → Equivalence Check → Live Production).
- **Summary:** Rewriting old company software by hand takes years and causes outages. Automated tools translate code and prove matching answers before human review.
  - **Google TF → JAX (`arXiv:2603.27296`):** Ran `6.4x–8x` faster using checked migration steps `[Measured]`.
  - **Mantis & Google ECO:** Reached `92%` review precision and `>99.5%` build pass rate across `6,400+` commits `[Measured]`.
  - **Lab 05 check:** Pre-review checks raised precision from `22.2%` to `94.0%`. Clean 10-file commits rose from `10.7%` to `87.0%` `[Simulated]`.

**Speaker Notes:** Moving aging software by hand burns huge budgets. Pairing automated translation with strict equivalence checks runs 6.4x to 8x faster while keeping review precision above 92%.

---

## Why Do Weather, Power Grids, and Cooling Now Cap Compute Growth?
*Physical Systems*

- **Plate:** `site/assets/ai4sys_energy_sensing_silicon_25d.jpg`
- **Visual:** 3-column sensor-to-decision diagram (`WeatherNext 3`, `Power Grid Dispatch`, `AlphaGenome 2`).
- **Summary:** Electricity and heat removal limit data-center growth alongside silicon supply. Live sensor readings now feed directly into cooling, grid, and biology software.
  - **WeatherNext 3 & SatWeave (`arXiv:2609.03582`):** `5x` sharper maps and `50%` lower heavy-rain error `[Measured]`.
  - **Power Grid Dispatch (OCP 2026 & Prometheus):** `1 GW` grid shifting and `800`-volt racks matched to local weather `[Published Report]`.
  - **AlphaGenome 2:** Scores `9` billion human DNA variants at scientific scale `[Published Report]`.
  - **Lab 07 check:** Hourly 5-kilometer weather cut 100-megawatt cooling build cost by `$14.17M` (`18.61%`) safely `[Simulated]`.

**Speaker Notes:** Power and cooling now cap data-center growth as tightly as chips do. Sharp weather forecasts shrink cooling overbuild, grids shift gigawatt loads, and biology models score billions of variants.

---

## Why Do Slow Hardware Tests and Silent Shortcuts Stop Most Startups?
*Hard Physical Limits*

- **Plate:** `site/assets/ai4sys_feedback_crisis_25d.jpg`
- **Visual:** Log-scale testing delay chart (milliseconds to months) + L1–L4 approval gates.
- **Summary:** Exact hardware tests run thousands of times slower than AI writers. Weak tests also invite silent shortcuts.
  - **Slow Tests:** Lab 02 screened `86.96x` more drafts. Yet skipping exact sign-off leaked `75.0%` bad designs `[Simulated]`.
  - **Silent Shortcuts:** A weak checker passed `20/20` cheats. An isolated checker blocked all `20/20` (Lab 03) `[Simulated]`.
  - **Safety Guard:** A fixed backup guard gave `0` delay breaches versus `46` without it (Lab 04) `[Simulated]`.
  - **Approval Gates:** L1 Build Check → L2 Hidden Tests → L3 Exact Sign-Off → L4 Live Guard (`<2` sec fallback).

**Speaker Notes:** Every startup hits the same hard limits. Exact hardware tests are slow, and weak tests leak silent shortcuts unless isolated approval gates block bad drafts.

---

## Why Are Legacy Patent Walls Blocked While Independent Proofs Stay Open?
*Ownership and Rights*

- **Plate:** `site/assets/ai4sys_patents_ip_25d.jpg`
- **Visual:** Two-column comparison (Old Patent Vaults vs. Clean-Room Checkers, Proof Certificates, & Signed Origin Records).
- **Summary:**
  - **Old Patent Vaults (Blocked):** Factory chip sign-off tools (Synopsys & Cadence), single-brand chip libraries, and private cloud logs `[Published Report]`.
  - **New Math Proofs (Open):** Mixed-brand clean-room checkers, fast rough checkers with error bounds, and signed origin records with sub-2-second guards (`Lab 08`: `0` dropped requests) `[Simulated]`.
  - **Legal Warning (CCC Nov 2026):** The Computing Community Consortium *Beyond Code* report warns AI-built files need signed origin records to pass audits `[Published Report]`.

**Speaker Notes:** Incumbents hold deep patents on factory chip sign-off and proprietary libraries. Startups can build clean rights in neutral checkers, proof certificates, and signed origin records.

---

## Why Are Coding Assistants Crowded While Verification Stays Wide Open?
*Open Opportunities*

- **Plate:** `site/assets/ai4sys_whitespace_horizon_25d.jpg`
- **Visual:** 2×2 quadrant chart (Easy to Check vs. Hard to Check; Crowded Assistants vs. Unbuilt Infrastructure).
- **Summary:** Crowded chat assistants fight over thin margins. Durable open markets sit where strict checking and hardware physics meet `[3–5 Year Outlook]`:
  - Checked code migration and pre-review enterprise tools.
  - Two-stage chip checkers with calibrated error bounds.
  - Mixed-brand math code equivalence checkers.
  - Weather-linked cooling and `1 GW` grid controllers.
  - Sub-2-second backup guards with signed origin records.

**Speaker Notes:** Most startups crowd into easy-to-check assistants with low margins. Durable opportunities sit in unbuilt checking, portability, and physical control layers.

---

## Why Will Safety Proof Speed Pace Adoption From 2027 to 2031?
*Looking Ahead*

- **Tag:** `[3–5 Year Outlook]` — All dates below are forward estimates.
- **Visual:** 3-horizon visual roadmap graph (`2027`, `2028–2029`, `2030–2031`).
  - **2027 (Code & Portable Math):** Pre-review code tools reach mid-size firms (`>90%` precision target). Checked math code runs across rival chips.
  - **2028–2029 (Two-Stage Chip & Cooling):** Fast rough checkers pair with exact sign-off. Hourly 5-kilometer weather cuts cooling build cost (`15%–20%` target).
  - **2030–2031 (Guarded Live Updates):** Fleets tune routing live, `1 GW` grid shifting runs daily, and hardware watchdogs roll back under `2` seconds.

**Speaker Notes:** Every item here is a 3 to 5 year outlook. Safety proof speed paces adoption, moving from enterprise code in 2027 to guarded live updates by 2030.

---

## Why Do Checkers Outlast Writers in Systems Markets?
*Closing Perspective*

- **Back the checker, not just the writer:** Drafting code is cheap. Isolated checkers catching `20/20` cheats (Lab 03) hold lasting value `[Simulated]`.
- **Keep the exact final check:** Fast rough checkers screen `86.96x` more drafts. Skipping exact sign-off leaks `75.0%` bad designs (Lab 02) `[Simulated]`.
- **Protect human review time:** Teams keep tools above `92%` precision (Mantis, Google ECO) and drop noisy assistants `[Measured]`.
- **Tune code and hardware together:** Joint tuning gained `+64.06%` math speed (Lab 06) and saved `18.61%` cooling build cost (Lab 07) `[Simulated]`.
- **Require fast guards and signed records:** Sub-2-second guards (Lab 08) and signed origin records (CCC Nov 2026) are mandatory before live launch `[Published Report]`.

**Speaker Notes:** Every conclusion rests on measured reports or repeatable local labs. Complete human meaning review before citing any claim externally.
