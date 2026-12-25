# Why Slow Exact Checking Stalls AI System Design—and How a Fast Pre-Screen Restores Speed Without Letting Bad Designs Pass

## Verified Research Papers and Keynote Commentary Backing This Analysis

- Arya Tschand, Chenyu Wang, Zishen Wan, ..., Vijay Janapa Reddi (Harvard), *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*, `arXiv:2602.15241` (Feb 2026).
- Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).

This is a draft. No person has reviewed it yet.

## AI Proposes System Designs in Seconds, While Exact Checking Takes Hours

A **generative model** is a computer program that writes new things, such as code or a chip layout. Here it writes candidate designs for computer systems. A candidate design is one proposed answer that may or may not be good.

These models now work at every level of computing. That runs from large software programs spread across many machines down to the chip itself.

Some levels it works on:

- **Distributed software**, meaning programs that run across many connected machines.
- **Compiler passes.** A compiler is the program that turns code people write into instructions a chip can run. A pass is one step of that work.
- **Microarchitecture simulators.** Microarchitecture is the inner layout of a processor chip. A simulator is a program that copies how that layout would behave, step by step.
- **RTL silicon synthesis.** RTL (register-transfer level) is a written description of a chip's circuits. Synthesis is the step that turns that description into real circuit parts.

A generative model can propose a candidate design in seconds. Checking that design exactly takes far longer. This exact check is called **verification**.

Verification can mean several slow jobs:

- Running the full chain of compiler tools.
- Running a **cycle-accurate simulator**, a program that copies the chip's behavior one clock tick at a time.
- Running **place-and-route**, the step that decides where each circuit part sits on the chip and how wires connect them.
- Running **timing sign-off**, the final check that every signal arrives on time.

Each of these can take minutes, hours, or days.

Tschand et al. study this in `arXiv:2602.15241`. They review more than 275 papers (Measured, counted by the paper). The papers cover 11 application areas and 3 layers of the computing stack (Measured, as the paper reports).

The authors find the same slow-checking problem again and again. They name it the **feedback loop crisis**. Feedback here means the result of a check that tells you whether a design is good. Partha Ranganathan also stresses this problem in his `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115501_LinkedIn.jpg`).

### Total Checked Designs Are Capped by the Sum of Proposal Time and Checking Time

Some symbols help count how many designs can be checked.

- Let $t_g$ be the real clock time the model takes to propose one design.
- Let $t_v$ be the real clock time the exact checker takes to judge it.
- Let $T$ be the total clock time you allow for the whole search.

In the simplest loop, the model proposes one design, the checker judges it, and then the loop repeats. The number of checked designs is:

$$N_{\text{exact}} = \left\lfloor \frac{T}{t_g + t_v} \right\rfloor$$

In words: divide the total time by the time for one propose-and-check round. Then round down to a whole number. $N_{\text{exact}}$ is the number of designs that get an exact check.

### Making the AI Ten Times Faster Yields Zero Extra Checked Designs When Checking Takes an Hour

Here is a worked example with chosen inputs. These are not measurements.

- The model takes $t_g = 2\text{ seconds}$ per design (Assumed).
- A hardware sign-off simulator takes $t_v = 3600\text{ seconds}$, which is 60 minutes (Assumed).
- So checking is 1800 times slower than proposing (Assumed, worked out from the inputs above). In symbols, $t_v / t_g = 1800$.
- The search runs for 24 hours, which is $T = 86400\text{ s}$ (Assumed).

The simple loop then finishes at most $N_{\text{exact}} = 23$ checked designs (Assumed, worked out from the inputs above).

Now make the model 10 times faster (Assumed). Its time drops to $t_g = 0.2\text{ s}$. The count of checked designs stays at 23. Speeding up the model gives no gain you can measure.

**Amdahl's Law** explains why. It says the slowest part of a job sets the limit on how fast the whole job can go. Here the slow part is the checker. Whenever $t_v$ is far larger than $t_g$ (written $t_v \gg t_g$), checking takes nearly all the time.

## A Fast Rough Pre-Screen Before Exact Sign-Off Multiplies How Many Designs Can Be Tested

The goal is to check more designs without ever letting a bad design through at the end. `arXiv:2602.15241` states a principle for this: **design for continuous feedback**. One way to do that is **multi-fidelity verification**. Fidelity means how close a check is to the exact truth. Multi-fidelity means using a cheap rough check first and a costly exact check later.

A **surrogate model** is a fast stand-in for the slow exact checker. It predicts the checker's answer instead of computing it fully. It may be a learned model trained on past checks. It may also be a hand-written formula.

The two-stage process works in this order:

1. **Stage 1, fast surrogate pre-screen.** The surrogate gives each design a predicted score, written $\hat{f}(x)$. Here $x$ is the design. This takes time $t_s$, which is far smaller than $t_v$. For example, $t_s = 1\text{ second}$ (Assumed). A design moves on only if its predicted score is at least a cutoff $\tau$. In symbols, $\hat{f}(x) \ge \tau$.
2. **Stage 2, exact sign-off check.** The real simulator or synthesis tool computes the true score $f(x)$. It runs only on the designs that passed the cutoff $\tau$. The share of designs that pass is $\alpha$. It is a fraction above zero and at most one, written $\alpha \in (0, 1]$.

Why each stage matters: Stage 1 throws away most weak designs cheaply. Stage 2 keeps the final answer exactly correct.

### Average Time per Design Drops Because Only a Small Share Reaches the Slow Exact Checker

The average clock time spent on each proposed design falls from $t_g + t_v$ to:

$$\mathbb{E}[t_{\text{2-stage}}] = t_g + t_s + \alpha \cdot t_v$$

In words: every design pays the proposal time $t_g$ and the surrogate time $t_s$. Only the share $\alpha$ also pays the slow exact check $t_v$. $\mathbb{E}$ means "the average value of".

### Screening Speed Rises Sharply as the Pre-Screen Filters Out Weak Candidates

The speed-up in designs screened, compared with exact checking alone, is:

$$S(\alpha) = \frac{t_g + t_v}{t_g + t_s + \alpha \cdot t_v}$$

In words: divide the old time per design by the new time per design. $S(\alpha)$ tells you how many times more designs you can screen in the same clock time.

### Passing Five Percent of Candidates to Exact Sign-Off Raises Screening Speed Nearly Twentyfold

Use these chosen inputs (Assumed):

- $t_g = 2\text{ s}$ to propose a design.
- $t_s = 1\text{ s}$ for the surrogate.
- $t_v = 3600\text{ s}$ for the exact check.
- A pass share of $\alpha = 0.05$, so 5% of designs go to full sign-off.

The average time per design falls from $3602\text{ s}$ to $183\text{ s}$ (Assumed, worked out from these inputs). That is a **19.7x** rise in designs screened per clock hour (Assumed, worked out from these inputs).

## Prediction Errors in the Fast Pre-Screen Create a Trade-Off Between Missed Winners and Wasted Checks

A fast surrogate is never exactly right. Write its prediction as $\hat{f}(x) = f(x) + \varepsilon$.

In words: the predicted score equals the true score plus an error $\varepsilon$. The typical size of that error is its **standard deviation**, written $\sigma_s$.

Two different kinds of mistake decide how much you can trust the system.

### Raising the Pre-Screen Cutoff Speeds Up Search but Discards More Truly Good Designs

A good design has a true score at or above a goal $y^*$, so $f(x) \ge y^*$. But the surrogate scores it below the cutoff, so $\hat{f}(x) < \tau$. The design is thrown away.

**Recall** is the share of truly good designs that you keep. False rejects lower recall.

Raising the cutoff $\tau$ lowers the pass share $\alpha$. That lets you screen more designs per hour. It also throws away more good designs.

### Keeping Exact Sign-Off Mandatory Turns False Passes Into Wasted Time Instead of Live Failures

A bad design has a true score below a safe level $y_{\text{safe}}$, so $f(x) < y_{\text{safe}}$. Yet the surrogate passes it, so $\hat{f}(x) \ge \tau$.

What happens next depends on how the surrogate is used:

- **As a pre-screen only, before a required exact check.** A false accept wastes one slot of slow simulator time, worth $t_v$. That lowers how many designs you finish per hour. But Stage 2 catches the bad design. Zero bad designs reach real use.
- **As a replacement for the exact check, by mistake.** Then false accepts go straight into real use.

Those escaped designs can cause real faults:

- **Timing violations**, where a signal on the chip arrives too late.
- **Memory corruption**, where stored data gets damaged.
- **SLA breaches.** An SLA (service-level agreement) is a written promise to customers about speed or uptime. A breach breaks that promise.

### Retraining the Fast Predictor on Every Exact Check Stops Accuracy From Drifting During Search

**Evolutionary search** makes new designs by changing and combining the best earlier ones, round after round. `arXiv:2512.14806` studies this kind of search.

It brings one more risk, called **surrogate drift**. The surrogate learned from a certain set of past designs. Over time, the search moves into designs unlike that set. The surrogate's typical error $\sigma_s$ then grows.

The fix is to keep retraining the surrogate. Each exact Stage 2 check gives a new pair: the design $x$ and its true score $f(x)$. Feeding every such pair back into the surrogate keeps it current. This closes a feedback loop between the rough check and the exact check.

## Irreducible Checking Delay Limits Search Progress Until Checking Is Split Into Fast and Exact Stages

The basic limit here is **`feedback_or_delay`**.

Exact checking has a minimum time, $t_v$, that cannot drop to zero. The checker must work out how signals travel, how parts compete for memory, and when transistors switch.

When designs are made about a thousand times faster than they can be checked, the search stalls. The way forward is to split checking into two parts. First comes a cheap early filter that still tells you something useful. Last comes an exact final sign-off.

## What Two-Stage Checking Proves, Where It Cannot Stand Alone, and the Test That Would Disprove It

- **What this analysis shows:** A fast surrogate pre-screen plus an exact final sign-off finds more good, checked designs per hour of clock time. The surrogate must be tuned to match the exact checker. The final sign-off still lets zero bad designs through.
- **What it does not show:** A surrogate alone cannot prove that a design is physically or logically correct.
- **A further limit:** Removing the exact Stage 2 check lets some bad designs escape.
- **How to prove it wrong:** Compare how the surrogate and the exact simulator rank the same designs. Suppose the match between the two rankings falls near zero, so the surrogate filters at random. Then count the truly good designs found per clock hour. If the two-stage method fails to beat exact-only search, the surrogate is not useful.
