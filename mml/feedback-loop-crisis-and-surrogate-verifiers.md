# Why does a fast AI helper still move slowly when every idea needs an hour-long test?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wait, screen, check, pass, mistake

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does speeding up an AI design writer barely help when each hardware test takes an hour? How does a two-step filter cut the wait?

A computer program can write a design in seconds. The full check can take an hour. So the wait for the check sets the pace. A fast first screen drops weak ideas in seconds. Only designs that pass it reach the slow check. Keeping the final check required stops any screen mistake from shipping. If the fast screen guesses poorly, good ideas fail to pass early.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Teams added a fast first step before the slow exact check. Before, every generated candidate went through the full check. Step one is a quick, approximate pre-screen. Step two is the slow exact hardware simulator or the sign-off toolchain. Sign-off is the final set of checks a chip design must pass before it is built.
2. **Why it helps:** The pre-screen rejects the bottom 90 to 95 percent (Assumed) of candidates in seconds. So far fewer ideas use up hour-long exact runs. Many more candidates get evaluated per hour of real time. The exact final sign-off still runs on every design that moves forward.
3. **Why that matters:** Physical simulation and chip timing sign-off take a fixed minimum time. That wait stalls any search that repeats many rounds. Cheap early filtering removes obvious losers before they join the slow line.
4. **Simple picture:** A chip design team uses an AI tool that proposes circuit changes in seconds. Each change must pass a timing sign-off run that takes about an hour. The team adds a fast model, trained on past sign-off results, that predicts each change's timing in seconds. Changes with poor predicted timing are dropped. Only the top few go to the real sign-off run. Each new sign-off result is added back to train the fast model.
5. **What would disprove it:** Replace the trained pre-screen with a random filter. The random filter's ranking has no link to the exact simulator's ranking. Count true passing designs found per hour by each setup. If the random filter finds as many as the trained two-step setup, then the pre-screen's accuracy does not cause the speedup.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A processor research team tests new cache designs. A cycle-accurate simulator, which replays the processor one clock tick at a time, takes hours per design. The team first runs a short, simplified simulation that takes seconds. It ranks all candidate designs by this quick result. Only the top-ranked designs get the full simulator run. The team compares quick and full results to see where the quick ranking was wrong.
- **Where the analogy breaks:** This example assumes the quick model stays accurate. An AI generator can produce unusual designs outside the range the quick model learned from. Then the quick model's estimates drift away from the truth. The example also does not show how often the quick model must be retrained.
- **Boundary / counterexample:** The fast screen may be used in place of exact sign-off, not before it. Then wrong passes go straight into production hardware or software. The screen may also face designs unlike its training data. Then it misses many good designs.
- **Transfer puzzle:** A chip team replaces its two-week full power-and-heat sign-off with a one-second prediction model. It stops running the full sign-off before sending designs to the factory. *What failure appears even if the fast model is 95% (Assumed) accurate, and how should the two steps be connected?*
  - *Strong answer:* Predicts that some overheating designs reach the factory through the 5% (Assumed) of cases the model gets wrong. Explains that the fast model must only pre-screen designs ahead of a required full sign-off.
  - *Common misconception:* Believes that making the fast model 10x (Assumed) faster, or generating more candidates, fixes the risk of skipping the exact test.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Feedback Loop Crisis** (the gap where fast AI idea writing stalls behind slow simulators, compilers, and chip sign-off), **Surrogate Model** (a fast approximate screen trained to predict the slow exact check's result in seconds), **Multi-Fidelity Verification** (a two-step process that combines a cheap early screen with a required slow exact check), **False-Accept Escape** (a broken design that reaches real use because the exact check was skipped)
- **Source:** `research/deep-surveys/feedback-loop-crisis-and-surrogate-verifiers.md` (SHA-256: `265a8553cbddc636…`)
- **What proof does not establish:** The source does not show that a fast pre-screen can confirm physical correctness on its own. It does not show that the pre-screen stays accurate without regular retraining on exact results.
