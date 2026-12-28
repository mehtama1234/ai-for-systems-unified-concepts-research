# ai-for-systems-unified-concepts-research — AI-native revision authority and maturity stages: how much live control an automated system should get

# AI-Native Revision Authority and Maturity Stages

## Sources this survey pins

- `arXiv:2607.21659` (Cheng Tan, L1–L4 Revision Authority).
- `arXiv:2602.15241`.
- `arXiv:2609.03582`.
- Local file `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`.
- Local file `Screenshot_20261223_115501_LinkedIn.jpg`.
- Local file `Screenshot_20261223_115505_LinkedIn.jpg`.

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> **Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. This is a draft; no person has reviewed it yet.

**Why does granting an AI live runtime control without fast automated watchdogs turn a minor request spike into a cascading cluster outage, and how do four revision-authority levels prevent it?**

## The core problem

Putting AI inside a working computer system is not a choice between two options. It is not "people control everything" versus "the AI controls everything". There are many steps in between.

The parts of a system change at different speeds. A mistake in each part also does a different amount of damage. People call the reach of that damage the **blast radius**.

- A bad choice in the overall design takes months to undo.
- A bad choice by the live job scheduler can fill every waiting line in a group of computers within seconds. A **scheduler** is the program that decides which request runs where. A group of computers working together is called a **cluster**.

Teams need a clear rule for how much an AI may change. That rule should match two things: how fast and how fully its changes can be checked, and how fast they can be undone. Undoing a change is called **rollback**.

Without such a rule, teams fail in one of two ways. Some never move past offline demos. Others suffer serious breakdowns when requests arrive that looks unlike anything the AI was trained on. Such requests is called **out-of-distribution (OOD)** requests.

## The levels of authority and the maths of delay

### Four levels of what an AI may change (`arXiv:2607.21659`)

Cheng Tan's Revision Authority framework (`arXiv:2607.21659`) splits what an AI may change into four levels, L1 to L4. The levels are ordered by how often the change happens and how easy it is to undo.

| Level | What the AI may change | Typical time for one round of change and check, $\tau_k$ | Main way the change is checked |
| --- | --- | --- | --- |
| **L1** | **Design**: overall structure, the connections between parts, and rules that must always hold | Weeks to months | Formal models, worked-out limits on paper, human design review |
| **L2** | **Implementation**: source code, compute routines, and settings files | Minutes to hours | Compilers, unit and integration tests, profilers |
| **L3** | **Policy**: rules for scheduling, caching, and routing | Seconds to minutes | Replaying recorded requests, copied live requests, early-release measurements |
| **L4** | **Runtime**: live changes to settings or to which code path runs | Milliseconds to seconds | Rules checked all the time, watchdog timers, instant fallback |

In the table, $\tau_k$ is the time for one round at level $k$. Some terms in the table need a plain meaning.

- A **compute routine** is a small, heavily used program that runs on a chip.
- A **compiler** turns code people write into instructions a chip can run.
- A **unit test** checks one small piece of code. An **integration test** checks that pieces work together.
- A **profiler** records where a program spends its time.
- **Caching** keeps copies of often-used data in fast memory. **Routing** decides where each request goes.
- **Replaying recorded requests** means feeding old real requests into the new rule. **Copied live request loads**, also called **shadow requests**, sends a copy of real requests to the new rule without using its answers.
- An **early-release measurement**, also called a **canary**, means trying a change on a small share of real requests first and watching the numbers.
- A **watchdog timer** is a timer that raises an alarm if the system stops responding in time.
- **Fallback** means switching back to a known safe rule.

### How long a breakdown lasts when unusual request bursts arrives

Take an L4 runtime controller. It sets the system's serving capacity $\mu(t)$, meaning requests it can finish per second at time $t$. Requests arrive at rate $\lambda(t)$, meaning requests per second at time $t$.

On normal request loads, the learned AI rule gives lower waiting time for the slowest requests than a cautious fixed rule. In symbols, $L_{\text{ai}} < L_{\text{static}}$. Here $L_{\text{ai}}$ is that waiting time under the AI rule. $L_{\text{static}}$ is that waiting time under the fixed rule.

Now unusual request bursts arrives at time $t = t_0$. The AI rule puts resources in the wrong place. Its serving capacity falls below demand. In symbols, $\rho_{\text{ai}} = \lambda / \mu_{\text{ai}} > 1$. In words: the load ratio $\rho_{\text{ai}}$ is arrivals divided by capacity under the AI rule, and it is above one. More requests arrive than leave.

So the waiting line $q(t)$ grows at a steady rate during the overload, as shown below.

$$\frac{dq}{dt} = \lambda - \mu_{\text{ai}} > 0$$

In words: each second, the line grows by arrivals minus completions. That difference is positive, so the line keeps growing.

Two delays pass before the safe rule takes over. $\tau_{\text{detect}}$ is the time for monitoring to notice the problem. $\tau_{\text{switch}}$ is the time to switch back to the checked fixed rule. The fixed rule can serve more than arrive: $\mu_{\text{safe}} > \lambda$. The formula below gives the total delay.

$$\tau_{\text{fb}} = \tau_{\text{detect}} + \tau_{\text{switch}}$$

In words: the feedback delay $\tau_{\text{fb}}$ is detection time plus switch time.

At the moment of the switch, the line has reached its longest, as shown below.

$$q_{\text{peak}} = (\lambda - \mu_{\text{ai}}) \cdot \tau_{\text{fb}}$$

In words: the peak line length is the growth per second times the seconds of delay.

After the switch, the safe rule clears the extra line. The formula below gives the time to clear it.

$$\tau_{\text{drain}} = \frac{q_{\text{peak}}}{\mu_{\text{safe}} - \lambda} = \tau_{\text{fb}} \cdot \frac{\lambda - \mu_{\text{ai}}}{\mu_{\text{safe}} - \lambda}$$

In words: the clearing time $\tau_{\text{drain}}$ is the peak line length divided by how fast the safe rule shrinks it. The safe rule shrinks the line by its spare capacity, $\mu_{\text{safe}} - \lambda$. The second form shows the clearing time also grows in step with the delay $\tau_{\text{fb}}$.

The formula below gives the total time the service misses its promised speed.

$$T_{\text{violation}} = \tau_{\text{fb}} \left(1 + \frac{\lambda - \mu_{\text{ai}}}{\mu_{\text{safe}} - \lambda}\right)$$

In words: the breakdown time $T_{\text{violation}}$ is the delay, plus the clearing time. Both parts grow in direct step with the delay $\tau_{\text{fb}}$. Double the delay and the breakdown lasts twice as long. The promised speed is written in a **service-level agreement (SLA)**, a contract that sets limits such as maximum waiting time.

This gives the core safety rule for L4 runtime authority.

- Suppose fallback is **automatic**, with a watchdog that notices in under a second. Then $\tau_{\text{fb}}$ is about 1 to 2 steps (Assumed). The peak line $q_{\text{peak}}$ stays small. The breakdown stays short.
- Suppose fallback needs a **person to be paged** and respond. Then $\tau_{\text{fb}} \gg \tau_{\text{spike}}$, meaning the delay is far longer than the spike itself. The line keeps growing. Memory runs out. Requests start timing out in large numbers. Failures spread from one computer to the rest of the cluster.

### Matching authority to the four-stage adoption ladder

Partha Ranganathan describes a four-stage maturity ladder for AI for Systems: *Replicate → Recombine → Reimagine → Reinvent*. Each stage fits a level of authority the AI has earned.

1. **Replicate (L2, assisted):** Automate well-understood coding tasks. Examples are routine code, writing tests, and simple mechanical restructuring. Existing compilers and unit tests check the work.
2. **Recombine (L2 to L3, mixed):** Combine known system rules across parts. Examples are code tuning guided by a profiler and scheduling rules checked on recorded requests. The part that writes changes is kept strictly apart from the part that checks them.
3. **Reimagine (L3 to L4, limited runtime):** Redesign how the system runs so AI adjusts rules continuously while live. Hard monitors guard rules that must always hold. Automatic fallback to a fixed rule is always ready.
4. **Reinvent (L1 to L4, joint design):** Redesign the system's structure, its connections, and the line between hardware and software. The new design is built around checkers made for AI and around live loops that repair themselves.

Moving up the ladder is unsafe unless two things also happen. The delay $\tau_{\text{fb}}$ must get shorter. The independent checkers must get stronger. Otherwise the control loop stops being stable.

## What the sources report

### Four levels of revision authority (`arXiv:2607.21659`)

Cheng Tan (`arXiv:2607.21659`) defines revision authority across design (L1), implementation (L2), policy (L3), and runtime (L4). The paper shows that safety protections must be built for the specific level granted. Suppose an AI may make live L4 changes, but it is only checked by offline L2 tests. Then nothing protects the system when live request loads shifts.

### Objective checkers and keeping the writer apart from the checker (`arXiv:2602.15241`, Day 23 screenshots)

These points were read directly from `Screenshot_20261223_115455_LinkedIn.jpg` and `Screenshot_20261223_115501_LinkedIn.jpg`.

- Systems work has **objective verifiers**. A verifier runs the code and measures waiting time, work done per second, and cost directly. This moves human engineers earlier in the work. They now state the problem and design the tests.
- The survey `arXiv:2602.15241` covers work from software down to chips. It says reliable use needs **hybrid AI plus classical tools**. It also needs **strict generator-verifier separation**: the program that writes a change must not be the one that approves it. This explains why a learned L4 runtime controller must stay inside fixed, classical safety limits.

## The basic limit and where the approach breaks

- **Basic limit:** `feedback_or_delay`. This is the time between a live rule failing on unusual request bursts and the system noticing and returning to a checked safe state.
- **Where it breaks, case 1: the fallback fails too.** The fixed fallback rule may share the broken state of the failed AI rule. It may also depend on the same used-up resource. Examples are a process killed for running out of memory, or a lock that every request is waiting on. A **lock** is a marker that lets only one task use a resource at a time. Switching rules then cannot restore service.
- **Where it breaks, case 2: switching back and forth.** The system may turn the AI rule back on as soon as the line clears. If there is no waiting period, it swings between overload and recovery. The slowest requests then wait even longer. The waiting period is called a **cooldown**. A gap between the switch-off and switch-on points is called **hysteresis**.
- **Where it breaks, case 3: quiet wrong answers.** Watchdogs catch slow responses and drops in work done quickly. But some bugs give wrong answers or damage data without slowing anything. Fast live monitors miss these. Catching them needs L1 or L2 checks, such as formal proofs or checks of rules that must always hold.

## Pinned evidence table

The second column shows the first 16 characters of each file's SHA-256 fingerprint. A fingerprint changes if the file changes by even one byte.

| Source or file | SHA-256 (first 16 hex) | What it adds here |
| --- | --- | --- |
| `arXiv:2607.21659` | — | Cheng Tan L1–L4 Revision Authority (design, implementation, policy, runtime) |
| `arXiv:2602.15241` | `9f054f03343e7425` (screenshot) | Hybrid AI plus classical tools; strict generator-verifier separation |
| `arXiv:2609.03582` | — | Context on how AI for systems is governed and designed |
| `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg` | `7ac8ae87a7e871f5` | Day 23: objective verifiers; human engineers move earlier, to designing tests |
| `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg` | `9f054f03343e7425` | Day 23: `arXiv:2602.15241` feedback loop crisis and generator-verifier separation |
| `raw-material/uploaded/Screenshot_20261223_115505_LinkedIn.jpg` | `d15444f0473dc255` | Day 23: closing summary of the three-week AI for Systems series |
| `labs/lab08_revision_authority_guardrails.py` | local script | Simulation in this repo of L1–L4 strange-requests spikes and automatic fallback; it gives the same result every run and needs no GPU |

---

# AI-native revision authority and maturity stages: how much live control an automated system should get

> How much live control should an automated system earn? What stops a sudden surge of traffic from turning a learned rule into an outage?

## The Core Answer

An automated system should gain control in clear stages. It should not jump straight to making live changes. A sudden surge of requests can break a rule the system learned. Then the damage grows with the time it takes to notice. A fast automatic monitor switches to a tested fallback rule before the waiting line grows out of control. This answer changes if the fallback shares the same broken memory or locks. Then switching rules does not bring service back.

## Five Steps Down to the Root Limit (Feedback Or Delay)
1. **What changed:** Two frameworks replace all-or-nothing automation. Cheng Tan's L1-L4 Revision Authority (arXiv:2607.21659) sets four levels of what an AI may change. The levels are design, implementation, policy, and runtime. Runtime means live settings while the system serves users. Partha Ranganathan's 4-stage adoption ladder has the stages Replicate, Recombine, Reimagine, and Reinvent. Each level of control is paired with an independent checker. Each live level is also paired with an automatic switch to a fixed, predictable fallback rule.
2. **Why it helps:** Each maturity stage limits what an AI controller may change. So the possible damage stays matched to how fast the change can be checked. At the L4 runtime level, a watchdog checks the system in under a second. A watchdog is an independent timer-based monitor. When it sees trouble, it switches to the fixed fallback rule. This limits how long the waiting line grows during traffic the learned rule never saw.
3. **Why that matters:** During overload, the backlog of waiting requests grows in direct proportion to the delay before rollback. The time to clear that backlog grows the same way. Rollback delay includes the time to notice and the time to switch. A human paged by phone takes minutes. An automatic fallback takes under a second. Shrinking that delay keeps a short traffic surge from turning into a full outage.
4. **Concrete picture:** A web service uses a learned controller to set how many requests each server accepts. During normal traffic it keeps response times low. Then a sudden surge arrives, unlike anything in its training data. A watchdog watches the request queue length and response time every second. When either crosses a set threshold, the watchdog switches to a simple fixed limit that was tested in advance. It waits until the system is stable before handing control back.
5. **What would disprove it:** Run an out-of-distribution traffic surge, meaning traffic outside what the learned rule was trained on. Compare an unguarded L4 runtime controller with human-only paging against an automatic watchdog-plus-fallback loop. Measure the peak queue backlog and how long the service-level agreement (SLA) is broken. An SLA is the promised response time. If the unguarded controller shows no larger backlog and no longer SLA breach, this explanation is wrong.

## Where This Applies — and Where It Stops
- **Familiar situation:** A site reliability team runs a learned autoscaler, a controller that adds or removes servers as traffic changes. Engineers watch dashboards of queue depth and tail latency, the slowest response times. A product launch sends traffic far above anything in the autoscaler's history. A watchdog sees queue depth cross its limit within seconds. It switches the cluster to a fixed rule that keeps a set number of servers running. Queues drain. Engineers then study the logs before turning the learned autoscaler back on.
- **Where this stops matching:** This example assumes the fallback rule runs on healthy machines. In real systems the fallback may share the same exhausted memory, stuck locks, or flood of retries. Then the switch does not help. The example also does not show silent data errors. Those errors do not make queues grow, so the watchdog never sees them.
- **Boundary / counterexample:** The fallback may share exhausted memory, stuck threads, or broken state with the failed learned rule. Then service still collapses. The monitor may also turn the learned rule back on without a cooldown. Then the system keeps switching back and forth.
- **Transfer check:** A payment service uses a learned rate limiter that saves server cost during normal weeks. One morning a partner's bug sends a flood of retried requests. The limiter keeps letting them through for ten minutes. It waits for an on-call engineer to approve an override. Memory runs out and the whole service goes down. *Which fundamental limit caused the outage, and what runtime monitor prevents it?*
  - *Strong answer:* Names feedback and rollback delay during a surge the limiter never saw. Proposes an automatic monitor on queue depth and memory use. The monitor switches at once to a fixed protective limit, with a cooldown before switching back.
  - *Common misconception:* Thinks human approval is always safer than an automatic fallback, even when the surge moves faster than any person can react.

## Technical Terms & Sources
- **Technical terms:** **L1-L4 Revision Authority** (four levels of allowed change to a system: design, implementation, policy, and runtime (arXiv:2607.21659)), **4-Stage Adoption Ladder (Replicate -> Recombine -> Reimagine -> Reinvent)** (Partha Ranganathan's stages for how far a team redesigns systems, matched to how strictly it checks changes), **Out-of-Distribution (OOD) Workload Spike** (a live traffic surge outside the range of data the learned rule was trained on), **Automatic Deterministic Fallback with Hysteresis** (a fast monitor that switches to a tested safe rule, then waits for stability before turning learned control back on)
- **Source:** `research/deep-surveys/ai-native-revision-authority-and-maturity-stages.md` (SHA-256: `00c41ac297c39e7e…`)
- **Scope limits:** The proofs about response-time watchdogs and fallback do not cover silent data corruption. They also do not cover subtle logic bugs that never make the queue grow.

*Draft under human review.*
