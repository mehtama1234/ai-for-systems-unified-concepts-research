# Why does keeping and testing many small code changes beat asking an AI for one perfect rule? — Clean Companion Writeup

> **Domain:** `ai-for-systems-unified-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does keeping a pool of tested rules and mutating the winners beat asking an AI to write one scheduling rule from scratch?

A single guess picks one common rule and misses hidden edge cases. Keeping a pool of working rules lets each test show which small change lowers cost or waiting time. Separate groups let each branch try a different idea before sharing winners. This fails when the test score rewards a shortcut instead of real work.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing single-shot LLM code generation with an island-based evolutionary archive (ADRS) that scores executable programs against a real system or simulator and feeds runtime diagnostics back into the next mutation.
2. **Why it helps:** Each generation conditions new code edits on verified parent programs and concrete failure traces rather than sampling blindly from the model's static prior, while isolated islands preserve distinct algorithmic branches so search does not collapse onto one greedy local trap.
3. **Why that matters:** Computer systems have objective, runnable tests for latency and cost, yet automated search will still exploit any gap between the test score and true production goals unless the human designer builds faithful workloads and constraints.
4. **Simple picture:** Several small cooking teams test variations of a recipe on real tasters, keep the top dishes in separate notebooks, and occasionally trade their best tricks instead of relying on one chef's first guess.
5. **What would disprove it:** Run a single-shot prompt and an island-based evolutionary archive with the same total LLM token budget on randomized MoE load-balancing skews and multi-region spot-preemption traces; if single-shot prompting matches or beats the archive on worst-case load and dollar cost, iterative evolution is unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A delivery dispatcher splits ten drivers into three regional groups, tries small route tweaks each week, measures actual late deliveries, and shares the winning route rule across groups.
- **Where it breaks:** Human drivers notice unwritten street hazards and refuse unsafe shortcuts, whereas automated code search will ruthlessly exploit any missing constraint in a software simulator.

## 4. Active-Recall Transfer Check
- **Scenario:** A hospital uses an automated search loop to evolve nurse shift-scheduling rules, scoring each rule only on average payroll cost over a calm summer month.
- **Question:** *What happens when the top-scoring rule is deployed during a winter flu surge, and what guard was missing?*
- **Strong answer:** Predicts severe understaffing during winter surges because the search optimized a narrow summer-cost proxy, and names diverse surge workloads plus hard minimum-coverage constraints as the missing guard.
- **Common misconception:** Assumes running more search generations on the same summer dataset will automatically make the schedule safe for winter surges.
