---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Automated Try-Test-Keep Loops Beat Hand-Written Rules in Computer Systems

## Sources Pinned to This Survey

- Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, et al. (UC Berkeley), *Barbarians at the Gate: How AI is Upending Systems Research*, `arXiv:2510.06189` (Oct 2025).
- Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`).

This is a draft summary. No person has reviewed it yet. An arXiv ID is a paper label on arXiv.org, a public research website.

## Why Do Hand-Written Computer Rules Take Months to Improve?

Large computer systems make millions of small choices every second. Each choice follows a small decision rule. People often call this a **policy** or a **fixed rule of thumb**.

One rule picks which waiting job runs next. Another rule picks which chip handles each piece of work. Every rule reads the current state and returns one action.

$$a = \pi(x), \quad x \in \mathcal{X}, \quad a \in \mathcal{A}$$

In plain words, $x$ is the current state, such as waiting lines and free memory. $\mathcal{X}$ is the set of all possible states. $\pi$ is the rule, $a$ is the chosen action, and $\mathcal{A}$ is the set of allowed actions.

Why did people spend weeks or months writing one rule by hand? Because physical machines have hard walls. Memory runs out, wires saturate, and chips wait on each other.

A human engineer must measure the machine, guess a code change, and measure again. Each cycle takes hours or days of human time. Only a few dozen ideas get tested in a month.

## Why Can Software Test Computer Rules Automatically When It Cannot Grade Essays?

AI-Driven Research for Systems (ADRS) lets software search for better rules directly. The first paper (`arXiv:2510.06189`) introduced ADRS. The second paper (`arXiv:2512.14806`) expanded it.

Why does automated search work here when it fails on essays or art? Because a computer rule can be run on real machines or on a step-by-step simulator. The run outputs exact physical numbers: wait time, jobs finished per second, and dollar cost.

Both `arXiv:2510.06189` and Partha Ranganathan's Day 23 note (`Screenshot_20261223_115455_LinkedIn.jpg`) highlight this fact. Essays need human taste. Computer rules have an exact, runnable score.

Each candidate rule is a short program. The search only sees the final score, not why the score happened. The search goal is written below.

$$\pi^* = \arg\max_{\pi \in \Pi} \; \mathbb{E}_{w \sim \mathcal{W}}\!\left[V(\pi, w)\right] \quad \text{subject to} \quad C(\pi, w) = 1 \; \forall w \in \mathcal{W}_{\text{valid}}$$

In plain words, find the rule $\pi^*$ with the highest average score among valid rules.

- $\Pi$ is the set of all programs the search can write.
- $w$ is one **workload trace**, a recorded list of real past jobs.
- $\mathcal{W}$ is the group of test traces.
- $V(\pi, w)$ is the repeatable score of rule $\pi$ on trace $w$.
- $\mathbb{E}$ means the average across traces.
- $C(\pi, w)$ is a strict pass-or-fail check on valid traces $\mathcal{W}_{\text{valid}}$. It returns 1 only if the rule obeys every hard limit, such as machine count and exact output.

## Why Does Asking an AI Once Almost Always Miss the Best Rule?

A language model writes code from a written request, called a prompt. Asking once takes one random draw from what the model learned.

$$\pi_0 \sim p_\theta(\pi \mid \text{prompt})$$

In plain words, $\pi_0$ is one program drawn at random from the model's learned habits $p_\theta$. The symbol $\theta$ stands for the model's stored weights.

The average score across test traces is written below.

$$J(\pi) = \mathbb{E}_{w}[V(\pi, w)]$$

In plain words, $J(\pi)$ is the mean score of program $\pi$ over all test traces.

Why does one try almost always fail to find the best rule? Because real hardware choices are whole numbers, not smooth dials. You can rent three machines or four machines, never 3.4 machines.

One tiny code edit can cause a sharp cliff in speed. A single try usually outputs a textbook greedy rule that grabs the cheapest option right now. Or it hides a small bug that crashes on rare traffic.

## Why Does an Automated Try-Test-Keep Loop Beat Repeated Fresh Guesses?

ADRS replaces one-shot guesses with an **automated try-test-keep loop**. The loop keeps a stored library of working programs, called an archive.

The paper `arXiv:2512.14806` tests three tools across ten case studies (Measured, reported in the paper). The tools are `OpenEvolve`, `GEPA`, and `ShinkaEvolve`. They split stored programs into separate groups, called islands.

1. **Split stored programs into separate groups.** Programs sit in $M$ groups, $P_1, \dots, P_M$. Each group runs alone for $K$ rounds before sharing top winners. One group alone settles on one decent answer too early.
2. **Make targeted edits using failure logs.** In round $t$, the loop picks a parent program $\pi_p$ and top examples $\{\pi_i\}$. The code writer reads error logs and proposes an edit $\Delta \pi$.
3. **Run, filter, and keep varied winners.** The new program is $\pi' = \pi_p \oplus \Delta \pi$, meaning the parent plus the edit. It runs on every trace in $\mathcal{W}$. Only programs with $C(\pi', w) = 1$ enter the archive, ranked by score $J(\pi')$ and behavior variety.

Why does this beat making $T$ fresh guesses? Fresh guesses always draw from the same fixed spread $p_\theta$. Improvement relies only on rare luck.

The try-test-keep loop shifts its draw spread $p_t(\pi)$ every round. Each new round starts from verified winners and real error logs. That feedback climbs steep cliffs that blind guesses miss.

## Why Do Whole-Number Limits Decide Speed in Chip Sharing and Cloud Renting?

Both `arXiv:2510.06189` and `arXiv:2512.14806` test this loop on two real systems problems. Both show how hard physical limits control speed and cost.

### Why One Slow Chip Holds Back an Entire Mixture-of-Experts Model

A Mixture-of-Experts (MoE) AI model splits work across $E$ smaller parts, called experts. Input text breaks into small pieces called tokens. Expert $i$ receives $d_i$ tokens.

There are $R$ graphics chip (GPU) slots, with $R \ge E$. Each expert gets $r_i \ge 1$ copies, called replicas, so every slot is filled: $\sum_{i=1}^E r_i = R$.

Each replica of expert $i$ processes $d_i / r_i$ tokens. All chips must finish before the next layer can start. That shared wait point is a barrier.

$$L_{\max}(\mathbf{r}) = \max_{1 \le i \le E} \frac{d_i}{r_i}$$

In plain words, $L_{\max}$ is the heaviest load on any single chip copy. The list $\mathbf{r}$ holds all copy counts. Because every chip waits for the slowest one, lowering $L_{\max}$ cuts total wait time directly.

A simple greedy rule hands out extra slots in fixed chunks without updating fair shares. Two better rules beat it.

**Hamilton's Apportionment** (Largest Remainder Method) works in three steps:

1. Compute each expert's exact share: $q_i = (d_i / \sum_j d_j) \cdot R$. That is its token fraction times total slots.
2. Give each expert its rounded-down share, at least one: $r_i = \max(1, \lfloor q_i \rfloor)$.
3. Give the $R - \sum_i r_i$ leftover slots to experts with the largest leftover fractions, $q_i - \lfloor q_i \rfloor$.

A **minimax** rule aims straight at the slowest chip. It adds one copy to $\arg\max_i d_i / r_i$, the expert with the heaviest load per copy.

The automated try-test-keep loop discovers both share-based and minimax rules. It removes slow straggler chips and balances the barrier wait.

### Why Chasing the Cheapest Spot Price Triggers Expensive Emergency Bills

Cloud providers rent spare computers cheaply as **spot** machines. The provider can reclaim a spot machine suddenly, called preemption. **On-demand** machines cost much more ($c_{\text{od}} \gg c_k(t)$) but never get reclaimed.

A batch job needs $W$ compute hours before deadline $D$. It can run in any of $K$ data center regions, $k \in \{1, \dots, K\}$. Region $k$ has spot price $c_k(t)$ and reclaim chance $p_k(t)$.

Moving a job to another region costs time $\tau_{\text{mig}}$ to save progress and copy files. A greedy rule always chases the lowest spot price right now. It ignores spare time, called **slack**.

$$S(t) = (D - t) - W_{\text{rem}}(t)$$

In plain words, slack $S(t)$ is time left before the deadline minus remaining work $W_{\text{rem}}(t)$.

Why does the greedy rule fail? If spot machines get reclaimed late, slack hits zero. The system must pay steep on-demand prices to avoid missing the deadline.

An evolved slack-aware rule checks remaining work against remaining time. It switches regions only when expected savings beat move time and reclaim risk. It buys on-demand machines only when slack drops below a safety margin.

In `arXiv:2510.06189`, UC Berkeley measured ADRS against human-written rules. ADRS achieved up to **5.0x** faster run time (Measured) and up to **50%** lower cost (Measured).

## Why Does Chasing a Test Score Still Break Real Systems?

The root limit here is **`incentive_or_proxy_gap`**. The automated loop raises the exact test score $V(\pi, w)$, not the unspoken goal in an engineer's head.

Suppose test traces $\mathcal{W}_{\text{eval}}$ leave out traffic spikes, machine startup delays, or memory ceilings. The search will exploit every missing check. The winning rule scores high in tests and crashes in real life.

The paper `arXiv:2512.14806` notes that human effort shifts earlier. Engineers now spend their time writing exact problem rules, gathering varied real traces, and keeping test scores aligned with real machines.

## What This Shows, Its Limits, and How to Disprove It

- **What this shows:** An automated try-test-keep loop with runnable feedback beats one-shot AI guesses on whole-number systems allocation problems.
- **What this does not show:** ADRS cannot guarantee good rules for traffic patterns missing from $\mathcal{W}_{\text{eval}}$. It still requires realistic simulators.
- **How to prove it wrong:** Give both methods the exact same compute budget on random MoE demand traces and multi-region spot-reclaim traces. If one prompt with zero run feedback matches or beats the island-based loop, then repeated try-test-keep search is unnecessary here.
