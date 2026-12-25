---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Enterprise Code Efficiency and Framework Migration

## Sources this survey pins

- `arXiv:2605.16517` (Google ECO).
- `arXiv:2603.27296` (multi-agent framework migration).
- `arXiv:2602.15241` (*GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*).
- Local file `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425982cb5dc37bbd1e99dcf433ea39d0b49950f9f25f46a7e2c`.

**Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. The SHA-256 value is a fingerprint of the screenshot file. If even one byte changes, the fingerprint changes. No person has reviewed this draft yet.

## Why does fast AI code writing stall instead of speeding up large software fleets?

Large software companies run hundreds of millions of lines of code. That code runs across thousands of machines in huge data centers. Engineers repeat two costly jobs across these fleets.

- **Ongoing code tuning:** finding the code sections that run most often, called **hot code paths**, and cutting their processor or memory use.
- **Large-scale framework migration:** moving live services and machine-learning workflows off older shared code libraries onto newer ones. Examples of older shared libraries are TensorFlow and older versions of JUnit, a Java testing library. Examples of newer targets are JAX and modern testing libraries.

Pointing a single unguided AI **language model** at this code backfires. A language model is a program trained on text and code that writes new code on request. It writes code changes, called **patches** or **diffs**, far faster than people can read them.

Why does that speed stall progress? Because human **code review**, where an engineer checks and approves every change, has a fixed physical speed limit. An unguided AI produces many patches that look neat but break hidden build rules or subtle program behavior. Others edit **cold code paths**, code that almost never runs, saving almost zero machine time. Senior engineers end up rejecting bad patches all day instead of shipping real fixes.

Queueing maths—the maths of waiting lines—shows this limit clearly. Suppose an AI sends patches at rate $\lambda_g$ per day. Human engineers can review at most $\mu_h$ patches per day. Suppose the AI writes a safe, valid patch with probability $p_u \in (0, 1)$, meaning some share between none and all.

- If $\lambda_g \ge \mu_h$, patches arrive at least as fast as people can read them. The review line grows without end, and every patch waits longer.
- Even if arrivals stay below human speed ($\lambda_g \le \mu_h$), good merged patches hit a hard cap. **Merging** means accepting a patch into the main code.

$$R_{\text{merged, unguided}} = \min(\lambda_g, \mu_h) \cdot p_u$$

In plain words: good merged patches per day equal the number reviewed times the share that are good. The number reviewed is whichever is smaller: arrivals or human review speed.

The share of engineer time wasted on bad patches is $1 - p_u$. Suppose $p_u = 0.20$ (Assumed). Then four out of five human reviews add zero value to the fleet.

## Why does an automatic pre-review check multiply human review output?

Human attention is scarce and slow, while computer checking is fast and repeatable. Putting an automatic, repeatable check before human review removes most bad patches before any person sees them.

That automatic gate runs four checks in order:

- **Compiling:** turning source code into a runnable program. Broken code stops here immediately.
- **Unit and integration tests:** running small checks on single pieces and larger checks on pieces working together.
- **Static analysis:** reading code without running it to flag known mistakes.
- **Microbenchmark and profiler measurement:** timing a small test and recording where the program spends processor cycles to confirm a real speedup.

Suppose this gate lets good patches pass with **recall** $r \approx 1$, meaning almost every good patch passes. Suppose it lets bad patches slip through at a tiny **false-positive rate** $\alpha \ll 1$.

Before the gate, people had to inspect $\lambda_g$ patches per day. With the gate, the lower daily rate reaching engineers is:

$$\lambda_h = \lambda_g \cdot \left(p_u r + (1 - p_u)\alpha\right)$$

In plain words: patches reaching people equal patches written times the share that pass the gate. Passing patches include good ones passing at rate $r$ and bad ones slipping past at rate $\alpha$.

By **Bayes' theorem**—a rule for updating a chance after new evidence—the share of good patches reaching engineers jumps from $p_u$ to:

$$p_{\text{gated}} = P(\text{valid} \mid \text{passed gate}) = \frac{p_u r}{p_u r + (1 - p_u)\alpha}$$

In plain words: **precision** ($p_{\text{gated}}$) is the good patches that pass divided by all patches that pass.

Consider a worked example with assumed inputs: $p_u = 0.25$, $r = 0.95$, and $\alpha = 0.03$ (Assumed).

$$p_{\text{gated}} = \frac{0.2375}{0.2375 + 0.0225} \approx 0.913$$

In plain words: about 91.3% of patches reaching people are good (Assumed; arithmetic from chosen inputs). Engineers read only $26\%$ as many diffs per patch written (Assumed). They approve over $3.6\times$ as many good patches per hour of review (Assumed). These are illustrative numbers, not measurements. Note that `labs/lab05_enterprise_code_migration.py` uses $\alpha = 0.025$ (Assumed), not 0.03, so its precision differs slightly.

## Why does unguided code scanning waste computer time on the wrong functions?

A **function** is a named block of code that does one job. Across a huge code base of $M$ functions, processor time is never spread evenly. A tiny handful of functions burn almost all the fleet's electricity and processor cycles. Most functions barely run at all.

This uneven spread is called a **heavy-tailed** distribution. It often follows a **power law**: $f_i \propto i^{-\beta}$ with $\beta \ge 1$. In plain words: rank functions from busiest to quietest. The share of fleet processor cores $f_i$ used by function $i$ drops steeply as rank $i$ grows. A larger $\beta$ puts even more work into the top few functions.

Suppose a patch cuts function $i$'s processor cost by a fraction $\delta_i$ across a fleet of $C_{\text{fleet}}$ cores. The processor cores saved are:

$$\Delta C_i = C_{\text{fleet}} \cdot f_i \cdot \delta_i$$

In plain words: cores saved equal total fleet cores times that function's share times the fraction cut. Speeding up a quiet function saves almost nothing, even if the local speedup looks huge.

Why does blind scanning fail here? Because picking functions roughly at random yields a tiny average share: $\mathbb{E}[f_i] = 1/M$. Almost every edit lands on cold code.

**Continuous fleet-wide profiling** fixes the cause. It measures live machines all the time and ranks every function by its real core share $f_i$. Automatic patch writing then targets only the top $k$ hottest functions. Their combined share $\sum_{i=1}^{k} f_i$ covers a large slice of all fleet computing.

Google's ECO system (`arXiv:2605.16517`) applies this exact order.

- Live fleet profiles pinpoint hot code and measure each region in **normalized CPU cores**, the count of standard processor cores it consumes.
- Candidate patches are written, compiled, tested for identical behavior, and timed on benchmarks before any engineer sees a **changelist** (bundle of edits).
- By discarding broken and low-impact patches automatically, ECO converts cheap machine checking into saved live processor cores without flooding reviewers.

## Why do multi-file framework upgrades collapse without fixed structure checks?

Upgrading a shared framework rarely touches just one file. Suppose a module spans $N$ linked files or tests, and each file edit fails on its own with chance $\epsilon$. The chance that the whole upgrade builds and passes with zero human fixes is:

$$P_{\text{clean}}(N) = (1 - \epsilon)^N \approx e^{-N \epsilon}$$

In plain words: every single file must succeed, so the success chances ($1 - \epsilon$) multiply together. The right side uses $e$, a fixed math constant for natural growth and decay. As $N$ grows, clean-run odds drop fast.

Consider an unguided single AI agent with $\epsilon = 0.20$ across $N = 10$ linked files (Assumed). Then $P_{\text{clean}} = 0.8^{10} \approx 0.107$. Roughly nine out of ten upgrades break and dump messy repairs onto engineers.

Why do errors stack up so fast? Because a language model reading raw text guesses which file calls which function. One wrong guess breaks every linked file downstream.

The multi-agent migration paper (`arXiv:2603.27296`) cuts $\epsilon$ sharply by separating fixed program analysis from AI editing:

- **Static analysis** extracts exact facts: the **call graph** (which function calls which), data types, and every spot using the old library. The AI never has to guess code structure.
- **Checked migration rule sheets** list proven mappings from old library calls to new ones, including tricky edge cases.
- **Scoped patch writing** restricts the AI to editing only within the analyzed boundaries.
- **Automatic tests** verify every resulting change.

If this lowers per-file error from $\epsilon = 0.20$ to $\epsilon = 0.014$ (Assumed), clean-run odds across $10$ files jump from $10.7\%$ to $86.9\%$ (Assumed; arithmetic from chosen inputs).

The paper reports two measured outcomes:

- In TensorFlow-to-JAX migrations, checked migrated programs ran **`6.4×–8×` faster** than old versions (Measured, the paper reports).
- In JUnit migrations, **`87%` of generated commits were accepted with no changes** (Measured, the paper reports). A **commit** is one saved bundle of code edits.

## Why must the program that writes code never be the one that approves it?

The Harvard survey *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon* (`arXiv:2602.15241`), inspected via `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, explains why both ECO and multi-agent migration succeed. A single AI checking its own code repeats the same blind spots that caused its mistakes.

Two strict rules prevent self-deception:

- **Hybrid AI plus classical tools:** Classical profilers, compilers, and static analyzers measure exact facts and map exact code structure. Language models handle only the edits that need flexible judgment.
- **Strict generator-verifier separation:** The writer never grades its own patch. Independent build, test, and profiling tools decide what enters the human review line.

## Why can checked code still fail in live data centers?

The root limit here is **`waiting_or_movement`**. Human reviewers waste time waiting on and reading unchecked diffs. Machines also waste work testing edits on code that barely runs.

Even with automatic checks, three real-world break points remain:

- **Weak or missing tests:** If tests let bad patches pass ($\alpha$ is large), subtle bugs slip into live services and force manual debugging later.
- **Timed tests that miss real traffic:** Microbenchmarks may run on tidy inputs unlike real fleet traffic. A patch can speed up the small test while burning more real cores in production.
- **Unwritten rules:** Old shared libraries often depend on hidden side effects absent from call graphs or rule sheets. Engineers must write those hidden rules down before automatic migration is safe.

## Pinned evidence table

| Source or file | What it adds here | How it was checked |
| --- | --- | --- |
| `arXiv:2605.16517` | Google ECO: fleet-wide code tuning guided by profiling | Cited empirical framework |
| `arXiv:2603.27296` | Multi-agent static analysis plus checked migration rule sheets (`6.4×–8×` speedup for TensorFlow to JAX and `87%` JUnit commits accepted unchanged; both Measured, the paper reports) | Cited empirical framework |
| `arXiv:2602.15241` | Hybrid AI plus classical tools; strict generator-verifier separation | Inspected via `Screenshot_20261223_115501_LinkedIn.jpg` (`9f054f03343e7425...`) |
| `labs/lab05_enterprise_code_migration.py` | Local simulation of the review line, pre-review filter, and cores saved; repeatable with no GPU | Run locally |
