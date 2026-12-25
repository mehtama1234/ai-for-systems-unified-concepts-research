# Why does keeping and testing many small code changes beat asking an AI for one perfect rule?

> Why does keeping a collection of tested rules, and editing the best ones, beat asking an AI to write one scheduling rule from scratch?

## The Core Answer

A single guess from a computer program picks a common rule. That rule can miss rare cases that matter. A saved collection of working rules lets each test show which small change lowers cost or waiting time. Separate groups each try a different idea before they share their best rules. This fails when the test score rewards a trick instead of real work.

## Five Steps Down to the Root Limit (Incentive Or Proxy Gap)
1. **What changed:** Researchers stopped asking a large language model (LLM) for code in one try. An LLM is the kind of AI that writes text and code. The new method is called AI-Driven Research for Systems (ADRS). ADRS keeps an archive, a saved collection of working programs. The archive is split into islands, separate groups that change on their own. Each program runs on a real system or on a simulator, a program that imitates the system. Each run gives a score. Error messages and timing details from each run go into the next code edit.
2. **Why it helps:** Each new edit starts from a program that already passed the test. The model also sees the exact failures from earlier runs. Without this, the model writes only from what it learned in training. Separate islands keep different kinds of solutions alive. So the search does not settle on one early idea that only looks good at first.
3. **Why that matters:** Computer systems have tests that run and return numbers for delay and cost. An automated search will still use any gap between the test score and the real goal. Only the human designer can close that gap. The designer does this by building realistic test workloads and strict rules.
4. **Concrete picture:** A cloud team runs batch jobs on spot machines. Spot machines are cheap computers that the cloud provider can take back at short notice. A program decides which region runs each job. The team lets ADRS edit that program. Each edited version runs on recorded traces of past machine take-backs. The team sees each version's dollar cost and whether jobs met their deadlines. ADRS keeps the lowest-cost versions in separate island groups.
5. **What would disprove it:** Give a one-try prompt and an island archive the same total LLM token budget. A token is a small piece of text the model reads or writes. Test both on mixture-of-experts (MoE) load-balancing cases with random uneven demand. An MoE model splits its work across many expert parts placed on different chips. Also test both on recorded multi-region spot take-back traces. If the one-try prompt matches or beats the archive on worst-case load and dollar cost, step-by-step evolution is not needed.

## Where This Applies — and Where It Stops
- **Familiar situation:** An AI serving team runs an MoE model on many graphics processing units (GPUs), chips that do many calculations at once. A rule decides how many GPU slots each expert part gets. Demand is uneven, so some GPUs get overloaded. All GPUs must finish before the next step starts, so the busiest GPU sets the pace. The team lets an automated loop edit this rule. Each edit runs on recorded request traffic. The loop records the load on the busiest GPU. It keeps the edits that lower that load.
- **Where this stops matching:** This example uses recorded traffic only. It does not show sudden bursts that are missing from the recording. It does not show the human work needed to build a faithful test. It also does not show whether the kept rule stays best when demand takes a new shape.
- **Boundary / counterexample:** Rules found this way may fail in real use. This happens if the test workload leaves out rare traffic bursts. It also happens if it leaves out waves of machine take-backs. It also happens if it leaves out the delay of moving a job's saved state. These rare events often set the real worst-case cost.
- **Transfer check:** A database team uses an automated search loop to evolve its caching rule. A cache keeps copies of often-used data in fast memory. The loop scores each rule only on average response time over one quiet week of recorded queries. *What happens when the top-scoring rule runs during a busy sales week, and what guard was missing?*
  - *Strong answer:* Predicts slow responses or overload in the busy week. Explains that the search tuned the rule to a narrow quiet-week score. Names the missing guard: varied busy-week test traffic plus hard limits on worst-case response time.
  - *Common misconception:* Thinks more search rounds on the same quiet week will make the rule safe for busy weeks.

## Technical Terms & Sources
- **Technical terms:** **AI-Driven Research for Systems (ADRS)** (a repeated loop that writes, tests, and improves runnable system rules using a measured score), **Island-Based Evolutionary Archive** (separate saved collections of working rules that change on their own before sharing their best rules), **Hamilton's Apportionment (Largest Remainder Method)** (splitting whole machine slots by each part's share of traffic, then giving leftover slots to the largest leftover fractions), **Multi-Region Spot Scheduling** (moving jobs on cheap machines that can be taken back between regions, weighing low prices against move delays and spare time before the deadline)
- **Source:** `research/deep-surveys/adrs-evolutionary-algorithm-discovery.md` (SHA-256: `9ff546336b7a69e7…`)
- **Scope limits:** The source does not show that an evolved rule stays best on new workloads outside the test set. The source does not remove the engineering work needed to build faithful tests.

*Draft under human review.*
