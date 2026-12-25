---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Smart Automated Tuners Break During Sudden Bursts Without Fixed Safety Rules

An AI tuner can read huge amounts of public code and still crash a live group of servers. When traffic stays calm, the tuner pushes speed higher. When a sudden burst arrives, waiting times shoot up and the service breaks.

## Why do public training records leave out critical system limits?

Live computer systems obey strict physical and site-specific rules. Very few of those rules ever appear in public code or online textbooks.

Chips slow themselves down past an unwritten heat limit. Customer contracts cap the wait of the slowest 1 percent of replies during busy spikes.

Shared data locks jam suddenly when too many tasks wait at once. Server racks draw from fixed power caps. Real chips also carry hidden hardware quirks found only after shipping.

A Harvard survey of AI for systems calls this the unwritten-knowledge gap. A pure end-to-end AI tuner learns only from public data. It has no way to know a site limit that was never written into its training records.

## Why does trimming spare margin in calm traffic trigger sudden crashes?

Consider a server pool handling incoming requests. Wait time depends directly on spare capacity. Spare capacity is serving speed minus incoming arrival rate.

During a calm day, servers might run at 65 percent of full load (Assumed). A learned tuner tries larger request groups to finish more work per second. That trims spare margin. In calm traffic, the numbers look great.

Then a sudden burst pushes incoming requests close to full capacity. Spare capacity shrinks toward zero, and waiting times explode at once.

Because the tuner never knew the site's unwritten spare-margin rule, it stepped straight over the cliff.

## Why does wrapping AI proposals in fixed safety guards keep both speed and safety?

Instead of letting an AI control live settings directly, teams pair two layers.

First, the AI layer watches live traffic and proposes an aggressive setting. It finds tuning combinations that cautious fixed rules miss.

Second, a fixed classical guard sits between the AI and the servers. That guard holds hard, explicit limits on wait time, waiting-line depth, and power draw.

Before any proposal runs, the guard checks it. If the setting sits inside the safe range, it runs as proposed. If it steps outside, the guard moves the setting back to the nearest safe value and logs the block.

During calm periods, the team keeps the AI's extra speed. During sudden bursts, the fixed guard caps unsafe choices before they take effect.

## Why does this two-layer split work across servers, code builders, and chips?

Every layer of a computer system already has proven, repeatable checkers.

On live servers, AI proposes grouping sizes while fixed rate limiters and intake guards turn away excess work.

In code builders, AI proposes new instruction orders while fixed checkers prove the new code computes the exact same answer.

In chip circuits, AI proposes layouts while fixed design tools check wiring rules and signal arrival times.

In every layer, the fixed guard supplies the exact boundary information missing from public training data.

## Why can a fixed guard still leave a system exposed?

A classical guard only enforces the limits engineers actually write into it.

Large systems have many linked limits across memory, heat, locks, and response times. If engineers forget to code a rare failure mode into the guard, an unusual AI choice can still cross that unguarded line.

## Why might this explanation be wrong, and how can we test it?

Compare a pure AI tuner with a hybrid tuner that adds fixed safety guards. Train the pure tuner without explicit safety limits. Run both through calm traffic and through sudden unseen bursts.

If the pure tuner hits zero wait-time or capacity breaks across every burst while matching the hybrid tuner's speed, then fixed classical guards are not needed there.

## Pinned Sources

- Primary survey: `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md` (SHA-256: `670a5245d8abc931...`).
- Harvard survey: `arXiv:2602.15241` (Feb 2026).
- UC Berkeley paper: `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan commentary: `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`.
- Limits of evidence: Fixed guards cannot stop failures from site limits that engineers left out of the guard.
