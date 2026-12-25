---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# AI-Native Revision Authority and Maturity Stages

## Sources this survey pins

- `arXiv:2607.21659` (Cheng Tan, L1–L4 Revision Authority).
- `arXiv:2602.15241`.
- `arXiv:2609.03582`.
- Local file `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`.
- Local file `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
- Local file `raw-material/uploaded/Screenshot_20261223_115505_LinkedIn.jpg`.

**Evidence status:** Draft synthesis grounded in verified arXiv preprints and inspected local primary artifacts. A preprint is a paper posted publicly before formal review. An arXiv ID is the label a paper has on arXiv.org. No person has reviewed this draft yet.

## Why is giving AI control of a live computer system not an all-or-nothing choice?

Putting AI inside a live computer system is not an all-or-nothing choice. It is not full human control versus full AI control. Different system parts change at very different speeds. A mistake in each part also has a different reach of damage, called its **blast radius**.

- A flawed overall design takes months of work to undo.
- A bad live **scheduler** choice can flood every waiting line in seconds. A scheduler assigns requests to machines inside a **cluster** (a group of computers).

Teams need a clear rule for what an AI may change. That rule must match two physical facts. First, how fast checks catch a mistake. Second, how fast **rollback** (undoing the change) restores safety. Without that match, teams stay stuck in offline demos or suffer bad outages under unseen traffic. People call unseen traffic **out-of-distribution (OOD)** traffic.

## Why must each level of AI change permission match a different checking speed?

Cheng Tan's Revision Authority framework (`arXiv:2607.21659`) splits AI permissions into four levels, L1 through L4. Each level has its own round-trip check time $\tau_k$ and undo method.

| Level | What the AI may change | Typical time for one round of change and check, $\tau_k$ | Main way the change is checked |
| --- | --- | --- | --- |
| **L1** | **Design**: overall structure, connections between parts, and rules that must always hold | Weeks to months | Formal models, worked-out limits on paper, human design review |
| **L2** | **Implementation**: source code, kernels, and settings files | Minutes to hours | Compilers, unit and integration tests, profilers |
| **L3** | **Policy**: rules for scheduling, caching, and routing | Seconds to minutes | Replaying recorded traffic, copied live traffic, early-release measurements |
| **L4** | **Runtime**: live changes to settings or to which code path runs | Milliseconds to seconds | Rules checked all the time, watchdog timers, instant fallback |

Here are the plain meanings of the tools in that table:

- A **kernel** is a small, heavily used program running on a chip.
- A **compiler** turns human code into chip instructions.
- A **unit test** checks one piece of code. An **integration test** checks pieces working together.
- A **profiler** records where a program spends time.
- **Caching** keeps hot data in fast memory. **Routing** sends each request to a server.
- **Replaying recorded traffic** tests rules on past requests. **Copied live traffic** (**shadow traffic**) tests live requests without returning answers to users.
- An **early-release measurement** (**canary**) tests a change on a tiny share of live traffic first.
- A **watchdog timer** raises an alarm if a system stops responding on time.
- **Fallback** switches back to a known safe rule.

Why does mixing levels cause outages? Suppose an AI holds L4 live control, yet teams rely only on offline L2 tests. Offline tests never see live traffic shifts. The running cluster stays unprotected.

## Why does a slow switch back to a safe rule turn a brief traffic spike into a long outage?

Take an L4 runtime controller. It sets serving capacity $\mu(t)$ (requests finished per second) while requests arrive at rate $\lambda(t)$.

On normal traffic, the AI rule beats a cautious fixed rule on waiting time: $L_{\text{ai}} < L_{\text{static}}$.

Now strange OOD traffic hits at time $t = t_0$. The AI puts resources in the wrong place. Its capacity drops below arrivals: $\rho_{\text{ai}} = \lambda / \mu_{\text{ai}} > 1$. More work arrives than finishes, so the waiting line $q(t)$ grows every second:

$$\frac{dq}{dt} = \lambda - \mu_{\text{ai}} > 0$$

In plain words: each second, the line grows by arrivals minus completions.

Two delays pass before a safe fixed rule ($\mu_{\text{safe}} > \lambda$) takes over. Monitoring needs $\tau_{\text{detect}}$ seconds to spot the overload. Switching needs $\tau_{\text{switch}}$ seconds. Total feedback delay is:

$$\tau_{\text{fb}} = \tau_{\text{detect}} + \tau_{\text{switch}}$$

In plain words: total delay equals detection time plus switch time.

By the time the safe rule starts, the waiting line reaches its peak:

$$q_{\text{peak}} = (\lambda - \mu_{\text{ai}}) \cdot \tau_{\text{fb}}$$

In plain words: peak backlog equals overload growth rate times total delay.

Next, the safe rule clears that backlog using its spare capacity ($\mu_{\text{safe}} - \lambda$):

$$\tau_{\text{drain}} = \frac{q_{\text{peak}}}{\mu_{\text{safe}} - \lambda} = \tau_{\text{fb}} \cdot \frac{\lambda - \mu_{\text{ai}}}{\mu_{\text{safe}} - \lambda}$$

In plain words: clearing time equals peak backlog divided by spare capacity. It scales directly with delay $\tau_{\text{fb}}$.

Total time the service misses its promised speed—its **service-level agreement (SLA)**—is:

$$T_{\text{violation}} = \tau_{\text{fb}} \left(1 + \frac{\lambda - \mu_{\text{ai}}}{\mu_{\text{safe}} - \lambda}\right)$$

In plain words: outage time equals switch delay plus clearing time. Double the delay, and the outage lasts twice as long.

This physics sets the core L4 safety rule:

- With **automatic fallback** and a sub-second watchdog, $\tau_{\text{fb}}$ is about 1 to 2 steps (Assumed). Peak backlog $q_{\text{peak}}$ stays small and recovery is fast.
- With **human-paged fallback**, $\tau_{\text{fb}} \gg \tau_{\text{spike}}$. Backlog balloons, memory runs out, requests time out, and failures spread across the cluster.

## Why does climbing the four-stage adoption ladder fail unless feedback delay shrinks first?

Partha Ranganathan describes a four-stage maturity ladder for AI for Systems: *Replicate → Recombine → Reimagine → Reinvent*. Each step needs stronger checks and shorter feedback delay $\tau_{\text{fb}}$:

- **Replicate (L2, assisted):** Automate routine code, tests, and mechanical edits. Existing compilers and unit tests check the work.
- **Recombine (L2 to L3, mixed):** Combine known tuning and scheduling rules checked by profilers and recorded traffic. Writer and checker stay strictly apart.
- **Reimagine (L3 to L4, limited runtime):** Let AI tune live rules inside strict monitors. Automatic fallback to a fixed safe rule stays ready.
- **Reinvent (L1 to L4, joint design):** Redesign system structure and the hardware-software split around independent checkers and self-repairing live loops.

Why does jumping ahead break live systems? Granting faster live control without shrinking $\tau_{\text{fb}}$ makes the control loop unstable under strange traffic.

## Why must the program that proposes a live change never be the one that checks safety?

Inspected Day 23 screenshots (`Screenshot_20261223_115455_LinkedIn.jpg` and `Screenshot_20261223_115501_LinkedIn.jpg`) and `arXiv:2602.15241` give two clear reasons:

- **Objective verifiers:** Computer systems measure waiting time, throughput, and cost directly. Human engineers move earlier in the work, into stating goals and designing hard tests.
- **Hybrid AI plus classical tools and strict generator-verifier separation:** An AI checking its own live rule repeats its own blind spots. Safe L4 runtime control must stay inside fixed, classical safety guards.

## Why can even an automatic fallback fail under real-world faults?

The root limit here is **`feedback_or_delay`**. It is the time between a live rule failing on strange traffic and the system restoring a safe state.

Even fast automatic fallback breaks in three real cases:

- **Shared broken state:** The fallback may share drained memory or a stuck **lock** with the failed AI rule. A lock lets only one task use a resource at once. Switching rules then cannot restore service.
- **Oscillation without waiting:** Turning the AI rule back on too fast causes repeated overload swings. Stopping this needs a **cooldown** (waiting period) and **hysteresis** (a gap between switch-off and switch-on points).
- **Silent wrong answers:** Watchdogs catch slow responses fast. Bugs that corrupt data at normal speed slip past them. Catching silent corruption needs L1 or L2 proofs and strict rule checks.

## Pinned evidence table

The second column shows the first 16 characters of each file's SHA-256 fingerprint. Any single-byte edit changes the fingerprint.

| Source or file | SHA-256 (first 16 hex) | What it adds here |
| --- | --- | --- |
| `arXiv:2607.21659` | — | Cheng Tan L1–L4 Revision Authority (design, implementation, policy, runtime) |
| `arXiv:2602.15241` | `9f054f03343e7425` (screenshot) | Hybrid AI plus classical tools; strict generator-verifier separation |
| `arXiv:2609.03582` | — | Context on how AI for systems is governed and designed |
| `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg` | `7ac8ae87a7e871f5` | Day 23: objective verifiers; human engineers move earlier, to designing tests |
| `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg` | `9f054f03343e7425` | Day 23: `arXiv:2602.15241` feedback loop crisis and generator-verifier separation |
| `raw-material/uploaded/Screenshot_20261223_115505_LinkedIn.jpg` | `d15444f0473dc255` | Day 23: closing summary of the three-week AI for Systems series |
| `labs/lab08_revision_authority_guardrails.py` | local script | Local zero-GPU simulation of L1–L4 strange-traffic spikes and automatic fallback; repeatable every run |
