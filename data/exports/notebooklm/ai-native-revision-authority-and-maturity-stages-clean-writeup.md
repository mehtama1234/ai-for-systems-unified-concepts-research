---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Giving AI Control of a Live Computer System Requires Four Permission Levels

Putting AI inside a live computer system is not an all-or-nothing choice. It is not full human control versus full AI control.

Different parts of a computer system change at very different speeds. Mistakes in each part also cause very different amounts of harm.

A bad overall design takes months of human work to undo. A bad live request-routing choice can flood every waiting line across servers in seconds.

Teams need a clear rule matching what an AI may change to how fast checks catch mistakes and undo them.

## Why must each level of AI permission match a different checking speed?

Cheng Tan's Revision Authority framework (`arXiv:2607.21659`) splits AI permissions into four distinct levels, L1 through L4:

- **L1 (Design):** Overall system structure and connections between parts. One change-and-check round takes weeks to months. Formal models and human design review check safety.
- **L2 (Implementation):** Source code, small math programs, and settings files. One round takes minutes to hours. Code translators, automated tests, and speed meters check safety.
- **L3 (Policy):** Rules for scheduling, fast-memory storage, and request routing. One round takes seconds to minutes. Teams replay recorded traffic, copy live traffic quietly, and test on tiny shares of users.
- **L4 (Runtime):** Live changes to settings or active code paths. One round takes milliseconds to seconds. Continuous monitors, alarm timers, and instant switchback to a safe rule guard live traffic.

Mixing levels causes outages. If an AI holds L4 live control while teams rely only on offline L2 tests, live traffic shifts go unguarded.

## Why does a slow switchback turn a brief traffic spike into a long outage?

Consider a live L4 controller serving incoming requests. On normal traffic, the AI rule cuts wait time below a cautious fixed rule.

Then strange, unseen traffic arrives. The AI places resources poorly, so its completion rate drops below the arrival rate.

Every second, the waiting line grows by arrivals minus completions. Two delays pass before a safe fixed rule takes over.

Monitoring takes time to spot the overload. Switching takes time to activate the safe rule.

Peak backlog equals the overload growth rate times that total feedback delay. Next, the safe rule clears the backlog using its spare capacity.

Total outage time equals switch delay plus clearing time. Double the delay, and both peak backlog and outage time double.

With an automatic sub-second alarm timer (about 1 to 2 time steps, assumed), the backlog stays small. Recovery is fast.

With human-paged manual switchback, the backlog swells until memory runs out. Failures then spread across servers.

## Why does advancing across adoption stages fail unless feedback delay shrinks first?

Partha Ranganathan describes four stages for AI in computer systems: Replicate, Recombine, Reimagine, and Reinvent.

Replicate automates routine code at L2. Recombine mixes known scheduling rules at L2 and L3.

Reimagine tunes live rules at L3 and L4 behind automatic switchback. Reinvent redesigns hardware and software together around independent checkers.

Jumping ahead to live control before shrinking feedback delay makes the control loop unstable under unseen traffic. Inspected Day 23 notes (`Screenshot_20261223_115455_LinkedIn.jpg`, `115501`) and `arXiv:2602.15241` add one strict rule.

The program that proposes a live change must never check its own safety.

## Why can even an automatic switchback fail under real faults?

Three concrete failures break automatic switchback. First, the safe rule may share exhausted memory or a stuck resource lock with the failed AI rule.

Second, turning the AI rule back on too quickly causes repeated overload swings. Stopping swings requires a waiting period and a clear margin between switch-off and switch-on.

Third, alarm timers catch slow replies fast. Bugs that silently return wrong data at normal speed still slip past them.

## What would prove this explanation wrong?

Run an L4 AI controller with slow human-paged recovery against one with automatic sub-second switchback during sudden unseen traffic spikes.

If slow manual recovery keeps peak backlogs and service outages as small as automatic switchback, feedback delay does not govern live safety.
