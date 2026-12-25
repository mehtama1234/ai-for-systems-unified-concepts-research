# Companion Guide to the Extended Papers and Related Topics

Draft status: `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

This is a draft. No person has reviewed its meaning yet. Until a person reviews it, nobody should quote it as a proven claim.

Writing rule for this page: everyday words first. Each technical term is explained the first time it appears. Each abbreviation is spelled out on first use.

## What this guide covers

This guide adds to a series of LinkedIn posts by Partha Ranganathan. LinkedIn is a public social network for work. The series is called `#AI4Systems`. It ran as one post a day for 25 days (Measured). Its subject is how artificial intelligence (AI) can help design and run computer systems.

The guide adds 10 research papers (Measured). Each paper was newly downloaded from arXiv. arXiv is a public website where researchers post papers, often before formal review. Each paper is a primary source. A primary source is the original paper, not a summary of it.

The guide also adds deeper notes on five related topics:

- Compilers. A compiler is the program that turns code people write into instructions a chip can run.
- Moving old code into a memory-safe language. A memory-safe language stops a program from reading or writing memory it should not touch.
- Optical circuit switches. These are network switches that steer light between glass fibers.
- Power racks that run on 800-Volt Direct Current (800 VDC).
- Studies of AI agents running in real use. An AI agent is an AI program that takes steps on its own, such as running tools or editing files.

The guide has 5 tracks (Measured). A track is one group of related ideas. Together the tracks hold 18 single ideas, called concepts (Measured).

The series status is as follows. 21 days and anchor posts are saved in this repository and checked (Measured: count of the saved days listed in this file). An anchor post is a post that frames the series, such as the kickoff post. Days 1, 6, 19, 24, and 25 are not saved yet. They stay marked as pending until someone saves them.

### How to read each concept

Each concept has the same parts:

- **Anchor:** where the idea comes from. This is a track name or an arXiv paper number and date.
- **What happens:** what the system does, step by step.
- **Why it works:** the cause behind the result.
- **Why it breaks:** the condition that makes the idea fail.
- **How to prove it wrong:** a test whose result could show the explanation is false.
- **Verified source:** the file in this repository where the source is recorded.

The tag in brackets after each heading names the basic limit behind the idea. There are six such limits:

- `information`: the system lacks some fact it needs.
- `waiting_or_movement`: time is lost waiting, or moving data or energy from one place to another.
- `feedback_or_delay`: the result of a change arrives late, so each round of trying takes long.
- `sample_support`: the system learned from examples that do not cover the new case.
- `boundary_constraint`: a hard physical or safety limit cannot be crossed.
- `incentive_or_proxy_gap`: the score being chased is not the same as the real goal.

## Saved posts and honest gaps in the series record

- **Why must every study note pin an exact local file instead of quoting short social links?** Short links break or hide behind sign-in walls. Without saved local copies and hash checks, nobody can verify numbers or separate real posts from guesses.

This track keeps an honest record of the series. 21 days and anchor posts are checked by their SHA-256 hash (Measured). The five missing days are tracked in the open. Nobody guesses their content.

A **SHA-256 hash** is a fixed string of letters and digits computed from a file's exact contents. If one character in the file changes, the hash changes. So a saved hash proves which exact file was read.

### Saved days versus pending days

- **Fundamental Limit:** `information`
- **Anchor:** Coverage audit.
- **What happens:** 21 posts and anchor posts from the series are saved in this repository (Measured). Each saved file has its exact SHA-256 hash recorded. Days 1, 6, 19, 24, and 25 are marked pending.
- **Why it works:** Each summary points to one exact saved file. So no post can be left out without anyone noticing. A summary also cannot invent claims for a post that was never downloaded.
- **Why it breaks (`information`):** A team may fill in missing days from memory. A team may also rely on someone else's recap. Then errors enter the course material. Those errors spread into the labs that are built on that material.
- **How to prove it wrong:** Run a hash check. Compare every cited day against `raw-material/uploaded/linkedin/index.json`. Fail the build if any cited day has no saved file.
- **Verified source:** The saved record is in `site/partha-series.html` and `raw-material/uploaded/linkedin/index.json`. That index holds 124+ LinkedIn posts collected by a script (Measured). The "+" means 124 or more.

### Following short links to the original papers

- **Fundamental Limit:** `waiting_or_movement`
- **Anchor:** Source checking.
- **What happens:** LinkedIn posts hide links to papers behind `lnkd.in` short links. A short link is a brief web address that forwards the reader to the real address. This repository's collection script followed 170 short links (Measured). They led to 216 direct web addresses of research and engineering pages (Measured).
- **Why it works:** Reading the original paper gives the exact hardware numbers. It also gives the test conditions. It gives the warnings about where the method fails. Short social posts leave these details out.
- **Why it breaks (`waiting_or_movement`):** Short links can stop working over time. They can also forward to a page that needs a sign-in. Then nobody else can repeat the check. This happens if the paper's details were not recorded right away.
- **How to prove it wrong:** Check all 82 main source addresses in `phase2_seed_urls.json` again (Measured). Count how many still open a record that can be checked. Such records live on arXiv, ACM, IEEE, or Springer. ACM is the Association for Computing Machinery. IEEE is the Institute of Electrical and Electronics Engineers. Both run research libraries. Springer is a science publisher.
- **Verified source:** Recorded in `raw-material/uploaded/linkedin/phase2_seed_urls.json` and `raw-material/frontier-sources/companion-arxiv-seed-papers-digest-2026.md`.

## Newly downloaded papers on chips and fast GPU code

- **Why do AI-written GPU programs slow down when moved to a different chip?** Fast code is tuned to one chip's exact private storage, memory layout, and wait times. When a newer chip changes those physical limits, old tuning misses the mark.

This section explains the papers taken from the links in Partha's posts. The papers date from 2025 and 2026. It covers the papers about chips and fast code, while the later section covers the rest of the 10 papers.

Some terms used across this section:

- A **Graphics Processing Unit (GPU)** is a chip with many small cores. It was built to draw images. It is now used to run AI math.
- A **kernel** is one small program that runs on a GPU. It does one math job, such as multiplying two tables of numbers.
- A **matrix** is a table of numbers. Multiplying matrices is the main math step in AI models.
- A **Large Language Model (LLM)** is an AI program trained on large amounts of text. It can write text and code.

### CUDA-L2: training an AI to write GPU matrix kernels

- **Fundamental Limit:** `boundary_constraint`
- **Anchor:** arXiv:2512.02551, December 2025.
- **What happens:** CUDA-L2 trains an LLM to write matrix kernels. It uses Reinforcement Learning (RL). RL is a training method where the model tries actions and gets a score for each try. Here the score is how fast the kernel actually runs on a real GPU. Training covers 1,000 matrix sizes (Measured, the paper reports). The numbers are half-precision. Half-precision numbers take less memory than standard numbers, which saves memory and time.
- **Why it works:** Timing on real hardware teaches the model three choices. It learns tile sizes, which set how big a block of the matrix each group of cores handles. It learns register blocking, which keeps numbers in a core's fastest private storage, called registers. It learns the order in which to load data from memory. The paper reports that the resulting kernels beat `cuBLAS` and `torch.matmul` on many sizes. `cuBLAS` is the GPU maker's hand-tuned math library. `torch.matmul` is the matrix multiply in the PyTorch AI software. These two are the baselines, the standard versions used for comparison.
- **Why it breaks (`boundary_constraint`):** A kernel is tuned for one GPU's number of registers and its cache size. A cache is a small, fast memory close to the cores. A newer GPU may have different amounts of each. Then the tuned kernel can run slower on it.
- **How to prove it wrong:** Take the best CUDA-L2 kernels. Compile them for a different GPU design without tuning them again. Measure how much slower they run, in percent, against `cuBLAS` on that GPU.
- **Verified source:** Su et al., `arXiv:2512.02551` (2025-12-02), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### SwizzlePerf: picking memory layouts using hardware facts

- **Fundamental Limit:** `waiting_or_movement`
- **Anchor:** arXiv:2508.20258, August 2025.
- **What happens:** SwizzlePerf gives an AI model exact facts about the GPU. These include the shape of the cache and the step size between memory reads, called the stride. They also include selected readings from a profiler. A profiler is a tool that counts events inside the chip while code runs. The model uses these facts to pick a swizzle layout for shared memory. Shared memory is fast memory that a group of GPU cores use together. A swizzle layout reorders where each value is stored. The goal is to avoid bank conflicts. Shared memory is split into banks. A bank conflict happens when several cores ask the same bank at once and must wait in turn.
- **Why it works:** The hardware counts show the model where the chip is waiting on memory. So the model does not try changes at random. It edits the code that causes the waiting.
- **Why it breaks (`waiting_or_movement`):** The profiler counts can be noisy. They can also miss key waits, such as L2 cache thrashing. The L2 cache is a second, larger cache. Thrashing means data is pushed out of it and fetched again over and over. Then the model tunes the wrong loop. It misses the real cause of slowness.
- **How to prove it wrong:** Run SwizzlePerf twice with the same number of tries. Give it the hardware counts in one run and remove them in the other. Record the difference in speed-up.
- **Verified source:** Tschand et al., `arXiv:2508.20258` (2025-08-27), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Astra: several AI agents tuning GPU kernels in a loop

- **Fundamental Limit:** `feedback_or_delay`
- **Anchor:** arXiv:2509.07506, September 2025.
- **What happens:** Astra splits the work of writing a GPU kernel across separate AI agents. One agent writes code. One agent tests that the answers are correct. One agent measures speed on the hardware. They repeat this until the measured speed stops rising.
- **Why it works:** Writing code, checking correctness, and timing are kept apart. So one bad edit cannot spoil the whole search.
- **Why it breaks (`feedback_or_delay`):** Each round must compile the code and time it on a GPU. That takes real clock time. Slow measuring rounds limit how many trial kernels can finish each hour.
- **How to prove it wrong:** Use many different operation sizes. Measure the total GPU-hours spent for each 1% cut in run time (Assumed). Check whether the search costs more than tuning by hand.
- **Verified source:** Wei et al., `arXiv:2509.07506` (2025-09-09), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### A3D: AI agents that design hardware accelerators

- **Fundamental Limit:** `feedback_or_delay`
- **Anchor:** arXiv:2605.15237, May 2026.
- **What happens:** A3D connects AI agents to chip design tools. One kind is High-Level Synthesis (HLS). HLS turns a program-style description into a circuit design. The other kind is Electronic Design Automation (EDA). EDA tools lay out and check chip designs. A3D starts from target workloads, the jobs the chip must run. It turns them into working accelerator blocks. An accelerator is a circuit built to do one kind of job fast.
- **Why it works:** A3D automates several design choices. It sets pragmas, which are hints written into the code for the HLS tool. It sets step-by-step stage depth, which is how many steps a calculation is split into. It sets how memory is divided into parts. Automating these lets a small team try far more chip layouts than writing Verilog by hand. Verilog is a language for describing circuits.
- **Why it breaks (`feedback_or_delay`):** Some checks only happen after the design is turned into a physical layout. This is called synthesis. Then the tools must confirm the circuit meets its clock speed, called timing closure. These steps take minutes to hours for each design. So there is a long delay between proposing a change and seeing the real chip area and clock speed.
- **How to prove it wrong:** Pick a large accelerator block. Compare A3D's early estimates with the final reports after place-and-route. Place-and-route is the step that places each part on the chip and draws the wires. Check timing and area.
- **Verified source:** Nallathambi et al., `arXiv:2605.15237` (2026-05-14), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

## Compilers, moving C++ code to Rust, and fresh-session code review

- **Why does pairing AI code translation with strict non-AI compiler checks catch bugs that human chats miss?** A strict compiler checks every memory rule before the program runs. A fresh review session also avoids trusting the writer's earlier guesses.

This section belongs to Act I of the course, which covers software. It looks at three things. Compilers can use learned rules. Old code can move to a stricter, type-checked language. Code review can use a fresh AI session that did not write the code. A type-checked language checks the kind of each value before the program runs.

### MLGO: learned rules for inlining and register use in LLVM

- **Fundamental Limit:** `sample_support`
- **Anchor:** Act I, compilers.
- **What happens:** LLVM is a widely used compiler toolkit. Its name once stood for Low-Level Virtual Machine. MLGO replaces some fixed, hand-written rules inside LLVM with small RL models. The models make two choices. One is inlining, which copies a small function's code into the place that calls it. The other is register placement, which decides which values stay in the chip's fastest storage.
- **Why it works:** The learned model reads features of the whole function. The source reports that it cuts the size of production program files by roughly 3% to 7% (Measured). These files are called binaries. The source reports faster running as well. No line of the original code changes.
- **Why it breaks (`sample_support`):** A new workload or a new processor may differ from the training examples. Then the learned rules can make worse choices than the simple rules. This lasts until the model is trained again.
- **How to prove it wrong:** Test a trained MLGO model on benchmark programs unlike its training set. Check whether binary size or throughput gets worse. Throughput is the amount of work done per second.
- **Verified source:** Google LLVM MLGO (`arXiv:2101.04808`), recorded in `companion-compilers-cpp-rust-formal-2026.md`.

### Automatic translation of C and C++ into Rust (DARPA TRACTOR and Google giflib)

- **Fundamental Limit:** `boundary_constraint`
- **Anchor:** Act I, memory safety.
- **What happens:** Automatic translation flows combine three tools. Static analyzers read code without running it and find likely problems. LLMs propose the translated code. The Rust compiler checks it. Together they rewrite old C and C++ libraries into Rust. Rust is a memory-safe language. DARPA is the Defense Advanced Research Projects Agency, a United States research funder. TRACTOR is its program for translating C to Rust. giflib is a widely used library for reading GIF image files.
- **Why it works:** Rust has a borrow checker. It is a strict checker inside the Rust compiler, and it does not use AI. On every translation try, it rejects two kinds of bugs before the program runs. One is a dangling pointer, a reference to memory that was already freed. The other is a buffer overflow, writing past the end of a block of memory.
- **Why it breaks (`boundary_constraint`):** In C++ code it is often unclear which part owns each block of memory. There are also Foreign Function Interface (FFI) boundaries. FFI is the point where Rust code calls code in another language. Both force the use of `unsafe` wrappers. An `unsafe` block turns off some of Rust's checks. The other choice is extra copies of memory. Redesigning the data structures avoids both.
- **How to prove it wrong:** Count the `unsafe` lines left in each thousand translated lines. Run fuzz testing, which feeds random inputs to find crashes. Compare tail latency with the original C or C++ library. Tail latency is the delay of the slowest requests.
- **Verified source:** DARPA TRACTOR and Google `giflib` and Android Rust migration reports, recorded in `companion-compilers-cpp-rust-formal-2026.md`.

### Fresh-session code review for AI-written code (Dave Rensin)

- **Fundamental Limit:** `information`
- **Anchor:** Act I, review practice.
- **What happens:** The usual habit is to ask the same AI chat that wrote the code to review it. Here a fresh review session is used instead. It is stateless, which means it holds no memory of the earlier chat. It sees only the diff, the requirements, and the test results. A diff is the list of lines that changed.
- **Why it works:** The fresh session never saw the drafting chat. So it does not carry the writer's confirmation bias. Confirmation bias is the habit of trusting one's own earlier reasoning. The fresh session can catch logic errors that the writing session explained away.
- **Why it breaks (`information`):** A fresh session may not know the design rules of the whole code base. Then it can miss side effects on other services. It can also flag a valid local pattern as a bug.
- **How to prove it wrong:** Plant 20 real bugs into diffs (Assumed). Have the writing session review its own code. Have a separate fresh session review the same code. Compare how many bugs each one catches.
- **Verified source:** Dave Rensin's December 10 post and essay, recorded in `companion-compilers-cpp-rust-formal-2026.md`.

## Optical circuit switches, 800 VDC power, and High-Level Synthesis

- **Why do high-power AI racks switch to light mirrors and 800-volt direct current?** Converting light to electricity wastes energy, and low-voltage racks lose too much heat in thick copper bars. Moving to optical switches and higher voltage cuts wasted energy and copper mass.

This section belongs to Act II of the course, which covers the physical layer. It looks at three physical parts designed together. They are light-based network switches, high-voltage power racks, and automatic chip design.

### Project Apollo and Palomar optical circuit switches

- **Fundamental Limit:** `waiting_or_movement`
- **Anchor:** Act II, optical networking.
- **What happens:** Palomar is Google's Optical Circuit Switch (OCS). Project Apollo is the Google project that uses these switches in its networks. Inside a Palomar switch are tiny mirrors built with Micro-Electro-Mechanical Systems (MEMS). MEMS are mechanical parts made at microscopic size on a chip. The mirrors tilt to steer laser beams from one glass fiber to another. The light is never turned into an electrical signal and back. That round trip is called optical-electrical-optical (O-E-O) conversion.
- **Why it works:** Skipping O-E-O conversion lowers the power the switch uses. The switch can also change its connections in milliseconds. This lets groups of Tensor Processing Units (TPUs) route around failed chips. A TPU is Google's own chip for AI math. A group of TPUs wired together is called a pod. The source names the TPU v4, v5p, and v6e pods.
- **Why it breaks (`waiting_or_movement`):** The mirrors must physically move. That takes milliseconds. Some traffic bursts change every microsecond. That traffic still needs electrical packet switches. A packet switch reads each small chunk of data and sends it on its way.
- **How to prove it wrong:** Use all-to-all traffic that shifts fast. In all-to-all traffic, every chip sends data to every other chip. Make the switch change slower than each burst lasts. Measure the finish time of the slowest jobs.
- **Verified source:** Google Jupiter, Apollo, and Palomar public papers, recorded in `companion-optical-switches-800vdc-silicon-2026.md`. Jupiter is the name of Google's data center network.

### 800 VDC power and the OCP Mt. Diablo sidecar rack

- **Fundamental Limit:** `boundary_constraint`
- **Anchor:** Act II, power delivery.
- **What happens:** Power arrives at a data center as alternating current (AC). Chips need direct current (DC). The plan moves the AC-to-DC conversion out of the compute rack. It goes into a separate sidecar rack beside it. This design is called Mt. Diablo. It comes from the Open Compute Project (OCP), a group that shares open hardware designs. The sidecar rack sends 800 VDC to compute racks that are cooled by liquid.
- **Why it works:** The plan raises rack voltage from 48 VDC to 800 VDC (Planning estimate). For the same power, this cuts electrical current by more than 16 times. Lower current means less energy turns into heat in the wires. This heat is called resistive loss. Lower current also means lighter copper busbars. A busbar is a thick metal strip that carries power inside a rack.
- **Why it breaks (`boundary_constraint`):** High DC voltage raises the risk of an arc fault. An arc fault is electricity jumping through the air between conductors. So the design needs wider gaps between conductors. It needs stricter insulation. It needs automatic safety interlocks during repair work. An interlock cuts power when a cover opens.
- **How to prove it wrong:** Calculate the resistive loss in the busbar for a rack drawing 250 kilowatts (Assumed). Do it at 48 VDC and at 800 VDC. Calculate the copper mass for each. Then check the safety clearance rules for arc flash.
- **Verified source:** Open Compute Project (OCP) 800 VDC and Mt. Diablo specifications, recorded in `companion-optical-switches-800vdc-silicon-2026.md`.

### High-Level Synthesis and Google XLS for AI-assisted chip design

- **Fundamental Limit:** `feedback_or_delay`
- **Anchor:** Act II, chip design levels.
- **What happens:** HLS toolchains, such as Google XLS, take a short, program-style hardware description. They compile it into Register Transfer Level (RTL) Verilog. RTL describes what the circuit does on every clock tick. The output is cycle-accurate, which means it is exact for every clock tick.
- **Why it works:** The program-style source is short. So an AI search agent has fewer places to make edits. Formal equivalence tools then check each generated circuit. They prove with logic that it matches the specification.
- **Why it breaks (`feedback_or_delay`):** The program-style code hides wire congestion on the physical chip. Wire congestion means too many wires must pass through the same area. So timing failures often appear hours later, during place-and-route.
- **How to prove it wrong:** Build a set of accelerators that use a lot of memory. Compare the clock speed HLS predicts with the final timing after routing.
- **Verified source:** Google XLS and HLS synthesis public material, recorded in `companion-optical-switches-800vdc-silicon-2026.md`.

## AlphaEvolve, AI for math, why agent teams fail, and real-world use

- **Why do multi-agent systems and fast AI coding tools fail in real production without strict checks?** Unclear handoffs multiply errors and cost, while fast unverified merges pile up hidden complexity. Only strict rules and independent checkers keep speed aligned with real quality.

This section belongs to Act III of the course. It looks at new methods found by AI and checked by programs. It also looks at studies of why AI agents fail. It looks at how faster coding with AI can add complexity to code over time.

### AlphaEvolve: evolving code for math and data center systems

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Anchor:** arXiv:2506.13131, June 2025.
- **What happens:** AlphaEvolve runs an evolutionary loop. In each round, Gemini models edit whole functions. Gemini is Google's family of LLMs. Automated evaluators then check that each edited function is correct. An evaluator is a program that scores each candidate. It also scores the function's speed. The best versions are kept and edited again.
- **Why it works:** The scoring is exact and automatic. The paper reports these results (Measured). It found a way to multiply two 4x4 matrices of complex numbers with 48 multiplications. The previous record was 49, set by Strassen's method from 1969. It made a Gemini kernel run 23% faster. That cut Gemini training time by 1%. It simplified Verilog for a TPU. It recovered 0.7% of Google's worldwide computing capacity.
- **Why it breaks (`incentive_or_proxy_gap`):** The evaluator may miss an unusual case. It may also measure a weak stand-in for the real goal, called a proxy metric. Then the search finds the gap and uses it. It raises the score without solving the real problem.
- **How to prove it wrong:** Run the automated try-test-keep loop with an incomplete set of tests. Then run extra tests that were held back. Check how quickly candidates pass the score but fail the held-back tests.
- **Verified source:** Novikov et al., `arXiv:2506.13131` (2025-06-16), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Accelerating Scientific Research with Gemini: case studies in math and computer science

- **Fundamental Limit:** `information`
- **Anchor:** arXiv:2602.03837, February 2026.
- **What happens:** Researchers work with Gemini on math and theoretical computer science. Gemini drafts steps of proofs. It tests counterexamples, which are cases that would show a claim is false. It helps tighten bounds, the limits a result is proven to stay within.
- **Why it works:** Gemini drafts candidate lemmas fast. A lemma is a small proven fact used to build a larger proof. It also drafts counterexamples fast. So human experts can test far more proof paths each day. The experts still check every final step with care.
- **Why it breaks (`information`):** A model can write proof steps that read smoothly but hide gaps in the logic. These gaps stay unless someone checks each line. That someone can be a human mathematician or a formal proof checker. A formal proof checker is a program that confirms each step follows from the last.
- **How to prove it wrong:** Take 20 model proof drafts that nobody has checked (Assumed). Have a formal checker or a panel of experts check them. The panel must not know where the drafts came from. Measure how often small logic errors appear.
- **Verified source:** Woodruff et al., `arXiv:2602.03837` (2026-02-03), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Why Do Multi-Agent LLM Systems Fail? The MAST list of failure types

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Anchor:** arXiv:2503.13657, March 2025.
- **What happens:** Researchers at UC Berkeley studied execution traces. A trace is the full log of what each agent did during a run. They labeled over 1,600 traces (Measured). The traces came from 7 Multi-Agent System (MAS) frameworks (Measured). A MAS framework is software that lets several AI agents work on one task. The researchers sorted the failures into groups. The groups are design flaws, coordination drift, and weak checking. Coordination drift means agents slowly lose track of who is doing what.
- **Why it works:** The study measured real traces. It showed that most failures come from unclear handoffs between roles. It also showed missing rules for when to stop. Single-step model mistakes caused fewer failures.
- **Why it breaks (`incentive_or_proxy_gap`):** Some teams add more agents without strict agreements on each agent's job. Some add them without independent checkers. Then handoff errors multiply. Token cost rises too. A token is a small piece of text, and AI services charge per token. The gain in correct answers stays small.
- **How to prove it wrong:** Take the same set of tasks. Run a multi-agent loop on them. Then run a single, limited workflow with a deterministic checker. Deterministic means it always gives the same result for the same input. Compare the pass rate and the cost.
- **Verified source:** Cemri et al., `arXiv:2503.13657` (2025-03-17), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Measuring Agents in Production (MAP): a field study

- **Fundamental Limit:** `boundary_constraint`
- **Anchor:** arXiv:2512.04123, December 2025.
- **What happens:** The MAP study interviewed 20 teams running AI agents in real use (Measured). It surveyed 86 engineers (Measured). The engineers worked across 26 industries (Measured).
- **Why it works:** The real-use data shows what successful teams do. They limit which tools each agent may use. They force the agent to follow a deterministic state machine. A state machine is a fixed set of steps with fixed rules for moving between them. They keep a human approval step before risky actions.
- **Why it breaks (`boundary_constraint`):** Some agent loops have no limits and no fixed end. Such a loop can break real rules with customers. It can exceed the allowed response time. It can skip the audit log, the record of every action taken. It can break safety rules.
- **How to prove it wrong:** Replay real recorded traffic. Run an agent with no limits on it. Run a limited workflow with deterministic guardrails on the same traffic. Guardrails are fixed checks that block forbidden actions. Measure the rate of incidents. Measure p99 latency, the delay that all but the slowest one percent of requests stay under.
- **Verified source:** Pan et al., `arXiv:2512.04123` (2025-12-02), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Speed at the cost of quality: Cursor AI coding speed versus long-term complexity

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Anchor:** arXiv:2511.04427, November 2025.
- **What happens:** Researchers at Carnegie Mellon ran a causal study. A causal study tries to show what caused a change, not just what happened at the same time. They studied open-source code projects that started using Cursor. Cursor is an AI coding tool. The researchers tracked three things. One was commit speed, how fast changes were saved into the project. One was warnings from static analysis tools. One was structural complexity, how tangled the code became.
- **Why it works:** The study tracked projects over months. This separates the quick gain in merge speed from the later cost of upkeep. Short demos hide that later cost.
- **Why it breaks (`incentive_or_proxy_gap`):** Some teams reward fast merges. Some do this without automatic checks on complexity and static analysis warnings. Then code grows larger than needed. The risk of defects rises over time.
- **How to prove it wrong:** Track two things for 90 days after a team starts AI coding (Assumed). Track static analysis warnings per line of code. Track how often bug fixes are rolled back. Compare teams with strict automatic merge checks and teams without them.
- **Verified source:** He et al., `arXiv:2511.04427` (2025-11-06), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

### Barbarians at the Gate: ADRS puts the checker first

- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Anchor:** arXiv:2510.06189, October 2025.
- **What happens:** AI-Driven Research for Systems (ADRS) uses AI to write many candidate algorithms for computer systems. An algorithm is a step-by-step method. An independent, exact checker then filters the candidates. The checker is a simulator or a test on real hardware. A simulator is a program that copies how a system behaves.
- **Why it works:** Some systems problems have an exact score. Examples are how evenly load is spread, the cost of cloud computing, and the cache hit rate. The cache hit rate is how often needed data is already in the cache. For such problems, automated search can beat hand-written fixed rules of thumb that are decades old.
- **Why it breaks (`incentive_or_proxy_gap`):** The checker may leave out sudden spikes in the slowest delays. It may leave out lock contention. Lock contention is when many tasks wait for the same shared item. It may leave out ways the hardware can fail. Then the search invents fragile rules that fail in live clusters. A cluster is a large group of connected computers.
- **How to prove it wrong:** Take the policies that won in ADRS. Test them on traffic records they have never seen. Choose traffic built to be hard on purpose. Measure how much the slowest delays grow.
- **Verified source:** Cheng et al., `arXiv:2510.06189` (2025-10-07), recorded in `companion-arxiv-seed-papers-digest-2026.md`.

## Record of pending days in the 25-day series

- **Saved in this repository (21 days and anchors, Measured):** Kickoff (December 2), Days 2, 3, 4, 5, 7, 8, 9, 10 (Dave Rensin anchor), 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23.
- **Not yet saved (never invented):** Days 1, 6, 19, 24, and 25. They may later be saved from a LinkedIn export or a web address. Then each will get its hash recorded in `raw-material/uploaded/linkedin/index.json`. Then it will be added here.
