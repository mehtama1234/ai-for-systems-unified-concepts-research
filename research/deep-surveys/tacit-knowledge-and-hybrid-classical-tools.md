# The Tacit Knowledge Problem and Hybrid AI + Classical Tools

> **Pinned Sources:**
> - Arya Tschand, Chenyu Wang, Zishen Wan, ..., Vijay Janapa Reddi (Harvard), *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*, `arXiv:2602.15241` (Feb 2026).
> - Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).
> - Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).

## 1. Core Problem: Undocumented Systems Intuition (Tacit Knowledge)

Production computing systems rely on hard operational constraints that rarely appear cleanly in public codebases or training corpora: thermal throttling envelopes, tail-latency service-level objectives (SLOs) under bursty traffic, lock-contention cliffs, power-delivery limits, and hardware errata.

In `arXiv:2602.15241`, Tschand et al. designate this recurring obstacle across software, architecture, and silicon as the **tacit knowledge problem**—also highlighted in Partha Ranganathan's `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115501_LinkedIn.jpg`). Because this operational knowledge is unwritten, site-specific, or embedded in decades-old engineering conventions, a pure end-to-end generative model trained on public data lacks the information needed to respect those hidden boundaries.

Let $\mathcal{K}_{\text{public}}$ denote the information present in training data and $\mathcal{K}_{\text{tacit}}$ denote the undocumented operational constraints governing a live system. Let $\mathcal{S}_{\text{safe}} \subset \mathcal{A}$ be the true feasible set of control actions defined by $\mathcal{K}_{\text{public}} \cup \mathcal{K}_{\text{tacit}}$. An end-to-end AI policy $\pi_{\text{AI}}$ trained only on $\mathcal{K}_{\text{public}}$ optimizes over a larger, unconstrained action set $\mathcal{A}$, producing actions $a_t = \pi_{\text{AI}}(x_t)$ that can exit $\mathcal{S}_{\text{safe}}$ during distribution shifts or traffic bursts.

## 2. Queueing Physics Under Bursty Traffic

Consider a server cluster or request scheduler tuning an admission or batching parameter $u_t$ under time-varying arrival rate $\lambda_t$ and service capacity $\mu$. In steady-state M/M/1 queueing, mean latency scales as $1 / (\mu - \lambda)$, which diverges steeply as utilization $\rho_t = \lambda_t / \mu \to 1$.

Under normal traffic ($\rho_t \approx 0.65$), an end-to-end AI tuner that aggressively increases batch size or reduces headroom to maximize average throughput appears to improve steady-state efficiency. However, when a sudden burst pushes $\lambda_t$ close to $\mu$, the undocumented queue-depth or tail-latency safety bound $L_{\text{p99}} \le L_{\max}$ is violated abruptly. Because the model never observed the unwritten site-specific headroom rule in $\mathcal{K}_{\text{public}}$, it cannot infer where the cliff lies before crossing it.

## 3. Design Principle: Hybrid AI Proposals Wrapped in Classical Hard Invariants

To overcome the tacit knowledge gap without discarding decades of proven engineering, `arXiv:2602.15241` identifies two paired design principles: **embracing hybrid approaches** (combining generative AI with classical deterministic tools) and **building on decades of systems knowledge**.

In a hybrid architecture, responsibilities are partitioned cleanly:

1. **AI Proposal Layer:** The generative model proposes candidate configurations, schedules, or tuning actions $\tilde{a}_t = \pi_{\text{AI}}(x_t)$ to explore high-dimensional trade-offs where hand-tuned heuristics are conservative.
2. **Classical Deterministic Guard / Projection Layer:** A classical solver, static analyzer, formal checker, or control barrier projects $\tilde{a}_t$ onto the verified safe set $\mathcal{S}_{\text{safe}}(x_t)$ before execution:

$$a_t = \Pi_{\mathcal{S}_{\text{safe}}(x_t)}(\tilde{a}_t) = \arg\min_{a \in \mathcal{S}_{\text{safe}}(x_t)} \|a - \tilde{a}_t\|$$

Examples across the computing stack (`arXiv:2602.15241`) include:
- **Distributed systems & scheduling:** AI proposes placement or batching adjustments while classical rate limiters, circuit breakers, and admission-control bounds enforce tail-latency and memory ceilings.
- **Compilers:** AI proposes pass orderings or loop transformations while deterministic compiler verification guarantees semantic equivalence.
- **Silicon / RTL design:** AI proposes microarchitectural or RTL candidates while classical electronic design automation (EDA) tools enforce design-rule checks (DRC), static timing analysis (STA), and formal equivalence.

## 4. Why Hybrid Dominates Pure End-to-End AI

Let $R(a_t, x_t)$ be the throughput reward and $I_{\text{viol}}(a_t, x_t) \in \{0, 1\}$ be an indicator of safety or SLO violation.
- **Pure classical conservative baseline:** Achieves $I_{\text{viol}} = 0$ (zero safety violations) by leaving large static safety margins, sacrificing throughput during calm traffic.
- **Pure end-to-end AI tuner:** Captures higher throughput during calm intervals, but suffers frequent safety violations ($I_{\text{viol}} = 1$) during bursty regimes because $\mathcal{K}_{\text{tacit}}$ is missing from its weights.
- **Hybrid AI + classical guard:** Captures the AI's throughput gains whenever $\tilde{a}_t \in \mathcal{S}_{\text{safe}}(x_t)$ and clamps $\tilde{a}_t$ to the boundary whenever a burst threatens an invariant, achieving high throughput **and** $I_{\text{viol}} = 0$.

## 5. Fundamental Limit: Information

The fundamental limit is **`information`**. A generative model cannot respect constraints that are absent from its training data and runtime context ($\mathcal{K}_{\text{tacit}} \notin \mathcal{K}_{\text{public}}$). Encoding tacit systems constraints explicitly inside classical deterministic guards supplies the missing structural information at runtime, preventing out-of-distribution failures.

## 6. Verification Boundary and Falsification Condition

- **What this analysis establishes:** Wrapping AI tuning proposals inside deterministic classical safety invariants eliminates undocumented latency and capacity violations under bursty traffic while retaining throughput gains over static conservative baselines.
- **What it does not establish:** A classical guard can only enforce invariants that engineers explicitly encode in $\mathcal{S}_{\text{safe}}$; unencoded failure modes remain unprotected.
- **Disproof condition:** If a pure end-to-end AI tuner trained without explicit safety constraints achieves zero latency and capacity violations across adversarial bursty traffic regimes while matching hybrid throughput, then classical safety wrappers are unnecessary for that operating regime.
