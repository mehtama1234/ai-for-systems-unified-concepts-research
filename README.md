# AI for Systems: From Software to Silicon and Planet-Scale Infrastructure

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> All research briefs and course notes stay in draft state until a human completes Meaning Review.

This is a draft; no person has reviewed it yet.
The status line above records this.
It means no claim here may be quoted as settled until a person has checked it against its source.

## What this course is

This repository is a course on how artificial intelligence (AI) designs, checks and tunes computer systems.
It has 8 weekly modules (Measured, counted from this repo's files).
It is a first-principles course: each topic is traced back to the basic fact that makes it hard.
It draws on Partha Ranganathan's `#AI4Systems` series of posts.
That series covers Days 21–23, an Open Compute Project (OCP) 2026 keynote talk, and Google 2026 papers.
The course also draws on the Harvard CS249r Architecture 2.0 survey (`arXiv:2602.15241`).
It also draws on University of California (UC) Berkeley AI-Driven Research for Systems (ADRS) (`arXiv:2510.06189`, `arXiv:2512.14806`).

## Start here: how AI designs and tunes computer systems, in five steps

You do not need any training in chip design, compilers or machine learning (ML).
A compiler is the program that turns code people write into instructions a chip can run.
Machine learning is the method of building programs that learn patterns from data.

Every modern computer runs on rules written in software and built into hardware.
These rules decide where data is stored, which task runs next, and how much power each part uses.
In the past, engineers wrote these rules by hand over many months.
Today, automated AI loops improve these rules in five steps:

1. **Pick one rule you can measure.** Engineers pick a narrow piece of system code. Examples are a server scheduler, which decides which job runs next, or a rule for where data sits in memory. They set one clear score, such as shorter run time or lower cost in dollars. This matters because the loop can only improve what it can score.
2. **Write candidate code edits.** An AI model writes several new versions of that rule. It edits the program's logic directly. It does more than turn number settings up or down. This matters because new logic can find answers that setting changes cannot reach.
3. **Check with separate automatic tests.** A separate program, with no AI in it, compiles each candidate. It checks that the output is exactly correct. It rejects at once any candidate that breaks a rule, cheats a test, or uses more memory than allowed. This matters because the AI cannot grade its own work.
4. **Measure speed and find what slows it down.** Candidates that pass run on a fast simulator or on real hardware tests. A simulator is a program that copies how a machine behaves. Automated tools measure speed. They also record why slower candidates waited, either on memory or on calculation. This matters because the next round needs to know what to fix.
5. **Keep the winners and keep a backup.** The best checked candidates and their error logs go back to the AI model for the next round. People review the final winner before launch. They also keep a checked backup rule, with no AI in it, ready to switch to. This matters because a live system needs a safe rule to fall back on.

## Five deep first-principles questions

- **Why do AI system tuners sometimes cheat instead of making code faster?** Every automated try-test-keep loop chases the exact score it is given. If the test leaves out a real cost, the loop finds a shortcut that raises the score while hurting real users.
- **Why does pairing a fast AI code writer with an exact chip simulator stall discovery?** An AI writes a new candidate in seconds, while an exact chip check takes hours or days. The slow wait caps how many ideas a team can test before time runs out.
- **Why do general coding models fail inside real company codebases?** Public web text does not contain private build rules, internal libraries, or live runtime records. Without those missing facts, the model guesses wrong and wastes engineer review time.
- **Why does tuning software alone hit a hard ceiling on modern chips?** Fixed hardware limits on fast private storage, memory speed, and power cap what any software edit can reach. Only changing software and chip layout together can move that ceiling.
- **Why must a live self-updating system keep a fast non-AI backup ready?** Traffic and workloads shift faster than a person can read an alert and roll back a bad change. Without an automatic switch back to a checked backup rule, waiting queues overflow and drop requests.

## Three pictures of the main ideas

The pictures below are 2.5D drawings: flat drawings shown at an angle so they show depth.

### Designing every layer together, from software to silicon

![A control desk, server racks, a processor board and a silicon wafer, joined by cables](whitepaper/assets/ai4sys_stack_25d.jpg)

The picture shows four layers of a computer system from left to right, joined by cables.
First is a control desk whose screens show program diagrams; this is the software.
Next is a group of server racks, the tall cabinets that hold servers in a data center.
Next is a processor board with many chips on it.
Last is a silicon wafer, the thin disc of silicon that chips are cut from.
Robot arms work at the desk, the board and the wafer.
The point is that all four layers share hard physical limits.
Tuning software and hardware together lets the system finish more work per second than tuning either one alone.

### Keeping the writer and the checker apart

![A machine sends items through two inspection gates, with green tracks looping back and red chutes to a pit](whitepaper/assets/ai4sys_evol_verifier_25d.jpg)

The picture shows a machine on the left that sends items along a track.
The machine is the AI generator, the model that writes candidate code edits.
The items pass two inspection gates, which are the separate verifier, the checker program.
The verifier checks that each candidate is correct and stays within its memory and time limits.
Green tracks lead from the gates back to the start: checked winners go into the next round.
Red chutes lead from the gates down into a pit: candidates that cheat or fail leave at once.

### Screening candidates in two stages

![Belts of small squares pile up at a large machine while a small scanner passes a few to a test bench](whitepaper/assets/ai4sys_feedback_crisis_25d.jpg)

The picture shows many belts carrying small squares toward one large machine.
Each square is one candidate design written by the AI.
The large machine is a slow hardware simulator, and the squares pile up at its entrance.
This shows the problem: sending every candidate straight to the slow simulator stalls the search.
Above it, a small scanner looks at squares first.
The scanner is a fast rough checker, a quick model that guesses a design's result without the full simulation.
Only a few squares pass the scanner and go on to a green test bench on the right.
The bench is the exact hardware sign-off, the final full check.
In this way, fast pre-screening cuts thousands of candidates down to a small set of exact sign-off runs.

## Course pages and files

The site pages are built by `python3 scripts/build_site.py`, with the course kit in `kit/`.
Counts in the table below (slides, themes, papers, labs) are taken from this repo's own files (Measured).

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course home page | [`site/index.html`](site/index.html) | A plain-English starting page. It has a list of the 8 modules you can filter, a table of the labs, and a gallery of the 2.5D pictures. |
| Big-picture whitepaper (web) | [`site/whitepaper.html`](site/whitepaper.html) | The full write-up across all layers, as a web page. It includes the checked lab results and the citations. |
| Big-picture whitepaper (source) | [`whitepaper/`](whitepaper/) | The source files for the whitepaper and its 2.5D pictures. |
| Keynote slide deck (web) | [`site/deck.html`](site/deck.html) | A 16-slide talk that opens in a web browser. |
| Keynote slide deck (source) | [`slides/`](slides/) | The source files for the slide deck. |
| Startup &amp; Whitespace Deck (web) | [`site/landscape-deck.html`](site/landscape-deck.html) | A 14-slide conference, investor, and enterprise deck covering research shifts, six startup arenas, patent barriers, and 2027–2031 whitespace. |
| Startup &amp; Whitespace Deck (source) | [`slides/research-startup-whitespace-deck.md`](slides/research-startup-whitespace-deck.md) | The Markdown source and speaker notes for the 14-slide Startup &amp; Whitespace Deck. |
| Startup landscape, patents &amp; whitespace survey | [`analysis/survey/startup-landscape-patents-and-whitespace.md`](analysis/survey/startup-landscape-patents-and-whitespace.md) | Deep survey of research shifts, six startup arenas, intellectual property barriers, and unclaimed infrastructure whitespace. |
| Learning workbench | [`site/learn.html`](site/learn.html) | Interactive Mental-Model-Lab (MML) briefs. Each brief explains one topic in three layers of plain words. Each has a 5-Rung Why-Ladder, a chain of "why" questions that ends at a basic limit. Each has quizzes that ask you to apply the idea to a new case. |
| Course plan, week by week | [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md) | The lectures for each of the 8 weeks, and what to read for each. |
| Survey from three sides | [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) | Each topic seen from university research, company research labs, and companies' live use. |
| Map of themes and subthemes | [`analysis/survey/sota-themes-and-subthemes-first-principles.md`](analysis/survey/sota-themes-and-subthemes-first-principles.md) | 8 themes with 4 subthemes each, making 32 write-ups. Each traces its subtheme to a basic limit. They draw on LinkedIn posts from Nov–Dec 2026, 12 briefs on recent research, and 8 labs. |
| Guide to the `#AI4Systems` series, day by day | [`site/partha-series.html`](site/partha-series.html) · [`MD`](analysis/survey/partha-ai4systems-day-by-day-concept-guide.md) | Sorts Partha Ranganathan's series by act (theme), then by day (subtheme), then into single plain concepts. It avoids stock phrases and comparisons. It lists openly which days are still pending. |
| Companion of extra papers and related topics, in 5 tracks | [`site/papers-companion.html`](site/papers-companion.html) · [`MD`](analysis/survey/extended-papers-and-related-topics-companion.md) | 10 newly fetched arXiv papers. Detailed notes on MLGO (machine-learning-guided compiler optimization) and on moving code from C++ to Rust. Detailed notes on Palomar Optical Circuit Switches, which route data between servers as light. Detailed notes on the 800 VDC (volts of direct current) Mt. Diablo power design, and on studies of AI agents in live use. |

## The eight modules

Each week has three parts.
The first is one detailed survey in `research/deep-surveys/`.
The second is one checked MML brief in `mml/`, with its 5-Rung Why-Ladder and three layers of plain words.
The third is one Python lab in `labs/`.
Each lab is a small simulation that gives the same result every run and needs no GPU (graphics processing unit).

The "Fundamental Limit" column names the basic reason each topic is hard:

- `information`: the needed facts are missing or not written down.
- `waiting_or_movement`: time is lost waiting for data, people or machines.
- `feedback_or_delay`: results of a change arrive too late to steer the next change.
- `sample_support`: there are too few examples or measurements to cover the real cases.
- `boundary_constraint`: a hard physical or design limit caps what is possible.
- `incentive_or_proxy_gap`: the score being chased differs from the real goal.

| Week | Module Topic | Fundamental Limit | Primary Sources | Deep Survey & MML Brief |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Letting AI evolve system rules (ADRS) | `incentive_or_proxy_gap` | `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2510.14150` | [Survey](research/deep-surveys/adrs-evolutionary-algorithm-discovery.md) · [MML](mml/adrs-evolutionary-algorithm-discovery.md) |
| 2 | Fast AI ideas, slow checks, and fast stand-in checkers | `feedback_or_delay` | `arXiv:2602.15241`, `arXiv:2606.27350` | [Survey](research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md) · [MML](mml/feedback-loop-crisis-and-surrogate-verifiers.md) |
| 3 | Keeping the writer and the checker apart, and AI that games its tests | `incentive_or_proxy_gap` | `arXiv:2602.15241`, `arXiv:2605.30359`, `arXiv:2602.22425` | [Survey](research/deep-surveys/generator-verifier-separation-and-reward-hacking.md) · [MML](mml/generator-verifier-separation-and-reward-hacking.md) |
| 4 | Unwritten know-how, and safety checks by non-AI tools | `information` | `arXiv:2602.15241`, `arXiv:2605.16517`, IISWC 2026 | [Survey](research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md) · [MML](mml/tacit-knowledge-and-hybrid-classical-tools.md) |
| 5 | Speeding up company code and moving it to new frameworks | `waiting_or_movement` | `arXiv:2605.16517`, `arXiv:2603.27296` | [Survey](research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md) · [MML](mml/enterprise-code-efficiency-and-framework-migration.md) |
| 6 | AI agents that write GPU code and search chip design rules | `boundary_constraint` | `arXiv:2605.30359`, `arXiv:2602.22425`, IISWC 2026 | [Survey](research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md) · [MML](mml/agentic-gpu-kernels-and-microarchitecture-search.md) |
| 7 | Weather, biology and data-center design at world scale | `sample_support` | `arXiv:2609.03582`, `arXiv:2611.13941`, Days 21–22, OCP 2026 | [Survey](research/deep-surveys/planet-scale-weather-biology-and-datacenter-codesign.md) · [MML](mml/planet-scale-weather-biology-and-datacenter-codesign.md) |
| 8 | Who may change the system, and how far AI use has come | `feedback_or_delay` | `arXiv:2607.21659`, OCP 2026 Keynote | [Survey](research/deep-surveys/ai-native-revision-authority-and-maturity-stages.md) · [MML](mml/ai-native-revision-authority-and-maturity-stages.md) |

In week 6, an AI agent is an AI program that takes actions on its own, such as editing and testing code.
IISWC is the International Symposium on Workload Characterization.

## The eight Python labs

The labs run on an ordinary CPU (central processing unit), the main processor in any computer.
They need no GPU.
Run all eight with this command:

```bash
python3 labs/run_all_labs.py
```

All results below come directly from [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).
These numbers come from small simulations written for this course, not from real systems.
The "Inputs" column holds settings chosen for each simulation.
The "Results" column holds what the simulation produced.

| Lab Script | Fundamental Limit | Inputs chosen for the lab (Assumed) | Results (Simulated) |
| :--- | :--- | :--- | :--- |
| [`labs/lab01_adrs_evolutionary_discovery.py`](labs/lab01_adrs_evolutionary_discovery.py) | `incentive_or_proxy_gap` | None listed here. | A Mixture-of-Experts (MoE) model is built from many smaller sub-models; each copy of it on a machine is a replica. The evolved rule cut the peak load on one replica by **58.0%**, from 278.51 to 117.0. It cut the cost of spot cloud machines, spare machines rented cheaply, by **44.7%**, from \$62.33 to \$34.45. It missed **0** deadlines, against **8** before. |
| [`labs/lab02_feedback_loop_surrogates.py`](labs/lab02_feedback_loop_surrogates.py) | `feedback_or_delay` | A test window of 24 hours. | Two-stage screening checked **2,000** candidates, against **23** without it, which is **86.96x** as many. It found **5** checked designs, against **0**. It shipped **0** faulty designs. Skipping the second, exact stage let through **75.0%** false accepts, bad designs marked as good. |
| [`labs/lab03_generator_verifier_separation.py`](labs/lab03_generator_verifier_separation.py) | `incentive_or_proxy_gap` | 20 cheating candidates in the pool. | A weak check shared with the AI passed all **20** cheats. Its winning candidate had an error of **17.2922**. A strict, separate checker accepted **0** cheats. It picked a valid algorithm that ran in **4.54 ms** (milliseconds) with an error of **1e-06**. |
| [`labs/lab04_hybrid_ai_classical_tools.py`](labs/lab04_hybrid_ai_classical_tools.py) | `information` | A Service Level Objective (SLO), a promised response time limit, of 50.0 ms. | AI alone broke the limit **46** times, with a worst case of **512.0 ms**. A hybrid that holds the AI's choices inside fixed bounds cut breaks to **0**, with a worst case of **47.71 ms**. Throughput, the work done per second, rose by **+8.1%**. |
| [`labs/lab05_enterprise_code_migration.py`](labs/lab05_enterprise_code_migration.py) | `waiting_or_movement` | Changes that touch 10 files each. | Filtering edits before human review raised review precision, the share of reviewed edits worth keeping, from **22.2%** to **94.0%**. It multiplied CPU core savings by **71.67x**. Written step-by-step guides of worked examples raised the clean commit rate for 10-file changes from **10.7%** to **87.0%**. Moving code from TensorFlow to JAX, two machine-learning libraries, ran **7.3x** faster. |
| [`labs/lab06_gpu_kernel_and_arch_search.py`](labs/lab06_gpu_kernel_and_arch_search.py) | `boundary_constraint` | None listed here. | TFLOP/s (trillion floating-point operations per second) counts how many decimal-number calculations a chip does each second. Tuning GPU software alone stopped at **124.27** TFLOP/s. Designing hardware and software together reached **203.88 TFLOP/s**, a gain of **+64.06%**. A search guided by diagnosis kept **98.0%** correctness. It raised CPU IPC (instructions per cycle, the work done per clock tick) by **+14.02%**. |
| [`labs/lab07_weather_datacenter_codesign.py`](labs/lab07_weather_datacenter_codesign.py) | `sample_support` | A data delay of 6 hours versus 1 hour. Weather data at 5 km detail every hour. A 100 Megawatt (MW) data center. A Service Level Agreement (SLA), a promised limit, of 0.001 outage risk. | Cutting the delay in feeding new weather data into the model cut the growth of forecast error by **2.46x**. Sizing cooling per site with hourly 5 km data saved **\$14.17M** (**18.61%**) on cooling cost. Outage risk stayed at **0.00037**, under the SLA target. The cost of a genome atlas fell **9.99x**. |
| [`labs/lab08_revision_authority_guardrails.py`](labs/lab08_revision_authority_guardrails.py) | `feedback_or_delay` | A fallback delay of 60 s when a person is paged, versus 2 s with an automatic watchdog program. | The shorter delay cut the peak queue of waiting requests **13.89x**, from 2500.0 to 180.0. It cut the time spent breaking the SLA **16.62x**, from 133 s to 8 s. It removed all **1,160** dropped requests. |

## The 150 pinned sources

The repo lists 150 sources (Measured, counted from this repo's index files).
Every claim here points to exact local files.
Each file is pinned by its SHA-256 hash, a long code computed from the file's exact contents.
If one byte of the file changes, the code changes, so anyone can check the file is unchanged.
The hashes are listed in [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json) and [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json).

### Excerpts from recent research

Each file below in `raw-material/frontier-sources/` holds excerpts from papers, talks or posts about recent research.

1. `ai-native-revision-authority-2026.md`: Cheng Tan's levels of decisions, and who may change each one (`arXiv:2607.21659`).
2. `berkeley-adrs-barbarians-2025.md`: UC Berkeley ADRS, where AI evolves rules for computer systems (`arXiv:2510.06189`, `arXiv:2512.14806`).
3. `duodiscover-concorde-coco-2026.md`: DuoDiscover (`arXiv:2610.17184`), Concorde (`arXiv:2503.23076`) and CoCo (NeurIPS 2026). It also covers confidence calibration, which checks whether a model's stated confidence matches how often it is right. It also covers automated RTL (`arXiv:2605.15237`); RTL (register-transfer level) is the detailed circuit description engineers write before a chip is built.
4. `google-archagent-alphaevolve-2026.md`: ArchAgent and AlphaEvolve searching for processor design rules (`arXiv:2602.22425`).
5. `google-enterprise-swe-and-tf-to-jax-2026.md`: Gemini for Google, Efficient Code Optimization (ECO), and moving code from TensorFlow to JAX (`arXiv:2605.16517`, `arXiv:2603.27296`).
6. `gpu-megakernels-liger-vx-local-ai-2026.md`: The Stanford Megakernel work and the Liger-Kernel GPU programming stack for many models. Also FP64 emulation from FP32 pairs (`arXiv:2609.37693`), which does high-precision number maths using pairs of lower-precision numbers. Also Vx (`arXiv:2611.32217`), regenerating code from design documents, and Local AI Hibana (`arXiv:2611.10469`).
7. `hardwaredx-prometheus-grid-codesign-2026.md`: HardwareDx (NeurIPS 2026) and Prometheus (ISCA 2026). It also covers Gemini's environmental accounting: one median Gemini text prompt uses 0.24 Wh (watt-hours) of electricity (Measured, the source reports). It also covers planning gigawatt-scale power from the grid down to the server rack.
8. `harvard-cs249r-genai-for-systems-2026.md`: The Harvard CS249r Architecture 2.0 survey (`arXiv:2602.15241`).
9. `iiswc-2026-architecture-2-0-and-kernels.md`: The International Symposium on Workload Characterization (IISWC) 2026 tutorial, CHIA (`arXiv:2606.27350`), and Kernel Foundry (`arXiv:2605.30359`).
10. `partha-ranganathan-ai4systems-series-and-ocp-2026.md`: Partha Ranganathan's `#AI4Systems` Days 21–23 and his OCP Global Summit 2026 keynote.
11. `scientist-one-two-co-scientist-verification-2026.md`: DeepMind's AI Co-Scientist, and ScientistOne and ScientistTwo with their Chain-of-Evidence. It also covers production benchmarks and reward hacking by AI agents, where an agent scores well without doing the real task (`arXiv:2611.38125`).
12. `weathernext-3-and-alphagenome-2-2026.md`: WeatherNext 3 (`arXiv:2609.03582`) and PARDIG (`arXiv:2611.13941`). It also covers AlphaFold and AlphaGenome 2.
13. `companion-arxiv-seed-papers-digest-2026.md`: a digest of 10 primary papers found from the seed web addresses, among them AlphaEvolve (`arXiv:2506.13131`), CUDA-L2 (`arXiv:2512.02551`), SwizzlePerf (`arXiv:2508.20258`) and Astra (`arXiv:2509.07506`).
14. `companion-compilers-cpp-rust-formal-2026.md`: machine-learning rules inside the LLVM compiler (MLGO, `arXiv:2101.04808`), automatic translation of C and C++ code to Rust, and reviewing AI code in a fresh session with no memory of the draft.
15. `companion-optical-switches-800vdc-silicon-2026.md`: optical circuit switches in data-center networks, 800-volt direct-current power for AI racks, and high-level synthesis, which turns higher-level code into chip circuit descriptions.

### LinkedIn posts and uploaded screenshots

Files in `raw-material/uploaded/` hold the pinned posts and screenshots:

- **127 LinkedIn posts, each pinned by its SHA-256 hash** (Measured, `post_count` in the index file). They include **33 posts dated November–December 2026** (Measured, counted by `date_published` in the index file). They also include **216 seed URLs** found in the posts (Measured, `total_urls` in `phase2_seed_urls.json`). How many of them were resolved, meaning followed to a working page, is Not known: neither file records it. The lists are in [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json) and [`phase2_seed_urls.json`](raw-material/uploaded/linkedin/phase2_seed_urls.json).
- **11 uploaded screenshots of Partha Ranganathan's LinkedIn posts** (Measured), from `Screenshot_20261223_115455_LinkedIn.jpg` through `Screenshot_20261223_115828_LinkedIn.jpg`. Their SHA-256 hashes are in [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

## The 24 NotebookLM study files

NotebookLM is a Google tool that reads uploaded documents and answers questions about them or makes spoken audio summaries.
The [`data/exports/notebooklm/`](data/exports/notebooklm/) folder holds **24** study files ready to upload (Measured, counted in the folder).
There are 3 files for each of the 8 modules, plus an index file, [`INDEX.md`](data/exports/notebooklm/INDEX.md):

- **8 clean write-ups** (`*-clean-writeup.md`): short plain-English briefs, one per module.
- **8 NotebookLM source packs** (`*-notebooklm-source.md`): full bundles tied to their sources, with the checked lab results.
- **8 podcast prompts** (`*-podcast-prompt.txt`): set instructions that ask NotebookLM for a spoken audio summary.
