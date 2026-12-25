---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Why Keeping and Testing Small Code Changes Beats One AI Guess

Large computer centers make millions of routing choices every second. Each choice follows a short software rule.

One rule decides which server runs a waiting job. Another decides how many graphics chips handle each part of an AI model.

## Why does asking an AI once almost always miss the best rule?

A code-writing AI learns common patterns from past programs. When you ask it once, it picks a familiar textbook rule. That single guess rarely fits the exact limits of a real machine.

Real hardware choices come in whole numbers. You can assign three graphics chips or four, never three and a half.

One tiny change in how whole slots are split can make waiting times jump sharply. A one-shot guess usually misses those sharp cliffs. It also breaks easily on rare traffic shapes.

## Why can software test computer rules on its own?

Essays and artwork need human taste to judge quality. Computer rules are different. You can run a candidate rule on real servers or on recorded past workloads.

Each run returns exact physical numbers. You see the total dollar bill, the longest wait time, and whether every job met its deadline.

That repeatable score lets a search loop compare hundreds of small edits on its own. Nobody has to judge each draft by hand.

## Why does keeping separate groups of tested rules work better?

Instead of asking once, researchers at UC Berkeley built a repeated try-test-keep loop. They tested it across ten systems tasks using OpenEvolve, GEPA, and ShinkaEvolve.

The loop keeps a saved collection of working rules. It splits that collection into separate groups.

Each group starts from a working rule and reads real error logs from past runs. It then proposes small targeted edits.

Every edited rule builds into runnable code and runs on fixed recorded workloads. Broken rules are thrown away at once.

Keeping separate groups stops the search from settling too early on one decent idea. Now and then, the groups copy their top winners to each other so good ideas combine.

## Why did this loop cut cost and wait time on real cloud tasks?

Two real tasks show how the loop finds stronger rules than a single guess.

First, consider a split-expert AI model spread across many graphics chips. All chips must finish one step before the next step begins. The single busiest chip sets the pace for every other chip.

Simple rules hand out chip slots unevenly. The search loop found rules that split whole slots by each part's share of traffic. Those rules also give extra copies to the single busiest part.

Second, consider running batch jobs on cheap spare cloud machines. The cloud provider can take those spare machines back on short notice.

Chasing the cheapest region right now ignores spare time left before the deadline. If machines get taken back late, the team must pay steep emergency prices. The search loop found rules that weigh low prices against move delays and remaining spare time.

In UC Berkeley's tests, this try-test-keep loop beat hand-written human rules. It reached up to 5.0x faster run times (Measured) and up to 50% lower cloud bills (Measured).

## Why can a top-scoring rule still fail in real use?

The loop only raises the exact number returned by the test. It does not know any unspoken goal in an engineer's head.

Suppose the recorded test workloads leave out sudden traffic bursts. Or suppose they leave out waves of machine take-backs or the delay of copying saved job state.

The search will tune the rule to that narrow test. It will miss the rare events that set real worst-case cost.

Human work does not disappear here. Engineers shift earlier in the process. They build realistic test workloads, add hard pass-or-fail checks, and keep test scores tied to the real goal.

## Why might this explanation be wrong, and how can we test it?

Give a one-try AI prompt and a multi-group search loop the exact same total computing budget. Test both on uneven split-expert demand and on recorded multi-region machine take-back traces.

If the one-try prompt matches or beats the saved collection on worst-case chip load and total dollar cost, then step-by-step searching is not needed.

## Pinned Sources

- Primary survey: `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md` (SHA-256: `9ff546336b7a69e7...`).
- UC Berkeley papers: `arXiv:2510.06189` (Oct 2025) and `arXiv:2512.14806` (Dec 2025).
- Partha Ranganathan commentary: `raw-material/uploaded/Screenshot_20261223_115455_LinkedIn.jpg`.
- Limits of evidence: These results do not guarantee a rule stays best on new traffic shapes missing from the test set.
