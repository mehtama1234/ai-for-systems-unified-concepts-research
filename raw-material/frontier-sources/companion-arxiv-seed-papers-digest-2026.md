# Companion Frontier Brief: Verified arXiv Primary Papers Digest (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Queried directly from `https://export.arxiv.org/api/query` on 2026-12-23 against seed URLs pinned in `raw-material/uploaded/linkedin/phase2_seed_urls.json`.

## Summary of 10 Verified Primary Papers

1. **AlphaEvolve (`arXiv:2506.13131`, published 2025-06-16)** — Alexander Novikov, Ngân Vũ, Marvin Eisenberger, Emilien Dupont (Google DeepMind).
   - **Mechanism:** Runs an evolutionary loop where Large Language Models (LLMs) propose direct code edits and automated evaluators score correctness and speed.
   - **Verified outcomes:** Found a 48-multiplication algorithm for 4x4 complex matrix multiplication (improving on Strassen's 1969 record of 49), sped up a key Gemini training matrix-multiplication kernel by 23% (cutting overall Gemini training time by 1%), simplified a Tensor Processing Unit (TPU) Verilog arithmetic circuit, recovered 0.7% of Google's worldwide data-center compute capacity via scheduling heuristics, and improved Log-Structured Merge-tree (LSM) compaction.
   - **Primary limit:** `incentive_or_proxy_gap` — automated evolutionary search requires an exact, fast evaluator that cannot be tricked.

2. **CUDA-L2 (`arXiv:2512.02551`, published 2025-12-02)** — Songqiao Su, Xiaoya Li, Albert Wang, Guoyin Wang.
   - **Mechanism:** Pairs Large Language Models (LLMs) with Reinforcement Learning (RL) using real Graphics Processing Unit (GPU) execution speed as the reward signal to tune Half-precision General Matrix Multiply (HGEMM) CUDA kernels across 1,000 matrix-shape configurations.
   - **Verified outcomes:** Outperforms standard matrix-multiplication baselines such as `torch.matmul` and `cuBLAS` across tested configurations.
   - **Primary limit:** `boundary_constraint` — kernel speed hits hard register, shared-memory, and memory-bandwidth ceilings on each GPU generation.

3. **SwizzlePerf (`arXiv:2508.20258`, published 2025-08-27)** — Arya Tschand, Muhammad Awad, Ryan Swann, Kesavan Ramakrishnan.
   - **Mechanism:** Feeds workload memory-access patterns, hardware cache specifications, and filtered profiler counters into Large Language Models (LLMs) so the model chooses memory-tile swizzle patterns that avoid cache-bank conflicts.
   - **Primary limit:** `waiting_or_movement` — naive blind search wastes trials because GPU stalls come from memory-hierarchy layout rather than arithmetic count.

4. **Astra (`arXiv:2509.07506`, published 2025-09-09)** — Anjiang Wei, Tianran Sun, Yogesh Seenichamy, Hang Song.
   - **Mechanism:** Coordinates specialized coding, testing, and profiling agents in a closed loop to tune production GPU kernels for machine-learning serving and training.
   - **Primary limit:** `feedback_or_delay` — tuning requires repeated hardware profiling runs to separate real speedups from compiler noise.

5. **A3D (`arXiv:2605.15237`, published 2026-05-14)** — Abinand Nallathambi, Christopher Knight, Shantanu Ganguly, Wilfried Haensch.
   - **Mechanism:** Uses an autonomous multi-agent workflow over High-Level Synthesis (HLS) and Electronic Design Automation (EDA) tools to translate application workloads into custom hardware accelerator designs.
   - **Primary limit:** `feedback_or_delay` — synthesis and timing-closure runs take minutes to hours, limiting how many microarchitecture candidates can be tested.

6. **Accelerating Scientific Research with Gemini (`arXiv:2602.03837`, published 2026-02-03)** — David P. Woodruff, Vincent Cohen-Addad, Lalit Jain, Jieming Mao.
   - **Mechanism:** Documents human-AI collaboration case studies in theoretical computer science and mathematics where Gemini proposes proof steps, counterexamples, and tighter bounds that domain experts check line by line.
   - **Primary limit:** `information` — a model can draft plausible proof steps with subtle logical leaps unless an expert or formal proof checker audits every step.

7. **Why Do Multi-Agent LLM Systems Fail? (`arXiv:2503.13657`, published 2025-03-17)** — Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal (UC Berkeley).
   - **Mechanism:** Introduces the Multi-Agent System Failure Taxonomy (MAST) built from 1,600+ annotated execution traces across 7 Multi-Agent System (MAS) frameworks, grouping failures into specification/design flaws, inter-agent misalignment, and weak task verification.
   - **Primary limit:** `incentive_or_proxy_gap` — adding more agents often hurts accuracy when role boundaries and termination checks are vague.

8. **Measuring Agents in Production (`arXiv:2512.04123`, published 2025-12-02)** — Melissa Z. Pan, Negar Arabzadeh, Riccardo Cogo, Yuxuan Zhu.
   - **Mechanism:** Field study (MAP) combining 20 deep interviews and a survey of 86 practitioners operating deployed agents across 26 industries.
   - **Verified finding:** Production teams favor constrained workflows, deterministic guardrails, and clear human escalation over open-ended autonomous loops.
   - **Primary limit:** `boundary_constraint` — live business latency, audit, and safety rules restrict how much autonomy teams can grant.

9. **Speed at the Cost of Quality: Cursor AI in Open-Source Projects (`arXiv:2511.04427`, published 2025-11-06)** — Hao He, Courtney Miller, Shyam Agarwal, Christian Kästner (CMU).
   - **Mechanism:** Causal difference-in-differences study measuring open-source repositories before and after adopting the Cursor AI coding assistant.
   - **Verified finding:** Short-term commit velocity rises, while static-analysis warnings and code complexity also climb over time if review gates stay unchanged.
   - **Primary limit:** `incentive_or_proxy_gap` — optimizing for lines merged per week increases long-term maintenance cost unless complexity and defect checks gate merges.

10. **Barbarians at the Gate: How AI is Upending Systems Research (`arXiv:2510.06189`, published 2025-10-07)** — Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li (UC Berkeley).
    - **Mechanism:** Defines AI-Driven Research for Systems (ADRS): generate diverse candidate algorithms and score them with an independent, exact systems verifier.
    - **Primary limit:** `incentive_or_proxy_gap` — discovery quality is capped by the fidelity of the automated verifier.
