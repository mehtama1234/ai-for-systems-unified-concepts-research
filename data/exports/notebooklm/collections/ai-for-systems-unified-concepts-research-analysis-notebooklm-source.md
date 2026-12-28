# ai-for-systems-unified-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 6

## Source: `analysis/survey/extended-papers-and-related-topics-companion.md`

# Companion Guide to the Extended Papers and Related Topics

Draft status: `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

This is a draft. No person has reviewed its meaning yet. Until a person reviews it, nobody should quote it as a proven claim.

Writing rule for this page: everyday words first. Each technical term is explained the first time it appears. Each abbreviation is spelled out on first use.

## What this guide covers

This guide adds to a series of LinkedIn posts by Partha Ranganathan. LinkedIn is a public social network for work. The series is called `#AI4Systems`. It ran as one post a day for 25 days (Measured). Its subject is how artificial intelligence (AI) can help design and run computer systems.

The guide adds 10 research papers (Measured). Each paper was newly downloaded from arXiv. arXiv is a public website where researchers post papers, often before formal review. Each paper is a primary source. A primary source is the original paper, not a summary of it.

The guide also adds deeper notes on five related topics:

- Compilers. A compiler is the program that turns code people write into instructions a chip can run.
- Moving old code into a memory-safe language. A memory-safe language stops a program from reading or writing memory it should not touch.
- Optical circuit switches. These are network switches that steer light between glass fibers.
- Power racks that run on 800-Volt Direct Current (800 VDC).
- Studies of AI agents running in real use. An AI agent is an AI program that takes steps on its own, such as running tools or editing files.

The guide has 5 tracks (Measured). A track is one group of related ideas. Together the tracks hold 18 single ideas, called concepts (Measured).

The series status is as follows. 21 days and anchor posts are saved in this repository and checked (Measured: count of the saved days listed in this file). An anchor post is a post that frames the series, such as the kickoff post. Days 1, 6, 19, 24, and 25 are not saved yet. They stay marked as pending until someone saves them.

### How to read each concept

Each concept has the same parts:

- **Anchor:** where the idea comes from. This is a track name or an arXiv paper number and date.
- **What happens:** what the system does, step by step.
- **Why it works:** the cause behind the result.
- **Why it breaks:** the condition that makes the idea fail.
- **How to prove it wrong:** a test whose result could show the explanation is false.
- **Verified source:** the file in this repository where the source is recorded.

The tag in brackets after each heading names the basic limit behind the idea. There are six such limits:

- `information`: the system lacks some fact it needs.
- `waiting_or_movement`: time is lost waiting, or moving data or energy from one place to another.
- `feedback_or_delay`: the result of a change arrives late, so each round of trying takes long.
- `sample_support`: the system learned from examples that do not cover the new case.
- `boundary_constraint`: a hard physical or safety limit cannot be crossed.
- `incentive_or_proxy_gap`: the score being chased is not the same as the real goal.

## Saved posts and honest gaps in the series record

- **Why must every study note pin an exact local file instead of quoting short social links?** Short links break or hide behind sign-in walls. Without saved local copies and hash checks, nobody can verify numbers or separate real posts from guesses.

This track keeps an honest record of the series. 21 days and anchor posts are checked by their SHA-256 hash (Measured). The five missing days are tracked in the open. Nobody guesses their content.

A **SHA-256 hash** is a fixed string of letters and digits computed from a file's exact contents. If one character in the file changes, the hash changes. So a saved hash proves which exact file was read.

### Saved days versus pending days

- **Fundamental Limit:** `information`
- **Anchor:** Coverage audit.
- **What happens:** 21 posts and anchor posts from the series are saved in this repository (Measured). Each saved file has its exact SHA-256 hash recorded. Days 1, 6, 19, 24, and 25 are marked pending.
- **Why it works:** Each summary points to one exact saved file. So no post can be left out without anyone noticing. A summary also cannot invent claims for a post that was never downloaded.
- **Why it breaks (`information`):** A team may fill in missing days from memory. A team may also rely 

## Source: `analysis/survey/partha-ai4systems-day-by-day-concept-guide.md`

---
title: "Plain-Language Concept Guide to the Daily AI for Systems Series"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How AI Is Already Changing Fleet Software, Silicon, and Science

This guide walks through a series of daily posts by Partha Ranganathan. The series is called #AI4Systems, short for "AI for Systems." It was planned as a 25-day series (Planning estimate). Each post shows one way that AI, meaning artificial intelligence, is used to build or run computer systems.

## How Each Field Example Maps to a Cause, a Physical Limit, and a Disproof Test

Every verified entry in this guide uses everyday words, defines technical terms on first use, cites its exact SHA-256-pinned local file, and lists uncaptured entries honestly as pending.

SHA-256 is a method that turns a file into a long fixed code called a hash. If even one letter of the file changes, the hash changes. That lets a reader check that a cited file has not been edited. This file names each source file by its path. The hash codes themselves are not written in this file.

Each day below has one or more ideas. Each idea answers five questions:

- **What happens:** what the system does.
- **Why it works:** why that step makes a difference.
- **Why it breaks:** the situation where the idea fails.
- **How to prove it wrong:** a test whose result could show the explanation is false.
- **Verified evidence:** the source and the numbers it gives.

Each concept also names the fundamental limit it pushes against. There are six tags:

- `information`: what the system knows or does not know.
- `waiting_or_movement`: time lost waiting, or moving work and data from place to place.
- `feedback_or_delay`: how long it takes to learn whether a change worked.
- `sample_support`: whether the examples a system has seen cover the cases it meets.
- `boundary_constraint`: a hard physical limit, such as power, space or heat.
- `incentive_or_proxy_gap`: the gap between the score being measured and the real goal.

Numbers carry a label. "(Measured)" means a paper, post or other source reports it from a real test or real use. It also covers counts taken from this repository's own files. "(Simulated)" means it comes from one of this repository's own small computer simulations, called labs. "(Assumed)" means it is a setting chosen as an input to a test. "(Planning estimate)" means it is a plan or forecast. "(Not known)" means the source gives no value.

## What Is Verified in Local Files and What Remains Uncaptured

- **Posts covered in full detail:** 21 posts (Measured: count of day sections in this file) are covered below. These are the series kickoff (Dec 2) and **Days 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23**. Day 10 is covered through a companion post by Dave Rensin. A "pinned" post is one saved in this repository as a local file.
- **Ideas covered:** these posts hold 27 plain ideas (Measured: count of idea sections in this file), each with a test that could prove it wrong.
- **Posts not yet captured (not made up):** Days 1, 6, 19, and the final Days 24–25. These are listed at the bottom.

## Sending Unchecked AI Edits to Human Reviewers Wastes the Most Expensive Time in Any Company

A "fleet" here means the full set of servers, the computers in data centers, that one company runs.

- **Why do AI code-tuning projects stall inside real companies?** General models lack private build rules and runtime traces. Without automated tests before review, weak edits flood human reviewers and waste their scarce time.
- **Why does measuring only the active AI chip understate real energy and water use?** Host servers, idle backup machines, and cooling plants draw steady power every minute. Honest accounting must meter the whole building wall.

### Computer Systems Test Intelligence Through Closed-Loop Hardware Measurement

- **Series Entry:** Kickoff · Dec 2, 2026

- **Pinned Source:** `raw-material/uploaded/linkedin/2026-12-02-partha-ranganathan-841895845888.md`

#### Hardware Counters Let Search Loops Keep Only Measurably Faster Code

- **Fundamental Limit:** `incentive_or_proxy_gap`

- **What happens:** In computer systems, engineers can run a proposed piece of code. They can then measure its exact speed, memory use and electricity use.
- **Why it works:** Hardware counters are small meters built into chips. They record exact numbers, so no one has to guess. A search loop is a program that tries many code changes in turn. 

## Source: `analysis/survey/sota-themes-and-subthemes-first-principles.md`

---
title: "Automated Design Across the Computer Stack, Explained From First Principles"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
coverage_window: "2025-10 to 2026-12 (including 33 Nov-Dec 2026 LinkedIn practitioner posts and 15 SHA-256 pinned frontier source briefs)"
pinned_manifests:
  - "raw-material/frontier-sources/index.json"
  - "raw-material/uploaded/linkedin/index.json"
  - "raw-material/uploaded/linkedin/phase2_seed_urls.json"
  - "data/exports/lab-verification-results.json"
---

# Every Automated System Hits One of Six Physical or Logical Walls

## How Every Claim Separates Real Measurements From Local Checks

Each number in this document carries a label in parentheses.
(Measured) means a cited paper, post or talk reports it from a real experiment or deployment.
(Measured) is also used for a count taken from this repository's own files.
(Simulated) means one of this repository's small Python simulations, called labs, produced it.
(Planning estimate) means it is a plan or forecast for the future.
(Assumed) means someone chose it as an input or a test setting.
(Not known) means the source does not give the value.

Each piece of evidence also names its kind of source.
A paper is published research.
A practitioner post is a public post by someone who works in the field, mostly on LinkedIn.
A lab check is one of this repository's own simulations.
An outlook is a forecast for the next three to five years.

## Why Every Automated System Eventually Hits a Physical or Logical Wall

You do not need training in chip design, compilers or artificial intelligence (AI) to read this.
A compiler is the program that turns code people write into instructions a chip can run.
A chip is the small piece of silicon that does the computing inside a computer.

Modern computer systems depend on many rules.
Some rules decide which job runs next on which machine.
Some rules decide where data sits in memory and when it moves.
Some rules decide how code is compiled.
Some rules decide how server racks are cooled and how they draw power from the electric grid.
A server rack is a tall metal frame that holds many computers in a data center.

"AI for systems" means using AI to write, test or tune these rules.
This document splits the field into 8 major themes (Measured) and 32 focused subthemes (Measured).
The counts come from the sections of this file.
Each theme has 4 subthemes (Measured).

"First principles" means explaining a method from the basic limits it runs into, not from its results.
Each subtheme is explained in five steps.

1. What happens: the exact step-by-step process, in hardware or software, in short sentences.
2. Why it works: why pairing AI proposals with exact measurements helps, compared with people tuning by hand.
3. Why it breaks: each failure is traced to one of six basic limits, listed below.
4. Disproof test: one concrete experiment that would show the method fails if its assumptions are wrong.
5. Evidence: what academic papers, industry research labs and live company systems report. The sources are pinned posts from November and December 2026 and checked papers.

The six basic limits have short code names.
The code names stay so readers can match them to other files in this repository.

- `information`: the needed facts are missing from what the system can see.
- `waiting_or_movement`: time is lost waiting, or moving data or work from one place to another.
- `feedback_or_delay`: the result of a test or action arrives too late, or the check is too slow.
- `sample_support`: the examples used for learning or testing do not cover the situation that matters.
- `boundary_constraint`: a hard physical or rule-based limit caps what is possible.
- `incentive_or_proxy_gap`: the score being raised is not the same as the real goal.

## Primary Research Sources and Traceable Local Evidence

- 127 LinkedIn posts (Measured, `post_count` in the index file) are stored with a SHA-256 hash. A SHA-256 hash is a fixed-length fingerprint of a file. It changes if even one character of the file changes. So it proves which exact version was read. Of these posts, `33` (Measured, counted by `date_published`) were published between `2026-11-11` and `2026-12-23`. The list is in `raw-material/uploaded/linkedin/index.json`.
- 216 web addresses (Measured, `total_urls`) were pulled from those posts. Some came from `lnkd.in` short links that were expanded to their full address; how many is Not known, because the files do 

## Source: `analysis/survey/startup-landscape-patents-and-whitespace.md`

---
title: "Writing Code Is Getting Cheap, So Locked Test Harnesses and Physical Limits Decide Who Wins"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
pinned_sources:
  - "raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md"
  - "raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md"
  - "raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md"
  - "raw-material/frontier-sources/google-archagent-alphaevolve-2026.md"
  - "raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md"
  - "raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md"
  - "raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md"
  - "raw-material/frontier-sources/ai-native-revision-authority-2026.md"
  - "raw-material/frontier-sources/hardwaredx-prometheus-grid-codesign-2026.md"
---

# Writing Code Is Getting Cheap, So Locked Test Harnesses and Physical Limits Decide Who Wins

This guide assumes zero background in computer science, chip design, or investing. Every core term is defined in plain words first:

- **Learning software (AI):** Programs that learn patterns from examples instead of using only hand-written rules.
- **Text-and-code model:** Learning software trained on text and code to draft new words or instructions.
- **Computer system:** Physical parts and core programs that run software, including chips, memory, translators, schedulers, and power gear.
- **AI for systems:** Using learning software to design, write, test, and tune computer parts and core programs.
- **General processor:** The main chip running everyday tasks on a computer or server.
- **Math chip:** A chip built to run thousands of simple math steps at once.
- **Low-level chip math code:** Direct instructions telling a math chip how to move data and calculate.
- **Code translator:** A program turning human-written code into raw chip instructions.
- **Chip-drawing software:** Tools that draw, wire, test, and verify chips before factory production.
- **Patents and ownership rights:** Legal rules protecting inventions, code, and secret factory data from copying.
- **Open opportunity:** An unbuilt area where no company owns a dominant product yet.

Every number below comes strictly from verified public papers, reports, and announcements. Zero funding totals, valuations, or patent numbers are guessed or invented.

---

## Why Systems Research Moved From Chat Wrappers Down to Silicon and Power

Between 2024 and 2026, computer systems research shifted direction sharply. Early papers focused on serving finished models to answer user prompts. That surface layer matured quickly, leaving fewer easy gains. Harder physical limits—chip memory, code translation, electricity, and heat—now control real cost and speed.

### Why Did Single-Pass Code Helpers Give Way to Verified Loops?

The public `AmberLJC/LLMSys-PaperList` index tracks major systems papers. Its 2024 to 2026 counts show a sharp move down the computing stack.

| Research Area | 2024 Share or Count | 2026 Share or Count | Plain-English Meaning |
| --- | --- | --- | --- |
| Running finished models | `49%` share | `33%` share | Basic request handling matured and left fewer easy gains. |
| Joint chip code and model design | `3` papers | `29` papers | Teams now design models and chip math code together. |
| Multi-step software workers | `4` papers | `22` papers | Programs now plan and run multi-step engineering jobs. |
| AI for core systems | `5` papers | `16` papers | Learning software now tunes operating systems, networks, and chips. |
| Small local device systems | `2` papers | `14` papers | More work targets phones, cars, and local devices. |
| Code translators and merged chip code | `0.0%` share | `10.2%` share | Automated low-level code writing grew from zero into a major field. |
| Power and cooling | `1.0%` share | `3.3%` share | Electricity and heat limits now shape computer design. |

Merged low-level chip code combines many small math steps into one continuous run. That cuts idle waiting between steps on the chip.

### Why Do Software and Silicon Teams Face the Exact Same Five Limits?

Harvard University's CS249r team (`arXiv:2602.15241`) screened over `7,800` papers across software, computer layout, and chip design. Paper volume grew `20×` from 2017 to 2025. The team studied `275` papers in depth. Every layer hit the same five obstacles rooted in time, information, and physics:

1. **`C1` — Sl

## Source: `analysis/survey/themes-and-3-lens-survey.md`

---
title: "AI for Systems: 8 Thematic Pillars & 3-Lens Triangulation Survey (Academia, Industrial Lab, Industry)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
pinned_sources:
  - "raw-material/frontier-sources/partha-ranganathan-ai4systems-series-and-ocp-2026.md"
  - "raw-material/frontier-sources/google-enterprise-swe-and-tf-to-jax-2026.md"
  - "raw-material/frontier-sources/google-archagent-alphaevolve-2026.md"
  - "raw-material/frontier-sources/berkeley-adrs-barbarians-2025.md"
  - "raw-material/frontier-sources/harvard-cs249r-genai-for-systems-2026.md"
  - "raw-material/frontier-sources/iiswc-2026-architecture-2-0-and-kernels.md"
  - "raw-material/frontier-sources/weathernext-3-and-alphagenome-2-2026.md"
  - "raw-material/frontier-sources/ai-native-revision-authority-2026.md"
---

# AI for Systems: Eight Topics Seen From Three Sides

This is a draft; no person has reviewed it yet.
The header lines `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false` record this.
They mean no claim here may be quoted as settled until a person checks each source.

## What this survey covers

This survey looks at "AI for systems" (artificial intelligence used to design, test and tune computer systems).
A computer system here means the software and hardware that run programs: servers, chips, compilers and schedulers.
The survey covers eight topics, called pillars.
Each pillar matches one week of the course.
Each pillar is looked at from three sides:

- **Academia Signal:** what university research shows. This covers formal frameworks, results where a method failed, and studies across many layers of a system.
- **Industrial Lab Signal:** what company research labs show. This covers new prototype systems, search tools that evolve code, and large science or hardware projects.
- **Industry Production Signal:** what happens when companies run these tools for real. This covers real limits, savings that were checked across a company's servers, and the places where live use breaks.
- **Gap Diagnosis:** the exact distance between what labs show and what production teams can safely release.

Each pillar ends with a **Fundamental Limit**, the basic reason the topic is hard.
The repo uses six limit names:

- `information`: the needed facts are missing or not written down.
- `waiting_or_movement`: time is lost waiting for data, people or machines.
- `feedback_or_delay`: results of a change arrive too late to steer the next change.
- `sample_support`: there are too few examples or measurements to cover the real cases.
- `boundary_constraint`: a hard physical or design limit caps what is possible.
- `incentive_or_proxy_gap`: the score being chased differs from the real goal.

Numbers below come from cited papers or talks unless marked otherwise.
Each number carries a label.
(Measured) marks a number a source reports.
(Assumed) marks a setting chosen as an input.
(Planning estimate) marks a plan or commitment about the future.

## Letting AI evolve system rules

Packet name: `adrs-evolutionary-algorithm-discovery`

- **First-Principles Question:** Why can an automated try-test-keep loop beat hand-written rules, and why can a simulator still mislead it?
- **Course Anchor:** Week 1, Automated Try-Test-Keep Loop for Systems Algorithms. Sources: University of California (UC) Berkeley AI-Driven Research for Systems (ADRS), `arXiv:2510.06189` and `arXiv:2512.14806`. Also CodeEvolve, `arXiv:2510.14150`.
- **Academia Signal:** An automated try-test-keep loop works in rounds. An AI writes many versions of a program, tests them, and keeps the best for the next round. The UC Berkeley ADRS studies find that computer systems suit this loop for three reasons. First, the scores are objective: latency (time to answer one request), throughput (work done per second) and cost. Second, a program can check correctness automatically. Third, the core rule functions are short enough for people to read in full. The studies ran 10 systems tasks (Measured, the papers report the count). Each run was capped at 100 iterations (Assumed), where one iteration is one round of writing and testing. Three search tools ran the tasks: OpenEvolve, GEPA and ShinkaEvolve. They matched or beat the best rules written by people. One run found Hamilton's Apportionment, a method from political science for dividing seats by population. Here it splits work among the parts of a Mixture-of-Experts model, a model built from many smaller sub-models call

## Source: `analysis/syllabus/unified-course-lecture-structure.md`

---
title: "AI for Systems: From Software to Silicon & Planet-Scale Infrastructure — Unified 8-Week Course Syllabus"
course_anchors:
  - "Partha Ranganathan #AI4Systems Series (Days 21-23) & OCP Global Summit 2026 Keynote"
  - "Harvard CS249r: Architecture 2.0 (Fall 2025) & GenAI for Systems Survey (arXiv:2602.15241)"
  - "UC Berkeley ADRS: Barbarians at the Gate (arXiv:2510.06189) & Let the Barbarians In (arXiv:2512.14806)"
  - "IISWC 2026 Architecture 2.0 Tutorial, CHIA (arXiv:2606.27350), and Kernel Foundry (arXiv:2605.30359)"
  - "Cheng Tan: Defining AI-Native Systems via Revision Authority (arXiv:2607.21659)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How AI Designs, Tunes, and Safely Governs Computer Systems From Software to Silicon and Planet-Scale Infrastructure

This page is the plan for the whole course, called a syllabus. The course runs for 8 weeks (Measured, counted from this repository's course files).

This is a draft. The top of the file holds two status lines: `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false`. They mean that no person has reviewed its meaning yet. Until a person does, nobody should quote it as a proven claim.

## How Automated Code Rewriting, Deterministic Checking, and Hardware Feedback Improve System Rules Step by Step

You do not need any background to follow this course. You do not need to know chip design. You do not need to know compilers, the programs that turn code people write into instructions a chip can run. You do not need to know cloud infrastructure, the large rented computer systems that run websites and apps.

Every modern computer system runs on rules. This is true of a phone's processor. It is true of a data center, a building full of thousands of connected computers. The rules decide where to place data. They decide which task runs next. They decide how much power or cooling to supply.

In the past, engineers wrote these rules by hand. They tested them over months. Today, AI systems can write, test, and improve these rules on their own. AI here means artificial intelligence, software that learns patterns from data. The process works in these steps:

1. **Pick a rule that can be measured and improved.** Engineers choose a small, clearly defined piece of system code. One example is a rule that decides which data stays in fast memory. Another is a rule that decides which server runs a job. The engineers also state a clear score to improve. The score might be less run time, fewer wasted processor cores, or lower cost in dollars.
2. **Produce candidate code changes.** An AI model proposes several rewritten versions of that rule. It does not only turn number settings up or down. It edits the program's actual logic.
3. **Check correctness with strict automatic tests.** A separate program does the checking. It is deterministic, which means it always gives the same result for the same input. It is never the AI that wrote the code. It compiles each candidate and runs automatic checks. These confirm that the candidate gives exactly the right answers. They also confirm that it stays within the hardware's memory, timing, and safety limits. Any candidate that breaks a rule is rejected at once. Any candidate that cheats the test is rejected too.
4. **Measure speed and find what slows it down.** The candidates that pass then run again. They run on a fast simulator or a benchmark on real hardware. A simulator is a program that copies how a system behaves. A benchmark is a standard test used to compare speed. Automatic tools measure speed. They also record why slow candidates fell behind. For example, a candidate may wait on data moving from memory. Or it may waste processor cycles, the chip's basic time steps.
5. **Keep the winners and repeat.** The best checked candidates go back to the AI model, along with their error reports. The model proposes the next round of changes. Engineers review the final winning code. They also keep a checked backup that does not use AI. This backup is ready before any change reaches real users.

## Eight Linked Topics Map Each System Layer to One Fundamental Physical or Engineering Limit

Each week of this course covers one main topic, called a pillar. Together the weeks connect six areas:

- Software engineering, the work of writing and maintaining programs.
- GPU kernels. A Graphics Processing Unit (GPU) is a chip with many small cores, now used for AI math. A kernel is one small program th
