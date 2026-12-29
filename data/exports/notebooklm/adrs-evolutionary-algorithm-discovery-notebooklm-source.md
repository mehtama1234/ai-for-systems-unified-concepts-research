# ai-for-systems-unified-concepts-research — Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

# AI-Driven Research for Systems (ADRS) and Evolutionary Algorithm Discovery

## Sources this survey pins

- Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, et al. (UC Berkeley), *Barbarians at the Gate: How AI is Upending Systems Research*, `arXiv:2510.06189` (Oct 2025).
- Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`).

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> This is a draft summary. No person has reviewed it yet. An arXiv ID is the label a paper has on arXiv.org, a public website for research papers.

**Why does a single prompt to a language model stall on textbook greedy rules for chip and cloud scheduling, and how does island-based evolutionary search with an executable verifier discover stronger rules?**

## The problem in plain words

Computer systems run on many small decision rules. People call such a rule a **policy** or a **rule of thumb**. A **scheduling** rule decides which job runs next. A **resource-placement** rule decides which machine or chip gets which piece of work. Each rule looks at the current state of the system and picks one action.

Written as maths, a rule takes the current state and returns a decision.

The state is $x \in \mathcal{X}$ and the decision is $a = \pi(x) \in \mathcal{A}$.

In words: $x$ is what the system looks like right now, such as queue lengths and free memory. $\mathcal{X}$ is the set of all states it could be in. $\pi$ is the rule. $a$ is the action the rule picks. $\mathcal{A}$ is the set of all allowed actions.

For decades, researchers wrote each rule by hand. They measured the system, edited code, and measured again. One rule could take weeks or months.

## What ADRS changes

AI-Driven Research for Systems (ADRS) is a way to let software search for these rules. The first paper, `arXiv:2510.06189`, introduced it. The second paper, `arXiv:2512.14806`, expanded it.

In ADRS, each candidate rule is a short computer program. A program generator writes many candidates. Each candidate is run and scored. The search keeps the best ones. This is called **black-box program search**. "Black box" means the search only sees the score, not why the score came out that way.

The goal is written as the formula below.

$$\pi^* = \arg\max_{\pi \in \Pi} \; \mathbb{E}_{w \sim \mathcal{W}}\!\left[V(\pi, w)\right] \quad \text{subject to} \quad C(\pi, w) = 1 \; \forall w \in \mathcal{W}_{\text{valid}}$$

In words: find the program $\pi^*$ with the highest average score, among programs that never break the rules. The symbols mean the following.

- $\Pi$ is the set of all programs the search can write.
- $w$ is one **workload trace**. A workload trace is a recorded list of real jobs or requests that a system once handled.
- $\mathcal{W}$ is the collection of workload traces used for testing.
- $V(\pi, w)$ is the score of program $\pi$ on trace $w$. It always gives the same number for the same inputs. Examples are lower waiting time for the slowest requests, more jobs done per second, or fewer dollars spent on cloud machines.
- $\mathbb{E}$ means "average over the traces".
- $C(\pi, w)$ is a pass-or-fail check. It equals 1 when the program obeys every hard rule and 0 when it does not. Hard rules include "never use more machines than exist", "never get stuck waiting forever", and "always produce the same output as before".
- $\mathcal{W}_{\text{valid}}$ is the set of traces on which the pass-or-fail check must hold.

## Why this works for systems research

Systems problems have a property most problems lack. A candidate rule can be checked by running it. The program is compiled and run on a real system or on a simulator. A **simulator** is a program that copies how a real system behaves, step by step. The run gives exact numbers for waiting time, jobs done, and cost.

The paper `arXiv:2510.06189` makes this point. Partha Ranganathan's `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115455_LinkedIn.jpg`) also highlights it. People call such a check an **objective, executable verifier**. Written essays or artwork have no such check. A person must judge them.

## Why one try from a language model is not enough

A **language model** is a program trained on large amounts of text and code. It writes new text or code from a written request, called a **prompt**. A **single-shot** call asks the model once and takes the one program it returns.

Written as maths:

$\pi_0 \sim p_\theta(\pi \mid \text{prompt})$

In words: the program $\pi_0$ is drawn at random from what the model has learned. $p_\theta$ is the model's spread of likely programs. $\theta$ stands for the model's learned settings.

The overall score of a program is $J(\pi) = \mathbb{E}_{w}[V(\pi, w)]$. In words: $J$ is the average score of program $\pi$ over the test traces.

This score does not change smoothly as the program changes. A small edit can make the score jump or drop. Many choices must be whole numbers, such as three machines, never part of a machine. So the score has many separate peaks and sharp cliffs.

A single try almost always returns a textbook rule. One common case is a **greedy** rule, which always picks the option that looks best right now. Or the program has a small bug that only shows up in rare cases.

## How evolutionary search works

ADRS frameworks replace the single try with **evolutionary search**. Evolutionary search keeps a stored set of programs, called an **archive**. It makes new programs by changing the best stored ones. It then keeps only the new programs that score well.

The paper `arXiv:2512.14806` tests three such frameworks across ten case studies (Measured, the paper reports the count). The frameworks are `OpenEvolve`, `GEPA`, and `ShinkaEvolve`. They use an **island-based** archive. The steps are these.

1. **Split the programs into groups (islands).** The candidate programs are split into $M$ groups, named $P_1, \dots, P_M$. Each group changes on its own for $K$ rounds. Then the groups share their top programs. This matters because one group alone tends to settle on one decent answer too early. Separate groups keep searching different kinds of answers.
2. **Make a guided change.** In round $t$, the search picks a parent program $\pi_p$. It also picks a few high-scoring programs $\{\pi_i\}$ from the same group as examples. A code-writing model proposes an edit $\Delta \pi$. The model sees the verifier's run logs and error messages when it writes the edit. This matters because the logs show the model what went wrong last time.
3. **Score and select.** The new program is $\pi' = \pi_p \oplus \Delta \pi$, which means the parent with the edit applied. It runs on every workload trace in $\mathcal{W}$. Only programs that pass the check $C(\pi', w) = 1$ enter the archive. They are ranked by their score $J(\pi')$. They are also ranked by how differently they behave from other stored programs. This matters because broken programs never become parents, and varied programs keep the search wide.

Here is why this beats repeated single tries. Suppose you make $T$ single tries. Each try draws from the same fixed spread $p_\theta$. The best of them only improves through rare lucky draws.

Evolutionary search changes what it draws from each round. In round $t$, it draws from a new spread $p_t(\pi)$. That spread is shaped by verified high-scoring parents and by logs of past failures. So each round starts from better programs. This lets the search find rules a person would not try first.

## Two worked systems problems

The papers `arXiv:2510.06189` and `arXiv:2512.14806` study two main problems. Both show how whole-number maths decides how fast a system runs.

### Spreading work across chips in a specialist-routed model

A **specialist-routed model** is a large AI model split into many parts called **experts**. Each piece of input text is broken into small **input pieces**. Each input piece is sent to only a few experts. **Inference** means running a trained model to answer requests.

A **GPU (graphics processing unit)** is a chip that does many calculations at once. AI models run on GPUs. An expert can have several copies, called **replicas**, each on its own GPU slot.

Here is the setup. There are $E$ experts. Expert $i$ receives $d_i$ input pieces, so the demand counts are $d_1, \dots, d_E$. There are $R$ GPU slots, with $R \ge E$, so each expert can get at least one. Each expert $i$ gets a whole number of replicas $r_i \ge 1$. All slots are used, so $\sum_{i=1}^E r_i = R$. In words: the replica counts add up to the number of slots.

Each replica of expert $i$ handles $d_i / r_i$ input pieces. All GPUs must finish before the next layer of the model can start. This wait point is called a **barrier**. So the slowest GPU sets the time, as below.

$$L_{\max}(\mathbf{r}) = \max_{1 \le i \le E} \frac{d_i}{r_i}$$

In words: $L_{\max}$ is the largest load on any one replica. $\mathbf{r}$ is the full list of replica counts. The formula takes each expert's input pieces divided by its replicas, then picks the largest. A smaller $L_{\max}$ means less waiting at the barrier.

A simple greedy rule gives each expert one replica first. It then hands out the leftover slots in fixed batches. Or it hands them out by raw demand order. It does not recompute each expert's fair share as it goes.

**Hamilton's Apportionment**, also called the **Largest Remainder Method**, does better. It works in three steps.

1. Compute each expert's exact fair share: $q_i = (d_i / \sum_j d_j) \cdot R$. In words: expert $i$'s share of all input pieces, times the number of slots.
2. Give each expert the whole-number part of its share, but at least one: $r_i = \max(1, \lfloor q_i \rfloor)$. The symbol $\lfloor q_i \rfloor$ means $q_i$ rounded down.
3. Hand out the $R - \sum_i r_i$ leftover slots. They go to the experts with the largest leftover fractions, $q_i - \lfloor q_i \rfloor$.

A second option aims straight at the slowest GPU. It keeps adding one replica to the expert with the highest load. In symbols, it increases $r_i$ for $\arg\max_i d_i / r_i$, the expert with the largest input-pieces-per-replica. This is called a **minimax** rule, because it lowers the maximum.

Evolutionary search finds rules of both kinds: share-based and minimax. These rules remove **straggler** GPUs, which are GPUs that finish last and hold up the rest. They shrink the gap between the busiest and least busy replica.

### Scheduling a batch job across cloud regions with spot machines

Cloud providers rent computers in many **regions**, meaning separate data center locations. **Spot** machines are spare machines sold cheap. The provider can take them back at short notice. Taking a machine back is called **preemption**. **On-demand** machines cost much more but are not taken back.

The papers `arXiv:2510.06189` and `arXiv:2512.14806` study this setup. A batch job needs $W$ hours of computing. It must finish before a deadline $D$. It can run in any region $k \in \{1, \dots, K\}$, one of $K$ regions. Each region has a spot price $c_k(t)$ that changes over time $t$. Each region also has a chance $p_k(t)$ that the spot machine gets taken back. The on-demand price is $c_{\text{od}} \gg c_k(t)$, which means far higher than spot prices. Moving the job to another region costs time $\tau_{\text{mig}}$. That time goes to saving the job's progress, called a **checkpoint**, and moving it.

A short-sighted greedy scheduler always picks the cheapest spot price right now. It ignores how much spare time is left. That spare time is called **slack**. It is computed as below.

$S(t) = (D - t) - W_{\text{rem}}(t)$

In words: slack is the time left before the deadline, minus the work still to do. $W_{\text{rem}}(t)$ is the remaining work at time $t$.

Here is what goes wrong. If spot machines get taken back late, little slack is left. The greedy scheduler must then switch to costly on-demand machines to make the deadline.

An evolved rule that watches slack behaves differently. It tracks remaining work against remaining time. It moves to another region only when the expected savings exceed two costs: the move time and the risk of being taken back. It switches to on-demand machines only when slack drops below a safety level.

The UC Berkeley case studies in `arXiv:2510.06189` report results against rules designed by people. ADRS reached up to **5.0x** faster run time (Measured, the paper reports). It also reached up to **50%** lower cost (Measured, the paper reports).

## The basic limit: the score is not the goal

The basic limit in ADRS is the **`incentive_or_proxy_gap`**. A **proxy** is a measured number that stands in for what people want. Evolutionary search raises the exact number the verifier returns, $V(\pi, w)$. It does not know what the researcher meant but did not write down.

Suppose the test traces $\mathcal{W}_{\text{eval}}$ leave something out. They might lack sudden request bursts. They might lack the delay of starting fresh machines. They might ignore memory limits on the hardware. The search will then find rules that take advantage of those gaps. Such rules score well in testing and fail in real use.

The paper `arXiv:2512.14806` concludes that this moves the human work earlier in the process. Researchers now spend most of their effort on three tasks:

- stating the problem precisely,
- collecting varied workload traces,
- building verifiers whose scores match how the real system behaves.

## What this shows, what it does not, and how to prove it wrong

- **What this analysis shows:** Evolutionary search with run-and-check feedback finds stronger rules than a single try from a model. This holds for systems allocation problems with whole-number choices and exact scores.
- **What it does not show:** ADRS does not promise the best rule for workloads missing from the test traces $\mathcal{W}_{\text{eval}}$. It does not remove the cost of building realistic simulators.
- **How to prove it wrong:** Give both methods the same compute budget. Test them on randomized specialist-routing demand patterns and on spot-preemption traces across regions. If a single prompt with no run feedback matches or beats island-based evolutionary search, then the repeated search is not needed for these problems.

---

# Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

> Why does keeping a collection of tested rules, and editing the best ones, beat asking an AI to write one scheduling rule from scratch?

## The Core Answer

A single guess from a computer program picks a common rule. That rule can miss rare cases that matter. A saved collection of working rules lets each test show which small change lowers cost or waiting time. Separate groups each try a different idea before they share their best rules. This fails when the test score rewards a trick instead of real work.

## Five Steps Down to the Root Limit (Incentive Or Proxy Gap)
1. **What changed:** Researchers stopped asking a large language model (LLM) for code in one try. An LLM is the kind of AI that writes text and code. The new method is called AI-Driven Research for Systems (ADRS). ADRS keeps an archive, a saved collection of working programs. The archive is split into islands, separate groups that change on their own. Each program runs on a real system or on a simulator, a program that imitates the system. Each run gives a score. Error messages and timing details from each run go into the next code edit.
2. **Why it helps:** Each new edit starts from a program that already passed the test. The model also sees the exact failures from earlier runs. Without this, the model writes only from what it learned in training. Separate islands keep different kinds of solutions alive. So the search does not settle on one early idea that only looks good at first.
3. **Why that matters:** Computer systems have tests that run and return numbers for delay and cost. An automated search will still use any gap between the test score and the real goal. Only the human designer can close that gap. The designer does this by building realistic test workloads and strict rules.
4. **Concrete picture:** A cloud team runs batch jobs on spot machines. Spot machines are cheap computers that the cloud provider can take back at short notice. A program decides which region runs each job. The team lets ADRS edit that program. Each edited version runs on recorded traces of past machine take-backs. The team sees each version's dollar cost and whether jobs met their deadlines. ADRS keeps the lowest-cost versions in separate island groups.
5. **What would disprove it:** Give a one-try prompt and an island archive the same total LLM token budget. A token is a small piece of text the model reads or writes. Test both on mixture-of-experts (MoE) load-balancing cases with random uneven demand. An MoE model splits its work across many expert parts placed on different chips. Also test both on recorded multi-region spot take-back traces. If the one-try prompt matches or beats the archive on worst-case load and dollar cost, step-by-step evolution is not needed.

## Where This Applies — and Where It Stops
- **Familiar situation:** An AI serving team runs an MoE model on many graphics processing units (GPUs), chips that do many calculations at once. A rule decides how many GPU slots each expert part gets. Demand is uneven, so some GPUs get overloaded. All GPUs must finish before the next step starts, so the busiest GPU sets the pace. The team lets an automated loop edit this rule. Each edit runs on recorded request traffic. The loop records the load on the busiest GPU. It keeps the edits that lower that load.
- **Where this stops matching:** This example uses recorded traffic only. It does not show sudden bursts that are missing from the recording. It does not show the human work needed to build a faithful test. It also does not show whether the kept rule stays best when demand takes a new shape.
- **Boundary / counterexample:** Rules found this way may fail in real use. This happens if the test workload leaves out rare traffic bursts. It also happens if it leaves out waves of machine take-backs. It also happens if it leaves out the delay of moving a job's saved state. These rare events often set the real worst-case cost.
- **Transfer check:** A database team uses an automated search loop to evolve its caching rule. A cache keeps copies of often-used data in fast memory. The loop scores each rule only on average response time over one quiet week of recorded queries. *What happens when the top-scoring rule runs during a busy sales week, and what guard was missing?*
  - *Strong answer:* Predicts slow responses or overload in the busy week. Explains that the search tuned the rule to a narrow quiet-week score. Names the missing guard: varied busy-week test traffic plus hard limits on worst-case response time.
  - *Common misconception:* Thinks more search rounds on the same quiet week will make the rule safe for busy weeks.

## Technical Terms & Sources
- **Technical terms:** **AI-Driven Research for Systems (ADRS)** (a repeated loop that writes, tests, and improves runnable system rules using a measured score), **Island-Based Evolutionary Archive** (separate saved collections of working rules that change on their own before sharing their best rules), **Hamilton's Apportionment (Largest Remainder Method)** (splitting whole machine slots by each part's share of traffic, then giving leftover slots to the largest leftover fractions), **Multi-Region Spot Scheduling** (moving jobs on cheap machines that can be taken back between regions, weighing low prices against move delays and spare time before the deadline)
- **Source:** `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md` (SHA-256: `9ff546336b7a69e7…`)
- **Scope limits:** The source does not show that an evolved rule stays best on new workloads outside the test set. The source does not remove the engineering work needed to build faithful tests.

*Draft under human review.*
