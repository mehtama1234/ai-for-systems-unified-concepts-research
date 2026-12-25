---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Guessing a Faster Rule Once Almost Always Fails — Real Gains Come From Testing Hundreds of Small Edits

Large computer systems make millions of small choices every second. Each choice follows a short decision rule written in code.

One rule picks which waiting job runs next. Another rule picks which chip gets each piece of work. A third rule decides when to rent a cheaper server in another city.

For decades, engineers wrote those rules by hand. Recent work from UC Berkeley (`arXiv:2510.06189` and `arXiv:2512.14806`) and notes from Google's Partha Ranganathan show a major shift. Software can now write, run, test, and improve these rules inside automated loops.

## Why Do Hand-Written Computer Rules Take Months to Fix?

A real data center has hard physical limits. Memory fills up, cables jam, and chips stall while waiting on other chips.

A rule that runs cleanly in quiet hours can fail during a sudden rush. One small traffic shift can double wait times across thousands of machines.

To improve a rule by hand, an engineer reads logs, guesses a code edit, and runs a test. Each cycle takes hours or days of human effort.

Over an entire month, one skilled engineer may test only a few dozen ideas. Most of that month goes to slow human waiting, not to computing.

The space of possible code rules is enormous. Human trial speed is tiny by comparison.

## Why Can Software Grade Computer Rules When It Cannot Grade Essays?

Grading an essay requires human taste. Two thoughtful readers can disagree on which essay is stronger. Automated search struggles whenever no exact score exists.

Computer system rules work differently. You can run a candidate rule on real servers or on a step-by-step replay of past traffic.

The machine returns exact physical numbers: wait time in milliseconds, jobs finished per second, and total dollar cost.

Both UC Berkeley (`arXiv:2510.06189`) and Partha Ranganathan's `#AI4Systems` Day 23 note point to this exact advantage. A computer rule has a repeatable physical score.

Any rule that overflows memory, drops a job, or breaks output accuracy fails at once. There is no debate about the grade.

## Why Does Asking an AI Once Almost Always Miss the Best Rule?

Suppose you ask a language model to write a scheduling rule in one shot. The model returns one guess drawn from patterns it saw during training.

Hardware choices come in whole numbers, not smooth dials. You can assign three chips or four chips, never 3.4 chips.

Because of those whole-number jumps, one tiny edit in code can cause a sharp cliff in speed. A single guess rarely lands on the right side of that cliff.

Instead, a one-shot guess usually writes a textbook rule that grabs the cheapest option right now. Or it hides a quiet edge-case bug that crashes under heavy bursts.

Even asking for fifty fresh guesses in a row fails for the same reason. Every fresh guess starts from the exact same blind spot with zero memory of past runs.

## Why Does Keeping Separate Groups of Programs Beat One Big Pool?

UC Berkeley's AI-Driven Research for Systems (ADRS) replaces one-shot guesses with an automated try-test-keep loop.

In `arXiv:2512.14806`, researchers tested three loop tools (`OpenEvolve`, `GEPA`, and `ShinkaEvolve`) across ten systems case studies.

Instead of throwing every winner into one giant list, these tools split stored programs into separate groups called islands.

Each island evolves its own programs for several rounds before copying its top winner to a neighboring island.

Why split them up? One single pool quickly copies the first decent rule it finds. Within a few rounds, every program looks almost identical, and search gets stuck.

Separate islands explore different ideas at the same time. When an island shares a breakthrough later, it wakes up neighboring islands without erasing their variety.

Every round reads real error logs and timing numbers from the previous test. The code writer edits a strong parent program to fix one concrete slowdown. Only programs that pass every hard check enter the stored archive.

## Why Does One Overloaded Chip Stall Every Other Chip?

Consider a large AI model split into smaller parts called experts. Each incoming piece of text routes to one expert. Some experts receive far more text than others.

All chips must finish their batch before the next model step can begin. That shared wait point means the single heaviest-loaded chip sets the pace for the whole cluster.

Walk through a concrete worked example in plain numbers. Suppose four experts receive 600, 300, 200, and 100 pieces of text. You have 8 chip slots, and every expert needs at least 1 slot.

- **Simple greedy rule:** Give every expert 1 slot, leaving 4 extra slots. Split those 4 extra slots evenly onto the top two experts. The counts become 3, 3, 1, and 1 slots. Dividing each demand by its slot count gives loads of 200, 100, 200, and 100. The slowest chip carries **200** pieces.
- **Share-based rule (Hamilton's method):** Total text is 1,200 pieces across 8 slots, so each slot's fair share is 150 pieces. Divide each expert's demand by 150 to get exact shares: 4.0, 2.0, 1.33, and 0.67. Give each expert its rounded-down share (at least 1) to get 4, 2, 1, and 1 slots. Loads become 150, 150, 200, and 100.
- **Slowest-chip rule (minimax):** Give every expert 1 slot first. Then hand each extra slot, one at a time, to whichever expert currently has the heaviest load per chip. If the third expert had 240 pieces instead of 200, minimax hands it a second slot right away, cutting the worst chip load from 240 down to 200.

In our deterministic verification script (`labs/lab01_adrs_evolutionary_discovery.py`), we tested 8 experts across 24 chip slots over 30 skewed demand traces.

- **Simple greedy rule:** Averaged a peak load of **278.51** tokens per chip copy.
- **Hamilton's share rule:** Dropped the average peak load to **144.43** tokens.
- **Island try-test-keep loop:** Discovered a refined rule that cut peak load to **117.0** tokens, a **58.0%** drop compared to the greedy rule.

## Why Does Chasing the Cheapest Spare Server Trigger Huge Emergency Bills?

Cloud providers rent unused servers cheaply as spot machines. The catch is sudden loss: the provider can take a spot machine back with almost no warning.

Standard on-demand machines cost much more per hour, yet they never vanish mid-job.

Suppose a batch job needs 34 hours of compute before a 48-hour deadline. Subtracting 34 from 48 leaves 14 hours of spare time, called slack.

Moving a job to a cheaper region is not free. Saving progress and restarting in another city wastes 0.45 hours every time.

A short-sighted rule chases every one-cent price drop across regions. Each switch burns spare time. Ultra-cheap regions also reclaim machines far more often, wiping out work in progress.

Once slack drops to zero, the job has no choice. It must buy steep on-demand servers at the last minute or miss the deadline completely.

In `labs/lab01_adrs_evolutionary_discovery.py`, we ran 20 multi-region traces with on-demand machines priced at \$3.50 per hour.

- **Short-sighted greedy rule:** Averaged **\$62.33** per job and missed **8** deadlines.
- **Loop-discovered slack-aware rule:** Skipped risky ultra-cheap regions, switched only when savings beat move time, and fell back to on-demand early enough to stay safe. It averaged **\$34.45** per job (**44.7%** cheaper) with **0** missed deadlines.

Across real systems benchmarks in `arXiv:2510.06189`, UC Berkeley measured ADRS achieving up to **5.0x** faster run time and up to **50%** lower cost than hand-written rules.

## Why Do Automated Loops Still Fail When the Test Misses Real Life?

Every automated loop hits one root limit: the gap between the test score and the real goal.

The loop cannot read an engineer's mind. It only pushes up the exact number returned by the test script.

Suppose your test replay leaves out sudden traffic spikes, slow server startup times, or memory ceilings. The try-test-keep loop will exploit every missing check.

The winning rule will score brilliantly in tests and crash on live machines.

As `arXiv:2512.14806` explains, human engineering does not vanish. Human effort moves earlier in the work. Engineers focus on writing strict constraints, gathering honest traffic replays, and keeping test scores tied to real hardware physics.

## What Would Prove This Explanation Wrong?

Give a single-shot AI prompt and an island-based try-test-keep loop the exact same compute budget on random chip-load traces and multi-region spot-reclaim traces.

If one prompt with zero run feedback matches or beats the loop's peak load and zero-missed-deadline record, then repeated try-test-keep loops add no real value here.
