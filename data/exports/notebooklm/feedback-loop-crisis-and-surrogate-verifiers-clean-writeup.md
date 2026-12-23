# Why does a fast AI helper still crawl when every idea needs an hour-long test? — Clean Companion Writeup

> **Domain:** `ai-for-systems-unified-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does speeding up an AI design generator barely help when each hardware test takes an hour, and how does a two-step filter fix the wait?

When an AI writes a design in seconds but the full check takes an hour, the wait sets the pace. A fast first screen drops weak ideas in seconds so only designs that pass reach the slow check. Keeping the final check mandatory stops any screen mistake from shipping. If the fast screen guesses poorly, good ideas fail to pass early.

## 2. 5-Rung Why-Ladder
1. **What changed:** Inserting a fast Stage-1 approximate pre-screener ahead of the slow Stage-2 exact hardware simulator or sign-off toolchain instead of running full sign-off on every generated candidate.
2. **Why it helps:** Rejecting the bottom 90 to 95 percent of candidates in seconds shrinks the fraction of ideas that consume hour-long exact runs, multiplying the number of candidates evaluated per wall-clock hour while keeping exact final sign-off intact.
3. **Why that matters:** Physical simulation and chip timing sign-off impose a hard waiting floor that stalls iterative search unless cheap early filtering removes obvious losers before they enter the slow queue.
4. **Simple picture:** An airport baggage line uses a fast X-ray scan to clear or reject most bags in seconds so the slow manual inspection table only opens the few flagged suitcases.
5. **What would disprove it:** Replace the calibrated pre-screener with a random filter that has zero rank correlation with the exact simulator; if the random filter still finds as many true passing designs per hour as the calibrated two-stage pipeline, then pre-screening accuracy does not drive the speedup.

## 3. Analogy & Where It Breaks
- **Familiar example:** A bakery tests fifty new dough mixes by checking weight and rise in two minutes before baking only the top three loaves in a one-hour stone oven.
- **Where it breaks:** In a bakery, physical ingredients behave consistently across batches, whereas an AI generator can evolve weird chip designs outside the fast screener's training range and make its estimates drift.

## 4. Active-Recall Transfer Check
- **Scenario:** A drug-discovery lab replaces a two-week wet-lab toxicity assay with a one-second predictive filter and stops running the wet-lab assay before clinical packaging.
- **Question:** *What failure mode appears even if the fast filter is 95% accurate, and how should the two stages be wired?*
- **Strong answer:** Predicts toxic compounds escaping into packaging via the 5% false-accept tail, and explains that the fast filter must only pre-screen candidates ahead of a mandatory wet-lab sign-off.
- **Common misconception:** Believes that making the fast filter 10x faster or generating more candidates fixes the safety risk of skipping the exact test.
