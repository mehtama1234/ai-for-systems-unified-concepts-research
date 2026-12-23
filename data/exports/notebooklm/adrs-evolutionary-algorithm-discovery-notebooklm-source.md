# ai-for-systems-unified-concepts-research — Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

# AI-Driven Research for Systems (ADRS) and Evolutionary Algorithm Discovery

> **Pinned Sources:**
> - Audrey Cheng, Shu Liu, Melissa Pan, Zhifei Li, et al. (UC Berkeley), *Barbarians at the Gate: How AI is Upending Systems Research*, `arXiv:2510.06189` (Oct 2025).
> - Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).
> - Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`).

## 1. Core Problem and First-Principles Formulation

Systems engineering relies on control policies, scheduling heuristics, and resource-placement algorithms that map runtime state $x \in \mathcal{X}$ to discrete allocation decisions $a = \pi(x) \in \mathcal{A}$. For decades, human researchers designed each policy $\pi$ by hand, iterating over weeks or months of profiling and code edits.

AI-Driven Research for Systems (ADRS), introduced in `arXiv:2510.06189` and expanded in `arXiv:2512.14806`, reformulates algorithm design as black-box program search over an executable policy space $\Pi$:

$$\pi^* = \arg\max_{\pi \in \Pi} \; \mathbb{E}_{w \sim \mathcal{W}}\!\left[V(\pi, w)\right] \quad \text{subject to} \quad C(\pi, w) = 1 \; \forall w \in \mathcal{W}_{\text{valid}}$$

Here $w \in \mathcal{W}$ is a systems workload trace, $V(\pi, w)$ is a deterministic performance score (such as negative tail latency, throughput, or negative cloud dollar cost), and $C(\pi, w) \in \{0, 1\}$ is a hard correctness predicate (such as capacity bounds, deadlock freedom, or output equivalence).

Why does this formulation work specifically in systems research? As noted in `arXiv:2510.06189` and highlighted in Partha Ranganathan's `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115455_LinkedIn.jpg`), systems problems admit **objective, executable verifiers**. Unlike open-ended prose or aesthetic tasks, a candidate policy $\pi$ can be compiled and executed against a real system or deterministic simulator to obtain exact measurements of latency, throughput, and cost.

## 2. Why Single-Shot Prompting Fails and Evolutionary Search Succeeds

A single-shot language model call samples one program $\pi_0 \sim p_\theta(\pi \mid \text{prompt})$ from its prior over code seen during training. In systems optimization, the objective landscape $J(\pi) = \mathbb{E}_{w}[V(\pi, w)]$ is non-convex, discontinuous, and sensitive to discrete integer constraints. A single sample almost always lands on a textbook greedy heuristic or suffers a subtle edge-case bug.

ADRS frameworks—including `OpenEvolve`, `GEPA`, and `ShinkaEvolve` evaluated across ten case studies in `arXiv:2512.14806`—replace single-shot generation with an **island-based evolutionary archive**:

1. **Population Partitioning (Islands):** Candidate programs are grouped into $M$ semi-isolated sub-populations (islands) $P_1, \dots, P_M$. Each island evolves independently for $K$ steps before periodic migration shares top programs across islands. This prevents premature collapse onto a single local optimum.
2. **Guided Mutation and Crossover:** At generation $t$, a parent program $\pi_p$ and high-scoring inspiration programs $\{\pi_i\}$ are sampled from an island archive. A code-generating model proposes a diff $\Delta \pi$ conditioned on the verifier's execution traces and error diagnostics.
3. **Deterministic Scoring and Selection:** The candidate $\pi' = \pi_p \oplus \Delta \pi$ is evaluated on the workload suite $\mathcal{W}$. Only candidates passing $C(\pi', w) = 1$ enter the archive, ranked by $J(\pi')$ and behavioral diversity descriptors.

The expected best score after $T$ independent single-shot trials grows only with the extreme-value tail of the static prior $p_\theta$. In contrast, evolutionary search shifts the sampling distribution $p_t(\pi)$ upward every generation by conditioning on verified high-fitness parents and diagnostic failure logs, enabling discovery of non-obvious mathematical structures.

## 3. Concrete Systems Mechanisms: MoE Load Balancing and Multi-Region Spot Scheduling

Two flagship systems domains studied in `arXiv:2510.06189` and `arXiv:2512.14806` illustrate how discrete math governs systems performance:

### 3.1 Mixture-of-Experts (MoE) Inference Load Balancing
Consider $E$ logical experts with token demand counts $d_1, \dots, d_E$ and $R \ge E$ physical GPU replica slots. Each expert $i$ must receive an integer count $r_i \ge 1$ of physical replicas such that $\sum_{i=1}^E r_i = R$. The per-replica load on expert $i$ is $d_i / r_i$, and the synchronous barrier latency of the MoE layer is determined by the maximum per-replica load:

$$L_{\max}(\mathbf{r}) = \max_{1 \le i \le E} \frac{d_i}{r_i}$$

A naive greedy heuristic assigns one replica per expert and then iteratively allocates remaining replicas in fixed batches or by raw demand rank without recomputing fractional quotas. By contrast, **Hamilton's Apportionment (Largest Remainder Method)** computes each expert's exact proportional quota $q_i = (d_i / \sum_j d_j) \cdot R$, assigns $r_i = \max(1, \lfloor q_i \rfloor)$, and distributes the remaining $R - \sum_i r_i$ slots to the experts with the largest fractional remainders $q_i - \lfloor q_i \rfloor$ (or, for minimax load, iteratively increments $r_i$ for $\arg\max_i d_i / r_i$). Evolutionary search discovers quota-based and minimax integer allocation rules that eliminate straggler GPUs and reduce maximum per-replica imbalance.

### 3.2 Multi-Region Cloud Spot Scheduling
In multi-region spot scheduling (`arXiv:2510.06189`, `arXiv:2512.14806`), a batch job requiring $W$ compute-hours before deadline $D$ can run across regions $k \in \{1, \dots, K\}$ with time-varying spot prices $c_k(t)$, preemption probabilities $p_k(t)$, and fallback on-demand price $c_{\text{od}} \gg c_k(t)$. Switching regions incurs checkpoint migration overhead $\tau_{\text{mig}}$.

A myopic greedy scheduler always picks the lowest spot price at time $t$ and ignores remaining slack $S(t) = (D - t) - W_{\text{rem}}(t)$. When spot capacity is preempted late in the window, the myopic policy is forced onto expensive on-demand instances. An evolved slack-aware policy tracks the ratio of remaining work to remaining deadline, switches proactively only when expected savings exceed migration cost plus preemption risk, and reserves on-demand fallback strictly when $S(t)$ falls below a safety threshold. Across the UC Berkeley case studies (`arXiv:2510.06189`), ADRS achieved up to **5.0x runtime improvements** or **50% cost reductions** compared with human-designed baselines.

## 4. Fundamental Limit: The Incentive / Proxy Gap

The fundamental limit exposed by ADRS is the **`incentive_or_proxy_gap`**. Evolutionary search optimizes the exact scalar score returned by the verifier $V(\pi, w)$, not the human researcher's unstated engineering intent.

If the evaluator workload $\mathcal{W}_{\text{eval}}$ omits bursty traffic spikes, cold-start migration delays, or hardware memory limits, the evolutionary loop relentlessly exploits those omissions. As `arXiv:2512.14806` concludes, automating algorithm search moves the human bottleneck upstream: researchers must now invest their primary effort in **problem formulation, workload diversity, and faithful verifier design** so that high verifier scores genuinely correspond to production systems performance.

## 5. Verification Boundary and Falsification Condition

- **What this analysis establishes:** Evolutionary archive search conditioned on executable verifier feedback systematically outperforms single-shot code generation on discrete systems allocation problems where exact objective metrics exist.
- **What it does not establish:** ADRS does not guarantee optimality on unseen workload distributions absent from $\mathcal{W}_{\text{eval}}$, nor does it eliminate the cost of building realistic simulators.
- **Disproof condition:** If a single-shot prompt without iterative execution feedback matches or beats an island-based evolutionary archive across randomized MoE demand skews and multi-region spot preemption traces under identical compute budgets, then iterative evolutionary search is unnecessary for these systems problems.

---

# Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** pool, test, score, branch, shortcut

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does keeping a pool of tested rules and mutating the winners beat asking an AI to write one scheduling rule from scratch?

A single guess picks one common rule and misses hidden edge cases. Keeping a pool of working rules lets each test show which small change lowers cost or waiting time. Separate groups let each branch try a different idea before sharing winners. This fails when the test score rewards a shortcut instead of real work.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Replacing single-shot LLM code generation with an island-based evolutionary archive (ADRS) that scores executable programs against a real system or simulator and feeds runtime diagnostics back into the next mutation.
2. **Why it helps:** Each generation conditions new code edits on verified parent programs and concrete failure traces rather than sampling blindly from the model's static prior, while isolated islands preserve distinct algorithmic branches so search does not collapse onto one greedy local trap.
3. **Why that matters:** Computer systems have objective, runnable tests for latency and cost, yet automated search will still exploit any gap between the test score and true production goals unless the human designer builds faithful workloads and constraints.
4. **Simple picture:** Several small cooking teams test variations of a recipe on real tasters, keep the top dishes in separate notebooks, and occasionally trade their best tricks instead of relying on one chef's first guess.
5. **What would disprove it:** Run a single-shot prompt and an island-based evolutionary archive with the same total LLM token budget on randomized MoE load-balancing skews and multi-region spot-preemption traces; if single-shot prompting matches or beats the archive on worst-case load and dollar cost, iterative evolution is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A delivery dispatcher splits ten drivers into three regional groups, tries small route tweaks each week, measures actual late deliveries, and shares the winning route rule across groups.
- **Where the analogy breaks:** Human drivers notice unwritten street hazards and refuse unsafe shortcuts, whereas automated code search will ruthlessly exploit any missing constraint in a software simulator.
- **Boundary / counterexample:** Evolutionary discovery fails to transfer to production if the evaluation workload omits rare traffic bursts, preemption storms, or checkpoint migration delays that dominate real-world tail cost.
- **Transfer puzzle:** A hospital uses an automated search loop to evolve nurse shift-scheduling rules, scoring each rule only on average payroll cost over a calm summer month. *What happens when the top-scoring rule is deployed during a winter flu surge, and what guard was missing?*
  - *Strong answer:* Predicts severe understaffing during winter surges because the search optimized a narrow summer-cost proxy, and names diverse surge workloads plus hard minimum-coverage constraints as the missing guard.
  - *Common misconception:* Assumes running more search generations on the same summer dataset will automatically make the schedule safe for winter surges.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **AI-Driven Research for Systems (ADRS)** (iterative loop that generates, tests, and refines runnable systems rules using an objective score), **Island-Based Evolutionary Archive** (separate pools of saved working rules that evolve on their own branches before trading winners), **Hamilton's Apportionment (Largest Remainder Method)** (splitting whole machine slots in proportion to traffic shares and giving leftover slots to the largest fractional remainders), **Multi-Region Spot Scheduling** (moving interruptible compute jobs across regions while balancing cheap prices against migration delay and deadline slack)
- **Source:** `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md` (SHA-256: `d74baea9fbe1932e…`)
- **What proof does not establish:** Does not prove that an evolved policy remains optimal under unseen workload distributions outside the simulator suite, nor does it eliminate the engineering effort required to construct faithful evaluators.
