---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# By the Time a Person Answers an Alert, a Bad Live Change Has Already Crashed the Service

Putting AI inside live computer infrastructure is not an all-or-nothing choice. Teams do not pick between total human control and total AI control. Different layers of a computer system change at very different speeds. Mistakes at each layer also cause very different damage.

## Why is giving AI control of a live computer system not an all-or-nothing choice?

A bad overall system design can take months of engineering work to undo. A bad live traffic-routing choice can flood every server waiting line in seconds. The reach of damage from one mistake is its **blast radius**.

Teams need a clear rule for what an AI may edit. That permission must match two physical facts:

- How fast an independent check can catch a mistake.
- How fast the system can undo the change and restore a known safe state.

Without that match, teams stay trapped in offline demos. Worse, they suffer severe outages the first time unseen traffic arrives.

## Why must each level of AI change permission match a different checking speed?

Cheng Tan's Revision Authority framework (`arXiv:2607.21659`) splits AI change permissions into four clear levels, `L1` through `L4`. Each level pairs a change scope with its own checking speed and safety tool:

- **L1 (Design):** Overall system structure, links between parts, and rules that must always hold. One check cycle takes weeks to months using formal models, worked-out limits, and human design review.
- **L2 (Implementation):** Source code, chip math programs, and settings files. One check cycle takes minutes to hours using compilers, unit tests, multi-piece tests, and timing profilers.
- **L3 (Policy):** Rules for scheduling jobs, keeping hot data in fast memory, and routing requests. One check cycle takes seconds to minutes using replayed past traffic, copied live traffic, and tiny early releases.
- **L4 (Runtime):** Live adjustments to settings or active code paths while traffic flows. One check cycle takes milliseconds to seconds using always-on monitors, watchdog timers, and instant fallback to a fixed safe rule.

Three safety tools make `L3` and `L4` testing concrete:

- **Copied live traffic** sends real requests to a new rule without showing its answers to users.
- **Tiny early releases** test a rule on a small slice of real traffic before wider rollout.
- **Watchdog timers** trigger an automatic switch back to a fixed safe rule if waiting lines spike.

Mixing levels breaks live systems. Giving an AI `L4` live control while relying only on offline `L2` tests leaves the running cluster blind to sudden traffic shifts.

## Why does a slow switch back to a safe rule turn a brief spike into a long outage?

Consider an `L4` live controller managing a server cluster. On normal traffic, the AI rule beats a cautious fixed rule. Waiting times stay short.

Now unseen traffic spikes suddenly. The AI controller misplaces work across servers. Its completion rate drops below the request arrival rate. Every second, more requests arrive than finish. The waiting line grows steadily.

Two delays pass before a safe fixed rule takes over. First, monitoring takes time to spot the overload. Second, switching takes time to turn on the safe rule. Add both delays together to get total feedback delay.

While the system waits during that delay, the backlog keeps piling up. Once the safe rule finally starts, it must clear that entire backlog using only its spare capacity above incoming traffic.

Double the feedback delay, and peak backlog doubles. Clearing time also doubles. Total time spent breaking promised response speeds doubles right along with it.

## Why Does Waiting for a Paged Engineer Let Request Queues Overflow Before Rollback Starts?

Walk through a concrete step-by-step numerical example from our local verification script (`labs/lab08_revision_authority_guardrails.py`). The simulation runs for `300` seconds (`5` minutes) in 1-second steps. Normal traffic arrives at `85` requests per second.

From second `60` to second `150` (`90` seconds), an unseen traffic spike hits at `140` requests per second:

- On normal traffic, the AI live rule finishes `135` requests per second. The fixed safe rule finishes `130`.
- During the unseen spike, the AI rule misplaces work and drops to `80` requests per second.
- Meanwhile, the fixed safe rule stays steady at `155` requests per second.
- The speed promise breaks whenever more than `80` requests wait in line. Server memory caps the line at `2,500` requests. Any extra requests drop right away.

Watch what happens every second the AI rule stays on during the spike. `140` requests arrive and only `80` finish. The waiting line grows by `60` requests every second (`140 - 80`).

Compare three safety setups step by step:

1. **Automatic 2-second watchdog with 30-second cooldown:** The line crosses `80` requests at tick 2 (`120` waiting). It hits `180.0` requests on tick 3 as the watchdog switches to the fixed safe rule. The safe rule clears `15` requests per second (`155 - 140`). Total breach lasts only `8` seconds, and `0.0` requests drop.
2. **Human-paged 60-second rollback:** Waiting `60` seconds for a person to see an alert and flip the switch lets `60 × 60 = 3,600` excess requests pile up. The line hits the `2,500.0` memory cap and drops `1,160.0` requests. Clearing that mountain stretches total breach to `133` seconds. That is `16.62` times longer than the automatic watchdog, with `13.89` times deeper peak backlog.
3. **No fallback at all:** The line stays pinned at `2,500.0`, breaks the speed promise for `137` seconds, and drops `2,900.0` requests.

Cutting switch delay from `60` seconds to `2` seconds turns a severe outage into an `8`-second blip with zero dropped requests.

## Why does climbing the four-stage AI adoption ladder fail unless feedback delay shrinks first?

Partha Ranganathan outlines a four-stage maturity ladder for AI in computer systems: *Replicate → Recombine → Reimagine → Reinvent*. Each step grants wider change authority and demands faster, stricter checking:

- **Replicate (`L2`):** Automate routine code, tests, and mechanical edits checked by existing compilers and unit tests.
- **Recombine (`L2` to `L3`):** Combine known tuning and scheduling rules checked by profilers and recorded traffic.
- **Reimagine (`L3` to `L4`):** Let AI adjust live rules inside always-on monitors with instant automatic fallback ready.
- **Reinvent (`L1` to `L4`):** Redesign overall system structure and hardware-software splits around independent checkers and fast self-repair.

Jumping straight to `Reimagine` without sub-second automatic fallback makes the live control loop unstable whenever unseen traffic arrives.

## Why must the program that proposes a live change never be the one that checks safety?

Inspected Day 23 screenshots (`Screenshot_20261223_115455_LinkedIn.jpg`, `115501`, and `115505`), along with `arXiv:2602.15241` and `arXiv:2609.03582`, point to two strict rules:

- Computer systems measure waiting time, completion rate, and cost directly. Human engineers move earlier in the work, toward stating clear goals and writing hard tests.
- An AI that checks its own live rule repeats its own blind spots. Safe `L4` runtime control must stay wrapped inside fixed classical safety guards.

The root physical limit here is feedback and switching delay (`feedback_or_delay`). The time between a live rule failing and a safe rule taking over sets both peak backlog and outage length.

## What would prove this explanation wrong?

This explanation would fail under three testable conditions:

- If a `60`-second human-paged rollback kept peak waiting lines and dropped requests as low as a `2`-second automatic watchdog during an unseen spike.
- If granting an AI `L4` live control with only offline `L2` unit tests prevented cluster outages under sudden traffic shifts.
- If an AI live controller reliably caught and fixed its own overload bugs without any independent classical watchdog.

Even fast automatic fallbacks can still fail in three real-world cases:

- **Shared broken state:** If the fallback shares drained memory or a stuck resource lock with the failed AI rule, switching rules cannot restore service.
- **Switching back too fast:** Turning the AI rule back on without a cooldown period causes repeated overload swings.
- **Silent wrong answers:** Watchdogs catch slow responses fast, but silent bugs that corrupt data at normal speed require `L1` and `L2` proofs and strict rule checks.

## Pinned sources

- `arXiv:2607.21659` (Cheng Tan, `L1`–`L4` Revision Authority).
- `arXiv:2602.15241` and `arXiv:2609.03582` (independent verifiers and hybrid classical guards).
- Day 23 primary screenshots (`Screenshot_20261223_115455_LinkedIn.jpg`, `115501`, `115505`).
- `labs/lab08_revision_authority_guardrails.py` (local repeatable simulation with no GPU required).
