---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Sending Unchecked AI Edits to Human Reviewers Wastes the Most Expensive Time in Any Company

Large software companies run hundreds of millions of lines of code every second. Engineers spend enormous time tuning slow code and moving old services onto newer shared libraries. Adding a fast AI code writer seems ready to solve both tasks overnight. In practice, raw code-writing speed often brings engineering teams to a halt.

## Why does fast AI code writing stall instead of speeding up large software teams?

An AI language model can write hundreds of code edits in an afternoon. Human engineers cannot read and check hundreds of edits in an afternoon. Every change to live company software still needs a human reviewer before it merges.

Human reading speed has a hard physical limit. Suppose an AI sends edits faster than senior engineers can read them. The waiting line of unchecked edits grows every day.

Worse still, an unguided AI makes many subtle mistakes. Some edits break hidden build rules. Others change program behavior on rare inputs. Many edits speed up cold code that almost never runs in live data centers.

Senior engineers then spend their whole day rejecting broken or useless edits. Good edits sit trapped behind bad ones in the same review line. Fast code writing without filtering turns human attention into a wasted waiting line.

## Why does an automatic check before human review multiply engineering output?

Computers can run repeatable checks in seconds at tiny cost. Humans are slow, scarce, and expensive. Putting an automatic checking gate in front of human reviewers flips the math.

The gate runs four strict steps on every AI edit before any person sees it:

- Compile the code to reject syntax and type errors right away.
- Run small unit tests and larger multi-piece tests to catch broken behavior.
- Run fixed code-reading tools to catch known mistakes without running the program.
- Time the edited code to confirm a real speedup.

Bad edits fail the gate and vanish silently. Only edits that compile, pass tests, and show real gains reach human reviewers.

Walk through a concrete numerical example in plain words. Suppose an AI writes `1,000` candidate edits. Only `250` of them are truly safe and useful (`25%`). The other `750` are broken or useless.

Without a gate, engineers read all `1,000` edits and reject `750` of them. Three out of four reviews produce zero value.

Now add an automatic gate that passes `95%` of good edits and lets only `3%` of bad edits slip through:

- From the `250` good edits, `237.5` pass the gate (`250 × 0.95`).
- From the `750` bad edits, only `22.5` slip past (`750 × 0.03`).
- In total, only `260` edits reach human reviewers (`237.5 + 22.5`).
- Out of those `260` edits, `237.5` are genuinely good. That is `91.3%` (`237.5 ÷ 260`).

Engineers read only `26%` as many edits per batch. Yet they approve over `3.6` times as many good edits per hour of reading time.

## Why does scanning code at random waste almost every computer cycle?

A company codebase holds thousands or millions of named code blocks called functions. Processor time is never spread evenly across those functions. A tiny handful of hot functions burn most of the fleet's electricity and processor cores.

Most functions sit quiet almost all day. Cutting `10%` off a quiet function saves almost zero real hardware. Cutting `10%` off a top hot function frees hundreds of live processor cores.

Google's ECO system (`arXiv:2605.16517`) uses live fleet measurements first. Continuous profilers watch running data-center machines and rank every function by actual processor core use. The AI writes edits only for the hottest functions.

Every candidate edit then goes through automatic compiling, behavior tests, and timing checks before an engineer sees it.

Our local verification script (`labs/lab05_enterprise_code_migration.py`) tests this exact mechanism on a modeled fleet of `100,000` standard processor cores across `2,000` functions. Both setups get `4,000` candidate edits and `1,200` human review slots over 30 days:

- An unguided agent scanning functions at random hits `22.2%` review precision. Engineers waste `934` of `1,200` reviews and save only `477.9` cores.
- The profiler-guided, gate-checked ECO model hits `94.0%` review precision. Engineers waste only `71` reviews and save `34,251.8` cores.

Targeting hot code and filtering bad edits first saves `71.67` times more processor cores from the same human review budget.

## Why do multi-file library moves collapse when an AI edits raw text?

Moving live software from an old shared library to a new one rarely touches one file. A single module often spans ten linked files and test suites. Every file must build and match the others, or the entire change fails.

Small per-file errors compound fast across linked files. Suppose an unguided AI makes a mistake in `20%` of files it edits. That gives an `80%` (`0.80`) clean chance on one file.

Now multiply `0.80` ten times for a ten-file move:

- After 1 file: `80.0%` chance of a clean build.
- After 3 files: `51.2%` chance (`0.80 × 0.80 × 0.80`).
- After 5 files: `32.8%` chance.
- After 10 files: only `10.7%` chance (`0.80` to the 10th power).

Roughly nine out of ten multi-file moves arrive broken. Engineers then spend hours untangling half-finished edits.

The root cause is guessing. An AI reading raw text guesses which file calls which function and how old library calls map to new ones. One wrong guess breaks every linked file downstream.

## Why do fixed code maps and checked rule sheets fix multi-file moves?

The multi-agent migration paper (`arXiv:2603.27296`) splits exact structural work from flexible AI editing. First, fixed code-analysis tools map the entire codebase without guessing. They list every function call, every data type, and every spot using the old library.

Second, engineers and tools build checked rule sheets. Each rule sheet lists proven replacements from old library calls to new ones, including tricky edge cases.

Third, the AI edits only within strict mapped boundaries. Fourth, automatic test suites check every resulting change.

Lowering per-file errors from `20%` to `1.38%` transforms the ten-file math. Multiply `0.9862` ten times and clean-build odds jump from `10.7%` to `87.0%`.

The paper reports two measured outcomes on real migrations:

- Migrated TensorFlow-to-JAX programs ran `6.4` to `8` times faster than the old versions.
- In JUnit test-library migrations, `87%` of generated commits were accepted with zero human edits.

## Why must the program that writes code never be the one that approves it?

The Harvard survey *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon* (`arXiv:2602.15241`, inspected via `raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`, SHA-256 `9f054f03343e7425`) explains why self-checking fails. When an AI grades its own code edit, it repeats the same blind spots that produced the bug.

Safe engineering systems enforce strict separation between writer and checker:

- Fixed classical tools measure live processor hot spots, map function calls, compile code, and run tests.
- Language models propose targeted edits inside those fixed guardrails.
- Independent build, test, and timing tools decide what enters the human review line.

The underlying physical limit across this entire workflow is waiting and wasted motion (`waiting_or_movement`). Human reviewers cannot read unchecked diffs at machine speed, and machines waste cycles testing edits on cold code.

## What would prove this explanation wrong?

This explanation would fail under three testable conditions:

- If removing the automatic pre-review gate still kept human review precision above `85%` on large company codebases.
- If blind random-function edits saved as many live processor cores as profiler-guided targeting on the same review budget.
- If a single unguided AI matched the `87%` clean multi-file commit rate without fixed code maps or checked rule sheets.

Even with strong gates, three real break points stay dangerous. Weak test suites let subtle bugs slip into live services. Tiny timing benchmarks can speed up neat test inputs while slowing down messy real traffic. Finally, old libraries often hide unwritten side effects that engineers must write down before any automated move is safe.
