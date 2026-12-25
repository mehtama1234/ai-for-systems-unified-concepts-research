---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Automated Try-Test-Keep Loops for Computer System Rules

This draft brief draws from two UC Berkeley research papers (`arXiv:2510.06189`, October 2025, and `arXiv:2512.14806`, December 2025) and Partha Ranganathan's Day 23 notes (`raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`). No human reviewer has approved it yet.

## Why do hand-written computer rules take months to improve?

Large computer systems make millions of small decisions every second. Each decision comes from a short software rule.

One rule decides which waiting job runs next. Another rule picks which physical chip handles each piece of work.

Every rule reads the current machine state, such as waiting lines and free memory. It then outputs one allowed action.

Writing a strong rule by hand takes weeks or months. Physical machines have strict limits. Memory runs out, network wires fill up, and chips wait on slower neighbors.

To improve a rule by hand, an engineer measures a slow system, guesses a code change, and runs a new test. Each round takes hours or days of human effort.

Even a skilled team can only test a few dozen ideas in a month.

## Why can software test computer rules automatically when it cannot grade essays?

UC Berkeley's AI-Driven Research for Systems approach turns rule writing into automated program search. Why does automated search succeed on computer rules while struggling on essays or art?

Essays require human judgment and taste. Computer rules admit exact, repeatable physical measurements.

A proposed rule is a short runnable program. You can run it on real machines or on a step-by-step simulator using recorded lists of past jobs.

Each run returns exact numbers: wait time, jobs finished per second, and dollar cost. A strict pass-or-fail check also confirms that the rule obeys every physical limit, such as machine counts and exact outputs.

Both `arXiv:2510.06189` and Partha Ranganathan's Day 23 note identify this runnable score as the main reason automated search works in systems engineering.

## Why does asking an AI once almost always miss the best rule?

A language model writes code from a written request. Asking it once draws one sample from patterns learned during training.

In computer systems, that single draw rarely finds the best rule. Why does one draw fail?

Hardware choices are whole numbers, not smooth dials. You can rent three servers or four servers, never 3.4 servers.

Changing a single line of code can trigger a sudden jump in wait time or a crash under unusual traffic. A single AI draw usually outputs a textbook rule that grabs the cheapest option right now.

Making many fresh, separate guesses still draws from the same fixed habit every time. Gains depend only on rare luck.

## Why does a multi-group try-test-keep loop beat fresh guesses?

The automated try-test-keep loop replaces one-shot guessing with a stored library of working programs. In `arXiv:2512.14806`, UC Berkeley tested three tools (`OpenEvolve`, `GEPA`, and `ShinkaEvolve`) across ten real case studies (measured, reported in the paper).

The loop works in three strict steps:

1. **Split stored rules into separate groups.** Candidate programs sit in several isolated groups. Each group improves alone for several rounds before sharing its top winners. Without separate groups, the search settles on one decent rule too early and stops exploring better ideas.
2. **Propose edits from real failure logs.** In each round, the loop picks a working parent program and high-scoring examples from the group. The AI code writer reads exact execution traces and error logs, then proposes a targeted code edit.
3. **Run, filter, and keep varied winners.** Every edited program runs on every recorded test trace. Only programs that pass all strict safety checks enter the library. Stored rules are ranked by both their average score and how differently they behave.

Because every round starts from verified winners and real error logs, the search improves steadily across sharp whole-number jumps that blind guesses miss.

## Why does one slow chip hold back an entire large AI model?

Two major UC Berkeley case studies (`arXiv:2510.06189` and `arXiv:2512.14806`) show how whole-number limits govern real speed.

First, large AI models often split incoming text across many smaller sub-models. Each sub-model receives a different number of text pieces.

There is a fixed number of graphics chip slots, and each sub-model needs at least one copy. All chips must finish their work before the next model step can start.

That shared wait point means total speed is set by whichever single chip copy carries the heaviest load. A simple rule that hands out extra chip copies in fixed chunks leaves some chips overloaded and others idle.

The try-test-keep loop discovered two sharper whole-number rules. One rule computes each sub-model's exact fair share of chip slots and rounds down to at least one copy.

It then gives leftover slots to whichever sub-models have the largest leftover fractions. A second rule looks directly at the single busiest chip copy and adds one copy to that sub-model until all slots are filled.

Both rules cut worst-case wait time directly.

## Why does chasing the cheapest cloud price trigger costly emergency bills?

The second case study examines renting spare cloud computers across multiple regions. Cloud providers rent idle machines cheaply, yet they can reclaim those machines with little notice.

Guaranteed machines cost far more, yet they are never reclaimed. A large job needs a fixed number of compute hours before a hard deadline.

Moving the job to a different region takes extra time to save progress and copy files. Spare time equals hours left before the deadline minus remaining compute hours.

A short-sighted rule always picks the cheapest region right now and ignores spare time. If spare machines get reclaimed late, spare time drops to zero.

The system must pay steep guaranteed-machine prices to finish before the deadline. An evolved rule tracks remaining work against remaining time.

It moves regions only when expected price savings beat move time and reclaim risk. It buys guaranteed machines only when spare time falls below a safety margin.

Across UC Berkeley's case studies (`arXiv:2510.06189`), automated search achieved up to **5.0x** faster run times (measured) and up to **50%** lower dollar costs (measured) compared with human-written rules.

## Why can chasing a test score still break live machines?

Every automated loop faces one core limit: the gap between a test score and real-world usefulness. The loop raises the exact number returned by the test script, not the unstated intent in a human's mind.

If test traces omit rare traffic spikes, cold startup delays, or memory limits, the search exploits every missing check. The winning code looks great on the test suite and fails in live data centers.

As `arXiv:2512.14806` concludes, automating rule search moves human effort upstream. Engineers must design faithful problem rules, collect varied real traces, and keep test scores aligned with physical reality.

## What this establishes and how to prove it wrong

This evidence establishes that a multi-group try-test-keep loop with runnable feedback outperforms one-shot AI code writing on whole-number system allocation tasks.

It does not prove that evolved rules stay best on unseen traffic missing from the test suite. It also does not remove the work of building honest simulators.

To prove this explanation wrong, give a single-shot prompt and a multi-group try-test-keep loop the exact same compute budget. Test both on randomized chip-load imbalances and multi-region reclaim traces.

If one prompt with zero execution feedback matches or beats the loop on worst-case load and total dollar cost, iterative search is unnecessary here.
