---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Unwritten Physical Limits Break Pure AI Tuners—and How Fixed Safety Guards Keep Speed High

Live computer systems obey strict physical limits that rarely appear in public code or online textbooks. Chips slow themselves down when heat crosses an unwritten mark.

Customer promises cap the wait of the slowest 1% of replies during bursts. Shared data locks jam when too many tasks wait at once.

Server racks have fixed watt budgets. Real chips also carry hidden hardware bugs found only after shipping.

In `arXiv:2602.15241`, Harvard researchers document this gap across software, chip layouts, and circuits. They call it the tacit knowledge problem: vital rules engineers use daily yet never write down publicly.

Partha Ranganathan highlights the same gap in his Day 23 notes (`Screenshot_20261223_115501_LinkedIn.jpg`).

## Why do pure AI tuners break live systems even after reading public code?

A pure end-to-end AI tuner learns only from public data. It never sees a data center's unwritten safety limits.

When live traffic changes, unchecked AI actions step outside the smaller set of truly safe settings.

No AI model can obey a hard physical limit missing from both its training text and its live inputs. The root limit is missing information.

## Why do server wait times explode suddenly when traffic spikes?

Consider a server pool adjusting batch sizes or incoming request limits. Wait time depends on spare capacity: server completion rate minus incoming arrival rate.

As a server gets closer to 100% busy, spare capacity shrinks toward zero. Wait time then shoots upward steeply.

Suppose calm traffic uses roughly 65% of server capacity (assumed). A pure AI tuner raises batch size and cuts spare capacity to finish more requests per second.

During calm hours, speed looks great. Then a sudden traffic burst pushes arrivals close to the server limit.

The site's unwritten slowest-1% wait limit snaps right away. Because public training data omitted that spare-capacity rule, the AI never saw the danger coming.

## Why does pairing AI proposals with fixed classical guards prevent crashes without losing speed?

Harvard's survey (`arXiv:2602.15241`) pairs two rules: combine AI with classical tools, and build on decades of proven systems engineering. Instead of giving an AI unchecked live control, a hybrid design uses two layers:

1. **AI proposal layer:** The AI proposes smart tuning settings across complex trade-offs where cautious fixed rules stay too timid.
2. **Fixed classical guard layer:** A repeatable rule-based tool checks every proposal before it runs. Safe proposals run unchanged. Unsafe proposals get moved back to the nearest proven safe setting.

This hybrid split beats both pure options. Cautious fixed rules stay safe yet waste calm-traffic speed.

Pure AI tuners win calm speed yet crash during bursts. The hybrid design keeps AI speed gains in calm traffic and holds zero safety breaks during bursts.

## Why do fixed guards work across servers, code translators, and silicon chips?

Every computing layer already has exact classical checkers. On servers, rate limiters cap requests per second, circuit breakers isolate failing machines, and admission rules turn away excess load.

In code translators, fixed checks prove rewritten code computes the exact same answer. In chip design, classical circuit tools enforce manufacturing spacing, signal timing, and exact logic match.

## What would prove this explanation wrong?

Train a pure AI tuner with zero fixed safety guards and test it under fault-inducing traffic bursts.

If the unguarded AI hits zero safety breaks while matching hybrid speed, fixed classical guards are unnecessary there.
