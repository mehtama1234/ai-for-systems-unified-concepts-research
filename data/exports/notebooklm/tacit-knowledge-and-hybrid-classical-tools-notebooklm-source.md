---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Unwritten Physical Limits and Fixed Classical Safety Guards

This draft brief draws from `arXiv:2602.15241` (Harvard systems survey, February 2026), Partha Ranganathan's Day 23 notes (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`), and `arXiv:2512.14806` (UC Berkeley, December 2025). No human reviewer has approved it yet.

## Why do pure AI tuners break live systems even after reading public code?

Live computer systems obey strict physical limits that rarely appear in public source code or online textbooks. Five unwritten limits cause frequent live failures:

- **Heat slowdown limits:** Chips cut their own clock speed when temperature crosses an unwritten mark.
- **Slowest-reply targets:** Customer contracts cap the wait time of the slowest 1% of replies during traffic spikes.
- **Shared-lock jams:** When too many tasks wait on one shared data lock, overall speed collapses suddenly.
- **Power limits:** Each server rack and chip can draw only a fixed watt budget safely.
- **Hidden chip bugs:** Hardware makers often discover subtle silicon flaws only after chips ship to data centers.

In `arXiv:2602.15241`, Tschand et al. identify this barrier across software, chip layouts, and circuits. They call it the tacit knowledge problem: vital know-how engineers rely on daily yet never write down publicly.

Partha Ranganathan highlights the same gap in his Day 23 note (`Screenshot_20261223_115501_LinkedIn.jpg`). Why does a pure end-to-end AI tuner fail here?

It learns only from public training data. It never sees the site's unwritten local rules.

Every live system has a full set of possible settings and a smaller subset of truly safe settings. Both public and unwritten limits define that safe subset.

When traffic changes, an unchecked AI picks across the full set and steps straight outside the safe subset.

## Why do server wait times explode suddenly when traffic spikes?

Waiting-line physics explains why tuning for calm traffic causes sudden burst outages. Consider a server pool adjusting batch size or request intake while requests arrive continuously.

Servers finish those requests at a fixed top rate. In a standard waiting-line model, average wait time grows as spare capacity shrinks.

Spare capacity equals completion rate minus arrival rate. As a server gets closer to 100% busy, spare capacity shrinks toward zero and wait time shoots upward steeply.

Suppose normal daytime traffic runs near 65% busy (assumed). A pure AI tuner raises batch size and trims spare capacity to finish more requests per second.

During calm traffic, its score looks impressive. Then a sudden burst pushes arrival rate close to server completion rate.

The site's unwritten slowest-1% wait limit breaks right away. Because public training text never recorded that spare-capacity margin, the AI had zero way to predict the overload.

## Why does pairing AI proposals with fixed classical guards prevent crashes without losing speed?

Harvard's survey (`arXiv:2602.15241`) combines two engineering rules: embrace hybrid systems and build on decades of proven systems tools. Rather than handing live control directly to an AI, a hybrid system runs two strict layers in sequence:

1. **AI proposal layer:** The AI proposes a tuning setting. It explores rich trade-offs across changing traffic where hand-written fixed rules stay overly cautious.
2. **Fixed classical guard layer:** A repeatable rule-based tool inspects every proposal before it runs. Examples include math solvers, code checkers, logic provers, and control barriers.

If the AI's proposal sits inside the proven safe set, it passes through unchanged. If the proposal steps outside the safe set, the guard moves it back to the nearest proven safe setting.

Compare all three system designs on completed work per second and safety breaks:

- **Pure cautious classical rules:** Hold zero safety breaks using wide fixed margins. They lose substantial speed during calm traffic.
- **Pure end-to-end AI tuner:** Wins high calm-traffic speed. It breaks unwritten safety limits during bursts.
- **Hybrid AI plus fixed classical guard:** Keeps AI speed gains inside the safe region during calm traffic. It clamps burst proposals at the safe edge, achieving high speed with zero safety breaks.

## Why do fixed classical guards work across servers, code translators, and silicon chips?

In `arXiv:2602.15241`, this two-layer split protects every computing layer because each layer already has exact, repeatable classical checkers:

- **Distributed servers:** AI proposes request batching and job placement. Fixed rate limiters cap requests per second. Circuit breakers isolate failing servers, and admission rules turn away excess load before lines explode.
- **Code translators:** AI proposes instruction orders and loop rewrites. Fixed translation checks prove that rewritten code computes the exact same math result.
- **Silicon circuits:** AI proposes layouts or written circuit plans. Classical electronic design tools enforce physical spacing, signal arrival timing, and exact circuit match.

## Why can public training data never supply site-specific safety rules?

The root physical limit here is missing information. No AI model trained on public text can obey a local hardware or customer rule absent from both its training data and its live inputs.

Fixed classical guards close this information gap directly. Engineers encode unwritten operational rules as explicit, repeatable runtime checks that supply the missing boundary data at run time.

## What this establishes and how to prove it wrong

This evidence establishes that wrapping AI tuning proposals inside fixed classical guards stops burst outages while keeping speed gains over timid fixed rules.

It does not guarantee safety against failure modes that engineers forget to code into the guard itself.

To prove this explanation wrong, train a pure AI tuner with zero classical safety guards and test it under fault-inducing traffic bursts.

If the unguarded AI hits zero safety breaks while matching hybrid speed, fixed classical guards are unnecessary in that setting.
