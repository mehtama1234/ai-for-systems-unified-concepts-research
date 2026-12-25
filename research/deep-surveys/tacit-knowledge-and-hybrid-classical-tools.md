---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Unwritten Physical Limits Break Pure AI Tuners—and How Fixed Safety Guards Keep Speed High

## Verified Sources Backing This Survey

- Arya Tschand, Chenyu Wang, Zishen Wan, ..., Vijay Janapa Reddi (Harvard), *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*, `arXiv:2602.15241` (Feb 2026).
- Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).
- Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).

This is a draft. No person has reviewed it yet.

## Why Do Pure AI Tuners Break Live Systems Even After Reading Public Code?

Live computer systems obey strict physical walls. Public code and online textbooks rarely list those walls.

- **Heat slowdown limits.** Chips cut their own speed when heat passes an unwritten threshold.
- **Slowest-reply targets (SLOs).** Customer promises cap the wait of the slowest 1% of replies during bursts.
- **Shared-lock jams.** When too many tasks wait on one data lock, speed collapses at once.
- **Power ceilings.** Each server rack and chip can draw only a fixed watt budget safely.
- **Chip bugs (errata).** Hardware makers find hidden silicon flaws only after shipping.

In `arXiv:2602.15241`, Tschand et al. find this barrier across software, chip layouts, and circuits. They call it the **tacit knowledge problem**: vital know-how engineers use but never write down publicly. Partha Ranganathan highlights the same gap in his `#AI4Systems` Day 23 note (`Screenshot_20261223_115501_LinkedIn.jpg`).

Why does a pure end-to-end AI tuner fail here? It learns only from public data $\mathcal{K}_{\text{public}}$. It never sees the site's unwritten rules $\mathcal{K}_{\text{tacit}}$.

- $\mathcal{A}$ is the full set of settings the AI could pick.
- $\mathcal{S}_{\text{safe}} \subset \mathcal{A}$ is the smaller set of safe settings set by public and unwritten rules.

At step $t$, the AI sees state $x_t$ and picks action $a_t = \pi_{\text{AI}}(x_t)$ across all of $\mathcal{A}$. When traffic shifts, unchecked actions step outside $\mathcal{S}_{\text{safe}}$.

## Why Do Server Wait Times Explode Suddenly When Traffic Spikes?

Consider a server pool tuning setting $u_t$, such as batch size or request intake. Requests arrive at rate $\lambda_t$. Servers finish them at fixed rate $\mu$.

In the standard **M/M/1** queue model (random arrivals, random service times, one server), average wait scales as shown below.

$$\text{Average Wait} \propto \frac{1}{\mu - \lambda}, \qquad \rho_t = \frac{\lambda_t}{\mu}$$

In plain words, wait time depends on spare capacity, $\mu - \lambda$. Utilization $\rho_t$ is how busy the server is. As $\rho_t$ nears 1, spare capacity shrinks to zero and wait time shoots up.

Why does calm-traffic tuning trigger a crash during bursts? Suppose normal traffic sits near $\rho_t \approx 0.65$ (Assumed). A pure AI tuner raises batch size and cuts spare capacity to boost requests per second (throughput).

In calm traffic, throughput looks great. Then a burst pushes $\lambda_t$ near $\mu$. The site's unwritten slowest-1% wait limit ($L_{\text{p99}} \le L_{\max}$) snaps at once. Because $\mathcal{K}_{\text{public}}$ omitted that spare-capacity rule, the AI cannot see the cliff ahead.

## Why Does Pairing AI Proposals With Fixed Classical Guards Prevent Crashes Without Losing Speed?

Harvard's survey (`arXiv:2602.15241`) pairs two rules: **embrace hybrid approaches** and **build on decades of systems knowledge**. Instead of unchecked AI control, a hybrid system uses two layers.

1. **AI proposal layer.** The AI proposes setting $\tilde{a}_t = \pi_{\text{AI}}(x_t)$. It explores complex trade-offs where hand-written rules stay too timid.
2. **Fixed classical guard layer.** A repeatable rule-based tool checks $\tilde{a}_t$ before it runs. It may be a solver, code checker, logic prover, or control barrier.

The guard moves every unsafe proposal back to the nearest proven safe setting.

$$a_t = \Pi_{\mathcal{S}_{\text{safe}}(x_t)}(\tilde{a}_t) = \arg\min_{a \in \mathcal{S}_{\text{safe}}(x_t)} \|a - \tilde{a}_t\|$$

In plain words, action $a_t$ is the safe choice closest ($\arg\min$) to proposal $\tilde{a}_t$. The symbol $\Pi$ marks this move to the safe set. Distance is $\|a - \tilde{a}_t\|$. Safe proposals pass through unchanged.

Compare three designs using throughput reward $R(a_t, x_t)$ and safety break flag $I_{\text{viol}}(a_t, x_t) \in \{0, 1\}$. Here 1 means a broken limit.

- **Pure cautious classical rules.** Hold $I_{\text{viol}} = 0$ via wide fixed margins, but lose calm-traffic throughput.
- **Pure end-to-end AI tuner.** Wins high calm throughput, but breaks limits in bursts ($I_{\text{viol}} = 1$) without $\mathcal{K}_{\text{tacit}}$.
- **Hybrid AI plus classical guard.** Keeps AI gains inside $\mathcal{S}_{\text{safe}}(x_t)$ and clamps bursts at the safe edge. It wins high throughput with $I_{\text{viol}} = 0$.

## Why Do Classical Guards Work Across Servers, Compilers, and Silicon Chips?

In `arXiv:2602.15241`, this split protects every layer because each layer already has exact checkers.

- **Distributed servers.** AI proposes batching and placement. Rate limiters cap requests per second. Circuit breakers isolate failing servers. Admission control turns away excess load.
- **Compilers.** AI proposes step orders and loop rewrites. Fixed compiler checks prove the new code computes the exact same result.
- **Chip circuits (RTL).** AI proposes layouts or circuit code. Classical electronic design automation (EDA) tools enforce manufacturing rules (DRC), signal timing (STA), and formal equivalence.

## Why Can Public Training Data Never Supply Site-Specific Safety Rules?

The root limit here is **`information`**. No AI model can obey a hard rule missing from its training text and live inputs: $\mathcal{K}_{\text{tacit}} \notin \mathcal{K}_{\text{public}}$.

Classical guards fix this gap directly. They encode unwritten limits as explicit live rules. That supplies the missing boundary data at run time.

## What Classical Guards Guarantee, Their Limits, and How to Disprove Them

- **What this shows:** Wrapping AI proposals in fixed classical guards stops burst crashes while keeping throughput gains over timid fixed rules.
- **What this does not show:** A guard enforces only rules coded into $\mathcal{S}_{\text{safe}}$. Unwritten failure modes stay exposed.
- **How to prove it wrong:** Train a pure AI tuner with zero safety guards and run fault-inducing bursts. If it hits zero breaks while matching hybrid throughput, guards are unnecessary there.
