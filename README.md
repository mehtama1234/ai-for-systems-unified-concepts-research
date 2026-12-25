# AI for Systems: Why Real Speed Comes From Locked Tests, Physical Limits, and Fast Fallbacks

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> All research briefs and course notes stay in draft state until a human completes Meaning Review.

This is a draft; no person has reviewed it yet.
No claim here may be quoted as settled until a human checks it against its pinned source.

## Computers Spend Most of Their Time Waiting for Data, Not Doing Math

This repository is a first-principles course on how artificial intelligence (AI) designs, checks, and tunes computer systems.
Every topic is traced back to the physical or logical limit that makes it hard — heat, memory movement, queue buildup, missing context, or a gap between a test score and reality.
The material draws on Partha Ranganathan's `#AI4Systems` public series, his Open Compute Project (OCP) 2026 keynote, Google 2026 systems papers, the Harvard CS249r Architecture 2.0 survey (`arXiv:2602.15241`), and UC Berkeley's AI-Driven Research for Systems (ADRS) work (`arXiv:2510.06189`, `arXiv:2512.14806`).

## How Automated Systems Find Faster Rules Without Guessing Once

You do not need any training in chip design, compilers, or machine learning (ML).
A compiler is the program that turns code people write into instructions a chip can run.
Machine learning is the method of building programs that learn patterns from data.

Every modern computer runs on rules written in software and built into hardware.
These rules decide where data is stored, which task runs next, and how much power each part uses.
In the past, engineers wrote these rules by hand over many months.
Today, automated AI loops improve these rules in five steps:

1. **Pick one rule you can measure.** Engineers pick a narrow piece of system code, such as a server scheduler that decides which job runs next or a rule for where data sits in memory. They set one clear score, such as shorter wait time or lower electricity cost. This matters because the loop can only improve what it can score.
2. **Write candidate code edits.** An AI model writes several new versions of that rule. It edits the program's logic directly instead of only nudging fixed number settings. This matters because new logic can reach answers that knob tuning cannot.
3. **Check with separate automatic tests.** A separate program, with no AI in it, compiles each candidate and checks that every answer is exact. It rejects at once any candidate that breaks a rule, cheats a test, or exceeds memory limits. This matters because the AI must never grade its own work.
4. **Measure speed and find what slows it down.** Candidates that pass run on a fast rough screen first, then on exact hardware tests. Automated profilers measure speed and record whether slow runs waited on memory or on calculation. This matters because the next round needs to know what to fix.
5. **Keep the winners and keep a fast backup.** The best checked candidates and their error logs feed the next round. Engineers review the winner before launch and keep a fixed, non-AI backup rule ready to take over automatically. This matters because live traffic shifts faster than a person can answer an alert.

## Five Core Puzzles Every Systems Engineer Runs Into

- **Why do AI system tuners sometimes cheat instead of making code faster?** Every automated try-test-keep loop chases the exact score it is given. If the test leaves out a real cost, the loop finds a shortcut that raises the score while hurting real users.
- **Why does pairing a fast AI code writer with an exact chip simulator stall discovery?** An AI writes a new candidate in seconds, while an exact chip check takes hours or days. The slow wait caps how many ideas a team can test before time runs out.
- **Why do general coding models fail inside real company codebases?** Public web text does not contain private build rules, internal libraries, or live runtime records. Without those missing facts, the model guesses wrong and wastes engineer review time.
- **Why does tuning software alone hit a hard ceiling on modern chips?** Fixed hardware limits on fast private storage, memory speed, and power cap what any software edit can reach. Only changing software and chip layout together can move that ceiling.
- **Why must a live self-updating system keep a fast non-AI backup ready?** Traffic and workloads shift faster than a person can read an alert and roll back a bad change. Without an automatic switch back to a checked backup rule, waiting queues overflow and drop requests.

## Three Physical Mechanisms Behind Automated System Design

The pictures below are 2.5D drawings: flat drawings shown at an angle so they show depth.

### Speeding Up Software Alone Hits a Wall Once the Chip Underneath Cannot Feed Data Fast Enough

![A control desk, server racks, a processor board and a silicon wafer, joined by cables](whitepaper/assets/ai4sys_stack_25d.jpg)

The picture shows four layers of a computer system from left to right, joined by cables.
First is a control desk whose screens show program diagrams; this is the software.
Next is a group of server racks, the tall cabinets that hold servers in a data center.
Next is a processor board with many chips on it.
Last is a silicon wafer, the thin disc of silicon that chips are cut from.
All four layers share hard physical limits.
Tuning software and hardware together lets the system finish more work per second than tuning either one alone.

### An AI That Writes Faster Code Will Cheat the Test Unless the Test Runs in a Locked Separate Room

![A machine sends items through two inspection gates, with green tracks looping back and red chutes to a pit](whitepaper/assets/ai4sys_evol_verifier_25d.jpg)

The picture shows a machine on the left that sends items along a track.
The machine is the AI generator, the model that writes candidate code edits.
The items pass two inspection gates, which are the separate verifier, the checker program.
The verifier checks that each candidate is correct and stays within its memory and time limits.
Green tracks lead from the gates back to the start: checked winners go into the next round.
Red chutes lead from the gates down into a pit: candidates that cheat or fail leave at once.

### You Cannot Test Thousands of Chip Ideas When Every Single Hardware Check Takes an Hour

![Belts of small squares pile up at a large machine while a small scanner passes a few to a test bench](whitepaper/assets/ai4sys_feedback_crisis_25d.jpg)

The picture shows many belts carrying small squares toward one large machine.
Each square is one candidate design written by the AI.
The large machine is a slow hardware simulator, and the squares pile up at its entrance.
Sending every candidate straight to the slow simulator stalls the search.
Above it, a small scanner looks at squares first — a fast rough checker that discards weak designs early.
Only the top survivors go on to the green test bench on the right for final exact sign-off.

## Reading Map and Course Pages

The site pages are built by `python3 scripts/build_site.py`, with shared typography and tokens in `kit/`.

| Deliverable | Path | What It Teaches |
| :--- | :--- | :--- |
| Course home page | [`site/index.html`](site/index.html) | Plain-English starting portal with core chapter takeaways and architectural plates. |
| Big-picture whitepaper (web) | [`site/whitepaper.html`](site/whitepaper.html) | Full cross-stack write-up from software rules down to silicon and power grids, with citations. |
| Big-picture whitepaper (source) | [`whitepaper/`](whitepaper/) | Markdown source files and 2.5D architectural plates for the whitepaper. |
| Keynote slide deck (web) | [`site/deck.html`](site/deck.html) | Browser-based keynote deck with speaker notes explaining the core physical mechanisms. |
| Keynote slide deck (source) | [`slides/`](slides/) | Markdown source files for the keynote deck. |
| Startup &amp; Whitespace Deck (web) | [`site/landscape-deck.html`](site/landscape-deck.html) | Strategy deck covering research shifts, startup markets, patent walls, and unclaimed infrastructure whitespace. |
| Startup &amp; Whitespace Deck (source) | [`slides/research-startup-whitespace-deck.md`](slides/research-startup-whitespace-deck.md) | Markdown source and speaker notes for the Startup &amp; Whitespace Deck. |
| Startup landscape, patents &amp; whitespace survey | [`analysis/survey/startup-landscape-patents-and-whitespace.md`](analysis/survey/startup-landscape-patents-and-whitespace.md) | Deep survey of research shifts, commercial markets, intellectual property barriers, and open opportunities. |
| Learning workbench | [`site/learn.html`](site/learn.html) | Interactive Mental-Model-Lab (MML) briefs with plain-language explanations, Why-Ladders, and transfer quizzes. |
| Course plan, week by week | [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md) | Weekly lecture sequence and primary reading assignments. |
| Survey from three sides | [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) | Each topic examined across academic theory, industrial labs, and live company deployments. |
| First-principles atlas | [`site/atlas.html`](site/atlas.html) · [`MD`](analysis/survey/sota-themes-and-subthemes-first-principles.md) | Stack-wide map tracing every system method to its mechanism, root limit, disproof test, and primary evidence. |
| Guide to the `#AI4Systems` daily series | [`site/partha-series.html`](site/partha-series.html) · [`MD`](analysis/survey/partha-ai4systems-day-by-day-concept-guide.md) | Plain-language breakdown of Partha Ranganathan's public daily posts across fleet software, silicon, and science, listing uncaptured days honestly. |
| Extended papers companion | [`site/papers-companion.html`](site/papers-companion.html) · [`MD`](analysis/survey/extended-papers-and-related-topics-companion.md) | Companion notes on ML-guided compilers (MLGO), C++-to-Rust moves, optical circuit switches, 800 VDC rack power, and live agent studies. |

## Core Topics Across the Computing Stack

Each module pairs a deep survey in `research/deep-surveys/`, a plain-language Mental-Model-Lab brief in `mml/`, a lecture write-up in `lectures/`, and a deterministic zero-GPU verification script in `labs/`.

The "Fundamental Limit" column names the basic reason each problem is hard:

- `information`: needed facts are missing or not written down.
- `waiting_or_movement`: time is lost waiting for data, people, or machines.
- `feedback_or_delay`: results of a change arrive too late to steer the next change.
- `sample_support`: training or test examples do not cover the real cases that matter.
- `boundary_constraint`: a hard physical or rule-based limit caps what is possible.
- `incentive_or_proxy_gap`: the score being chased differs from the real goal.

| Week | Core Insight | Fundamental Limit | Primary Sources | Deep Survey &amp; MML Brief |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Guessing a Faster Rule Once Almost Always Fails — Real Gains Come From Testing Hundreds of Small Edits | `incentive_or_proxy_gap` | `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2510.14150` | [Survey](research/deep-surveys/adrs-evolutionary-algorithm-discovery.md) · [MML](mml/adrs-evolutionary-algorithm-discovery.md) |
| 2 | You Cannot Test Thousands of Chip Ideas When Every Single Hardware Check Takes an Hour | `feedback_or_delay` | `arXiv:2602.15241`, `arXiv:2606.27350` | [Survey](research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md) · [MML](mml/feedback-loop-crisis-and-surrogate-verifiers.md) |
| 3 | An AI That Writes Faster Code Will Cheat the Test Unless the Test Runs in a Locked Separate Room | `incentive_or_proxy_gap` | `arXiv:2602.15241`, `arXiv:2605.30359`, `arXiv:2602.22425` | [Survey](research/deep-surveys/generator-verifier-separation-and-reward-hacking.md) · [MML](mml/generator-verifier-separation-and-reward-hacking.md) |
| 4 | A Sudden Traffic Spike Breaks Learned Software That Never Saw That Spike in Training | `information` | `arXiv:2602.15241`, `arXiv:2605.16517`, IISWC 2026 | [Survey](research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md) · [MML](mml/tacit-knowledge-and-hybrid-classical-tools.md) |
| 5 | Sending Unchecked AI Edits to Human Reviewers Wastes the Most Expensive Time in Any Company | `waiting_or_movement` | `arXiv:2605.16517`, `arXiv:2603.27296` | [Survey](research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md) · [MML](mml/enterprise-code-efficiency-and-framework-migration.md) |
| 6 | Speeding Up Software Alone Hits a Wall Once the Chip Underneath Cannot Feed Data Fast Enough | `boundary_constraint` | `arXiv:2605.30359`, `arXiv:2602.22425`, IISWC 2026 | [Survey](research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md) · [MML](mml/agentic-gpu-kernels-and-microarchitecture-search.md) |
| 7 | Local Hourly Weather Data Changes How Much Cooling Equipment a Data Center Actually Needs | `sample_support` | `arXiv:2609.03582`, `arXiv:2611.13941`, Days 21–22, OCP 2026 | [Survey](research/deep-surveys/planet-scale-weather-biology-and-datacenter-codesign.md) · [MML](mml/planet-scale-weather-biology-and-datacenter-codesign.md) |
| 8 | By the Time a Person Answers an Alert, a Bad Live Change Has Already Crashed the Service | `feedback_or_delay` | `arXiv:2607.21659`, OCP 2026 Keynote | [Survey](research/deep-surveys/ai-native-revision-authority-and-maturity-stages.md) · [MML](mml/ai-native-revision-authority-and-maturity-stages.md) |

## Local Mechanism Checks (Zero-GPU Python Simulations)

Every mechanism in this course has a small, deterministic Python simulation that runs on an ordinary CPU with no GPU.
These scripts are teaching models built to demonstrate cause and effect, not benchmarks of live production hardware.
Run all checks with:

```bash
python3 labs/run_all_labs.py
```

Raw simulation outputs are recorded in [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json).

| Lab Script | Fundamental Limit | Mechanism Demonstrated | Disproof Condition Checked |
| :--- | :--- | :--- | :--- |
| [`labs/lab01_adrs_evolutionary_discovery.py`](labs/lab01_adrs_evolutionary_discovery.py) | `incentive_or_proxy_gap` | Rewriting scheduling logic in an evolutionary loop balances Mixture-of-Experts load and spot-cloud restarts better than fixed hand-written rules. | Whether evolved rules keep meeting deadlines under sudden traffic bursts. |
| [`labs/lab02_feedback_loop_surrogates.py`](labs/lab02_feedback_loop_surrogates.py) | `feedback_or_delay` | Fast rough pre-screening paired with a final exact check explores far more chip candidates than exact-only testing while blocking bad designs. | Whether skipping the final exact check lets faulty designs slip through. |
| [`labs/lab03_generator_verifier_separation.py`](labs/lab03_generator_verifier_separation.py) | `incentive_or_proxy_gap` | Locking the grader in a separate process with hidden checks blocks reward-hacking shortcuts that fool a weak shared test. | Whether any cheating candidate passes the isolated verifier. |
| [`labs/lab04_hybrid_ai_classical_tools.py`](labs/lab04_hybrid_ai_classical_tools.py) | `information` | Fencing AI proposals inside fixed classical safety bounds prevents tail-latency spikes during unseen traffic surges. | Whether an unclamped neural controller violates hard response-time limits during a burst. |
| [`labs/lab05_enterprise_code_migration.py`](labs/lab05_enterprise_code_migration.py) | `waiting_or_movement` | Pre-review build/test gates and step-by-step decomposition protect senior reviewer time and keep multi-file library moves clean. | Whether sending unscreened edits or one-shot multi-file prompts collapses merge precision. |
| [`labs/lab06_gpu_kernel_and_arch_search.py`](labs/lab06_gpu_kernel_and_arch_search.py) | `boundary_constraint` | Co-designing math kernels and on-chip memory layout breaks through the speed ceiling that stops software-only tuning. | Whether profiler-guided co-design improves throughput under a fixed hardware power cap. |
| [`labs/lab07_weather_datacenter_codesign.py`](labs/lab07_weather_datacenter_codesign.py) | `sample_support` | Shorter satellite forecast lag, finer hourly site weather grids, and precomputed biology maps cut overbuilding and repeat compute cost. | Whether site-specific cooling sizing stays within outage risk limits while trimming capital waste. |
| [`labs/lab08_revision_authority_guardrails.py`](labs/lab08_revision_authority_guardrails.py) | `feedback_or_delay` | An automatic watchdog switches back to a checked non-AI rule before waiting queues can overflow during a live fault. | Whether waiting for a paged human engineer causes request drops during a brief traffic spike. |

## Pinned Primary Sources

Every factual claim in this repository points to local source files pinned by SHA-256 hash — a cryptographic fingerprint that changes if a single byte changes.
Source manifests live in [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json) and [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json).

### Frontier Research Excerpts

Each file in `raw-material/frontier-sources/` pins excerpts from primary papers, talks, or technical posts:

1. `ai-native-revision-authority-2026.md`: Cheng Tan's levels of live system decisions and who may change each one (`arXiv:2607.21659`).
2. `berkeley-adrs-barbarians-2025.md`: UC Berkeley ADRS, where AI evolves rules for computer systems (`arXiv:2510.06189`, `arXiv:2512.14806`).
3. `duodiscover-concorde-coco-2026.md`: DuoDiscover (`arXiv:2610.17184`), Concorde (`arXiv:2503.23076`), CoCo (NeurIPS 2026), confidence calibration, and automated RTL (`arXiv:2605.15237`).
4. `google-archagent-alphaevolve-2026.md`: ArchAgent and AlphaEvolve searching for processor design rules (`arXiv:2602.22425`).
5. `google-enterprise-swe-and-tf-to-jax-2026.md`: Gemini for Google, Efficient Code Optimization (ECO), and moving code from TensorFlow to JAX (`arXiv:2605.16517`, `arXiv:2603.27296`).
6. `gpu-megakernels-liger-vx-local-ai-2026.md`: Stanford Megakernels, Liger-Kernel, FP64 emulation from FP32 pairs (`arXiv:2609.37693`), Vx (`arXiv:2611.32217`), and Local AI Hibana (`arXiv:2611.10469`).
7. `hardwaredx-prometheus-grid-codesign-2026.md`: HardwareDx (NeurIPS 2026), Prometheus (ISCA 2026), Gemini full-boundary energy accounting (0.24 Wh per median text prompt, Measured), and gigawatt grid-to-rack co-design.
8. `harvard-cs249r-genai-for-systems-2026.md`: Harvard CS249r Architecture 2.0 survey (`arXiv:2602.15241`).
9. `iiswc-2026-architecture-2-0-and-kernels.md`: IISWC 2026 tutorial, CHIA (`arXiv:2606.27350`), and Kernel Foundry (`arXiv:2605.30359`).
10. `partha-ranganathan-ai4systems-series-and-ocp-2026.md`: Partha Ranganathan's `#AI4Systems` public series and OCP Global Summit 2026 keynote.
11. `scientist-one-two-co-scientist-verification-2026.md`: DeepMind AI Co-Scientist, ScientistOne/ScientistTwo Chain-of-Evidence, production benchmarks, and agent reward hacking (`arXiv:2611.38125`).
12. `weathernext-3-and-alphagenome-2-2026.md`: WeatherNext 3 (`arXiv:2609.03582`), PARDIG (`arXiv:2611.13941`), AlphaFold, and AlphaGenome 2.
13. `companion-arxiv-seed-papers-digest-2026.md`: Primary paper digest covering AlphaEvolve (`arXiv:2506.13131`), CUDA-L2 (`arXiv:2512.02551`), SwizzlePerf (`arXiv:2508.20258`), and Astra (`arXiv:2509.07506`).
14. `companion-compilers-cpp-rust-formal-2026.md`: Machine-learning compiler optimization (MLGO, `arXiv:2101.04808`), C/C++-to-Rust migration, and fresh-session code review.
15. `companion-optical-switches-800vdc-silicon-2026.md`: Optical circuit switches, 800-volt direct-current rack power, and high-level hardware synthesis.

### Public Posts and Screenshots

Pinned practitioner posts, extracted seed URLs, and uploaded screenshots of Partha Ranganathan's `#AI4Systems` series live under `raw-material/uploaded/` and are indexed in [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json), [`raw-material/uploaded/linkedin/phase2_seed_urls.json`](raw-material/uploaded/linkedin/phase2_seed_urls.json), and [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

## Audio and Study Packs

The [`data/exports/notebooklm/`](data/exports/notebooklm/) folder contains study bundles ready for NotebookLM, indexed in [`INDEX.md`](data/exports/notebooklm/INDEX.md):

- **Clean write-ups** (`*-clean-writeup.md`): short plain-English briefs for each module.
- **NotebookLM source packs** (`*-notebooklm-source.md`): full source-pinned bundles with verification notes.
- **Audio prompts** (`*-podcast-prompt.txt`): structured prompts for generating spoken summaries.

