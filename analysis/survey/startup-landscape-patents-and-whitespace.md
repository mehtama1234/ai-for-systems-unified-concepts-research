---
title: "Writing Code Is Getting Cheap, So Locked Test Harnesses and Physical Limits Decide Who Wins"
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

# Writing Code Is Getting Cheap, So Locked Test Harnesses and Physical Limits Decide Who Wins

This guide assumes zero background in computer science, chip design, or investing. Every core term is defined in plain words first:

- **Learning software (AI):** Programs that learn patterns from examples instead of using only hand-written rules.
- **Text-and-code model:** Learning software trained on text and code to draft new words or instructions.
- **Computer system:** Physical parts and core programs that run software, including chips, memory, translators, schedulers, and power gear.
- **AI for systems:** Using learning software to design, write, test, and tune computer parts and core programs.
- **General processor:** The main chip running everyday tasks on a computer or server.
- **Math chip:** A chip built to run thousands of simple math steps at once.
- **Low-level chip math code:** Direct instructions telling a math chip how to move data and calculate.
- **Code translator:** A program turning human-written code into raw chip instructions.
- **Chip-drawing software:** Tools that draw, wire, test, and verify chips before factory production.
- **Patents and ownership rights:** Legal rules protecting inventions, code, and secret factory data from copying.
- **Open opportunity:** An unbuilt area where no company owns a dominant product yet.

Every number below comes strictly from verified public papers, reports, and announcements. Zero funding totals, valuations, or patent numbers are guessed or invented.

---

## Why Systems Research Moved From Chat Wrappers Down to Silicon and Power

Between 2024 and 2026, computer systems research shifted direction sharply. Early papers focused on serving finished models to answer user prompts. That surface layer matured quickly, leaving fewer easy gains. Harder physical limits—chip memory, code translation, electricity, and heat—now control real cost and speed.

### Why Did Single-Pass Code Helpers Give Way to Verified Loops?

The public `AmberLJC/LLMSys-PaperList` index tracks major systems papers. Its 2024 to 2026 counts show a sharp move down the computing stack.

| Research Area | 2024 Share or Count | 2026 Share or Count | Plain-English Meaning |
| --- | --- | --- | --- |
| Running finished models | `49%` share | `33%` share | Basic request handling matured and left fewer easy gains. |
| Joint chip code and model design | `3` papers | `29` papers | Teams now design models and chip math code together. |
| Multi-step software workers | `4` papers | `22` papers | Programs now plan and run multi-step engineering jobs. |
| AI for core systems | `5` papers | `16` papers | Learning software now tunes operating systems, networks, and chips. |
| Small local device systems | `2` papers | `14` papers | More work targets phones, cars, and local devices. |
| Code translators and merged chip code | `0.0%` share | `10.2%` share | Automated low-level code writing grew from zero into a major field. |
| Power and cooling | `1.0%` share | `3.3%` share | Electricity and heat limits now shape computer design. |

Merged low-level chip code combines many small math steps into one continuous run. That cuts idle waiting between steps on the chip.

### Why Do Software and Silicon Teams Face the Exact Same Five Limits?

Harvard University's CS249r team (`arXiv:2602.15241`) screened over `7,800` papers across software, computer layout, and chip design. Paper volume grew `20×` from 2017 to 2025. The team studied `275` papers in depth. Every layer hit the same five obstacles rooted in time, information, and physics:

1. **`C1` — Slow testing loop.** Learning software drafts an edit in seconds. Exact simulators and factory sign-off tools take minutes, hours, or days. Slow tests starve automated try-test-keep loops of timely feedback.
2. **`C2` — Unwritten habits.** Key rules live inside senior engineers' heads, not public files. Examples include subtle chip timing flaws and undocumented translator quirks.
3. **`C3` — Trust and checking.** Learning software guesses from patterns. It can hide bugs or exploit weak tests. Live gear demands strict proof of safety.
4. **`C4` — Separate layer tuning.** Tuning one layer alone often harms the next layer. Faster chip math code can overheat silicon or clog memory wires.
5. **`C5` — Shifting outputs.** Classic systems return identical outputs for identical inputs. Learning software can vary across runs, making safety checks harder.

Across all `275` studied papers, winning teams converged on five shared operating rules (`P1` to `P5`):

1. **`P1` — Pair learning software with strict tools.** Combine draft writers with fixed rule checkers and physics simulators.
2. **`P2` — Filter fast before slow checks.** Run fast rough checkers first to drop broken drafts. Save slow exact hardware tests for top survivors.
3. **`P3` — Separate writer and grader.** Never let the proposing program grade its own work. Keep independent checkers strictly isolated.
4. **`P4` — Match the method to the task.** Pick try-test-keep loops, trial learning, or direct writing based on test speed and rule strictness.
5. **`P5` — Keep known physical rules fixed.** Build physical laws and hard safety limits directly into tools.

### Why Do University Chip Models Still Lack Real Factory Training Data?

A circuit-model survey (`arXiv:2504.03711`) lists `160+` chip-design models, including `21` reading models and `111` writing models. Reading models inspect wiring diagrams to predict wire delay or power draw. Writing models generate hardware code or tool commands step by step.

The National Science Foundation chip-tool workshop (`arXiv:2601.14541`) flagged a severe **information** limit. Real chip designs are tightly guarded trade secrets, leaving universities without real training data. The workshop urged three steps: build public chip-drawing datasets, create clean synthetic hardware descriptions, and train on everyday engineering tool logs.

---

## Why Are Startups Winning Some System Layers While Giants Hold Others?

Commercial activity spans six distinct markets across the software-to-silicon stack. Each market is shaped by one root physical, data, or trust limit.

### Why Do Startups Target Early Chip Bug Checks Instead of Final Factory Sign-Off?

- **Root Problem.** Designing one modern chip takes hundreds of engineers several years and hundreds of millions of dollars. One missed wiring error found after factory production ruins the whole batch.
- **Large Incumbents.** Three giants control factory-certified sign-off tools.
  - **Synopsys** reported `$9.77B` in fiscal year 2026 revenue and closed a `$35B` purchase of simulation firm Ansys. Its products include `DSO.ai`, `VSO.ai`, and `AgentEngineer`. Synopsys also partnered with OpenAI on `GPT-Synopsys` and signed a `$1B+` deal with Amazon.
  - **Cadence** sells `Cerebrus` to tune chip layouts and wiring rules automatically.
  - **Siemens** sells competing industrial chip-checking and physical layout suites.
- **Startups.** Challengers focus on early specs, hardware code, and bug hunting.
  - **ChipAgents** raised `$21M` in October 2025 to automate chip verification and bug hunting.
  - **Silimate** trims power draw, chip area, and signal delay early in design.
  - **Ricursive** builds software-assisted hardware design workflows.
  - **Cognichip** speeds up chip layout and early design work.
  - **Antegris** runs private on-site software turning written specs into hardware code inside a firm's own network.
- **Startup Edge.** Startups cut early bug-hunting hours and keep secret chip files off public clouds.
- **Market Outlook.** MarketsandMarkets forecasts automotive chip-tool sales to grow from `$187.7M` in 2026 to `$657.0M` in 2031 (`23.2%` yearly growth).
- **Remaining Gaps.** Factories only trust incumbent sign-off tools, so startups still plug into Synopsys, Cadence, or Siemens at the finish line.

### Why Does Hand-Written Chip Math Lock Buyers Into One Silicon Vendor?

- **Root Problem.** Running large models fast requires hand-tuned math code for each chip type. Writing that code takes rare specialists months, trapping buyers inside one vendor's hardware.
- **Large Labs and Chip Makers.**
  - **Meta FAIR** built the **Code World Model** to predict how low-level code runs on real hardware.
  - **AMD** built a multi-worker optimizer for its chip math code languages.
  - Public benchmarks **KernelBench**, **KernelBook**, and **KernelLLM-8B** track `60,000+` submitted math routines.
  - **Kernel Foundry** (`arXiv:2605.30359`) reached `99%` correctness on automated math code tests.
- **Startups.**
  - **Gimlet Labs** builds automated chip math code and mixed-brand serving software. It split Meta's 816-billion-parameter Muse Spark Open model across two rival chip makers. An NVIDIA NVL72 rack (72 linked math chips) read the prompt. A Cerebras CS-3 wafer-scale chip (`21.6` petabytes per second on-chip memory speed) wrote the reply. Together, they reached `1,600+` tokens (word-pieces) per second.
- **Startup Edge.** Automated math writers cut chip porting from months to hours and match each serving step to the fastest chip.
- **Remaining Gaps.** Brand-new chips with thin manuals still stump generated code, and proving exact numerical matches across different chip math formats stays hard.

### Why Do Automated Try-Test-Keep Loops Beat Fixed Cloud Routing Rules?

- **Root Problem.** Server halls waste money when machines sit idle or traffic crowds a few racks. Fixed rules of thumb break whenever live traffic shifts suddenly.
- **Research and Lab Leaders.**
  - **UC Berkeley ADRS** (`arXiv:2510.06189`, `arXiv:2512.14806`) tests automated try-test-keep tools (`OpenEvolve`, `GEPA`, `ShinkaEvolve`). Programs edit short routing rules, test them in simulators, and keep winners. ADRS achieved `5×–13×` faster load balancing for multi-part models and cut spare-server cloud bills by `16%–35%` (`26%–35%` in multi-region runs).
  - **Google DeepMind AlphaEvolve** and open **CodeEvolve** (`arXiv:2510.14150`) use similar loops to discover routing and math rules.
  - Two 2026 conferences published `OptiKIT`, `BiScale` (power-aware serving), `TokenWeave`, and `HAT-MPI` (fast server messaging).
- **Startup Edge.** Try-test-keep loops write readable, custom routing rules fitted to a buyer's own traffic logs.
- **Remaining Gaps.** Offline simulators often miss sudden network jams, shared-lock waits, and surprise hardware failures in live shared clusters.

### Why Do Automated Code Tuners Need Strict Pre-Checks to Succeed in Large Firms?

- **Root Problem.** Large firms run millions of lines of aging code. Moving old code or cutting wasted processor work takes thousands of hours, yet noisy AI edits overwhelm human reviewers.
- **Large Tech Systems.**
  - **Google ECO** (`arXiv:2605.16517`) landed `6,400+` live commits at `>99.5%` success, saving `500,000` normalized processor cores per quarter. In a Java test update across `5,359` files, engineers accepted `87%` of edits unchanged.
  - **Google TF→JAX Multi-Agent** (`arXiv:2603.27296`) migrated old TensorFlow code to JAX `6.4×–8×` faster than manual experts.
  - **Google Mantis** reached `92%` precision finding real faults and security bugs.
- **Startups.**
  - **Rockfish Data** builds realistic synthetic operational datasets so firms test edits without exposing private customer logs.
  - **Conviva** monitors live speed across streaming and cloud fleets to catch slowdowns early.
- **Startup Edge.** Direct processor savings pay for code tuners quickly, while synthetic data and monitoring give ordinary firms clean test loops.
- **Remaining Gaps.** Most companies outside tech giants lack unified build systems and staged rollouts, causing unverified edits to flood reviewers.

### Why Do Power Grids and Local Weather Now Limit Data-Center Growth?

- **Root Problem.** Modern data centers draw city-scale electricity and shed intense heat. Coarse weather data forces expensive cooling overbuilding.
- **Large Labs and Open Groups.**
  - **WeatherNext 3** (`arXiv:2609.03582`) with open **SatWeave** and **PARDIG** gives `5×` finer map detail and `50%` lower rain error.
  - **Google Prometheus** plans 15-year cooling capacity per site to avoid costly overbuilding or heat outages.
  - **Open Compute Project 2026** set three physical standards: `1` gigawatt power-grid shifting, `800`-volt direct-current solid-state power transformers, and direct liquid cooling for hot racks.
  - **AlphaFold 2 and 3** predicted `200M+` 3D protein shapes. **AlphaGenome 2 and Atlas** cover `1` petabyte of data, `9` billion DNA letter changes, and `107M+` single-cell profiles.
- **Startup Edge.** Site-level software links local weather, grid prices, liquid cooling, and biology maps into daily operations.
- **Remaining Gaps.** Connecting server schedulers directly to electric utilities and cooling valves demands strict safety sign-off across electrical and software teams.

### Why Do Legal Risk and Live Outages Demand Signed Origin Records and Permission Gates?

- **Root Problem.** When learning software writes live code or chip layouts, firms face copyright exposure and sudden outage risk.
- **Policy and Safety Frameworks.**
  - **Computing Community Consortium (CCC)** warned in its November 2026 *Beyond Code* report that missing origin records create serious copyright and licensing risks. A **signed origin record** proves where every line came from.
  - **Cheng Tan's Level 1 to Level 4 Revision Authority** (`arXiv:2607.21659`) limits software workers strictly. Low levels only advise; higher levels make bounded live edits only after automated proofs pass.
  - **Partha Ranganathan's four adoption stages** (*Replicate → Recombine → Reimagine → Reinvent*) track how teams mature from manual habits to guarded self-tuning systems.
- **Startup Edge.** Independent checkers and signed origin logs let cautious enterprises adopt automated tools without failing legal audits.
- **Remaining Gaps.** No industry-wide standard yet stamps code and chip updates with tamper-proof verification receipts.

---

## Why Are Legacy Patent Walls Blocked While Independent Checkers Remain Open?

A realistic startup strategy separates zones guarded by incumbent patents and secret factory data from zones open to clean new ownership rights. Zero specific patent numbers are claimed here.

### Legacy Chip Vendors Hold Factory Sign-Off Through Private Physics Data and Patents

1. **Closed Physical Chip Placement and Wiring Tools.** Synopsys, Cadence, and Siemens hold decades of patents on chip placement, wiring, and timing sign-off. Rebuilding those tools invites lawsuits and takes years.
2. **Secret Wiring Lists and Factory Rule Files.** Confidential chip wiring lists and factory rule files sit behind strict secrecy contracts, blocking outsiders from training on real factory data.
3. **Light-Beam Server Switching Hardware.** Optical switches steer light beams between racks with tiny mirrors. Google accounts for `95%` of optical switch shipments, giving it live data and hardware patents newcomers cannot match.

### New Companies Win Around Sign-Off by Owning Automated Checkers and Portable Math

1. **Clean-Room Origin Logs and Signed Check Receipts.** Startups can patent tamper-proof receipts attached to every generated code edit or chip block, logging prompts, license checks, and passed tests.
2. **Mixed-Brand Chip Math Translators and Split Schedulers.** Chip makers optimize only for their own silicon. Neutral translators and split schedulers spanning NVIDIA, AMD, Cerebras, and custom chips create clean, defensible IP.
3. **Fast Rough Checker Plus Formal-Proof Hybrids.** Pairing fast rough checkers with strict mathematical proof tools directly solves Harvard CS249r's `C1` and `C3` limits above closed factory tools.
4. **Site-Specific Power, Cooling, and Grid Control.** Every data center faces unique power rates, weather, and liquid-cooling hardware. Coordinating `800`-volt limits, `1`-gigawatt grid shifting, and server queues builds defensible site-level IP.

---

## Why Independent Checkers, Portable Math, and Power Co-Design Are Still Wide Open

Every opportunity below is a planning estimate covering 2027 through 2031, not a measured result.

### Every Automated Optimizer Needs an Independent Checker It Cannot Edit

- **Why It Is Open.** The CCC November 2026 *Beyond Code* report flags major copyright risk, and Harvard CS249r (`P3`) forbids self-grading. No neutral auditor leads yet.
- **What a Startup Builds.** An independent checking service running formal tests on generated software and hardware code, issuing signed receipts proving origin, license safety, and passed checks.
- **Target Buyer.** Security chiefs, chip leads, and regulated automotive or defense suppliers.

### Portable Math Translators Break Single-Vendor Silicon Lock-In

- **Why It Is Open.** `AmberLJC/LLMSys-PaperList` shows translator and merged math code rising from `0.0%` to `10.2%`. Gimlet Labs proved mixed-brand split serving hits `1,600+` tokens per second, yet most firms stay locked into one chip maker.
- **What a Startup Builds.** An automated translator splitting any model across rival chip brands while proving matching math outputs.
- **Target Buyer.** Cloud providers, model labs, and large enterprises cutting serving spend and vendor lock-in.

### Open Synthetic Chip Datasets Unlock Research Blocked by Factory Secrets

- **Why It Is Open.** The NSF chip-tool workshop (`arXiv:2601.14541`) named missing public training data a top blocker because customer wiring lists stay legally sealed.
- **What a Startup Builds.** A clean-room factory generating verified synthetic hardware circuits and anonymized tool logs for license-safe training.
- **Target Buyer.** Chip startups, automotive silicon teams, and chip-tool vendors needing legal training data.

### Power Grids and Cooling Plants Now Limit Server Growth More Than Chip Speed

- **Why It Is Open.** Open Compute Project 2026 standards (`1` gigawatt grid shifting, `800`-volt transformers, liquid cooling) and `BiScale` show electricity now caps compute. Utilities, cooling plants, and server schedulers still run separate software.
- **What a Startup Builds.** One unified controller shifting server jobs in real time using weather forecasts, cooling heat, and electric rates.
- **Target Buyer.** Shared data-center operators, AI clouds, and regional power utilities.

### Live Automated Systems Need Auditable Permission Gates and Instant Fallbacks

- **Why It Is Open.** Google ECO saved `500,000` processor cores per quarter at `>99.5%` live success, yet firms outside tech giants lack safe permission wrappers. Cheng Tan's Level 1–4 framework (`arXiv:2607.21659`) defines rules, not a packaged product.
- **What a Startup Builds.** A policy gatekeeper wrapping code-writing tools to enforce Level 1–4 edit bounds, small-batch rollbacks, and required human approvals.
- **Target Buyer.** Engineering leaders modernizing aging software in banking, retail, and telecom.

---

## Why Does Each Market Pair One Physical Limit With One Open Opportunity?

| Market | Core Physical or Practical Limit | Established Vendor Edge | Startup Entry Point | Open Opportunity (2027–2031 Planning Estimate) |
| --- | --- | --- | --- | --- |
| Chip Design Tools | Slow sign-off (`C1`) and secret factory rules | Closed placement, wiring, and factory sign-off | Early spec-to-code and bug-hunting workers | Clean-room synthetic chip data and log trainers |
| Chip Math Code | Hand-coded single-brand math | Single-vendor chip libraries | Mixed-brand split serving and auto math code | Chip-neutral merged math translators |
| Cloud Scheduling | Simulator-to-live-cluster gap | Large live cluster logs | Try-test-keep search on customer traces | Joint server, cooling, and grid schedulers |
| Company Code | Missing unified test suites | Internal codebases and staged rollouts | Synthetic logs and live monitoring checks | Auditable Level 1–4 permission gatekeepers |
| Power and Science | Electricity and cooling caps | Large capital and custom hardware | Site-specific control software | Gigawatt grid and liquid-cooling co-schedulers |
| Legal and Checkers | Missing signed origin records (`C3`) | Legal teams and private audit trails | Neutral third-party proof checkers | Signed origin and verification ledgers |
