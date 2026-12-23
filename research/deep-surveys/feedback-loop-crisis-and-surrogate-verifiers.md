# The Feedback Loop Crisis and Two-Stage Surrogate Verifiers

> **Pinned Sources:**
> - Arya Tschand, Chenyu Wang, Zishen Wan, ..., Vijay Janapa Reddi (Harvard), *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*, `arXiv:2602.15241` (Feb 2026).
> - Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).
> - Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).

## 1. Core Problem: The Generation–Verification Speed Mismatch

Across the computing stack—from distributed software runtimes down to compiler passes, microarchitecture simulators, and RTL silicon synthesis—generative models produce candidate designs in seconds. Exact verification, however, requires running full compilation toolchains, cycle-accurate simulators, place-and-route flows, or physical timing sign-off that take minutes, hours, or days.

In `arXiv:2602.15241` (analyzing more than 275 papers across 11 application areas and 3 stack layers), Tschand et al. identify this recurring bottleneck as the **feedback loop crisis**, also emphasized in Partha Ranganathan's `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115501_LinkedIn.jpg`).

Let $t_g$ be the wall-clock time for a generative model to propose one candidate design, and let $t_v$ be the wall-clock time for the exact ground-truth verifier to evaluate it. For a sequential search budget of total wall-clock time $T$, the number of verified iterations is:

$$N_{\text{exact}} = \left\lfloor \frac{T}{t_g + t_v} \right\rfloor$$

When $t_g = 2\text{ seconds}$ and a hardware sign-off simulator takes $t_v = 3600\text{ seconds}$ (60 minutes), the speed ratio is $t_v / t_g = 1800$. Over a 24-hour search budget ($T = 86400\text{ s}$), a naive loop completes at most $N_{\text{exact}} = 23$ verified evaluations. Making the AI generator 10x faster ($t_g = 0.2\text{ s}$) changes $N_{\text{exact}}$ from 23 to 23—zero measurable gain. By Amdahl's Law applied to iterative search, the verification step dominates total latency whenever $t_v \gg t_g$.

## 2. Two-Stage Surrogate Pre-Screening Mathematics

To break the verification bottleneck without sacrificing final correctness, `arXiv:2602.15241` distills the principle of **designing for continuous feedback** via hierarchical or multi-fidelity verification.

Consider a two-stage pipeline:
1. **Stage 1 (Fast Surrogate Pre-Screener):** A learned or analytical surrogate model $\hat{f}(x)$ evaluates each candidate in time $t_s \ll t_v$ (for example, $t_s = 1\text{ second}$). Only candidates with predicted score $\hat{f}(x) \ge \tau$ advance to Stage 2.
2. **Stage 2 (Exact Sign-Off Verifier):** The ground-truth simulator or synthesis toolchain $f(x)$ runs only on the fraction $\alpha \in (0, 1]$ of candidates that pass the surrogate threshold $\tau$.

The expected wall-clock time per generated candidate drops from $t_g + t_v$ to:

$$\mathbb{E}[t_{\text{2-stage}}] = t_g + t_s + \alpha \cdot t_v$$

The effective candidate screening throughput multiplier over exact-only verification is:

$$S(\alpha) = \frac{t_g + t_v}{t_g + t_s + \alpha \cdot t_v}$$

For $t_g = 2\text{ s}$, $t_s = 1\text{ s}$, $t_v = 3600\text{ s}$, and a pass rate $\alpha = 0.05$ (5% of candidates sent to full sign-off), the average time per candidate drops from $3602\text{ s}$ to $183\text{ s}$—a **19.7x throughput increase** in screened candidates per wall-clock hour.

## 3. Surrogate Error, Recall, and False-Accept Risk

A fast surrogate is never exact. Suppose the surrogate prediction is $\hat{f}(x) = f(x) + \varepsilon$, where $\varepsilon$ is approximation error with standard deviation $\sigma_s$. Two distinct failure modes govern system reliability:

1. **False Rejects (Lost Recall):** A genuinely high-performing candidate satisfies $f(x) \ge y^*$ but is discarded because $\hat{f}(x) < \tau$. Raising $\tau$ reduces $\alpha$ (increasing throughput) but increases false rejects.
2. **False Accepts (Wasted Sign-Off or Unsafe Release):** A bad candidate with $f(x) < y_{\text{safe}}$ passes the surrogate ($\hat{f}(x) \ge \tau$).
   - If the surrogate is used **only as a pre-screener** before mandatory exact sign-off, a false accept wastes one $t_v$ slot of simulator time, reducing net efficiency, but **zero** invalid designs reach production because Stage 2 catches them.
   - If the surrogate is mistakenly used **to replace** exact sign-off, false accepts escape directly into deployment—causing timing violations, memory corruption, or SLA breaches.

In evolutionary search (`arXiv:2512.14806`), surrogate drift creates an additional hazard: as the generator evolves designs outside the surrogate's training distribution, $\sigma_s$ grows. Calibration therefore requires continuously updating the surrogate using every new exact evaluation $(x, f(x))$ produced by Stage 2, closing a multi-fidelity feedback loop.

## 4. Fundamental Limit: Feedback or Delay

The fundamental limit is **`feedback_or_delay`**. Physical and computational verification imposes a nonzero latency floor $t_v$ required to simulate signal propagation, memory contention, or transistor timing. When decision generation outpaces verification delay by three orders of magnitude, search stalls unless verification is factored into cheap, informative early filters coupled with exact final sign-off.

## 5. Verification Boundary and Falsification Condition

- **What this analysis establishes:** Factoring verification into a calibrated fast surrogate pre-screener plus exact final sign-off increases the number of high-quality verified designs discovered per unit wall-clock time while preserving zero-defect final sign-off.
- **What it does not establish:** A surrogate model alone cannot certify physical or functional correctness; removing exact Stage 2 sign-off introduces non-zero false-accept escapes.
- **Disproof condition:** If a surrogate model's rank correlation with the exact simulator drops near zero (random filtering), then the expected number of true high-performing candidates found per wall-clock hour under two-stage filtering will fail to beat exact-only search, disproving the surrogate's utility.
