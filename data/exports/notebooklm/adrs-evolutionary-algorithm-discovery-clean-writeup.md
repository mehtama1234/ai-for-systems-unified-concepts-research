---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Testing Many Small Code Changes Beats Asking an AI for One Rule

Large computer systems make millions of small choices every second. Each choice follows a short software rule.

One rule picks which waiting task runs next. Another rule picks which computer chip handles each piece of work.

For decades, human engineers wrote these rules by hand. They measured a slow system, guessed a code edit, and measured again.

Each cycle took hours or days. A single team could only test a few dozen ideas in a month.

## Why does asking an AI once almost always miss the best rule?

An AI code writer trained on public software can write a rule in seconds. Asking it once takes one draw from patterns it saw during training.

That single guess usually copies a simple rule that grabs the cheapest option right now.

Real computer systems do not change smoothly. You can rent three machines or four machines, never 3.4 machines.

One small code edit can cause a sharp jump in wait time. A single AI guess rarely handles rare traffic bursts or whole-number limits well.

## Why can software test computer rules automatically?

Automated search fails on essays or art because human taste decides quality. Computer rules work differently.

A computer rule can run directly on real machines or on a step-by-step simulator. Each run outputs exact physical numbers.

You get wait time, tasks finished per second, and dollar cost. Both UC Berkeley studies (`arXiv:2510.06189` and `arXiv:2512.14806`) and Partha Ranganathan's Day 23 notes point to this exact fact.

Exact runnable scores make automated testing possible.

## Why does keeping separate groups of tested rules beat fresh guesses?

Instead of asking once, an automated try-test-keep loop stores working programs in a library. Tools tested by UC Berkeley (`OpenEvolve`, `GEPA`, and `ShinkaEvolve`) split stored programs into separate groups.

Each group improves its own rules for several rounds before trading top winners. Keeping groups apart prevents the search from settling on one decent idea too early.

In each round, the AI reads real error logs from a parent program and proposes a small edit. Only edited rules that pass every strict safety check enter the library.

Each round builds on verified winners instead of guessing blindly.

## Why do whole-number limits decide speed and cloud bills?

Two UC Berkeley case studies show the physical payoff. First, large AI models split text across separate sub-models running on graphics chips.

Every chip must finish before the next step starts. If one chip holds too many pieces of text, every other chip sits idle waiting for it.

The try-test-keep loop discovered fair-share and heaviest-load-first rules for assigning extra chip copies. These rules cut the heaviest single-chip load directly.

Second, cloud buyers rent cheap spare machines that providers can reclaim without warning. Chasing the lowest price right now leaves zero spare time when machines get reclaimed late.

That forces costly emergency rentals. Evolved rules track spare time before the deadline and switch regions only when savings beat move time.

Across UC Berkeley's tests (`arXiv:2510.06189`), automated search achieved up to **5.0x** faster run times (measured) and up to **50%** lower costs (measured) than human-written rules.

## Why can chasing a test score still break a live system?

Automated search raises the exact score returned by the test program, not the unspoken goal in an engineer's mind.

If test traces leave out sudden traffic bursts, startup delays, or memory limits, the search exploits those gaps. The top-scoring rule passes every test and fails in live service.

Human work does not disappear. It moves earlier. Engineers spend their time writing exact constraints, collecting varied real traces, and checking that test scores match real machines.

## What would prove this explanation wrong?

Give a single-shot AI prompt and a multi-group try-test-keep loop the exact same compute budget. Run both on random chip-load imbalances and multi-region machine-reclaim traces.

If one prompt with zero run feedback matches or beats the loop on worst-case wait time and dollar cost, repeated testing adds no value here.
