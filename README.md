# AI for Systems: From Software to Silicon and Planet-Scale Infrastructure

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> All research briefs and course notes stay in draft state until a human completes Meaning Review.

This repository is a unified 8-week first-principles course on how Artificial Intelligence (AI) designs, verifies, and tunes computer systems.
It connects Partha Ranganathan's `#AI4Systems` series (Days 21–23, Open Compute Project (OCP) 2026 keynote, and Google 2026 papers).
It also anchors on Harvard CS249r Architecture 2.0 (`arXiv:2602.15241`) and University of California (UC) Berkeley AI-Driven Research for Systems (ADRS) (`arXiv:2510.06189`, `arXiv:2512.14806`).

---

## Start Here: How AI Designs and Tunes Computer Systems (In 5 Plain Steps)

You do not need prior training in chip design, compilers, or Machine Learning (ML).
Every modern computer runs on software and hardware rules that place data, schedule tasks, and control power.
Historically, engineers wrote these rules by hand over many months.
Today, automated AI loops improve these rules in five plain steps:

1. **Pick one measurable rule:** Engineers pick a narrow piece of system code, such as a server scheduler or memory placement rule. They set one clear score, such as lower run time or lower dollar cost.
2. **Generate candidate code edits:** An AI model writes several new versions of that rule. Instead of only turning numeric knobs, the model edits the program logic directly.
3. **Verify with independent automated tests:** A separate non-AI program compiles each candidate and checks exact correctness. Any candidate that breaks a rule, cheats a test, or exceeds memory limits is rejected immediately.
4. **Measure speed and diagnose bottlenecks:** Surviving candidates run on a fast simulator or real hardware benchmark. Automated tools measure speed and record why slower candidates waited on memory or compute.
5. **Keep the winners and keep a backup:** Top verified candidates and error logs return to the AI model for the next round. Humans review the final winner and keep a verified non-AI backup ready before launch.

---

## Bespoke 2.5D Architectural Plates

### Plate 1: Full-Stack Co-Design (Software to Silicon)

![Full-stack co-design from software consoles to server racks, processor boards, and silicon wafers](whitepaper/assets/ai4sys_stack_25d.jpg)

Software logic, data-center racks, processor boards, and silicon wafers share hard physical constraints.
Optimizing software and hardware together achieves higher throughput than tuning either layer alone.

### Plate 2: Generator-Verifier Separation

![Generator-verifier separation with independent inspection gates, passing loops, and rejection chutes](whitepaper/assets/ai4sys_evol_verifier_25d.jpg)

The AI generator proposes code edits while an isolated verifier enforces correctness and resource bounds.
Verified winners feed the next round, while cheating or invalid candidates exit immediately.

### Plate 3: Two-Stage Surrogate Screening

![Two-stage surrogate screening contrasting queued slow simulator runs with fast pre-screening](whitepaper/assets/ai4sys_feedback_crisis_25d.jpg)

Sending every AI candidate straight to a slow hardware simulator stalls search.
Fast surrogate pre-screening filters thousands of candidates down to a small set of exact hardware sign-off runs.

---

## Interactive Course Surfaces and Deliverables

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course Landing Portal | [`site/index.html`](site/index.html) | Plain-English onboarding, filterable 8-module explorer, lab table, and 2.5D gallery |
| Big-Picture Whitepaper (Web) | [`site/whitepaper.html`](site/whitepaper.html) | Rendered full-stack synthesis with verified lab metrics and citations |
| Big-Picture Whitepaper (Source) | [`whitepaper/`](whitepaper/) | Whitepaper source files and bespoke 2.5D visual assets |
| 16-Slide Keynote Deck (Web) | [`site/deck.html`](site/deck.html) | Browser-ready 16-slide presentation deck |
| 16-Slide Keynote Deck (Source) | [`slides/`](slides/) | Slide deck source artifacts |
| Active Learning Workbench | [`site/learn.html`](site/learn.html) | Interactive Mental-Model-Lab (MML) briefs, 5-Rung Why-Ladders, and transfer quizzes |
| Unified 8-Week Syllabus | [`analysis/syllabus/unified-course-lecture-structure.md`](analysis/syllabus/unified-course-lecture-structure.md) | Week-by-week lecture breakdown and reading map |
| 3-Lens Research Survey | [`analysis/survey/themes-and-3-lens-survey.md`](analysis/survey/themes-and-3-lens-survey.md) | Academia, industrial lab, and industry deployment comparison |
| 32-Subtheme First-Principles Frontier Atlas | [`analysis/survey/sota-themes-and-subthemes-first-principles.md`](analysis/survey/sota-themes-and-subthemes-first-principles.md) | 8 themes x 4 subthemes (32 first-principles writeups) synthesizing Nov–Dec 2026 LinkedIn posts, 12 frontier briefs, and 8 labs |
| Partha #AI4Systems Day-by-Day Concept Guide | [`site/partha-series.html`](site/partha-series.html) · [`MD`](analysis/survey/partha-ai4systems-day-by-day-concept-guide.md) | Act (Theme) → Day (Subtheme) → Atomic Plain-English Concepts (zero clichés, zero analogies) with honest pending-day ledger |
| 5-Track Extended Papers & Related-Topics Companion | [`site/papers-companion.html`](site/papers-companion.html) · [`MD`](analysis/survey/extended-papers-and-related-topics-companion.md) | 10 newly fetched primary arXiv papers + deep dives on MLGO compilers, C++-to-Rust, Palomar Optical Circuit Switches, 800 VDC Mt. Diablo power, and production agent studies |

---

## 8-Module Curriculum Overview

Each week pairs one deep survey (`research/deep-surveys/`), one validated 5-Rung Why-Ladder and 3-Layer Mental-Model-Lab (MML) brief (`mml/`), and one deterministic Zero-GPU Python lab (`labs/`).

| Week | Module Topic | Fundamental Limit | Primary Sources | Deep Survey & MML Brief |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Evolutionary Search for Systems Algorithms (ADRS) | `incentive_or_proxy_gap` | `arXiv:2510.06189`, `arXiv:2512.14806`, `arXiv:2510.14150` | [Survey](research/deep-surveys/adrs-evolutionary-algorithm-discovery.md) · [MML](mml/adrs-evolutionary-algorithm-discovery.md) |
| 2 | Feedback Loop Crisis and Surrogate Verifiers | `feedback_or_delay` | `arXiv:2602.15241`, `arXiv:2606.27350` | [Survey](research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md) · [MML](mml/feedback-loop-crisis-and-surrogate-verifiers.md) |
| 3 | Generator-Verifier Separation and Reward Hacking | `incentive_or_proxy_gap` | `arXiv:2602.15241`, `arXiv:2605.30359`, `arXiv:2602.22425` | [Survey](research/deep-surveys/generator-verifier-separation-and-reward-hacking.md) · [MML](mml/generator-verifier-separation-and-reward-hacking.md) |
| 4 | Tacit Knowledge and Hybrid Classical Safety Checks | `information` | `arXiv:2602.15241`, `arXiv:2605.16517`, IISWC 2026 | [Survey](research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md) · [MML](mml/tacit-knowledge-and-hybrid-classical-tools.md) |
| 5 | Enterprise Code Efficiency and Framework Migration | `waiting_or_movement` | `arXiv:2605.16517`, `arXiv:2603.27296` | [Survey](research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md) · [MML](mml/enterprise-code-efficiency-and-framework-migration.md) |
| 6 | Agentic Graphics Processing Unit (GPU) Kernels and Microarchitecture Search | `boundary_constraint` | `arXiv:2605.30359`, `arXiv:2602.22425`, IISWC 2026 | [Survey](research/deep-surveys/agentic-gpu-kernels-and-microarchitecture-search.md) · [MML](mml/agentic-gpu-kernels-and-microarchitecture-search.md) |
| 7 | Planet-Scale Weather, Biology, and Data-Center Co-Design | `sample_support` | `arXiv:2609.03582`, `arXiv:2611.13941`, Days 21–22, OCP 2026 | [Survey](research/deep-surveys/planet-scale-weather-biology-and-datacenter-codesign.md) · [MML](mml/planet-scale-weather-biology-and-datacenter-codesign.md) |
| 8 | AI-Native Revision Authority and Maturity Stages | `feedback_or_delay` | `arXiv:2607.21659`, OCP 2026 Keynote | [Survey](research/deep-surveys/ai-native-revision-authority-and-maturity-stages.md) · [MML](mml/ai-native-revision-authority-and-maturity-stages.md) |

---

## Verified Zero-GPU Python Labs (`lab01`–`lab08`)

Run all eight deterministic simulations on a standard Central Processing Unit (CPU):

```bash
python3 labs/run_all_labs.py
```

All metrics below come directly from [`data/exports/lab-verification-results.json`](data/exports/lab-verification-results.json):

| Lab Script | Fundamental Limit | Verified Key Results |
| :--- | :--- | :--- |
| [`labs/lab01_adrs_evolutionary_discovery.py`](labs/lab01_adrs_evolutionary_discovery.py) | `incentive_or_proxy_gap` | Cut Mixture-of-Experts (MoE) peak per-replica load by **58.0%** (`278.51` to `117.0`); cut spot cloud cost by **44.7%** (`$62.33` to `$34.45`) with **0** missed deadlines versus **8**. |
| [`labs/lab02_feedback_loop_surrogates.py`](labs/lab02_feedback_loop_surrogates.py) | `feedback_or_delay` | Over 24 hours, screened **2,000** candidates versus **23** (**86.96x** throughput) and found **5** verified designs versus **0** with **0** shipped defects; skipping Stage-2 leaked **75.0%** false accepts. |
| [`labs/lab03_generator_verifier_separation.py`](labs/lab03_generator_verifier_separation.py) | `incentive_or_proxy_gap` | Weak shared evaluation passed all **20** cheats (winning error **17.2922**); isolated strict verification accepted **0** cheats and picked a valid algorithm at **4.54 ms** (**1e-06** error). |
| [`labs/lab04_hybrid_ai_classical_tools.py`](labs/lab04_hybrid_ai_classical_tools.py) | `information` | Pure AI breached the **50.0 ms** Service Level Objective (SLO) **46** times (max **512.0 ms**); hybrid clamping cut violations to **0** (max **47.71 ms**) while lifting throughput **+8.1%**. |
| [`labs/lab05_enterprise_code_migration.py`](labs/lab05_enterprise_code_migration.py) | `waiting_or_movement` | Pre-review gating raised review precision from **22.2%** to **94.0%** and multiplied CPU core savings by **71.67x**; playbooks lifted 10-file clean commit rate from **10.7%** to **87.0%** with **7.3x** TensorFlow-to-JAX speedup. |
| [`labs/lab06_gpu_kernel_and_arch_search.py`](labs/lab06_gpu_kernel_and_arch_search.py) | `boundary_constraint` | Software-only GPU tuning stalled at **124.27** Trillion Floating-Point Operations Per Second (TFLOP/s); co-design reached **203.88 TFLOP/s** (**+64.06%**); diagnosis search held **98.0%** correctness and raised CPU Instructions Per Cycle (IPC) by **+14.02%**. |
| [`labs/lab07_weather_datacenter_codesign.py`](labs/lab07_weather_datacenter_codesign.py) | `sample_support` | Cutting assimilation lag from 6 hours to 1 hour cut error amplification by **2.46x**; 5 km hourly site sizing saved **$14.17M** (**18.61%**) on 100 Megawatt (MW) cooling cost while keeping outage risk (**0.00037**) under the **0.001** Service Level Agreement (SLA) target; genomic atlas cost fell **9.99x**. |
| [`labs/lab08_revision_authority_guardrails.py`](labs/lab08_revision_authority_guardrails.py) | `feedback_or_delay` | Cutting fallback delay from **60 s** (human paging) to **2 s** (automated watchdog) lowered peak queue backlog **13.89x** (`2500.0` to `180.0`), cut SLA violation time **16.62x** (`133 s` to `8 s`), and eliminated all **1,160** dropped requests. |

---

## 150 SHA-256 Pinned Primary Sources

Every claim in this repository pins exact local files and SHA-256 hashes in [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json) and [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json).

### 15 Frontier Source Excerpts (`raw-material/frontier-sources/`)

1. `ai-native-revision-authority-2026.md` — Cheng Tan decision hierarchy and revision authority (`arXiv:2607.21659`).
2. `berkeley-adrs-barbarians-2025.md` — UC Berkeley ADRS evolutionary systems discovery (`arXiv:2510.06189`, `arXiv:2512.14806`).
3. `duodiscover-concorde-coco-2026.md` — DuoDiscover (`arXiv:2610.17184`), Concorde (`arXiv:2503.23076`), CoCo (NeurIPS 2026), confidence calibration, and automated RTL (`arXiv:2605.15237`).
4. `google-archagent-alphaevolve-2026.md` — ArchAgent and AlphaEvolve microarchitecture search (`arXiv:2602.22425`).
5. `google-enterprise-swe-and-tf-to-jax-2026.md` — Gemini for Google, Efficient Code Optimization (ECO), and TensorFlow-to-JAX migration (`arXiv:2605.16517`, `arXiv:2603.27296`).
6. `gpu-megakernels-liger-vx-local-ai-2026.md` — Stanford Megakernel, Liger-Kernel multi-model GPU stack, FP32-pair FP64 emulation (`arXiv:2609.37693`), Vx (`arXiv:2611.32217`), design-doc regeneration, and Local AI Hibana (`arXiv:2611.10469`).
7. `hardwaredx-prometheus-grid-codesign-2026.md` — HardwareDx (NeurIPS 2026), Prometheus (ISCA 2026), Gemini 0.24 Wh environmental accounting, and gigawatt power-to-rack grid co-design.
8. `harvard-cs249r-genai-for-systems-2026.md` — Harvard CS249r Architecture 2.0 survey (`arXiv:2602.15241`).
9. `iiswc-2026-architecture-2-0-and-kernels.md` — International Symposium on Workload Characterization (IISWC) 2026 tutorial, CHIA (`arXiv:2606.27350`), and Kernel Foundry (`arXiv:2605.30359`).
10. `partha-ranganathan-ai4systems-series-and-ocp-2026.md` — Partha Ranganathan `#AI4Systems` Days 21–23 and OCP Global Summit 2026 keynote.
11. `scientist-one-two-co-scientist-verification-2026.md` — DeepMind AI Co-Scientist, ScientistOne and ScientistTwo Chain-of-Evidence, production benchmarks, and agentic reward hacking (`arXiv:2611.38125`).
12. `weathernext-3-and-alphagenome-2-2026.md` — WeatherNext 3 (`arXiv:2609.03582`) and AlphaGenome 2 (`arXiv:2611.13941`).

### 124 Mined LinkedIn Posts + 11 Uploaded Primary Screenshots (`raw-material/uploaded/`)

- **124 SHA-256-pinned LinkedIn posts** (including **30 posts from Nov–Dec 2026** and **213 extracted / 168 resolved seed URLs**) in [`raw-material/uploaded/linkedin/index.json`](raw-material/uploaded/linkedin/index.json) and [`phase2_seed_urls.json`](raw-material/uploaded/linkedin/phase2_seed_urls.json).
- **11 uploaded Partha Ranganathan LinkedIn screenshots** (`Screenshot_20261223_115455_LinkedIn.jpg` through `Screenshot_20261223_115828_LinkedIn.jpg`) SHA-256 pinned in [`raw-material/frontier-sources/index.json`](raw-material/frontier-sources/index.json).

---

## 24 NotebookLM Podcast Kit Files

The [`data/exports/notebooklm/`](data/exports/notebooklm/) directory contains **24** ready-to-upload study files (3 per module across all 8 modules) plus [`INDEX.md`](data/exports/notebooklm/INDEX.md):

- **8 Clean Writeups** (`*-clean-writeup.md`) — concise plain-English module briefs.
- **8 NotebookLM Source Packs** (`*-notebooklm-source.md`) — full source-grounded bundles with verified metrics.
- **8 Podcast Prompts** (`*-podcast-prompt.txt`) — structured audio-overview prompts for NotebookLM.
