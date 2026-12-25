---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Four Levels of AI Change Authority and Live Safety in Computer Systems

This draft brief draws from `arXiv:2607.21659` (Cheng Tan, L1–L4 Revision Authority), `arXiv:2602.15241`, `arXiv:2609.03582`, and three inspected Day 23 screenshots (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`, `115501`, and `115505`). No human reviewer has approved it yet.

## Why is giving AI control of a live computer system not an all-or-nothing choice?

People often treat AI control in live computer systems as a simple switch. Either humans control everything or AI controls everything.

That framing ignores physical reality. Different parts of a computer system change at very different speeds. Errors in each part also cause very different amounts of harm.

A flawed overall system design takes months of engineering effort to undo. By contrast, a bad live scheduling choice can fill every waiting line across servers in seconds.

Engineering teams need an explicit rule governing what an AI may change. That permission must match two physical timescales.

First is how quickly checks detect a mistake. Second is how quickly undoing the change restores safe operation.

Without that match, teams stay stuck in offline demos or suffer severe outages when unseen traffic arrives.

## Why must each level of AI permission match a different checking speed?

Cheng Tan's Revision Authority framework (`arXiv:2607.21659`) separates AI permissions into four levels, L1 through L4. Each level operates on its own check-and-undo timescale:

- **L1 (Design):** Overall system structure, connections between parts, and rules that must never break. One round of change and review takes weeks to months. Safety relies on formal models, worked limits, and human design review.
- **L2 (Implementation):** Source code, small math programs, and settings files. One round takes minutes to hours. Safety relies on code translators, small unit checks, multi-part tests, and speed meters.
- **L3 (Policy):** Rules for scheduling jobs, storing hot data in fast memory, and routing requests. One round takes seconds to minutes. Safety relies on replaying recorded traffic, copying live traffic quietly, and testing on tiny shares of users.
- **L4 (Runtime):** Live adjustments to settings or active code paths while users are connected. One round takes milliseconds to seconds. Safety relies on continuous checks, alarm timers, and instant switchback to a known safe rule.

Why does mixing levels cause outages? Suppose an AI receives L4 live control, yet the team relies only on offline L2 tests.

Offline tests never see sudden live traffic shifts. The running servers stay completely unguarded.

## Why does a slow switchback turn a brief traffic spike into a long outage?

The physics of waiting lines explains why L4 safety depends directly on feedback delay. Consider a live controller setting how many requests servers finish per second while requests arrive continuously.

During normal traffic, the AI rule beats a cautious fixed rule and keeps wait times low. Now strange, unseen traffic arrives.

Because the AI has never seen this pattern, it assigns resources poorly. Its completion rate drops below the incoming arrival rate.

More requests arrive each second than finish. The waiting line grows every second by arrivals minus completions.

Before a safe fixed rule can take over, two delays pass. Monitoring takes time to spot the overload. The system then takes time to switch rules.

Total feedback delay equals detection time plus switch time. By the moment the safe rule starts, the waiting line reaches its peak size.

Peak backlog equals overload growth rate multiplied by total feedback delay. Next, the safe rule drains that backlog using its spare capacity.

Clearing time equals peak backlog divided by spare capacity. Total outage time equals switch delay plus clearing time.

Both peak backlog and total outage time scale directly with total feedback delay. Double the delay, and the outage lasts twice as long.

This physics sets the core L4 rule:

- **Automatic sub-second switchback:** A fast alarm timer triggers switchback in 1 to 2 time steps (assumed). Peak backlog stays small and service recovers rapidly.
- **Human-paged manual switchback:** Humans must wake up, inspect logs, and switch rules manually. Delay grows far longer than the spike itself. Backlogs swell, memory runs out, requests time out, and failures spread.

## Why does advancing across the four adoption stages fail unless feedback delay shrinks first?

Partha Ranganathan outlines four maturity stages for AI in computer systems: Replicate, Recombine, Reimagine, and Reinvent. Moving safely through these stages requires stronger checks and shorter feedback delay at every step:

1. **Replicate (L2, assisted):** Automate routine code edits, tests, and mechanical fixes. Existing code translators and unit checks verify the work.
2. **Recombine (L2 to L3, mixed):** Combine known tuning and scheduling rules checked by speed meters and replayed traffic. Code writing stays strictly apart from checking.
3. **Reimagine (L3 to L4, bounded live control):** Let AI adjust live rules inside strict continuous monitors. Automatic switchback to a fixed safe rule stays ready.
4. **Reinvent (L1 to L4, joint redesign):** Redesign system structure and hardware-software splits around independent checkers and self-repairing live loops.

Jumping straight to live control without shrinking feedback delay first makes the control loop unstable under unseen traffic.

## Why must the program that proposes a live change never check its own safety?

Inspected Day 23 notes (`Screenshot_20261223_115455_LinkedIn.jpg` and `115501`) and `arXiv:2602.15241` give two concrete reasons.

First, computer systems admit objective physical checks for wait time, completed work, and cost. Human engineers move earlier into stating exact goals and building hard tests.

Second, an AI checking its own live decisions repeats the exact blind spots that caused its mistakes. Safe L4 live control must stay inside fixed, classical safety monitors.

## Why can even an automatic switchback fail under real-world faults?

The fundamental physical limit here is feedback delay. It is the time between a live rule failing on unseen traffic and the system restoring a safe state.

Even fast automatic switchback breaks in three concrete cases:

- **Shared broken state:** The safe rule may share exhausted memory or a stuck resource lock with the failed AI rule. Switching rules then cannot restore service.
- **Repeated swings without waiting:** Switching back to the AI rule too quickly triggers repeated overload cycles. Stopping swings needs a waiting period and a clear margin between switch-off and switch-on points.
- **Silent wrong answers:** Alarm timers catch slow responses fast. Bugs that corrupt data at normal speed pass right through them. Stopping silent corruption needs L1 and L2 proofs plus strict output checks.

## What this establishes and how to prove it wrong

This evidence establishes that AI change authority must match checking and undo timescales, and that L4 live safety scales directly with feedback delay. It does not prove that fast switchback alone stops silent data corruption or shared-state failures.

To prove this explanation wrong, compare an L4 controller using slow human-paged switchback against one using automatic sub-second switchback during unseen overload spikes.

If slow manual recovery keeps peak backlogs and outage duration as small as automatic switchback, feedback delay is not the controlling limit.
