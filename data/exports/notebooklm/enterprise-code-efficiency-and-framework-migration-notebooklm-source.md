# ai-for-systems-unified-concepts-research — Enterprise code efficiency and framework migration: why fast code writing needs checks before review

# Enterprise Code Efficiency and Framework Migration

## Sources this survey pins

- `arXiv:2605.16517` (Google ECO).
- `arXiv:2603.27296` (multi-agent framework migration).
- `arXiv:2602.15241` (*GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*).
- Local file `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425982cb5dc37bbd1e99dcf433ea39d0b49950f9f25f46a7e2c`.

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. The SHA-256 value is a fingerprint of the screenshot file. If the file changed by even one byte, the fingerprint would change. This is a draft; no person has reviewed it yet.

**Why does pointing an unguided AI code writer at a large warehouse-scale codebase flood senior engineers with broken diffs while saving almost no fleet compute, and how do profiler targeting plus pre-review verification multiply real CPU core savings?**

## The core problem

Large software companies run hundreds of millions of lines of code. That code runs on **warehouse-scale fleets**: many thousands of machines in large data centers. Two tasks come up again and again. Both use a lot of computer time and a lot of engineer time.

1. **Ongoing code tuning across the fleet:** finding the parts of the code that run most often, called **hot code paths**. Then fixing those parts so they use fewer processor cycles or less memory movement across thousands of machines.
2. **Large-scale framework migration:** moving working services and machine-learning pipelines off old **frameworks** onto newer ones. A framework is a shared library of code that many programs are built on. Examples of old ones are TensorFlow, a machine-learning library, and older versions of JUnit, a testing library for the Java language. Examples of new targets are JAX, a newer machine-learning library, and modern testing frameworks.

Teams have tried pointing a single AI **language model** straight at their code with no guidance. A language model is a program trained on large amounts of text and code that writes new code from a request. It writes code fast. But human **code review**, where an engineer reads and approves each change, becomes the hard limit.

An unguided model writes many changes that look right but are not. A proposed change to the code is called a **patch** or a **diff**. Many of these diffs fail hidden build rules. Some break subtle rules the running program depends on. Others change **cold code paths**, code that rarely runs, so they save almost no fleet computing. Senior engineers then spend their time rejecting bad diffs instead of approving checked improvements.

## The maths of waiting and checking

Two simple pieces of maths explain why unguided code writing fails. One is **queueing theory**, the maths of waiting lines. The other is **conditional probability**, the chance of one thing given that another thing is true.

### Human review is a waiting line with a fixed speed

An automatic code writer sends in patches at rate $\lambda_g$ (patches per day). Human engineers can review at most $\mu_h$ (patches per day). An unguided writer produces a truly valid, safe patch with probability $p_u \in (0, 1)$. In words: $p_u$ is the share of its patches that are good, somewhere between none and all.

- If $\lambda_g \ge \mu_h$, patches arrive at least as fast as people can review them. The waiting line grows without limit. Each patch waits longer and longer.
- Even if arrivals are slowed to $\lambda_g \le \mu_h$, good merged patches are capped. **Merging** means accepting a patch into the main code. The cap is shown below.

$$R_{\text{merged, unguided}} = \min(\lambda_g, \mu_h) \cdot p_u$$

In words: the rate of good merged patches is the number reviewed per day times the share that are good. The number reviewed is the smaller of arrivals and review capacity.

- The share of review time wasted on bad patches is $1 - p_u$. Take $p_u = 0.20$ (Assumed). Then four out of five reviews add nothing to the code.

### An automatic check before review filters out bad patches

Now add an automatic check before any person sees a patch. The check always gives the same result for the same patch. It has four parts.

1. **Compiling**: turning the code into a runnable program. If that fails, the patch is broken.
2. **Unit and integration tests**: programs that check small pieces, and pieces working together, give the right answers.
3. **Static analysis**: tools that read the code without running it and flag known kinds of mistakes.
4. **Microbenchmark and profiler measurement**: a microbenchmark is a small timed test. A profiler records where a program spends its time. Together they show whether the patch is faster.

The check lets good patches through with **recall** $r \approx 1$. Recall is the share of good patches that pass; here it is close to all. It lets bad patches through with **false-positive rate** $\alpha \ll 1$. The false-positive rate is the share of bad patches that wrongly pass; here it is far below one.

Before the check, $\lambda_g$ patches per day reached people. The formula below gives the new, lower rate.

$$\lambda_h = \lambda_g \cdot \left(p_u r + (1 - p_u)\alpha\right)$$

In words: patches reaching people per day equal patches written per day times the share that pass. Passing patches are of two kinds. Good ones pass at rate $r$, and they make up $p_u$ of all patches. Bad ones pass at rate $\alpha$, and they make up $1 - p_u$.

**Bayes' theorem** is a rule for working out a chance given new evidence. By Bayes' theorem, the share of good patches among those people see rises from $p_u$. The formula below gives the new share.

$$p_{\text{gated}} = P(\text{valid} \mid \text{passed gate}) = \frac{p_u r}{p_u r + (1 - p_u)\alpha}$$

In words: $p_{\text{gated}}$ is the chance a patch is good, given that it passed the check. It equals the good patches that pass, divided by all patches that pass. This share is called **precision**.

Here is a worked example. The inputs are chosen for illustration: $p_u = 0.25$, $r = 0.95$, and $\alpha = 0.03$ (Assumed). The result is shown below.

$p_{\text{gated}} = \frac{0.2375}{0.2375 + 0.0225} \approx 0.913$

In words: about 0.913 of the patches people see are good (Assumed; this follows by arithmetic from the chosen inputs). People look at only $26\%$ as many diffs for each patch written (Assumed). They approve more than $3.6\times$ as many good patches per hour of review (Assumed). These are not measurements.
The lab `labs/lab05_enterprise_code_migration.py` uses $\alpha = 0.025$ (Assumed), not 0.03, so its precision differs from this example.

### Most computer time goes to a few functions, so measure first

A **function** is a named piece of code that does one job. Across a large code base, computer use is spread unevenly among functions $i = 1, \dots, M$. A few functions use most of the time. Most functions use almost none. This is called a **heavy-tailed** spread.

It is often described by a **power law**: $f_i \propto i^{-\beta}$ with $\beta \ge 1$. In words: line functions up from most-used to least-used. The share used by the function in place $i$ falls off as $i$ raised to the power $-\beta$. Here $f_i$ is the share of the fleet's processor cores used by function $i$. A larger $\beta$ means the top few functions take an even bigger share.

Suppose a patch cuts function $i$'s processor cost by a fraction $\delta_i$. The fleet has $C_{\text{fleet}}$ processor cores in total. The formula below gives the cores saved.

$$\Delta C_i = C_{\text{fleet}} \cdot f_i \cdot \delta_i$$

In words: cores saved equal the fleet's total cores, times that function's share, times the fraction cut. So a patch to a rarely used function saves almost nothing, even if it makes that function much faster.

Unguided scanning picks functions roughly at random across the code. The expected share of a random pick is tiny: $\mathbb{E}[f_i] = 1/M$. In words: on average, one function's share out of $M$ functions.

**Continuous fleet-wide profiling** works differently. It records which functions use the most cores across the whole fleet, all the time. It ranks functions by $f_i$ before any patch is written. Automatic patch writing and checking then focus only on the top $k$ busiest functions. In symbols, $\sum_{i=1}^{k} f_i$ is the combined share of those top $k$ functions. That combined share covers a large part of all fleet computing.

### Errors stack up when a migration touches many files

Take a migration of a module that spans $N$ linked files or tests. Suppose each file edit fails on its own with probability $\epsilon$. The chance the whole migration builds and passes tests with no human fixes is given below.

$$P_{\text{clean}}(N) = (1 - \epsilon)^N \approx e^{-N \epsilon}$$

In words: each file succeeds with chance $1 - \epsilon$. All $N$ files must succeed, so the chances multiply. The right side is a close shortcut using $e$, a fixed number used in growth and decay maths. The chance of a clean run shrinks fast as files are added.

Worked example: an unguided single agent with $\epsilon = 0.20$ across $N = 10$ linked files (Assumed). Then $P_{\text{clean}} = 0.8^{10} \approx 0.107$. In words: about one migration in ten comes out clean.

A structured **multi-agent** migration splits the job into steps. Each step is handled by a separate program or AI agent.

1. **Static analysis**, run by ordinary tools, pulls out exact facts. These include the **call graph** (which function calls which), the data types, and every place the old framework is used.
2. **Migration playbooks** write down checked mappings from old framework calls to new ones, including tricky edge cases.
3. **Limited patch writing** lets the AI edit only within the scope the analysis and playbook set.
4. **Automatic tests** check the result.

Suppose this drops the error per file from $\epsilon = 0.20$ to $\epsilon = 0.014$ (Assumed). Then the clean-run chance across $10$ files rises from $10.7\%$ to $86.9\%$ (Assumed; this follows by arithmetic from the chosen inputs).

## What the papers report

### Code tuning across a large fleet (Google ECO, `arXiv:2605.16517`)

Google's ECO system (`arXiv:2605.16517`) joins continuous fleet-wide profiling with automatic patch writing. It adds a strict check before any human review.

- Continuous profiles from live machines find hot code. Each hot region has a measured cost in **normalized CPU cores**. That is the count of standard processor cores its running uses up.
- Candidate changes are written, compiled, tested to confirm they behave the same, and timed on benchmarks. All this happens before any engineer sees a **changelist**, the bundle of edits sent for review.
- ECO filters out broken or low-value diffs before human review. It turns machine checking time into saved processor cores in the live fleet. It does this without flooding human reviewers.

### Static analysis plus playbooks for framework migration (`arXiv:2603.27296`)

The framework-migration paper (`arXiv:2603.27296`) shows one main point. Keeping fixed program analysis apart from AI editing stops errors from spreading across files.

- Static-analysis tools pull out exact links between files, where each name is defined, and every place each function is called. The AI is not asked to guess the code's structure from raw text.
- Reusable migration playbooks write down the rules for each kind of change and the facts that must stay true.
- The paper reports that in TensorFlow-to-JAX migrations, the checked migrated programs ran **`6.4×–8×` faster** than the old versions (Measured, the paper reports).
- The paper reports that in JUnit migrations, **`87%` of generated commits were accepted with no changes** (Measured, the paper reports). A **commit** is one saved set of changes to the code. This shows that the pre-review check and the playbook structure removed most of the human rework.

### Keeping the writer apart from the checker (`arXiv:2602.15241`)

The Harvard survey *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon* (`arXiv:2602.15241`) was inspected via `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`. It names two design rules. Both explain why ECO and multi-agent migration work.

1. **Hybrid AI plus classical tools:** Ordinary profilers, compilers, and static analysis tools do exact measuring and pull out code structure. Language models do the code writing that needs judgment.
2. **Strict generator-verifier separation:** The model that writes a patch never approves its own work. Separate build, test, and profiling checks decide which patches enter the human review line.

## The basic limit and where the approach breaks

- **Basic limit:** `waiting_or_movement`. Here this means two things. Human reviewers wait and waste effort when unchecked diffs reach the review line. Machines also waste work running and testing changes to code that rarely runs.
- **Where it breaks, case 1: weak or missing tests.** If the tests let many bad patches through ($\alpha$ is large), subtle wrong behavior passes the check. It then quietly causes wrong results in the live system. Or it forces people back into debugging by hand.
- **Where it breaks, case 2: timed tests that do not match real use.** Microbenchmarks may use inputs unlike real fleet inputs. A patch can then speed up the test and use more real processor cores in the live fleet.
- **Where it breaks, case 3: unwritten rules.** Old frameworks sometimes rely on hidden side effects. Those effects do not show up in call graphs or playbooks. Automatic migration then needs a person to write down the rule before it is safe to run.

## Pinned evidence table

| Source or file | What it adds here | How it was checked |
| --- | --- | --- |
| `arXiv:2605.16517` | Google ECO: fleet-wide code tuning guided by profiling | Cited empirical framework |
| `arXiv:2603.27296` | Multi-agent static analysis plus playbook migration (`6.4×–8×` speedup for TensorFlow to JAX and `87%` JUnit commits accepted unchanged; both Measured, the paper reports) | Cited empirical framework |
| `arXiv:2602.15241` | Hybrid AI plus classical tools; strict generator-verifier separation | Inspected via `Screenshot_20261223_115501_LinkedIn.jpg` (`9f054f03343e7425...`) |
| `labs/lab05_enterprise_code_migration.py` | Simulation in this repo of the review line, the pre-review filter, and cores saved; it gives the same result every run and needs no GPU | Run locally |

---

# Enterprise code efficiency and framework migration: why fast code writing needs checks before review

> Why can faster automatic code writing still slow down a software team? What change keeps human reviewers from being buried in broken drafts?

## The Core Answer

Fast code writers fill the review queue when most drafts break hidden rules. An automatic check placed before any person looks acts as a filter. It blocks broken edits early. Working on costly code first keeps each change worth the review. A clear written guide keeps each edit small and safe. This answer changes if the automatic check misses real errors. Then faulty edits come straight back to the human reviewers.

## Five Steps Down to the Root Limit (Waiting Or Movement)
1. **What changed:** Engineering teams stopped letting one AI agent rewrite code with no guidance. An agent is an AI program that takes actions on its own. Google ECO (arXiv:2605.16517) uses a profiler to pick what to change. A profiler is a tool that measures where machines spend their time. Another system (arXiv:2603.27296) uses several agents, static analysis, and a playbook for migration. Static analysis reads code structure without running it. A playbook is a written set of checked translation steps. Migration means moving code from an old framework to a new one. Both systems add automatic build, test, and speed checks before a person reviews the code.
2. **Why it helps:** Automatic compiling, unit tests, and profiler measurements reject broken changes before they reach human reviewers. They also reject changes that save no time. So fewer drafts arrive per hour, and a larger share of them are valid. Static call graphs list exactly which code calls which. Together with written playbooks, they lower the error rate for each file. So changes that touch many files pass without manual rework.
3. **Why that matters:** Human review time is a fixed limit, and drafts wait in line for it. Filtering bad drafts before review removes wasted waiting and reading. The cited results include savings in normalized CPU cores, meaning machine capacity freed across the fleet. The migration paper reports 87% (Measured) of JUnit migration commits landed with no changes. It reports 6.4x-8x (Measured) speedups for TensorFlow-to-JAX migrations.
4. **Concrete picture:** A large company runs the same code on a large fleet of servers. Its profiler shows that a few functions use a large share of all machine time. An automated system drafts faster versions of those functions. Each draft is compiled, unit-tested, and timed on a benchmark. Drafts that fail, or save no time, are thrown away. Engineers only review drafts that passed every check. They see the measured time saved next to each change.
5. **What would disprove it:** Give both setups the same number of human reviewer hours. One is an unguided single agent with no build, test, or profiler checks before review. The other is the checked ECO and playbook pipeline. Measure merged CPU core savings and the share of commits that land unchanged. If the unguided agent matches or beats the checked pipeline, this explanation is wrong.

## Where This Applies — and Where It Stops
- **Familiar situation:** A team must move many test files from an old version of JUnit, a Java testing framework, to a new version. A multi-agent system reads each file's structure and follows a written migration playbook. It builds the code and runs the tests on every changed file. Files that fail are fixed or dropped before review. Engineers open only changes that already build and pass their tests.
- **Where this stops matching:** This example shows changes that tests can check. It does not show bugs that no existing test covers. It does not show behavior that only appears under live traffic, such as timing between threads. It also does not replace a person's review of overall design.
- **Boundary / counterexample:** Automatic tests may cover only part of the code. Small speed tests may not match real production inputs. Then wrong or slower changes pass the filter. Human engineers must go back to fixing bugs by hand.
- **Transfer check:** A company uses an AI tool to write security patches ten times faster than its engineers. Every patch needs an engineer's approval before it ships. Most drafts call library functions that the company removed long ago. Engineers spend all day rejecting patches, and fewer patches ship than before. *Why did the number of shipped patches drop despite faster drafting, and what concrete guard fixes the bottleneck?*
  - *Strong answer:* Names engineer approval time as a limited queue filled by low-quality drafts. Proposes an automatic build and test check that rejects patches calling removed functions before any engineer looks. Puts the highest-risk patches first.
  - *Common misconception:* Thinks producing even more drafts per hour will eventually raise the number of shipped patches.

## Technical Terms & Sources
- **Technical terms:** **Google ECO (Warehouse-Scale Code Optimizer)** (choosing costly code from fleet measurements, then filtering changes with build, test, and speed checks before review (arXiv:2605.16517)), **Generator-Verifier Separation** (the rule that the program writing a draft never approves its own check (arXiv:2602.15241)), **Static-Analysis + Playbook Migration** (reading exact code structure and applying checked translation rules before testing (arXiv:2603.27296)), **Normalized CPU Core Savings** (machine capacity freed across the whole fleet by speeding up a checked piece of costly code)
- **Source:** `research/deep-surveys/enterprise-code-efficiency-and-framework-migration.md` (SHA-256: `ddb04e0240b66d3c…`)
- **Scope limits:** The simulation and the cited results do not show that automatic checks remove the need for human design review. They do not show that the checks catch logic bugs missing from existing tests.

*Draft under human review.*
