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

## Software That Designs, Tests, and Tunes Real Computer Systems
*AI for Systems*

- **Plate:** `site/assets/ai4sys_stack_25d.jpg`
- **Summary:** Software programs now write and test the rules that run computer chips, server racks, and power grids. Writing code is now fast and cheap. Checking that code on real machines decides who wins.
- **Key Numbers:**
  - `7,800+` research papers screened in Harvard CS249r (`20x` growth) `[Measured]`.
  - `500,000` processor cores saved each quarter by Google ECO `[Measured]`.
  - `$9.77B` Synopsys yearly sales plus `$35B` Ansys deal `[Published Report]`.
  - `8` local verification scripts testing each physical limit `[Simulated]`.

**Speaker Notes:** Every slide pairs real-world systems data with explicit evidence tags—Measured, Published Report, Simulated, or 3–5 Year Outlook—so claims stay verifiable.

---

## Why Guessing Fails and Independent Testing Wins
*The Core Shift*

- **Visual:** Two-panel SVG comparing Single-Pass Guessing vs. Try-Test-Keep Loop.
- **Summary:** Computer systems follow strict rules for memory, timing, and power. A single-pass AI guess often looks neat while hiding fatal errors. Pairing the writer with an automatic test loop fixes errors before any human reviews them.
  - **Single-Pass Guessing:** One request produces one AI guess with no machine check, leading to hidden bugs and high review cost.
  - **Try-Test-Keep Loop:** The AI drafts many tries, a separate compiler or hardware test checks each try, failed error logs feed back for retries, and only passing code ships.

**Speaker Notes:** Guessing code in one pass fails silently. Running every guess against a real compiler or hardware checker catches mistakes before launch.

---

## Research Moved From Writing Snippets to Verifying Full Systems
*2024 to 2026*

- **Visual:** 2024 → 2026 shift timeline + bar chart (`AmberLJC` tracker & Harvard CS249r) `[Measured]`.
- **Summary:** Teams stopped crowding around basic chat wrappers. Research moved deeper into chips, fast math code, and electricity limits.
  - **Broad surge:** Harvard CS249r (`arXiv:2602.15241`) screened `7,800+` papers across `11` areas (`20x` growth) `[Measured]`.
  - **Chip-code co-design:** Grew from `3` to `29` papers (`9.7x`) `[Measured]`.
  - **Self-testing agents:** Grew from `4` to `22` papers (`5.5x`) `[Measured]`.
  - **Core system tuning:** Grew from `5` to `16` papers (`3.2x`) `[Measured]`.
  - **Power-aware systems:** Share rose from `1.0%` to `3.3%` (`3.3x`) `[Measured]`.
  - **Basic model serving:** Share cooled from `49%` to `33%` `[Measured]`.

**Speaker Notes:** Between 2024 and 2026, research attention moved away from basic model serving toward chip-code co-design, self-testing system agents, and power-aware software. Harvard CS249r screened over 7,800 papers across 11 areas.

---

## Where Companies Are Spending Money Today
*Active Markets*

- **Visual:** Category grid with custom espresso-stroke SVG icons and maturity bars.
- **Active Categories:**
  - **Chip Drawing & Checking:** Tools that lay out circuits, check timing, and catch design defects before factory runs.
  - **Cross-Brand Math Code:** Programs that write fast math routines for NVIDIA, AMD, and custom chips automatically.
  - **Automatic Cloud Routing:** Software that places jobs on cheaper spare servers and balances heavy traffic.
  - **Old Code Modernization:** Tools that cut cloud bills and move aging company code to newer software systems.
  - **Weather, Grids & Biology:** High-detail weather forecasts, data-center cooling control, and gene analysis systems.
  - **Independent Checking & Proof (Cross-Cutting):** Separate test checkers, fast backup guards, and signed ownership logs for every layer.

**Speaker Notes:** Active companies cluster into distinct vertical layers from silicon chips to power grids, plus a cross-cutting layer for independent checking and proof records.

---

## Drawing and Checking Computer Chips Faster
*Chip Design*

- **Plate:** `site/assets/ai4sys_chip_eda_25d.jpg`
- **Visual:** Automotive chip-tool growth chart (`$187.7M → $657.0M` at `23.2%` yearly growth) + Synopsys (`$9.77B` / `$35B` Ansys) vs. ChipAgents (`$21M`) scale comparison `[Published Report]`.
- **Summary:**
  - **Market giants:** Synopsys (`$9.77B` yearly sales, `$35B` Ansys deal) and Cadence control final chip sign-off `[Published Report]`.
  - **Challengers:** ChipAgents (`$21M` raised), Silimate, Ricursive, Cognichip, and Antegris speed up circuit bug checks `[Published Report]`.
  - **Buyer rule:** Factories trust incumbent final checks, so startups win early testing hours first.

**Speaker Notes:** Chip design software is dominated by Synopsys and Cadence, who control final factory sign-off. Startups like ChipAgents focus on faster early checking and bug hunting, then connect into incumbent sign-off tools.

---

## Writing Fast Chip Math That Runs Across Rival Hardware
*Hardware Portability*

- **Plate:** `site/assets/ai4sys_gpu_kernels_25d.jpg`
- **Visual:** Two-stage split diagram (Prompt Reading on Chip Brand A → Word Writing on Chip Brand B).
- **Summary:**
  - **Mixed-chip speed:** Gimlet Labs pairs NVIDIA and Cerebras chips at `1,600+` word-pieces per second `[Published Report]`.
  - **Verified accuracy:** Kernel Foundry (`arXiv:2605.30359`) reaches `99%` pass rate; KernelBench tracks `60,000+` tries `[Measured]`.
  - **Joint tuning gain:** Lab 06 reached `+64.06%` higher speed when tuning code and chip memory together `[Simulated]`.

**Speaker Notes:** Writing low-level math code by hand locks companies to one chip vendor. Automated math-code writers and two-stage serving splits let teams mix NVIDIA, AMD, and specialized chips while verifying exact numerical answers.

---

## Routing Cloud Work Automatically as Traffic Shifts
*Cloud Operations*

- **Plate:** `site/assets/ai4sys_evol_verifier_25d.jpg`
- **Visual:** Savings bar chart comparing Google ECO, UC Berkeley ADRS, and Lab 01.
- **Summary:**
  - **Google ECO:** Saves `500,000` processor cores every quarter across `6,400+` checked updates (`arXiv:2605.16517`) `[Measured]`.
  - **UC Berkeley ADRS:** Automated search cut spare-server cloud bills `16%–35%` and sped up load balancing `5x–13x` `[Measured]`.
  - **Local check (Lab 01):** Automated rules cut peak server load `58.0%` and spare-server cost `44.7%` with `0` missed deadlines `[Simulated]`.

**Speaker Notes:** Cloud routing rules are short programs with clear scores like server bill and response delay. Automated search loops at Google and UC Berkeley now discover routing rules that beat hand-written policies.

---

## Moving Old Company Software Without Breaking It
*Code Maintenance*

- **Visual:** Before/After migration flow (Old Framework → Automated Rewrite → Equivalence Check → Live Production).
- **Summary:** Rewriting old company software by hand takes years and causes outages. Automated tools now translate old code and prove the new version matches the old answers before engineers approve it.
  - **Google TF → JAX (`arXiv:2603.27296`):** Ran `6.4x–8x` faster using checked migration steps `[Measured]`.
  - **Mantis & Google ECO:** Reached `92%` review precision and `>99.5%` build pass rate across `6,400+` commits `[Measured]`.
  - **Lab 05 check:** Pre-review checks lifted review precision from `22.2%` to `94.0%` and multi-file clean rates from `10.7%` to `87.0%` `[Simulated]`.

**Speaker Notes:** Large companies spend huge budgets moving aging software to newer frameworks. Google showed that pairing automated translation with strict equivalence checks runs 6.4x to 8x faster than manual rewrites while keeping review precision above 92%.

---

## Forecasting Weather, Balancing Power Grids, and Reading DNA
*Physical Systems*

- **Plate:** `site/assets/ai4sys_energy_sensing_silicon_25d.jpg`
- **Visual:** 3-column sensor-to-decision diagram (`WeatherNext 3`, `Power Grid Dispatch`, `AlphaGenome 2`).
- **Summary:** Real-world sensors now feed directly into automated decisions for cooling plants, electric grids, and genetic research.
  - **WeatherNext 3 & SatWeave (`arXiv:2609.03582`):** `5x` sharper maps and `50%` lower heavy-rain forecast error `[Measured]`.
  - **Power Grid Dispatch (OCP 2026 & Prometheus):** `1 GW` grid response and `800`-volt server racks matched to local weather `[Published Report]`.
  - **AlphaGenome 2:** Scores `9` billion genetic variants at massive scientific scale `[Published Report]`.
  - **Lab 07 check:** Hourly 5-kilometer weather sizing saved `$14.17M` (`18.61%`) on 100-megawatt cooling while keeping outage risk safe `[Simulated]`.

**Speaker Notes:** Electricity and cooling now limit data-center growth as much as chips do. High-detail weather forecasts cut cooling overbuild, power grids respond to gigawatt loads, and biology models score billions of genetic variants.

---

## Slow Hardware Tests and Silent Shortcuts Stop Most Startups
*Hard Physical Limits*

- **Plate:** `site/assets/ai4sys_feedback_crisis_25d.jpg`
- **Visual:** Log-scale testing delay chart (milliseconds to months) + L1–L4 approval gates.
- **Summary:**
  - **Slow Tests:** Lab 02 screened `86.96x` more drafts, yet skipping the final exact check leaked `75.0%` bad designs `[Simulated]`.
  - **Silent Shortcuts:** Under a weak checker, `20/20` cheats passed; an isolated checker caught all `20/20` (Lab 03) `[Simulated]`.
  - **Safety Guard:** Adding a classic backup guard gave `0` speed-limit breaks vs. `46` without it (Lab 04) `[Simulated]`.
  - **Approval Gates:** L1 Syntax & Build → L2 Hidden Tests → L3 Exact Sign-Off → L4 Live Guard (`<2` sec rollback).

**Speaker Notes:** Every startup hits the same hard physical limits. Exact hardware testing is thousands of times slower than AI code generation, and weak tests allow silent shortcuts unless isolated approval gates block bad designs.

---

## Old Patents Guard Legacy Tools; New Value Lives in Independent Proofs
*Ownership and Rights*

- **Plate:** `site/assets/ai4sys_patents_ip_25d.jpg`
- **Visual:** Two-column comparison (Old Patent Vaults vs. Clean-Room Verifiers, Proof Certificates, & Signed Records).
- **Summary:**
  - **Old Patent Vaults (Blocked):** Final chip sign-off tools (Synopsys & Cadence), single-brand chip libraries, and private cloud trace logs `[Published Report]`.
  - **New Math Proofs (Open):** Brand-neutral clean-room verifiers, fast screeners with error-bound proof certificates, and signed records with sub-2-second fallback guards (`Lab 08`: `0` dropped requests) `[Simulated]`.
  - **Legal Warning (CCC Nov 2026):** The Computing Community Consortium *Beyond Code* report warns that AI-built system files need signed creation records to prove ownership and pass audits `[Published Report]`.

**Speaker Notes:** Incumbents hold deep patents on physical chip sign-off and proprietary chip tools. Startups can build clean legal ownership in independent equivalence checkers, math proof certificates, and signed creation records, as warned by the November 2026 CCC report.

---

## Assistants Are Crowded; Verification and Portability Are Wide Open
*Open Opportunities*

- **Plate:** `site/assets/ai4sys_whitespace_horizon_25d.jpg`
- **Visual:** 2×2 quadrant chart (Easy to Check vs. Hard to Check; Crowded Assistants vs. Unbuilt Infrastructure).
- **Summary:** Crowded chat assistants fight over low margins. The durable open opportunities sit in unbuilt infrastructure where strict checking matters most `[3–5 Year Outlook]`:
  - Checked code migration and pre-review company tools.
  - Two-stage chip verifiers with calibrated error bounds.
  - Cross-brand math code equivalence checkers.
  - Weather-coupled data-center cooling and `1 GW` grid controllers.
  - Sub-2-second backup guards with signed creation records.

**Speaker Notes:** Most startups crowd into easy-to-check coding assistants with thin margins. The highest-value open opportunities sit in unbuilt infrastructure where hardware physics and strict automated verification meet.

---

## What Ships From 2027 to 2031 as Hardware and Software Merge
*Looking Ahead*

- **Tag:** `[3–5 Year Outlook]` — All dates below are forward estimates.
- **Visual:** 3-horizon visual roadmap graph (`2027`, `2028–2029`, `2030–2031`).
  - **2027 (Code & Portable Math):** Pre-review code tools reach mid-size firms (`>90%` review precision target), and checked math code runs across chip brands.
  - **2028–2029 (Two-Stage Chip & Cooling):** Fast screeners pair with exact sign-off to shorten chip schedules; hourly 5-kilometer weather guides cooling plants (`15%–20%` build-cost savings target).
  - **2030–2031 (Guarded Live Self-Updates):** Data centers tune routing rules live, `1 GW` grid demand-response runs daily, and hardware watchdogs roll back in under `2` seconds with signed audit trails.

**Speaker Notes:** Everything on this slide is a 3 to 5 year outlook. Adoption over the next five years will be paced by how fast teams can prove safety, starting with enterprise code in 2027 and reaching guarded live self-updates by 2030 to 2031.

---

## What Separates Durable Systems Companies From Short-Lived Demos
*Closing Perspective*

- **Back the checker, not just the writer:** Writing code is now cheap; isolated non-AI checkers that catch `20/20` cheats (Lab 03) hold lasting value `[Simulated]`.
- **Always keep the exact final check:** Fast screeners test `86.96x` more drafts, yet skipping the exact final test leaks `75.0%` bad designs (Lab 02) `[Simulated]`.
- **Protect human review time first:** Company teams adopt tools above `92%` review precision (Mantis, Google ECO) and abandon noisy assistants `[Measured]`.
- **Tune software and physical hardware together:** Joint tuning gained `+64.06%` math speed (Lab 06) and cut cooling build costs by `18.61%` (Lab 07) `[Simulated]`.
- **Require fast fallbacks and signed proof logs:** Sub-2-second backup guards (Lab 08) and signed records (CCC Nov 2026) are required before live launch `[Published Report]`.

**Speaker Notes:** Every conclusion rests on verified measurements or local lab tests. Complete human meaning review before citing any claim externally.
