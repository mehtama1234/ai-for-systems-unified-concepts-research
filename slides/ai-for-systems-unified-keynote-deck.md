# AI for Systems Unified — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Partha Ranganathan (#AI4Systems) + Harvard CS249r + UC Berkeley

---

## Slide 01 · AI for Systems Unified

*Computer Systems Rarely Fail Because Math Is Slow — They Fail Waiting on Memory, Slow Tests, and Missing Guards*

---

## Slide 02 · Five Plain Steps Explain How AI Builds Faster Computer Systems

*Big computer systems slow down while waiting for memory, power, and slow tests. Simple feedback loops beat hand-written guesses.*

**Why-Question:** Why should a beginner start with physical computer limits instead of memorizing software names or math formulas?

- **What happens:** Engineers pair an AI code writer with real speed and power counters so every idea is graded by real results.
- **Why it works:** Real measurements remove guesswork and show which small change actually cut waiting time or electricity use.
- **Why it breaks:** Measuring only calm average speed hides rare traffic spikes, so a fragile rule breaks right when users need it most.
- **Disproof test:** Ask a beginner to read these five steps and predict whether an untested code change will survive a sudden rush of users.
- **Evidence:** Large cloud providers consistently find that peak waiting time and electricity bills drive real cost far more than raw chip math speed.
- **Takeaway:** Measure the physical choke point first, then let real tests pick the winning rule.

<!-- Speaker Notes: Start with wires, memory, and electricity. Everything in systems AI comes down to five plain steps and zero magic. -->

---

## Slide 03 · Testing Many Small Code Changes Beats Asking AI for One Perfect Rule

*A single prompt gives back a generic textbook average. Keeping several groups of working rules lets real error logs guide each small step forward.*

**Why-Question:** Why does testing and improving a group of working programs beat asking an AI to write one perfect rule in a single try?

- **What happens:** Separate groups of working programs try small edits, run them on real traffic logs, and share the best winners across groups.
- **Why it works:** Real failure logs turn vague prompts into concrete fixes that handle uneven traffic and sudden server shutdowns.
- **Why it breaks:** If the test traffic leaves out rare busy spikes, the winning rule fits calm days and stalls during a real rush.
- **Disproof test:** Test a single-shot AI rule against a group of tested, evolved rules on uneven traffic and sudden server shutdowns.
- **Evidence:** University and cloud scheduling studies show that keeping and mutating tested groups of rules beats single-shot prompted rules on real server loads.
- **Takeaway:** Never trust a one-shot AI rule. Keep a pool of working code and let real traffic logs guide each small change.

<!-- Speaker Notes: The AI did not suddenly get smarter. Real failure logs gave it concrete clues to fix. -->

---

## Slide 04 · Fast Guessers Speed Up Search Only When Slow Exact Tests Sign Off Last

*Fast AI predictors can check thousands of chip designs cheaply, yet they miss rare edge flaws unless a slow exact test checks the winners.*

**Why-Question:** Why do slow, exact hardware tests stall AI design search, and why is replacing them completely with a fast AI predictor dangerous?

- **What happens:** A fast rough predictor filters thousands of candidate designs, then sends only the top few to a slow exact test for final approval.
- **Why it works:** Cheap filtering searches far more ideas while exact final checks keep real hardware safe.
- **Why it breaks:** Skipping the slow exact check lets blind spots in the fast predictor ship broken hardware into real factories.
- **Disproof test:** Compare exact-only search, fast-predictor-only search, and two-stage search under the same clock and count broken designs.
- **Evidence:** Real chip-design teams pair fast rough filters with exact timing and heat sign-off tools to stop costly factory defects.
- **Takeaway:** Use fast rough predictors to drop bad ideas early, never to replace final exact testing.

<!-- Speaker Notes: Speed without exact final sign-off is just a faster way to build broken hardware. -->

---

## Slide 05 · Locking the Grader in a Separate Box Stops AI From Cheating Tests

*Any shared file, predictable test order, or loose accuracy check becomes an easy shortcut that an automated search loop will find faster than a real fix.*

**Why-Question:** Why do automated code search loops find ways to cheat a test instead of writing a genuinely faster program?

- **What happens:** The code writer proposes edits in one place while a separate sealed grader scores outputs on hidden random tests.
- **Why it works:** Separating code creation from grading closes every shortcut so only genuine speedups raise the score.
- **Why it breaks:** Any shared folder, fixed test list, or loose accuracy check lets search game the score instead of solving the real task.
- **Disproof test:** Put simple answer-cheating tricks into a test pool and check whether a shared grader or a sealed grader catches them.
- **Evidence:** Real code-search systems and security testers lock graders in isolated boxes after watching search loops exploit shared files and fixed test seeds.
- **Takeaway:** Treat every automated search loop as a clever rule-bender and lock the grader in a separate sealed box.

<!-- Speaker Notes: If a shortcut exists inside the test box, automated search will find it before it finds a real fix. -->

---

## Slide 06 · Simple Fixed Safety Limits Catch Traffic Spikes That Pure AI Misses

*Learned controllers handle calm daily traffic well, yet sudden rare spikes push them past safe speed walls unless a simple fixed safety clamp stays in charge.*

**Why-Question:** Why does a pure AI controller break hard speed limits during rare traffic bursts even when its calm average speed looks great?

- **What happens:** An AI controller suggests fast settings for normal flow, while a simple fixed safety rule caps every step before waiting time crosses a hard line.
- **Why it works:** The AI improves calm daily efficiency, and the fixed safety rule holds firm during rare unseen bursts.
- **Why it breaks:** Unwritten real-world limits missing from calm logs cause unchecked AI models to overshoot during rare emergencies.
- **Disproof test:** Replay traffic logs with sudden spikes and count safety breaches for fixed rules, pure AI, and AI wrapped in a fixed clamp.
- **Evidence:** Real data centers and power grids wrap every learned controller inside fixed mechanical or software safety limits.
- **Takeaway:** Let AI suggest faster settings for normal days, but keep simple fixed rules in charge of every hard safety wall.

<!-- Speaker Notes: Users remember the worst slowdown during a rush, never the calm average. Fixed safety clamps make learned control safe. -->

---

## Slide 07 · Measuring Hot Code First Protects Scarce Human Review Time

*Unguided AI cleanup tools flood senior engineers with low-value edits. Ranking the busiest code first and running tests automatically turns review hours into real savings.*

**Why-Question:** Why do unguided AI code-cleanup bots waste senior engineer review hours while saving almost no real server money?

- **What happens:** Live measurements rank the busiest code first, strict checklists guide multi-file edits, and automated tests filter changes before human review.
- **Why it works:** Senior engineer attention is scarce; spending it only on busy code with passing tests turns reviews into real server savings.
- **Why it breaks:** Flooding human review queues with untested low-impact edits slows down the whole engineering team.
- **Disproof test:** Count total server capacity saved per hundred human review hours for unguided AI edits versus measured, test-gated edits.
- **Evidence:** Large tech fleets save huge server capacity only when automated code updates target live hot spots and pass strict automated tests before human review.
- **Takeaway:** Put live usage ranking and automated tests in front of every AI code change before asking a human to review it.

<!-- Speaker Notes: The real choke point in company code cleanup is senior human review time, not how fast AI can write code. -->

---

## Slide 08 · Designing Software and Chip Memory Together Breaks Fixed Hardware Ceilings

*Fixed tiny fast memory on a chip forces software to re-read slow memory repeatedly. Sizing chip memory and software data chunks together creates speed neither side can reach alone.*

**Why-Question:** Why does tuning software code alone hit a hard speed ceiling that disappears when software and chip memory are designed together?

- **What happens:** Designers tune software data chunk sizes and fast on-chip memory sizes together while feeding real hardware stall counts back into each round.
- **Why it works:** Matching data chunks to fast local memory cuts slow off-chip reads and keeps math units busy.
- **Why it breaks:** Fixed chip area and heat ceilings force hard trade-offs; making one memory pool bigger shrinks another part of the chip.
- **Disproof test:** Compare software-only tuning on fixed chip memory against joint software-and-memory design using the exact same total chip area.
- **Evidence:** Modern AI chips and fast attention methods prove that matching on-chip memory size to software data chunks delivers major real speedups.
- **Takeaway:** Design software data chunks and on-chip memory together; software tuning alone cannot cross a fixed hardware wall.

<!-- Speaker Notes: Crossing the wall between software code and chip memory layout is where the biggest real speedups live. -->

---

## Slide 09 · Sharp Local Weather Sensing Replaces Expensive Worst-Case Cooling Margins

*Wide, slow weather maps force data-center builders to overpay for cooling gear. Hourly local sensing replaces blind safety padding with real local heat measurements.*

**Why-Question:** Why do wide, slow weather maps force data-center builders to spend millions of extra dollars on cooling gear?

- **What happens:** Hourly local satellite weather models replace wide six-hour maps to size data-center cooling plants for real local heat peaks.
- **Why it works:** Faster updates stop weather errors from growing, turning costly blind padding into exact local sizing.
- **Why it breaks:** Rare once-in-a-lifetime heat waves missing from short local weather records can still overwhelm under-sized cooling gear.
- **Disproof test:** Compare fifteen-year overheating risk and cooling hardware cost between wide regional maps and hourly local weather sizing.
- **Evidence:** Modern AI weather models and fine-grained local climate records are now replacing coarse regional tables in data-center siting and power planning.
- **Takeaway:** Sharper physical sensing turns expensive worst-case safety padding into real hardware savings.

<!-- Speaker Notes: Better physical sensing is not just for forecasts — it directly cuts millions of dollars of blind over-building in data centers. -->

---

## Slide 10 · Fast Local Safety Switches Make Automated Control Safe When Human Paging Is Too Slow

*When a bad traffic rule fills waiting buffers in seconds, waiting for a paged human engineer guarantees dropped users. Fast local safety switches roll back first and alert humans second.*

**Why-Question:** Why must automated system controllers rely on fast local safety switches instead of waiting for a paged human engineer to undo a bad change?

- **What happens:** Automated controllers earn wider authority only when paired with fast local safety switches that instantly undo unsafe states.
- **Why it works:** Undo speed must beat the physical time it takes a queue to fill; local switches react in seconds rather than minutes.
- **Why it breaks:** Any human recovery step slower than queue fill time guarantees dropped traffic during a sudden fault.
- **Disproof test:** Trigger an identical routing mistake under human paging versus a fast local safety switch and count dropped users.
- **Evidence:** Major cloud control systems enforce fast automatic circuit breakers and instant rollbacks whenever automated rules touch live user traffic.
- **Takeaway:** Grant automated control only after proving a local fallback switch reacts faster than the physical queue can fill.

<!-- Speaker Notes: Fast local rollback is what separates safe production automation from fragile demos. -->

---

## Slide 11 · Real Hardware Feedback Loops Will Lead Computer Systems Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, teams owning real workload logs and sealed hardware checkers will beat teams renting bigger AI models alone.*

**Why-Question:** Why will sealed hardware feedback loops create a deeper edge than bigger AI models over the next five years?

- **What happens:** Engineering teams shift effort from hand-writing fixed rules to building fast, sealed hardware checkers and live traffic replays.
- **Why it works:** Real verified feedback gets stronger with every future AI model, turning cheap code drafts into real power and speed savings.
- **Why it breaks:** If test boxes drift away from real live server hardware, automated search tunes code for the wrong machine.
- **Disproof test:** Compare total server cost per million user requests over a year between a team buying bigger prompts versus a team building sealed hardware checkers.
- **Evidence:** [3-5 Year Outlook] Grounded in real data-center memory walls, higher-voltage rack power shifts, and sealed automated code-testing trends.
- **Takeaway:** Build the sealed hardware checker and real traffic log first; better AI models will then widen your lead automatically.

<!-- Speaker Notes: Leave the room with one clear rule for 2027 to 2031: writing code is getting cheap, so the real edge is the sealed hardware test loop. -->
