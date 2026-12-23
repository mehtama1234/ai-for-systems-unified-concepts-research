---
source_id: "frontier:google-enterprise-swe-and-tf-to-jax-2026"
title: "Google Enterprise Software Engineering Customization (ECO, JUnit) and Multi-Agent TensorFlow-to-JAX Migration"
authors: ["Kini et al. (Google, arXiv:2605.16517)", "Stoyan Nikolov, Partha Ranganathan et al. (Google, arXiv:2603.27296)"]
year: 2026
primary_sources:
  - "https://arxiv.org/abs/2605.16517"
  - "https://arxiv.org/abs/2603.27296"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Google Enterprise Software Engineering Customization and Multi-Agent TensorFlow-to-JAX Migration

## 1. Provenance and Scope
This excerpt summarizes verified findings from two 2026 Google engineering papers:
1. **Kini et al., "Customizing an LLM for Enterprise Software Engineering" (`arXiv:2605.16517`, May 2026):** Documents Gemini for Google (GfG), internal mid-training specialization, automated code efficiency optimization (ECO), and large-scale JUnit test migration.
2. **Stoyan Nikolov et al., "A Multi-agent AI System for Deep Learning Model Migration from TensorFlow to JAX" (`arXiv:2603.27296`, March 2026):** Documents a planner-orchestrator-coder multi-agent workflow for migrating production ML models from TensorFlow to JAX.

## 2. Enterprise Customization and Production Code Efficiency (`arXiv:2605.16517`)
- **Why general models fall short in enterprise repositories:** General-purpose coding models lack exposure to internal build rules, proprietary libraries, peer-review conventions, and production telemetry traces. In a blind A/B study with over 29,000 Google developers, the baseline Gemini model required more conversational turns to write valid internal imports and build targets.
- **Mid-training intervention:** Google injected a trillion-token internal engineering data mixture near the end of pretraining before supervised fine-tuning. The mixture includes:
  - Historical changelists (CLs) paired with natural-language descriptions and Critique code-review comments.
  - Multi-file fill-in-the-middle code contexts.
  - Multi-turn agentic trajectories reconstructing code search, file navigation, and diff edits.
  - Production optimization commits paired with Dapper distributed execution traces so the model learns runtime latency and CPU waste patterns invisible to static code checkers.
- **Developer A/B study results (>29,000 developers):** Developers using Gemini for Google (GfG) submitted 11%–14% more agent-assisted code changes than the control group, and the survival rate of accepted AI-generated code in final merged submissions rose by 16.80%. In this environment, over 75% of code is already drafted or written with AI assistance, making survival rate in final submissions a stricter measure than raw acceptance.
- **ECO (Efficient Code Optimizer):** An LLM-driven production optimizer targeting fleet CPU waste. Across 6,400+ submitted commits, ECO saved 500,000 normalized CPU cores per quarter while maintaining a >99.5% success rate through automated build, test, and review gates.
- **Large-scale JUnit migration:** An automated migration workflow updated 5,359 files (over 149,000 lines of code), with 87% of generated changes accepted unmodified by human reviewers.

## 3. Multi-Agent TensorFlow-to-JAX Migration (`arXiv:2603.27296`)
- **Engineering problem:** Although most new ML work at Google runs on JAX, thousands of production models remain in TensorFlow. Because TensorFlow and JAX differ in state handling, control flow, and execution semantics, manual migration requires hundreds of expert engineering years.
- **Planner-Orchestrator-Coder architecture:**
  - **AI Planner:** Combines deterministic static analysis with AI reasoning to split a complex model into small, ordered migration steps. Each step is scoped so a single coder agent produces code that compiles and runs tests in a valid intermediate state. Complex layers are split into dozens of small steps across related files.
  - **Orchestrator and Coder Agents:** Follow the step-by-step plan using AI-generated example playbooks rather than attempting a single massive rewrite.
  - **AI Judges and Quality Metrics:** When legacy components lack unit tests, structured quality checks and AI judges verify style, dependency rules, and behavioral fidelity.
- **Measured speedup:** Across commercial production workloads in Google's environment, the multi-agent system achieved a **6.4x to 8x speedup** over manual expert migration.

## 4. Core Systems Engineering Lesson
Both papers show that raw model intelligence is not enough for enterprise systems engineering. Speed and reliability come from pairing domain-adapted models with deterministic static analysis, narrow verifiable step boundaries, production execution traces (such as Dapper), and automated build-and-test gates that catch errors before human review.

## 5. Evidence Boundaries
- Results were measured inside Google's unified monorepo, Cider IDE, Critique review pipeline, and automated presubmit testing infrastructure. Organizations without strong automated test suites or unified build systems may see lower unmodified acceptance rates and slower verification cycles.
- Numerical figures for ECO (500,000 normalized CPU cores/quarter, 6,400+ commits, >99.5% success) and JUnit (5,359 files, 87% unmodified) reflect Google's reported internal production telemetry from `arXiv:2605.16517` and linked reporting.
