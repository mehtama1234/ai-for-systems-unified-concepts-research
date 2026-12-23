# Why does a smart automated tuner break sudden traffic spikes unless old safety rules wrap it?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** unwritten, spike, guard, clamp, margin

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does an AI systems tuner violate hidden delay limits during sudden traffic bursts unless classical safety guards clamp its choices?

Live systems depend on unwritten safety limits that never appear in public training data. During calm traffic, an AI tuner trims the safety margin to push speed higher, then crashes when a sudden spike hits. Wrapping AI choices inside a classical guard lets the guard clamp unsafe moves before they run. If engineers forget to encode a limit in the guard, that limit stays exposed.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Wrapping AI-proposed configuration and batching adjustments inside deterministic classical safety wrappers (rate limiters, admission guards, and formal checkers) rather than letting an end-to-end AI control live parameters directly.
2. **Why it helps:** Deterministic guards project every AI proposal back inside hard latency, queue-depth, and capacity bounds before execution, preventing unwritten site limits from being breached during traffic bursts while preserving AI throughput gains during calm intervals.
3. **Why that matters:** Generative models lack operational constraints absent from their training corpus, so explicit runtime invariants are required to supply that missing boundary information before unsafe actions execute.
4. **Simple picture:** A race car driver can steer aggressively through open corners while an electronic rev-limiter and traction guard physically cap engine speed before the motor blows.
5. **What would disprove it:** Compare a pure end-to-end AI tuner against a hybrid AI-plus-classical-guard tuner across calm and bursty traffic regimes; if the pure AI tuner trained without explicit safety limits incurs zero tail-latency or capacity violations across all bursts while matching hybrid throughput, classical wrappers are unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A smart home thermostat learns your daily schedule to save power, while a mechanical high-limit switch physically cuts off the furnace if pipe temperature ever nears a dangerous ceiling.
- **Where the analogy breaks:** A furnace has one simple physical temperature cutoff, whereas a distributed computer system or chip has dozens of coupled limits across latency, memory, power, and lock contention.
- **Boundary / counterexample:** Classical guards protect only the invariants that engineers explicitly formalize and enforce; undocumented failure modes left outside the guard remain vulnerable to out-of-distribution AI actions.
- **Transfer puzzle:** A power-grid operator replaces classical breaker-relay limits with a pure AI voltage-routing controller trained on five years of normal summer demand. *What happens during a rare winter ice-storm load surge, and how should the AI controller be integrated instead?*
  - *Strong answer:* Predicts cascading line-limit violations during the unseen ice-storm surge due to missing tacit boundary information, and proposes wrapping AI routing proposals inside deterministic classical relay and thermal-limit guards.
  - *Common misconception:* Assumes pure AI will generalize smoothly to rare grid emergencies if given a larger neural network trained on normal summer logs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Tacit Knowledge Problem** (unwritten systems intuition and site-specific failure cliffs absent from training data), **Hybrid AI + Classical Tools** (pairing an AI proposer with a deterministic classical guard that clamps unsafe choices), **Safe-Set Projection** (pulling an out-of-bounds AI choice back to the nearest verified safe setting before execution), **Tail-Latency SLO Bound** (hard upper limit on worst-case waiting time during a traffic spike)
- **Source:** `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md` (SHA-256: `86aa5a4ea8ece4d7…`)
- **What proof does not establish:** Does not prove that classical guards can prevent failures from undocumented constraints that engineers themselves failed to include in the guard.
