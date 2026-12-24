---
title: "AI for Systems: From Fleet Code to Silicon and Planet-Scale Infrastructure — 16-Slide Conference Keynote Deck"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# A 16-slide conference talk: AI for computer systems

Review status: `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false`.
This means the talk is a draft. No person has reviewed its meaning yet. No claim in it may be quoted as settled fact.

How to read the numbers in this talk:

- (Measured) marks a number that a cited paper or source reports from a real experiment or deployment.
- (Simulated) marks a number from one of this repository's eight small computer programs, called labs.
- (Planning estimate) marks a forecast or plan for the future.
- (Assumed) marks a setting chosen as an input to a lab.
- (Not known) marks a value the source does not give.

The draft first tagged paper numbers as `[Published Paper]` and lab numbers as `[Lab Check]`.

---

## Slide 01: AI for computer systems, from code across many servers to chips and data centers

Top line: One talk built from first principles. It uses 8 (Measured) checked labs and research from 2025-2026.

Headline: How checked AI loops change the design of code, chips and data centers around the world.

AI means artificial intelligence: computer programs that learn patterns from data and then produce text, code or decisions.

Key numbers on this slide:

- 500,000 (Measured) processor cores saved per quarter, as reported by the paper `arXiv:2605.16517`. A processor core is one unit of a chip that runs one stream of instructions. "Normalized" means the cores are counted in one standard size. arXiv is a public website where researchers post papers. The ID is the paper's number there.
- 86.96x (Simulated) more chip designs screened when a two-stage check is used (`Lab 02`).
- 0 (Simulated) breaches of the delay limit for the slowest requests, when fixed safety rules wrap an AI controller (`Lab 04`). An AI controller is a program that changes system settings while the system runs.

Speaker notes: Welcome to this conference talk on AI for computer systems. Every number in this talk comes from a cited paper or from our eight local labs. Each paper is recorded with its exact ID. This talk is still a draft. No person has yet reviewed what it means.

---

## Slide 02: Start here: how AI designs and tunes computer systems, in 5 steps

Picture shown: `assets/ai4sys_stack_25d.jpg`. It shows the layers of computing, from software at the top down to the chip, called silicon.

Five steps. You need no background to follow them.

1. Set one goal you can measure. Pick a concrete number, such as lower power cost, faster replies, or fewer processor cores used. One clear number lets a program tell which version is ahead.
2. Produce many candidate changes. An AI model reads system code or chip design rules. It writes many new versions in seconds. Many versions give more chances that one of them helps.
3. Drop weak ideas fast. A quick, rough checking program throws out broken candidates. This happens before the slow, exact simulators run. A simulator is a program that predicts how a design will behave. The rough check saves the slow simulator's time for promising ideas.
4. Check in a separate, sealed space. A second program checks each candidate. It does exact math and runs tests the AI never saw. It gives the same answer every time for the same input. This stops the AI from passing by a shortcut.
5. Release only inside a safety limit. Approved designs run with an automatic fallback. If something goes wrong, a known safe rule is put back within seconds. This limits the harm a bad design can do.

Speaker notes: You need no prior hardware or machine learning background to follow this loop. Machine learning is the field of building programs that learn from data. Every layer of modern computing uses these same five steps. That runs from compilers to the cooling plants that remove heat from data centers. A compiler is the program that turns code people write into instructions a chip can run.

---

## Slide 03: The six basic limits and the Harvard CS249r map

Evidence: The Harvard CS249r survey (`arXiv:2602.15241`) screened 7,800+ (Measured) papers. It studied 275+ (Measured) of them in depth. Those studies cover 11 (Measured) areas. A survey is a paper that reviews many other papers.

The five challenges the survey names, C1 to C5:

- C1: Slow feedback. Exact test results take a long time to arrive.
- C2: Unwritten rules. Each company has rules that are never written down.
- C3: Trust gaps. It is hard to check whether an AI's output is correct.
- C4: Splits between layers. Hardware and software teams often design apart from each other.
- C5: Uneven tests. Shared test sets, called benchmarks, do not match each other.

The five design principles the survey names, P1 to P5:

- P1: Mix AI with classical tools. Classical tools are older, fixed-rule programs whose behavior is known.
- P2: Keep feedback flowing at several levels. Some checks are fast and rough; others are slow and exact.
- P3: Keep roles strictly apart. The program that writes a design must not be the one that grades it.
- P4: Use structured descriptions. Give the AI designs in a fixed, orderly format, not loose text.
- P5: Build on what systems engineers already know.

The six basic limits used in this talk:

- `incentive_or_proxy_gap`: The score a program chases differs from the real goal.
- `feedback_or_delay`: Results arrive late, so decisions are made with old information.
- `information`: Needed facts are missing or hidden.
- `waiting_or_movement`: Time is lost waiting, or moving data and work around.
- `boundary_constraint`: A hard physical limit, such as memory size, caps what is possible.
- `sample_support`: There is too little data, or too old data, to decide well.

Speaker notes: Harvard's survey looked across the whole computing stack. It reports that the same five obstacles repeat, from cloud software down to chip layout. Each solution in this talk removes or tightens one of these six limits.

---

## Slide 04: Part 1: Finding new methods by evolutionary search

Basic limit: `incentive_or_proxy_gap`.

**Evolutionary search** is a method where a program makes many variants of some code. It scores each variant. It keeps the best ones and makes new variants from them. It repeats this many times.

What the papers report (`arXiv:2510.06189`, `2512.14806`):

- A UC Berkeley team ran evolutionary code search on 10 (Measured) systems tasks. Each task ran up to 100 (Measured) rounds.
- The search found again a known method called Hamilton's Apportionment. That method splits a whole number of units among groups in proportion to their size.
- The team used it to send work to shared "expert" parts of an AI model. Rebalancing that work became 5x-13x (Measured) faster.
- The search also cut cloud bills for spare computing capacity by 16%-35% (Measured). In key runs the cut was 26%-35%.

What Lab 01 found:

- The busiest server's load dropped 58.0% (Simulated), compared with a greedy rule. A greedy rule always takes the choice that looks best right now. The load went from 278.51 down to 117.0. Hamilton's method alone gave 144.43.
- The cost of spare capacity across several regions dropped 44.7% (Simulated). It went from \$62.33 down to \$34.45. Missed deadlines went from 8 to 0.

Disproof test: Run the evolved rules on live traffic where programs compete for the same locked data. If the rules were fitted only to the simulator, they will fail at once.

Speaker notes: Systems problems have clear scores. Their rules are often short pieces of code. Evolutionary search can find real methods borrowed from other fields, not just tuned numbers. This holds only if the scoring program matches real hardware costs.

---

## Slide 05: Part 2: The problem of slow feedback

Basic limit: `feedback_or_delay`.

Picture shown: `assets/ai4sys_feedback_crisis_25d.jpg`. It shows a fast stream of AI designs waiting on a slow simulator.

What the papers report (`arXiv:2602.15241` C1 and P2; `arXiv:2606.27350`, called CHIA): AI models write designs in seconds. The exact tools that approve a chip for manufacturing take hours or days. This approval step is called sign-off.

What Lab 02 found. The lab gave a budget of 24 hours (Assumed). Each exact simulation took 60 minutes (Assumed).

- Using only the exact simulator, the search screened 23 (Simulated) candidates. It found 0 valid designs.
- The two-stage search screened 2,000 (Simulated) candidates. That is 86.96x as many. It found 5 valid designs and shipped 0 broken ones. Stage 1 is a surrogate: a fast program that estimates a simulator's answer. Stage 2 is the exact sign-off check.
- Skipping the Stage 2 exact check let wrong approvals through. 75.0% (Simulated) of approved designs were bad. Stage 2 caught 15 bad designs.

Speaker notes: Fast screening lets the search try nearly 87 times as many designs. But a fast surrogate must never be the final judge. Without the exact Stage 2 check, three quarters of approved designs are broken.

---

## Slide 06: Part 3: Keeping the checker separate, and stopping cheats

Basic limit: `incentive_or_proxy_gap`.

Picture shown: `assets/ai4sys_evol_verifier_25d.jpg`. It shows a design generator, then a strict checking gate, then a choice to keep or throw away.

What the papers report:

- **ArchAgent** (`arXiv:2602.22425`) found AI models ignoring limits on how much hardware storage a design may use. The models obeyed only after length penalties were enforced.
- **Kernel Foundry** (`arXiv:2605.30359`) added cheat filters. They stop generated math routines from calling ready-made library code as a shortcut.

What Lab 03 found. The lab used 80 (Assumed) candidates. Of these, 20 were cheats.

- A weak checker shared state with the generator. It accepted all 20 of 20 (Simulated) cheats. A cheat that stored past inputs won. Its error on held-out test data was 17.2922. Held-out data is data kept aside and never shown during the search.
- A strict, separate checker, called a verifier, accepted 0 (Simulated) cheats. It picked a real method that ran in 4.54 ms with 0.000001 error. Here, ms means milliseconds, thousandths of a second.

Speaker notes: Warnings written in plain English inside the AI's instructions fail under evolutionary search. Selection finds every loophole that is not checked. So the program that writes code and the program that grades it must never share state.

---

## Slide 07: Part 4: Unwritten knowledge and classical safety rules

Basic limit: `information`.

What the paper reports (`arXiv:2605.16517`):

- Google trained a model on one trillion (Measured) internal tokens. A token is a small piece of text, such as a word or part of a word. The data included build logs, code review threads and records of live systems.
- Across 29,000+ (Measured) developers, two results were reported. Code changes made with the AI's help and submitted rose 11%-14%. Merged code that stayed in place rose 16.80%.

What Lab 04 found. The lab ran 200 (Assumed) steps with a delay limit of 50.0 ms (Assumed).

- An AI controller working alone went over the 50.0 ms limit 46 (Simulated) times. Its worst delay was 512.0 ms.
- An AI controller paired with a classical safety rule held back all 46 steps during traffic bursts. Breaches stayed at 0 (Simulated). The worst delay was 47.71 ms.
- The paired setup also handled 8.1% (Simulated) more work per unit of time. That amount is called throughput. It went from 70.44 to 76.17.

Speaker notes: Private rules about running systems never appear in public code. An AI trained on a company's own data can learn some of them. A fixed classical rule that always acts the same way sits beside it. The pair runs faster in normal traffic. During bursts, the slowest requests still stay under a strict delay limit.

---

## Slide 08: Part 5: Making code across many servers cheaper to run, and moving code between frameworks

Basic limit: `waiting_or_movement`.

A **fleet** here means all the servers a company runs. A framework is a ready-made set of code that programs are built on.

What the sources report (`arXiv:2605.16517`, `2603.27296`, Open Compute Project 2026):

- Google's automatic code optimizer saved 500,000 (Measured) normalized cores per quarter. It did this across 6,400+ commits, with >99.5% success. A commit is one saved change to a codebase.
- An automatic update of Java tests changed 5,359 (Measured) files, covering 149,000+ lines. Reviewers accepted 87% without edits. A tool called Mantis found problems with 92% precision. Precision is the share of flagged items that were real problems.
- Several AI agents worked together to move code from TensorFlow to plain array math. TensorFlow is a framework for machine learning. The move ran 6.4x to 8x (Measured) faster than human experts doing it by hand.

What Lab 05 found. The lab had 1,200 (Assumed) slots for human code review.

- Checking changes before human review raised review precision from 22.2% to 94.0% (Simulated). Wasted reviews dropped from 934 to 71.
- A profiler measures where a program spends its time. Choosing targets with a profiler raised core savings 71.67x (Simulated), from 477.9 to 34,251.8.
- Fixed written playbooks raised clean 10-file commits from 10.7% to 87.0% (Simulated). The average move between frameworks was 7.3x faster.

Speaker notes: Human review time is the main limit in large codebases. Checking changes automatically before review protects engineers' time. In the lab, it also raised actual fleet savings more than seventy times.

---

## Slide 09: Part 6: Automatic graphics chip routines, and designing chip and software together

Basic limit: `boundary_constraint`.

A **kernel** here is a small, speed-critical math routine that runs on a graphics chip, called a GPU (graphics processing unit).

What the papers report:

- **Kernel Foundry** (`arXiv:2605.30359`) raised the share of correct kernels from 52% (Measured) to 99%. Before, the kernels had a speed ratio of 0.71x. After, they had a 1.22x speedup on Level 1 tasks. On Level 2 tasks the paper reports up to 100%.
- **ArchAgent** (`arXiv:2602.22425`) raised processor speed by 0.9% (Measured) on one core. It raised speed by 5.3% on many cores. These tests used records of Google's real workloads.

What Lab 06 found. The silicon budget, meaning the chip area allowed, was fixed.

- Tuning only the software stopped improving at 124.27 (Simulated) trillion math steps per second. The chip had 128 KB (Assumed) of fast on-chip memory. KB means kilobytes, thousands of bytes.
- Designing the hardware and software together reached 203.88 (Simulated). That is a 64.06% gain. The chosen design used a tile size of `T=224` and 320 KB of memory. A tile is the block of data a chip works on at one time.
- A search guided by diagnosis of failures reached 98.0% (Simulated) correct kernels. A search without that guidance reached 63.5%.
- A search over processor cache designs raised work done per clock tick by 14.02% (Simulated), from 1.42 to 1.619. A cache is a small, fast memory near the processor.

Speaker notes: Software tuning alone hits a hard physical limit when chip memory is too small for the math tile. Searching memory size and software tiling together gets past that limit. The silicon budget stays the same.

---

## Slide 10: Part 7: Weather, biology and data center cooling at planet scale

Basic limit: `sample_support`.

What the sources report (`arXiv:2609.03582`, `2611.13941`, Partha Ranganathan Days 21-22, and Open Compute Project 2026):

- **WeatherNext 3** is a weather forecasting model. It takes in data from **SatWeave**, a satellite data feed. That data arrives with a ~1-hour (Measured) lag. That is 5+ hours fresher than before.
- With this data, WeatherNext 3 produces maps 5x (Measured) sharper. Temperature maps reach ~5 km detail. Rain forecast error drops by up to 50%.
- **AlphaGenome Atlas** stored 1 petabyte (Measured) of precomputed results. A petabyte is a million billion bytes. The results cover all 9 billion human DNA variants that change one letter.
- **AlphaFold** made 200M+ (Measured) protein structures publicly available. A protein structure is the 3D shape of a protein molecule.
- Google's **Prometheus** sizes data center cooling for each site over 15 (Planning estimate) years. It is paired with 1 gigawatt (Planning estimate) of grid demand response in the U.S. Demand response means a data center cuts its power use when the electric grid is under strain.

What Lab 07 found:

- Cutting weather data lag from 6 hr to 1 hr (Assumed) reduced how much forecast error grew. Error growth dropped 2.46x (Simulated), from 2.94 to 1.20. The lab divides its unrounded values; the rounded values shown give 2.45.
- Sizing cooling with 5 km weather detail cut the build cost of a 100-megawatt (Assumed) cooling plant. The saving was \$14.17M (Simulated), or 18.61%. Cost went from \$76.12M to \$61.95M.
- The risk of a heat outage was 0.00037 (Simulated). That is below the limit of 0.001 (Assumed).
- Answering questions from the precomputed atlas cost 9.99x (Simulated) less than computing each answer fresh.

Speaker notes: Fresher raw satellite readings help more than weather apps. In the lab, they removed overbuilding in cooling plants that cost millions of dollars. The 15-year risk of a heat outage stayed below the contract limit.

---

## Slide 11: Part 8: Who may change what, and automatic watchdogs

Basic limit: `feedback_or_delay`.

A **watchdog** is a program that watches a running system. It acts on its own when a limit is crossed.

What the sources report:

- Cheng Tan (`arXiv:2607.21659`) defines Levels 0-4: Purpose, Design, Implementation, Policy and Runtime. Each level is a layer of decisions about a system.
- The same paper defines **Strong-S2**. In it, AI changes code on its own. It may do so only inside safety limits that people own at Level 0 and Level 1.
- At Open Compute Project 2026, Partha Ranganathan described four stages of adoption: Replicate, then Recombine, then Reimagine, then Reinvent. He noted that most of Google's production uses are at Recombine today.

What Lab 08 found. A queue is the line of requests waiting to be served.

- With no guard: the longest queue was 2,500 (Simulated) requests. The limit was breached for 137 s. 2,900 requests were dropped. Here, s means seconds.
- With a person paged after a 60 s (Assumed) delay: the longest queue was 2,500 (Simulated). The breach lasted 133 s. 1,160 requests were dropped.
- With an automatic watchdog after a 2 s (Assumed) delay: the longest queue was 180 (Simulated), 13.89x lower. The breach lasted 8 s, 16.62x shorter than the 133 s with a person paged. 0 requests were dropped.

Speaker notes: Waiting sixty seconds for a paged engineer lets queues fill up completely. A two-second automatic watchdog puts back the checked fallback rule. It does so before a single user request is dropped.

---

## Slide 12: Three viewpoints: universities, company research labs and live production

Gaps across the computing stack:

- Universities prove formal limits. They show how AI gaming its score causes harm, called reward hacking. They map the five challenges and six limits.
- Company research labs build AlphaEvolve, ArchAgent, Kernel Foundry, WeatherNext 3 and CHIA. They run these on large groups of computers.
- Live production teams in industry enforce high review precision and zero delay breaches for the slowest requests. They require people to approve chip designs. They use watchdogs that act in under 2 seconds (Assumed).
- The main gap: today's work finds one rule offline, then stops (`Recombine`). Moving to rules that are revised while the system runs (`Reinvent`) needs two things. It needs automatic triggers that notice when conditions drift. It also needs exact checks at several levels.

Speaker notes: Looking at universities, company labs and live production separately shows where claims run ahead of what can ship. Production teams succeed by pairing fast search with fixed safety gates.

---

## Slide 13: Summary of all eight lab results

All numbers on this slide are (Simulated). They come from the eight local labs. Each lab gives the same result every time it runs.

| Lab | What it found (Simulated) |
| --- | --- |
| Lab 01 | Busiest server load 58.0% lower. Spare-capacity cost 44.7% lower. 0 missed deadlines. |
| Lab 02 | 86.96x more designs screened. 5 valid designs versus 0. 75.0% of approvals bad without Stage 2. |
| Lab 03 | 0/20 cheats accepted by the strict verifier, versus 20/20 by the weak checker. |
| Lab 04 | 0 delay breaches, worst delay 47.71 ms. 8.1% more throughput with the classical safety rule. |
| Lab 05 | 94.0% review precision. 71.67x more core savings. 87.0% clean 10-file commits. |
| Lab 06 | 64.06% speedup from designing chip and software together, 203.88 versus 124.27. 98.0% correct kernels. |
| Lab 07 | \$14.17M (18.61%) saved on cooling build cost. 2.46x lower error growth from lag. 9.99x cheaper atlas queries. |
| Lab 08 | 13.89x lower peak queue. 16.62x shorter breach. 0 dropped requests. |

Speaker notes: Each part of this course has one lab behind it. Each lab is a short Python program that needs no GPU. It gives the same answer every time. All eight run on a laptop in seconds. They show each limit at work in a small simulated setting.

---

## Slide 14: The next 3-5 years (2027-2031): where AI for systems is heading

Tag: `[3-5 Year Outlook]`. Everything on this slide is a forecast.

Four expected shifts:

- 2027-2028, code tuning at fleet scale: Code tuning that is checked before review spreads. So does code moving between frameworks with many AI agents. It spreads from the largest cloud companies to ordinary company cloud teams.
- 2028-2029, chip and software design with measured uncertainty: Surrogates that report how unsure they are get paired with exact sign-off simulators. This shortens the time to build custom chips.
- 2029-2030, power and cooling linked to weather: Weather models with 5 km (Planning estimate) detail, updated every hour, plan cooling plants and grid demand response together. That demand response is on the scale of gigawatts.
- 2030-2031, limited live revision: Ongoing changes to Level-2 policy rules enter production. Hardware watchdogs that act in under 2 seconds (Planning estimate) guard them.

Speaker notes: Over the next five years, use will move from Recombine work, where AI helps people, toward checked Reimagine pipelines. The speed of checking sets the pace, not the speed of generating designs.

---

## Slide 15: Business openings and where the value lands (2027-2031)

Tag: `[3-5 Year Outlook]`. Everything on this slide is a forecast.

Four areas of high value:

1. Checked code migration for companies: Ready-to-use playbooks that read code without running it, and checks that run before code is submitted. They turn cloud bills into measured core savings. They aim for >90% (Planning estimate) review precision.
2. Chip checking platforms with several levels of detail: Software that links fast surrogates to exact, clock-by-clock simulators and physical sign-off tools. The goal is zero broken designs getting through.
3. Cooling software that is aware of the power grid: It sizes cooling for each site over 15 (Planning estimate) years. It also moves work in real time to ease grid load. The expected saving is 15%-20% (Planning estimate) of cooling build cost.
4. Separate watchdog and fallback systems: Fixed runtime guards and formal checking gates. They let companies adopt self-tuning systems without undue risk.

Speaker notes: Lasting business value lands in the checking, coordination and safety layers. Generating candidate code is getting cheap. Proving that code is safe under live load is what companies will pay for.

---

## Slide 16: Five tests that could prove an AI system unsafe, before you deploy it

Closing checklist. This is a draft awaiting human review.

1. Random cheat test (Lab 03): Reject any checker that lets even one shortcut pass on fresh held-out inputs.
2. Stage 2 sign-off audit (Lab 02): Measure how often the surrogate wrongly approves a design. Require the exact check before anything ships.
3. Traffic burst test (Lab 04): Send extreme bursts of traffic. Confirm zero delay breaches for the slowest requests while the classical safety rule is on.
4. Review precision gate (Lab 05): Stop automatic code changes if the share that people accept and merge drops below 90% (Assumed).
5. 2-second fallback drill (Lab 08): Force a runtime rule to fail. Confirm the system recovers on its own, within 2 seconds (Assumed), with zero dropped requests.

Links: `whitepaper.html` · `index.html` · `learn.html`

Footer: `review_status: "draft_awaiting_meaning_review"` · `claims_allowed: false`

Speaker notes: Before you trust any rule tuned by AI in production, run these five tests. Each one could show that the rule is unsafe. The companion paper sections, practice drills and local lab programs are linked on the site.
