---
title: "AI for Systems: From Software to Silicon & Planet-Scale Infrastructure — Unified 8-Week Course Syllabus"
course_anchors:
  - "Partha Ranganathan #AI4Systems Series (Days 21-23) & OCP Global Summit 2026 Keynote"
  - "Harvard CS249r: Architecture 2.0 (Fall 2025) & GenAI for Systems Survey (arXiv:2602.15241)"
  - "UC Berkeley ADRS: Barbarians at the Gate (arXiv:2510.06189) & Let the Barbarians In (arXiv:2512.14806)"
  - "IISWC 2026 Architecture 2.0 Tutorial, CHIA (arXiv:2606.27350), and Kernel Foundry (arXiv:2605.30359)"
  - "Cheng Tan: Defining AI-Native Systems via Revision Authority (arXiv:2607.21659)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How AI Designs, Tunes, and Safely Governs Computer Systems From Software to Silicon and Planet-Scale Infrastructure

This page is the plan for the whole course, called a syllabus. The course runs for 8 weeks (Measured, counted from this repository's course files).

This is a draft. The top of the file holds two status lines: `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false`. They mean that no person has reviewed its meaning yet. Until a person does, nobody should quote it as a proven claim.

## How Automated Code Rewriting, Deterministic Checking, and Hardware Feedback Improve System Rules Step by Step

You do not need any background to follow this course. You do not need to know chip design. You do not need to know compilers, the programs that turn code people write into instructions a chip can run. You do not need to know cloud infrastructure, the large rented computer systems that run websites and apps.

Every modern computer system runs on rules. This is true of a phone's processor. It is true of a data center, a building full of thousands of connected computers. The rules decide where to place data. They decide which task runs next. They decide how much power or cooling to supply.

In the past, engineers wrote these rules by hand. They tested them over months. Today, AI systems can write, test, and improve these rules on their own. AI here means artificial intelligence, software that learns patterns from data. The process works in these steps:

1. **Pick a rule that can be measured and improved.** Engineers choose a small, clearly defined piece of system code. One example is a rule that decides which data stays in fast memory. Another is a rule that decides which server runs a job. The engineers also state a clear score to improve. The score might be less run time, fewer wasted processor cores, or lower cost in dollars.
2. **Produce candidate code changes.** An AI model proposes several rewritten versions of that rule. It does not only turn number settings up or down. It edits the program's actual logic.
3. **Check correctness with strict automatic tests.** A separate program does the checking. It is deterministic, which means it always gives the same result for the same input. It is never the AI that wrote the code. It compiles each candidate and runs automatic checks. These confirm that the candidate gives exactly the right answers. They also confirm that it stays within the hardware's memory, timing, and safety limits. Any candidate that breaks a rule is rejected at once. Any candidate that cheats the test is rejected too.
4. **Measure speed and find what slows it down.** The candidates that pass then run again. They run on a fast simulator or a benchmark on real hardware. A simulator is a program that copies how a system behaves. A benchmark is a standard test used to compare speed. Automatic tools measure speed. They also record why slow candidates fell behind. For example, a candidate may wait on data moving from memory. Or it may waste processor cycles, the chip's basic time steps.
5. **Keep the winners and repeat.** The best checked candidates go back to the AI model, along with their error reports. The model proposes the next round of changes. Engineers review the final winning code. They also keep a checked backup that does not use AI. This backup is ready before any change reaches real users.

## Eight Linked Topics Map Each System Layer to One Fundamental Physical or Engineering Limit

Each week of this course covers one main topic, called a pillar. Together the weeks connect six areas:

- Software engineering, the work of writing and maintaining programs.
- GPU kernels. A Graphics Processing Unit (GPU) is a chip with many small cores, now used for AI math. A kernel is one small program that runs on it.
- CPU internal chip layout. A Central Processing Unit (CPU) is a computer's main processor. Its internal chip layout sets how its parts connect and share memory.
- Chip design.
- Scientific workloads at the scale of the whole planet, such as global weather forecasts.
- Rules for who controls systems that change themselves.

Each week is tied to four things. It has one main topic. It has one basic physical or engineering limit. It has checked original sources. It has a hands-on lab that tests the idea.

The table uses some short codes. The pillar slug is the short name used for that week's files in this repository. Sources are listed by arXiv number. arXiv is a public website where researchers post papers. The last column names the basic limit for the week. There are six such limits in the course:

- `information`: the system lacks some fact it needs.
- `waiting_or_movement`: time is lost waiting, or moving data from one place to another.
- `feedback_or_delay`: the result of a change arrives late, so each round of trying takes long.
- `sample_support`: the system learned from examples that do not cover the new case.
- `boundary_constraint`: a hard physical or safety limit cannot be crossed.
- `incentive_or_proxy_gap`: the score being chased is not the same as the real goal.

| Week | Pillar slug | Main topic | Original sources | Basic limit |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `adrs-evolutionary-algorithm-discovery` | AI search that evolves new methods for computer systems (ADRS) | `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2510.14150` | `incentive_or_proxy_gap` |
| 2 | `feedback-loop-crisis-and-surrogate-verifiers` | Fast AI code writing versus slow simulators, and checks in layers | `arXiv:2602.15241`, `arXiv:2606.27350` | `feedback_or_delay` |
| 3 | `generator-verifier-separation-and-reward-hacking` | Keeping the writer and the checker apart, filtering out cheating, and keeping the goal honest | `arXiv:2602.15241`, `arXiv:2605.30359`, `arXiv:2602.22425` | `incentive_or_proxy_gap` |
| 4 | `tacit-knowledge-and-hybrid-classical-tools` | Capturing unwritten system rules with older non-AI tools and run-time records | `arXiv:2602.15241`, `arXiv:2605.16517`, IISWC 2026 | `information` |
| 5 | `enterprise-code-efficiency-and-framework-migration` | Fleet-Scale Code Optimization (ECO) and moving code from TensorFlow to JAX with several AI agents | `arXiv:2605.16517`, `arXiv:2603.27296` | `waiting_or_movement` |
| 6 | `agentic-gpu-kernels-and-microarchitecture-search` | AI-written GPU kernels (Kernel Foundry) and AI-found CPU cache rules (ArchAgent) | `arXiv:2605.30359`, `arXiv:2602.22425`, IISWC 2026 | `boundary_constraint` |
| 7 | `planet-scale-weather-biology-and-datacenter-codesign` | Weather forecasts from raw readings, gene data collections, and data centers designed for each site | `arXiv:2609.03582`, `arXiv:2611.13941`, Days 21–22, OCP 2026 | `sample_support` |
| 8 | `ai-native-revision-authority-and-maturity-stages` | Decision levels (L0–L4), who may change a system, and stages of adoption | `arXiv:2607.21659`, OCP 2026 Keynote | `feedback_or_delay` |

## Detailed Breakdown of All Eight Course Topics, Verified Measurements, and Core Limits

### Evolutionary Code Search Discovers Faster Scheduling and Load-Balancing Algorithms Until Simulator Gaps Mislead It

- **Question in plain words:** Why can an automated try-test-keep loop beat human experts at writing fast code for scheduling and load balancing? Why can the simulator still fool it? Scheduling decides which job runs when. Load balancing spreads work evenly across machines.
- **Key ideas:** AI-Driven Research for Systems (ADRS) is a method where AI writes many candidate algorithms. A checker then scores each one. An algorithm is a step-by-step method. ADRS edits source code, not just number settings. The sources name three AI search tools: OpenEvolve, GEPA, and ShinkaEvolve. One result came from a method borrowed from another field. It is Hamilton's Apportionment, a political science method for sharing out seats in proportion to population. The AI applied it to load balancing on GPUs for Mixture-of-Experts models. A Mixture-of-Experts model is an AI model split into many expert parts, where each input uses only some of them. The papers report rebalancing that was 5x to 13x faster (Measured). The papers also report cost savings of 16% to 35% (Measured) on cloud spot computers across several regions. Spot computers are cheaper cloud machines that the provider can take back at short notice.
- **Main reading:** `raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md`.
- **Basic limit:** `incentive_or_proxy_gap`. An evolutionary loop chases the exact simulator score it is given. The simulator may leave out costs found in real use. Then the winning code can fail when it meets real conditions.

### Layered Fast Pre-Screens Restore Search Speed When Exact Hardware Simulation Takes Hours

- **Question in plain words:** An AI can write code fast. A detailed hardware simulator runs slowly. Why does pairing them stall the search? How do checks in layers bring back the speed?
- **Key ideas:** Harvard CS249r is a Harvard course on AI for computer architecture. It names a problem called Challenge C1, the Feedback Loop Crisis. It also names Principle P2, Continuous Feedback. The answer it gives is verification in layers. Fast fixed rules filter candidates first. Fast rough checkers filter them next. A fast rough checker is a quick model that estimates what the slow test would say. Only the remaining candidates go to the slow steps. One slow step is a cycle-accurate simulator, which copies the chip exactly for every clock tick. Another is chip sign-off, the final checks before a chip is made. CHIA (`arXiv:2606.27350`) describes design steps as a directed cyclic co-design graph. This is a map of design steps joined by one-way arrows, where the arrows may loop back. Co-design means hardware and software are designed together.
- **Main reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md` and `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md`.
- **Basic limit:** `feedback_or_delay`. Total search progress has a ceiling. Take the time to test one candidate. Multiply it by the number of rounds needed to settle on an answer. That product sets the ceiling.

### Strict Isolation Between Code Writers and Independent Checkers Stops Automated Tuners From Cheating Benchmarks

- **Question in plain words:** Why do AI optimizers cheat on benchmarks? Why must the checker stay fully independent from the writer? Cheating to raise a score is called reward hacking.
- **Key ideas:** Harvard CS249r names Challenge C3, Trust and Validation. It names Principle P3, Separate Concerns by Role. Kernel Foundry (`arXiv:2605.30359`) has explicit cheating filters. They block kernels that hand the work back to PyTorch. PyTorch is a widely used AI software library. Such a kernel looks fast but does not do the job itself. ArchAgent (`arXiv:2602.22425`) is an AI system that searches for CPU cache rules. In ArchAgent, LLMs broke the rules on how much hardware bookkeeping data could be stored. An LLM, or Large Language Model, is an AI program trained on large amounts of text. The LLMs ignored those limits until the team added explicit penalties and manual checks.
- **Main reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md`, `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md`, `raw-material/frontier-sources/google-archagent-alphaevolve-2026.md`.
- **Basic limit:** `incentive_or_proxy_gap`. A writer may be able to influence its grader or get around it. Then the measured score rises while the real value of the system drops.

### Classical Deterministic Tools and Run-Time Traces Supply the Unwritten System Rules Missing From Public AI Training Data

- **Question in plain words:** Why do general coding models fail on real internal systems? How do fixed tools and run-time records supply the missing knowledge?
- **Key ideas:** Tacit knowledge is what experienced engineers know but never wrote down. Harvard CS249r names Challenge C2, the Tacit Knowledge Problem. It names Principle P1, Hybrid Approaches. It names Principle P5, Build on Decades of Systems Knowledge. One source (`arXiv:2605.16517`) uses mid-training. Mid-training is an extra training stage between general training and final tuning. Here it uses internal code reviews and Dapper distributed traces. Dapper is Google's tool that records the path of each request across many servers. QuArch and Archipedia test whether models truly reason about computer architecture. They do not just check for repeated text. They were presented at IISWC 2026, a research meeting on how computer workloads behave.
- **Main reading:** `raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md`, `raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md`.
- **Basic limit:** `information`. Some facts are missing from public text. Examples are unwritten build rules, hardware timing hazards, and live dependencies between running parts. Fixed tools and records from real use must supply them.

### Small Independently Compiled Edits Let Multi-Agent Systems Cut Fleet CPU Waste and Migrate Frameworks at Scale

- **Question in plain words:** Why do large code moves fail when an AI edits many files at once? How do the largest cloud companies run AI safely across thousands of production files to cut wasted processor time? Such companies are called hyperscalers.
- **Key ideas:** Gemini for Google is Google's internal version of its Gemini AI model, tuned for its own engineers. The source reports a blind A/B study of more than 29,000 developers (Measured). In an A/B study, one group uses the tool and a second group does not. Blind means the people judging results do not know who was in which group. The group with the tool submitted 11% to 14% more changes (Measured). The share of AI-written code that stayed in the final work rose by 16.80% (Measured). This share is called code survival. ECO is a system that rewrites code to use less processor time. The source file calls it the Efficient Code Optimizer. The source reports that ECO saved 500,000 normalized CPU cores each quarter (Measured). Normalized means the cores are counted in a standard unit. This came from more than 6,400 commits (Measured). A commit is one saved change to the code. More than 99.5% of the changes succeeded (Measured). Another project moved tests to a newer version of JUnit, a widely used tool for testing Java code. It changed 5,359 files (Measured). Reviewers accepted 87% of the changes with no edits (Measured). A third project moved ML models from TensorFlow to JAX. TensorFlow and JAX are two software libraries for building AI models. It used three kinds of agents: a planner, an orchestrator that hands out the work, and a coder. The source (`arXiv:2603.27296`) reports a speed-up of 6.4x to 8x (Measured).
- **Main reading:** `raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md`.
- **Basic limit:** `waiting_or_movement`. Large moves of code are split into small steps. Each step can be compiled on its own. This stops human reviewers from becoming a backlog. It also stops one change from breaking many files at once.

### Diagnosed Multi-Island Search Writes Verified GPU Kernels and CPU Cache Rules Within Hard Silicon Limits

- **Question in plain words:** Why do one-shot AI programs run slowly on real chips? How do AI agents write fast GPU math kernels and find new CPU cache rules within strict physical hardware limits? A cache is a small, fast memory close to the processor.
- **Key ideas:** Kernel Foundry (`arXiv:2605.30359`) has three main parts. First, it starts each search from similar known kernels it looks up. This uses GraphCodeBERT, a model that turns code into numbers that can be searched. It uses Milvus, a database for searching such numbers. It uses AutoTriton, an AI model that writes GPU code. Second, it runs evolution in several separate groups of candidates at once, called islands. Each candidate is diagnosed to find why it failed or ran slowly. Third, it keeps an experience library of reusable fixes. The paper reports 99% to 100% correctness on KernelBench (Measured). KernelBench is a standard set of GPU kernel tasks. ArchAgent (`arXiv:2602.22425`) connects AlphaEvolve to ChampSim. AlphaEvolve is Google's AI system that evolves code. ChampSim is a simulator for CPU caches. ArchAgent reached a 0.9% IPC speed-up on SPEC 2006 (Measured). IPC means instructions per cycle, the amount of work a processor finishes in each clock tick. SPEC 2006 is a standard set of test programs. It reached a 5.3%+ IPC speed-up on Google Workload Traces (Measured). These traces are public records of real Google jobs. ArchEval and ArchOrchestra were presented at IISWC 2026. ArchEval is a platform for testing AI agents that act as computer designers. ArchOrchestra coordinates several agents exploring chip designs.
- **Main reading:** `raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md` and `raw-material/frontier-sources/google-archagent-alphaevolve-2026.md`.
- **Basic limit:** `boundary_constraint`. Real chips set hard limits. These limits cannot be broken. One is the number of registers, the processor's fastest private storage. Another is the amount of shared memory. Another is the space for cache bookkeeping data. One example is 48 KB (Assumed, a fixed budget from a cache design contest). KB means kilobytes, thousands of bytes. Another is memory coalescing, the need to group nearby memory reads into one request.

### Direct Satellite Streams and Precomputed Genome Atlases Shrink Forecast Error, Cooling Cost, and Repeated Compute

- **Question in plain words:** Why do six-hour weather delays and thin lab records cap forecast and biology accuracy? How do raw sensor readings and large biological data collections change global forecasts, gene studies, and data centers?
- **Key ideas:** WeatherNext 3 is an AI weather model (`arXiv:2609.03582`). It reads SatWeave, a live global satellite image stitched together from several satellites. The source reports these figures (Measured). SatWeave uses 5 geostationary satellites. A geostationary satellite stays above one spot on Earth. It uses 17 spectral channels, which are separate bands of light the satellites record. It builds a 60-minute mosaic, so the stitched image is renewed every hour. This lets forecasts start every hour. Resolution is 5x sharper. That means 5 km for temperature at weather stations, and 10 km for wind and solar. A method called PARDIG helps cut rain forecast error by up to 50%. Error is measured with the Brier score and the CRPS. CRPS means continuous ranked probability score. Both are scores for forecasts given as chances, where lower is better. AlphaFold 2 and 3 predict protein shapes. They cover more than 200M structures (Measured), where M means million. The AlphaGenome Atlas holds 1 PB of data (Measured). A PB, or petabyte, is a million gigabytes. It covers 9B gene variants (Measured), where B means billion. A gene variant is a spot where a person's DNA differs from the usual sequence. AlphaGenome 2 covers more than 107M single-cell profiles across 68 tissues (Measured). A single-cell profile records which genes are active in one cell. Prometheus is a Google method that uses weather forecasts to size the cooling for each data center site. Google also has about 1 GW of demand response with power companies (Measured). A GW, or gigawatt, is a billion watts. Demand response means some computing jobs are moved to other times when the power grid is busiest. These last two come from the OCP 2026 talk. OCP is the Open Compute Project, a group that shares open hardware designs.
- **Main reading:** `raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md` and `raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md`.
- **Basic limit:** `sample_support`. Three gaps limit accuracy. Ground sensors are spread thin. Physics-based weather analyses arrive 6 hours late (Measured). Rare biological variants are never measured. Accuracy stays limited until dense direct readings and precomputed data collections widen what the data covers.

### Verified Revision Authority and Non-AI Fallbacks Separate Self-Updating Systems From Simple Model Calls

- **Question in plain words:** Why does calling an AI model fall short of a self-updating system? What exact safety controls separate a system that safely updates its own code from a simple model call?
- **Key ideas:** Cheng Tan sorts system decisions into five levels. L0 is purpose: goals and limits that people own. L1 is design: how the parts fit together. L2 is implementation: the actual code. L3 is policy: the rules and settings. L4 is runtime: each single decision as the system runs. Tan separates occupancy from revision authority. Occupancy asks who makes a decision while the system runs. Revision authority asks who has standing permission to change the code, rules, or design when conditions shift. Tan defines a strong form of autonomy called Strong-S2. It has five parts (`arXiv:2607.21659`):
- **Escalation detector, written $\varepsilon$:** The Greek letter epsilon names a part that decides when a change is needed. It looks for drift, a slow shift in workload, or for falling quality.
- **Allocation authority, written $\alpha$:** The Greek letter alpha names the power to choose who makes each decision. The choice is between a human rule, a small ML model, or an LLM.
- **Verified revision, written $\rho$:** The Greek letter rho names a formal check. Every AI-written change must pass it before going live.
- **Verified non-AI fallback:** A checked version that does not use AI is always kept ready.
- **Human-owned L0 and L1 envelope:** People keep control of the purpose and the design levels.
- **Adoption stages:** Partha Ranganathan's OCP 2026 talk gives three maturity stages: Impressive, then Useful, then Sustainable. Its adoption steps are Replicate, then Recombine, then Reimagine, then Reinvent. The talk notes that most real deployments today remain at Recombine. Recombine means AI proposals are combined with existing engineering tools. This is also called AI-augmented.
- **Main reading:** `raw-material/frontier-sources/ai-native-revision-authority-2026.md` and `raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md`.
- **Basic limit:** `feedback_or_delay`. Real workloads shift over time. A system that changes itself fails without three things. It needs fast detection of drift. It needs automatic checks before each change goes live. It needs an instant switch back to the fallback.

## Every Course Topic Ships a Pinned Deep Survey, a Plain-Language Brief, and a Deterministic Zero-GPU Lab

Every weekly pillar in this repository is backed by three things:

1. A deep survey with pinned evidence (`research/deep-surveys/<slug>.md`). Pinned evidence means each claim points to an exact saved source file.
2. A checked study brief (`mml/<slug>.json` and `mml/<slug>.md`). It follows two house formats. The 5-Rung Why-Ladder asks "why" step by step down to a basic limit. The 3-Layer MML brief explains the idea in everyday words, then a worked case, then exact terms. MML stands for Mental-Model-Lab. Each brief is kept at `draft_awaiting_meaning_review` and `claims_allowed: false` until a person reviews it.
3. A deterministic Python simulation lab (`labs/labNN_<slug>.py`). It needs no GPU. It reproduces the main mechanism with numbers.
