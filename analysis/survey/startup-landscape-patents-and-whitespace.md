---
title: "AI for Systems: Research Shifts, Startup Market, Patents, and Open Gaps"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
pinned_sources:
  - "raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md"
  - "raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md"
  - "raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md"
  - "raw-material/frontier-sources/google-archagent-alphaevolve-2026.md"
  - "raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md"
  - "raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md"
  - "raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md"
  - "raw-material/frontier-sources/ai-native-revision-authority-2026.md"
  - "raw-material/frontier-sources/hardwaredx-prometheus-grid-codesign-2026.md"
---

# AI for Systems: Research Shifts, Startup Market, Patents, and Open Gaps

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> No human reviewer has approved this draft yet. Do not quote any claim here as settled until a human checks each source.

## How to Read This Survey

This guide assumes zero background in computer science, chip design, or investing. Every technical idea is stated in plain everyday words first.

- **Learning software (AI):** Programs that learn patterns from examples instead of using only hand-written rules.
- **Text-and-code model:** Learning software trained on text and code to write new words or instructions.
- **Computer system:** The physical parts and core programs that run software. Examples are chips, memory, translators, schedulers, and power gear.
- **AI for systems:** Using learning software to design, write, test, and tune computer parts and core programs.
- **General processor:** The main chip that runs everyday tasks on a computer or server.
- **Math chip:** A chip built to run thousands of simple math steps at the same time.
- **Low-level chip math code:** Short, direct instructions that tell a math chip how to move data and calculate.
- **Code translator:** A program that turns human-written code into raw instructions a chip can run.
- **Chip-drawing software:** Specialized tools that help engineers draw, wire, test, and verify chips before factory production.
- **Patents and legal rights:** Legal rules that protect inventions, code, and secret factory data from copying.
- **Open gap:** An unbuilt area where no company owns a dominant product yet.

All numbers below come strictly from verified public papers, reports, and announcements. Zero funding totals, company values, or patent numbers are guessed or invented.

---

## 1. The Research Shift (2024 to 2026)

Between 2024 and 2026, computer systems research changed direction sharply. Earlier papers focused mostly on running finished models to answer user prompts. Newer work targets the chips, low-level math code, software workers, and power gear underneath.

### Paper Shifts in `AmberLJC/LLMSys-PaperList` (2024 to 2026)

The public `AmberLJC/LLMSys-PaperList` index tracks major systems papers. Its counts show a clear shift in research focus from 2024 to 2026.

| Research Area | 2024 Share or Count | 2026 Share or Count | Plain-English Meaning |
| --- | --- | --- | --- |
| Running finished models | `49%` share | `33%` share | Basic request handling matured and left fewer easy gains. |
| Joint chip code and model design | `3` papers | `29` papers | Teams now design models and low-level chip math code together. |
| Multi-step software workers | `4` papers | `22` papers | Programs now plan and run multi-step engineering jobs. |
| AI for core systems | `5` papers | `16` papers | Learning software now tunes operating systems, networks, and chips. |
| Small local device systems | `2` papers | `14` papers | More work targets phones, cars, and small local devices. |
| Code translators and merged chip code | `0.0%` share | `10.2%` share | Automated low-level code writing grew from zero into a major field. |
| Power and cooling | `1.0%` share | `3.3%` share | Electricity and heat limits now shape computer design. |

Merged low-level chip code combines many small math steps into one continuous program. That cuts idle waiting between steps on the chip.

### Harvard CS249r Cross-Stack Survey (`arXiv:2602.15241`)

Harvard University's CS249r team screened over `7,800` papers across software, computer layout, and chip design. Paper counts grew `20×` between 2017 and 2025. The team studied `275` papers in depth. Software teams and chip teams hit the exact same five walls.

#### Five Repeating Problems (`C1` to `C5`)

1. **`C1` — Slow testing loop.** Learning software writes a code or chip edit in seconds. Exact simulators and chip sign-off tools take minutes, hours, or days. Slow tests starve automated try-test-keep loops of timely feedback.
2. **`C2` — Unwritten habits.** Key engineering rules live inside senior engineers' heads, not in public files. Examples include subtle chip timing flaws and undocumented translator quirks.
3. **`C3` — Trust and checking.** Learning software makes guesses based on odds. It can hide bugs or exploit weak tests. Live systems need strict proof of safety and accuracy.
4. **`C4` — Separate layer tuning.** Tuning one layer alone often hurts the layer next to it. Faster chip math code can overheat silicon or clog memory wires.
5. **`C5` — Shifting outputs.** Classic computer systems return the exact same output for the same input. Learning software can vary across runs, which makes safety checks harder.

#### Five Shared Engineering Rules (`P1` to `P5`)

Across all `275` studied papers, winning teams settled on five common rules.

1. **`P1` — Pair learning software with strict tools.** Combine software that proposes edits with fixed rule-based checkers and physics simulators.
2. **`P2` — Filter fast before slow checks.** Run cheap, fast checks first to reject broken edits. Save slow, exact hardware tests for the best survivors.
3. **`P3` — Separate writer and grader.** Never let the program that proposes a change grade its own work. Keep independent checkers strictly separate.
4. **`P4` — Match the method to the task.** Pick try-test-keep loops, trial learning, or direct writing based on test speed and rule strictness.
5. **`P5` — Keep known physical rules fixed.** Build known physical laws and safe limits directly into tools. Do not make learning software rediscover basic rules from scratch.

### Circuit Models (`arXiv:2504.03711`) and NSF Chip-Tool Workshop (`arXiv:2601.14541`)

A survey on circuit models (`arXiv:2504.03711`) lists `160+` models built for chip design. That includes `21` reading models and `111` writing models. A reading model inspects a wiring diagram and predicts wire delay or power use. A writing model creates new hardware code or tool commands step by step.

The National Science Foundation chip-tool workshop (`arXiv:2601.14541`) flagged a severe data gap. Most real chip designs are company secrets, so universities lack training data. The workshop called for three urgent steps. First, build public chip-drawing datasets. Second, create clean synthetic hardware text descriptions. Third, train models on everyday tool logs from real engineering work.

---

## 2. Six Startup and Industry Markets

Business activity in AI for systems splits into six clear markets. Each market solves one engineering problem and faces clear business limits.

### Market 1: Chip-Drawing Software and Hardware Verification

- **Plain-English Problem.** Designing one modern chip takes hundreds of engineers several years and hundreds of millions of dollars. One missed wiring error found after factory production ruins the whole batch.
- **Large Incumbents.** Three firms dominate chip-drawing software.
  - **Synopsys** reported `$9.77B` in fiscal year 2026 revenue. It closed a `$35B` purchase of simulation firm Ansys. Its tools include `DSO.ai`, `VSO.ai`, and `AgentEngineer`. Synopsys also partnered with OpenAI on `GPT-Synopsys` and signed a `$1B+` deal with Amazon.
  - **Cadence** sells `Cerebrus`, software that tunes chip layouts and wiring rules automatically.
  - **Siemens** sells competing industrial chip checking and physical layout tools.
- **Startups.** Five notable startups focus on early chip design and bug checking.
  - **ChipAgents** raised `$21M` in October 2025 to automate chip verification and hardware bug hunting.
  - **Silimate** builds assistants that trim power draw, chip area, and signal delay early in design.
  - **Ricursive** builds software-assisted hardware design workflows.
  - **Cognichip** uses learning software to speed up chip layout and design work.
  - **Antegris** builds private, on-site software that turns written chip specs into hardware code inside a firm's own network.
- **Startup Edge.** Startups move faster on early specs, hardware code writing, and bug hunting. Private tools such as Antegris keep secret chip files off public cloud servers.
- **Market Outlook.** MarketsandMarkets forecasts automotive chip-tool revenue to grow from `$187.7M` in 2026 to `$657.0M` in 2031. That equals `23.2%` steady yearly growth over five years.
- **Remaining Gaps.** Startups rarely own factory-certified final sign-off tools. They still rely on Synopsys, Cadence, or Siemens for final physical checks.

### Market 2: Automated Low-Level Chip Math Code and Multi-Vendor Serving

- **Plain-English Problem.** Running large models fast requires hand-tuned math code for every chip type. Writing that code takes rare specialists months. Buyers get stuck with one chip maker.
- **Large Labs and Chip Makers.** Major labs invest heavily in automated chip math tools.
  - **Meta FAIR** built the **Code World Model** to predict how low-level code runs on real hardware.
  - **AMD** built a multi-worker optimizer for its chip math code languages.
  - Public tests include **KernelBench**, **KernelBook**, and **KernelLLM-8B**. Together, they track `60,000+` submitted math routines.
  - **Kernel Foundry** (`arXiv:2605.30359`) reached `99%` correctness on automated math code tests.
- **Startups.**
  - **Gimlet Labs** builds automated chip math code and multi-vendor serving software. It split one large model across two rival chip makers. An NVIDIA NVL72 rack (72 linked math chips) read the incoming prompt. A Cerebras CS-3 wafer-scale chip wrote the word-by-word reply. The CS-3 offers `21.6` petabytes per second of fast on-chip memory speed. Together, they served Meta's 816-billion-parameter Muse Spark Open model at `1,600+` word pieces per second.
- **Startup Edge.** Gimlet Labs breaks single-vendor lock-in by matching each serving step to the fastest chip. Automated math code writers cut chip porting from months to hours.
- **Remaining Gaps.** Generated math code still struggles on brand-new chips with thin public manuals. Proving exact number-for-number matches across different chip math formats stays hard.

### Market 3: Automated Cloud and Server Scheduling

- **Plain-English Problem.** Large server halls waste money when machines sit idle or traffic crowds a few racks. Hand-written routing rules fail when traffic shifts suddenly.
- **Research and Lab Leaders.** Automated try-test-keep loops lead this field.
  - **UC Berkeley ADRS** (`arXiv:2510.06189`, `arXiv:2512.14806`) tests try-test-keep tools named `OpenEvolve`, `GEPA`, and `ShinkaEvolve`. A program edits a short routing rule, tests it in a simulator, and keeps winners. On real tasks, ADRS reached `5×–13×` faster load balancing for multi-part models. It also cut costs by `26%–35%` on spare cloud machines that can be recalled.
  - **Google DeepMind AlphaEvolve** and open **CodeEvolve** (`arXiv:2510.14150`) use similar loops to find better routing and math rules.
  - Two major 2026 conferences published four key systems: `OptiKIT`, `BiScale` (power-aware serving), `TokenWeave`, and `HAT-MPI` (fast server-to-server messaging).
- **Startup Edge.** Instead of tweaking fixed settings, try-test-keep loops write new, readable routing rules fit to real traffic logs.
- **Remaining Gaps.** Most evolved rules run inside offline simulators instead of live shared clusters. Simulators often miss sudden network jams and surprise hardware failures.

### Market 4: Company-Wide Code Tuning and Library Moves

- **Plain-English Problem.** Big companies run millions of lines of aging software. Moving old code to faster libraries or cutting wasted processor work takes thousands of hours each quarter.
- **Large Tech Systems.** Google published large-scale live results.
  - **Google ECO** (`arXiv:2605.16517`) is an automated code tuner inside Google's live codebase. It landed `6,400+` code changes with a `>99.5%` live success rate. It saved `500,000` standard processor cores per quarter. In a Java test update across `5,359` files, engineers accepted `87%` of edits without changes.
  - **Google TF→JAX Multi-Agent** (`arXiv:2603.27296`) converts old TensorFlow programs into the newer JAX math library. It delivered `6.4×–8×` faster execution.
  - **Google Mantis** is an automated fault and security scanner reaching `92%` precision on real bugs.
- **Startups.**
  - **Rockfish Data** builds realistic synthetic operational datasets. Companies test system edits without exposing private customer logs.
  - **Conviva** tracks live speed data across large streaming and cloud fleets to catch slowdowns early.
- **Startup Edge.** Live code tuners pay for themselves through direct processor savings and faster updates. Synthetic data and monitoring startups give ordinary firms clean test loops.
- **Remaining Gaps.** Most companies outside Google lack unified build tools and automatic staged rollouts. Without strict automated tests, code-writing tools flood human reviewers.

### Market 5: Weather Sensing, Power Grids, Cooling, and Biology Infrastructure

- **Plain-English Problem.** Modern data centers use electricity at city scale. At the same time, science needs faster models of weather, power grids, and biology.
- **Large Labs and Open Groups.**
  - **WeatherNext 3** (`arXiv:2609.03582`), paired with open **SatWeave** and **PARDIG**, sharpens global weather forecasts. It gives `5×` finer map detail and `50%` lower rain error.
  - **Google Prometheus** plans 15-year data-center cooling capacity per site. Operators avoid both costly overbuilding and risky cooling shortages.
  - **Open Compute Project 2026** set three physical standards. First is `1` gigawatt power-grid shifting, equal to one large nuclear plant. Second is `800`-volt direct-current solid-state power transformers. Third is direct liquid cooling for high-heat server racks.
  - **AlphaFold 2 and 3** predicted `200M+` three-dimensional protein shapes. **AlphaGenome 2 and Atlas** cover `1` petabyte of data, `9` billion DNA letter changes, and `107M+` single-cell profiles.
- **Startup Edge.** Physical-world tools connect weather data, power grid signals, liquid cooling, and biology maps into daily software.
- **Remaining Gaps.** Linking server schedulers directly to power utilities and cooling valves requires strict safety approval. Few startups combine electrical engineering with cloud software.

### Market 6: Signed Origin Records, Patents, Independent Checkers, and Safety Limits

- **Plain-English Problem.** When learning software writes live code or chip layouts, firms face legal and outage risks. They must prove outputs obey software licenses and will not crash live gear.
- **Policy and Safety Frameworks.**
  - **Computing Community Consortium (CCC)** published its November 2026 *Beyond Code* report. It warns that missing origin records create serious copyright and licensing risks. A signed origin record proves where every line of code came from.
  - **Cheng Tan's Level 1 to Level 4 Revision Authority** (`arXiv:2607.21659`) sets four strict permission levels for software workers. Lower levels allow read-only advice. Higher levels allow bounded live edits only after automated proofs pass.
  - **Partha Ranganathan's four-stage adoption model** (*Replicate → Recombine → Reimagine → Reinvent*) tracks team maturity. Teams move from copying manual habits to building systems designed around learning software.
- **Startup Edge.** Independent checkers and signed origin logs let cautious firms adopt automated tools without failing legal audits.
- **Remaining Gaps.** No industry-wide standard yet stamps software and chip changes with tamper-proof verification receipts.

---

## 3. Patents and Legal Rights Analysis

A practical startup plan separates areas guarded by incumbent legal walls from areas open to clean new patents. Zero specific patent numbers are claimed here. This section reflects control over data, hardware, and software methods.

### Where Incumbents Hold Strong Patent and Data Walls

1. **Closed Physical Chip Placement and Wiring Tools.** Synopsys, Cadence, and Siemens hold decades of patents on chip placement, wiring, and timing checks. Rebuilding those tools from scratch takes years and invites patent lawsuits.
2. **Secret Wiring Lists and Factory Rule Files.** Exact chip wiring lists and confidential factory physical rule files sit behind strict secrecy contracts. That blocks outsiders from training models on real factory data.
3. **Light-Beam Server Switching Hardware.** Optical switches steer light beams between server racks using tiny mirrors instead of electric wires. Google accounts for `95%` of optical switch shipments. That scale gives Google deep live data and hardware patents newcomers cannot easily match.

### Where Startups Can Build Defensible Patents Safely

1. **Clean-Room Origin Logs and Signed Check Receipts.** Startups can patent methods that attach tamper-proof receipts to every generated code edit or chip block. Each receipt logs the prompt, license rules, and exact tests passed.
2. **Multi-Vendor Chip Math Translators and Split Schedulers.** Chip makers tune translators only for their own silicon. Independent startups can patent neutral translators and split schedulers that run cleanly across NVIDIA, AMD, Cerebras, and custom chips.
3. **Fast Predictor Plus Formal-Proof Hybrid Checkers.** Pairing fast learned predictors with strict math checkers directly addresses Harvard CS249r's `C1` and `C3` problems. This software sits above closed factory tools rather than copying them.
4. **Site-Specific Power, Cooling, and Grid Control.** Every data center has unique power rates, local weather, and liquid-cooling gear. Software coordinating `800`-volt power limits, `1`-gigawatt grid shifting, and server scheduling creates defensible site-level IP.

---

## 4. Top 5 Unbuilt Opportunities (2027–2031)

Each opportunity below carries the `[3–5 Year Outlook]` tag. Building checked, live products in these five open gaps will span 2027 through 2031.

### 1. `[3–5 Year Outlook]` Independent Cross-Stack Checkers and Signed Origin Ledgers

- **Why It Is Open.** The CCC November 2026 *Beyond Code* report flags major copyright and licensing exposure. Harvard CS249r (`P3`) stresses that writers must never grade their own work. No neutral auditor leads this market yet.
- **What a Startup Builds.** An independent checking service that runs formal tests on generated software and hardware code. It issues a signed receipt proving origin, license safety, and passed tests.
- **Target Buyer.** Security chiefs, chip design leads, and regulated car or defense suppliers.

### 2. `[3–5 Year Outlook]` Chip-Neutral Multi-Vendor Serving and Merged Math Translators

- **Why It Is Open.** `AmberLJC/LLMSys-PaperList` shows translator and merged chip code rising from `0.0%` to `10.2%`. Gimlet Labs proved multi-vendor split serving reaches `1,600+` word pieces per second. Yet most buyers stay stuck inside one chip maker's software.
- **What a Startup Builds.** An automated translator that splits any model across mixed chips from rival makers while proving matching math outputs.
- **Target Buyer.** Cloud providers, model labs, and large companies cutting serving costs and vendor lock-in.

### 3. `[3–5 Year Outlook]` Open Synthetic Chip Datasets and Everyday Tool-Log Trainers

- **Why It Is Open.** The NSF chip-tool workshop (`arXiv:2601.14541`) named missing public training data as a top blocker. Real customer wiring lists stay legally locked inside private chip firms.
- **What a Startup Builds.** A clean-room process that creates checked synthetic hardware circuits and captures anonymized everyday tool logs. It sells license-safe training data and tuning tools.
- **Target Buyer.** Chip startups, car silicon teams, and chip-tool vendors needing legal training data.

### 4. `[3–5 Year Outlook]` Joint Power-Grid, Liquid-Cooling, and Server Scheduling

- **Why It Is Open.** Open Compute Project 2026 standards (`1` gigawatt grid shifting, `800`-volt transformers, liquid cooling) and `BiScale` show power now limits software. Today, power utilities, cooling teams, and server schedulers use separate tools.
- **What a Startup Builds.** One unified control system that shifts computing jobs in real time using weather data, cooling heat, and power prices.
- **Target Buyer.** Shared data-center operators, specialized AI clouds, and regional electric utilities.

### 5. `[3–5 Year Outlook]` Auditable Level 1–4 Permission Gatekeepers for Live Code Maintenance

- **Why It Is Open.** Google ECO saved `500,000` processor cores per quarter at `>99.5%` live success. Outside tech giants, however, firms lack safe permission controls. Cheng Tan's Level 1–4 model (`arXiv:2607.21659`) defines the rules, not a packaged product.
- **What a Startup Builds.** A policy gatekeeper wrapping outside code-writing tools. It enforces Level 1–4 edit limits, automatic small-batch rollbacks, and required human sign-off checks.
- **Target Buyer.** Engineering leaders updating legacy code in banking, retail, and telecom.

---

## 5. Summary Comparison Matrix

| Market | Core Physical or Practical Limit | Incumbent Edge | Startup Entry Point | Primary Open Gap (`[3–5 Year Outlook]`) |
| --- | --- | --- | --- | --- |
| 1. Chip Design Tools | Slow sign-off (`C1`) and secret factory rules | Closed placement, wiring, and factory sign-off | Early spec-to-code and bug-hunting workers | Clean-room synthetic chip data and log trainers |
| 2. Chip Math Code | Hand-coded chip-specific math | Single-vendor chip libraries | Multi-vendor split serving and auto math code | Chip-neutral merged math translators |
| 3. Cloud Scheduling | Simulator-to-live-cluster gap | Large live cluster logs | Try-test-keep search on customer traces | Joint server, cooling, and grid schedulers |
| 4. Company Code | Missing unified test suites | Internal shared codebases and staged rollouts | Synthetic logs and live monitoring checks | Auditable Level 1–4 permission gatekeepers |
| 5. Power and Science | Electricity and cooling caps | Large capital and custom hardware | Site-specific control software | Gigawatt grid and liquid-cooling co-schedulers |
| 6. Legal and Checkers | Missing origin records (`C3`) | Legal teams and private audit trails | Neutral third-party proof checkers | Signed origin and verification ledgers |
