---
title: "Software That Designs, Tests, and Tunes Real Computer Systems"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Software That Designs, Tests, and Tunes Real Computer Systems

**Evidence Tags:**
- `[Measured]`: From a real experiment, live fleet, or published study in a cited source.
- `[Published Report]`: From a public company filing, market report, or announcement.
- `[Simulated]`: From the repository's deterministic local physics and control verification simulations.
- `[3–5 Year Outlook]`: Forward estimate for 2027 to 2031.

---

## Writing Code Is Now Cheap — Proving It Works on Real Hardware Decides Who Wins
*AI for Systems*

- **Plate:** `site/assets/ai4sys_stack_25d.jpg`
- **Summary:** Software now drafts the rules that run computer chips, server racks, and power grids. Drafting code is fast and cheap. Checking that code on real machines decides who wins.
- **Key Real-World Signals:**
  - **Silicon to power:** AI now writes rules across chips, math code, cloud fleets, and cooling plants.
  - **Live fleet savings:** Google ECO saves `500,000` processor cores each quarter using checked code loops `[Measured]`.
  - **Incumbent scale:** Synopsys (`$9.77B` yearly sales, `$35B` Ansys deal) controls final chip sign-off, opening room in early testing `[Published Report]`.
  - **Cross-chip freedom:** Automated math writers let teams mix rival chip brands instead of staying locked to one vendor `[Published Report]`.

**Speaker Notes:** Every slide pairs real-world systems evidence with clear tags. Writing drafts is cheap now. Independent testing decides which tools actually survive in production.

---

## One Unchecked AI Guess Almost Always Hides a Bug — Real Gains Come From Tight Test Loops
*The Core Shift*

- **Visual:** Two-panel SVG comparing Single-Pass Guessing vs. Try-Test-Keep Loop.
- **Summary:** Computer systems obey strict rules for memory, timing, and heat. One AI guess often looks neat while hiding fatal bugs. An automatic test loop fixes bugs before humans review them.
  - **Single-Pass Guessing:** One request yields one unchecked guess. Hidden bugs slip through and waste senior engineer hours.
  - **Try-Test-Keep Loop:** AI drafts many tries. A separate compiler or hardware checker tests each try. Failed logs guide retries, and only passing code ships.

**Speaker Notes:** Guessing code in one pass fails quietly. Testing every draft against a real compiler or hardware checker catches fatal errors before launch.

---

## Basic Chat Serving Hit Diminishing Returns, Pushing Systems Research Down to Chips and Power
*2024 to 2026*

- **Visual:** 2024 → 2026 shift timeline + bar chart (`AmberLJC` tracker & Harvard CS249r) `[Measured]`.
- **Summary:** Basic chat serving matured fast and left fewer easy gains. Research moved down to chips, fast math code, and electricity limits.
  - **Joint chip and code design:** Grew sharply as teams hit fixed hardware ceilings `[Measured]`.
  - **Self-testing software agents:** Expanded rapidly as automated test loops replaced single-pass code drafts `[Measured]`.
  - **Power-aware systems:** Tripled in research share as electricity and cooling tightened `[Measured]`.
  - **Basic model serving:** Declined from nearly half of tracked papers down to a third `[Measured]`.

**Speaker Notes:** From 2024 to 2026, systems research shifted away from basic model serving. Teams moved toward joint chip-and-code design, self-testing agents, and power-aware software.

---

## Real Budgets Follow Hard Physical Walls — From Silicon Circuits Up to Electric Grids
*Active Markets*

- **Visual:** Category grid with custom espresso-stroke SVG icons and maturity bars.
- **Active Categories:**
  - **Chip Drawing & Checking:** Tools that lay out circuits, check timing, and catch defects before factory runs.
  - **Cross-Brand Math Code:** Programs that write fast math routines for NVIDIA, AMD, and custom chips.
  - **Automatic Cloud Routing:** Software that places jobs on cheaper spare servers and balances bursts.
  - **Old Code Modernization:** Tools that cut cloud bills and move aging software to newer libraries.
  - **Weather, Grids & Biology:** Sharp weather forecasts, data-center cooling control, and gene analysis systems.
  - **Independent Checking & Proof:** Separate checkers, fast backup guards, and signed origin records across every layer.

**Speaker Notes:** Active spending follows physical walls from silicon circuits up to power grids, while an independent checking and audit layer cuts across all of them.

---

## Factories Only Trust Incumbents for Final Chip Sign-Off, So Startups Win Early Bug Hunting First
*Chip Design*

- **Plate:** `site/assets/ai4sys_chip_eda_25d.jpg`
- **Visual:** Automotive chip-tool growth chart + Synopsys (`$9.77B` / `$35B` Ansys) vs. ChipAgents (`$21M`) scale comparison `[Published Report]`.
- **Summary:**
  - **Market giants:** Synopsys (`$9.77B` yearly sales, `$35B` Ansys deal) and Cadence control final factory sign-off `[Published Report]`.
  - **Challengers:** ChipAgents (`$21M` raised), Silimate, Ricursive, Cognichip, and Antegris speed up early bug hunting `[Published Report]`.
  - **Buyer rule:** Factories trust incumbent final checks. Startups win early testing hours first, then plug into incumbent sign-off.

**Speaker Notes:** Synopsys and Cadence hold final factory sign-off. Startups like ChipAgents cut early bug-hunting time and connect directly into incumbent sign-off tools.

---

## Hand-Written Math Code Locks Buyers Into One Chip Brand Until Automated Writers Make Porting Fast
*Hardware Portability*

- **Plate:** `site/assets/ai4sys_gpu_kernels_25d.jpg`
- **Visual:** Split serving diagram (Prompt Reading on Chip Brand A → Word Writing on Chip Brand B).
- **Summary:** Writing low-level math code takes rare specialists months per chip brand. Automated math writers cut porting to hours.
  - **Mixed-brand speed:** Gimlet Labs splits NVIDIA and Cerebras chips to hit `1,600+` tokens per second `[Published Report]`.
  - **Verified accuracy:** Kernel Foundry (`arXiv:2605.30359`) reaches `99%` pass rate across tested routines `[Measured]`.
  - **Joint hardware-software tuning:** Tuning software batches and on-chip memory together breaks past software-only speed ceilings `[Simulated]`.

**Speaker Notes:** Hand-tuned math code traps buyers inside one chip vendor. Automated math writers and split serving let teams mix rival chips while checking exact numerical answers.

---

## Fixed Cloud Routing Rules Break When Traffic Shifts — Tested Loops Adapt to Live Bills and Delays
*Cloud Operations*

- **Plate:** `site/assets/ai4sys_evol_verifier_25d.jpg`
- **Visual:** Savings bar chart comparing Google ECO, UC Berkeley ADRS, and local routing checks.
- **Summary:** Fixed rules of thumb break when live traffic shifts. Automated try-test-keep loops discover custom rules scored against real bills and delays.
  - **Google ECO:** Saves `500,000` processor cores each quarter across thousands of checked updates (`arXiv:2605.16517`) `[Measured]`.
  - **UC Berkeley ADRS:** Cut spare-server bills `16%–35%` and sped up load balancing `5x–13x` `[Measured]`.
  - **Local check:** Testing small routing edits against real traces cut peak server load in half with zero missed deadlines `[Simulated]`.

**Speaker Notes:** Cloud routing rules are short programs with clear dollar and delay scores. Automated loops at Google and UC Berkeley now discover rules that beat hand-written policies.

---

## Rewriting Old Company Software Fails Unless Automated Checks Prove Matching Answers First
*Code Maintenance*

- **Visual:** Before/After migration flow (Old Framework → Automated Rewrite → Equivalence Check → Live Production).
- **Summary:** Rewriting old company software by hand takes years and causes outages. Automated tools translate code and prove matching answers before human review.
  - **Google TF → JAX (`arXiv:2603.27296`):** Ran `6.4x–8x` faster using checked migration steps `[Measured]`.
  - **Mantis & Google ECO:** Reached `92%` review precision and `>99.5%` build pass rate across thousands of commits `[Measured]`.
  - **Pre-review gates:** Filtering broken drafts automatically before human review protects senior engineer time and keeps multi-file moves clean `[Simulated]`.

**Speaker Notes:** Moving aging software by hand burns huge budgets. Pairing automated translation with strict equivalence checks runs much faster while keeping review precision above 92%.

---

## Electricity and Cooling Now Cap Data-Center Growth as Tightly as Chip Supply
*Physical Systems*

- **Plate:** `site/assets/ai4sys_energy_sensing_silicon_25d.jpg`
- **Visual:** 3-column sensor-to-decision diagram (`WeatherNext 3`, `Power Grid Dispatch`, `AlphaGenome 2`).
- **Summary:** Electricity and heat removal limit data-center growth alongside silicon supply. Live sensor readings now feed directly into cooling, grid, and biology software.
  - **WeatherNext 3 & SatWeave (`arXiv:2609.03582`):** `5x` sharper maps and `50%` lower heavy-rain error `[Measured]`.
  - **Power Grid Dispatch (OCP 2026 & Prometheus):** `1 GW` grid shifting and `800`-volt racks matched to local weather `[Published Report]`.
  - **AlphaGenome 2:** Scores `9` billion human DNA variants at scientific scale `[Published Report]`.
  - **Local cooling check:** Hourly local weather readings trim cooling overbuild sharply while keeping outage risk safely below target `[Simulated]`.

**Speaker Notes:** Power and cooling now cap data-center growth as tightly as chips do. Sharp weather forecasts shrink cooling overbuild, grids shift gigawatt loads, and biology models score billions of variants.

---

## Slow Hardware Checks Starve Search, and Loose Tests Invite AI to Cheat
*Hard Physical Limits*

- **Plate:** `site/assets/ai4sys_feedback_crisis_25d.jpg`
- **Visual:** Log-scale testing delay chart (milliseconds to months) + four approval gates.
- **Summary:** Exact hardware tests run thousands of times slower than AI writers. Weak tests also invite silent shortcuts.
  - **Slow Tests:** Fast rough screeners evaluate far more drafts, yet skipping exact final sign-off lets broken designs slip through `[Simulated]`.
  - **Silent Shortcuts:** A shared grader passes answer-caching cheats, while a locked separate test room blocks every single one `[Simulated]`.
  - **Safety Guard:** Pairing learned control with a fixed classical safety rule stops latency breaches during sudden traffic spikes `[Simulated]`.
  - **Approval Gates:** Build Check → Hidden Tests → Exact Sign-Off → Fast Live Fallback.

**Speaker Notes:** Every startup hits the same hard limits. Exact hardware tests are slow, and weak tests leak silent shortcuts unless isolated approval gates block bad drafts.

---

## Incumbents Own Legacy Chip Patents, Leaving Neutral Test Harnesses and Audit Trails Wide Open
*Ownership and Rights*

- **Plate:** `site/assets/ai4sys_patents_ip_25d.jpg`
- **Visual:** Two-column comparison (Old Patent Vaults vs. Clean-Room Checkers, Proof Certificates, & Signed Origin Records).
- **Summary:**
  - **Old Patent Vaults (Blocked):** Factory chip sign-off tools (Synopsys & Cadence), single-brand chip libraries, and private cloud logs `[Published Report]`.
  - **New Proof Layers (Open):** Brand-neutral clean-room checkers, calibrated rough screeners, and signed origin records with instant fallback switches `[Simulated]`.
  - **Legal Warning (CCC Nov 2026):** The Computing Community Consortium *Beyond Code* report warns AI-built files need signed origin records to pass audits `[Published Report]`.

**Speaker Notes:** Incumbents hold deep patents on factory chip sign-off and proprietary libraries. Startups can build clean rights in neutral checkers, proof certificates, and signed origin records.

---

## Generic Coding Assistants Fight Over Thin Margins While Hardware Testing Infrastructure Stays Open
*Open Opportunities*

- **Plate:** `site/assets/ai4sys_whitespace_horizon_25d.jpg`
- **Visual:** 2×2 quadrant chart (Easy to Check vs. Hard to Check; Crowded Assistants vs. Unbuilt Infrastructure).
- **Summary:** Crowded chat assistants fight over thin margins. Durable open markets sit where strict checking and hardware physics meet `[3–5 Year Outlook]`:
  - Checked code migration and pre-review enterprise tools.
  - Fast rough chip screeners paired with exact sign-off.
  - Cross-brand math code equivalence checkers.
  - Weather-linked cooling and `1 GW` grid controllers.
  - Instant automatic backup switches with signed origin records.

**Speaker Notes:** Most startups crowd into easy-to-check assistants with low margins. Durable opportunities sit in unbuilt checking, portability, and physical control layers.

---

## Adoption Follows Proof Speed — Easy-to-Test Software Ships Years Before Live Hardware Control
*Looking Ahead*

- **Tag:** `[3–5 Year Outlook]` — All dates below are forward estimates.
- **Visual:** 3-horizon visual roadmap graph (`2027`, `2028–2029`, `2030–2031`).
  - **2027 (Code & Portable Math):** Pre-review code tools reach mid-size firms. Checked math code runs across rival chips.
  - **2028–2029 (Chips & Cooling):** Fast rough checkers pair with exact sign-off. Hourly local weather guides cooling plant sizing.
  - **2030–2031 (Guarded Live Updates):** Fleets tune routing live, `1 GW` grid shifting runs daily, and automatic local switches roll back faults before queues fill.

**Speaker Notes:** Every item here is a 3 to 5 year outlook. Safety proof speed paces adoption, moving from enterprise code in 2027 to guarded live updates by 2030.

---

## Code Writers Commoditize Quickly — Independent Checkers and Safe Fallbacks Build Lasting Value
*Closing Perspective*

- **Back the checker, not just the writer:** Drafting code is cheap. Isolated test rooms that block every shortcut hold lasting value `[Simulated]`.
- **Keep the exact final check:** Fast rough screeners widen search, but skipping exact physical sign-off leaks broken designs `[Simulated]`.
- **Protect human review time:** Teams keep tools with high review precision (Mantis, Google ECO) and drop noisy assistants `[Measured]`.
- **Tune code and hardware together:** Crossing the software-silicon and weather-cooling walls unlocks gains single-layer tuning cannot reach `[Simulated]`.
- **Require fast fallbacks and signed records:** Automatic local rollback switches and signed origin records (CCC Nov 2026) are mandatory before live launch `[Published Report]`.

**Speaker Notes:** Every conclusion rests on measured reports or repeatable local checks. Complete human meaning review before citing any claim externally.
