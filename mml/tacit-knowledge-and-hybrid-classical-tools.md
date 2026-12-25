# Why does a smart automated tuner break during sudden traffic bursts unless older safety rules surround it?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** unwritten, burst, guard, cap, margin

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does an AI tuner for computer systems break hidden delay limits during sudden traffic bursts? Why does this stop only when older, fixed safety rules cap its choices?

Live computer systems depend on unwritten safety limits. These limits never appear in the public data a tuning program learns from. During calm traffic, the program trims the spare margin to push speed higher. Then a sudden burst arrives and the system breaks. A fixed guard checks each choice the program makes. It can cap unsafe moves before they run. If engineers forget to write a limit into the guard, that limit stays unprotected.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Teams put fixed classical safety rules around AI-proposed changes to settings and batching. Batching means grouping requests to handle them together. Classical rules here include rate limiters, admission guards, and formal checkers. A rate limiter caps how many requests enter per second. An admission guard turns away work when the system is too full. A formal checker proves that a setting obeys written rules. The AI no longer controls live settings directly from end to end.
2. **Why it helps:** The fixed guards move every AI proposal back inside hard limits before it runs. The limits cover response time, queue depth, and capacity. So unwritten site limits are not broken during traffic bursts. During calm periods, the AI's extra throughput stays in place. Throughput means work done per second.
3. **Why that matters:** AI models do not know operating limits that are missing from their training data. Explicit runtime rules supply that missing information. They do it before any unsafe action runs.
4. **Simple picture:** An AI service team uses a learned tuner to set batch size on its model servers. Bigger batches handle more requests per second but make each request wait longer. On a calm day, the tuner picks large batches and throughput rises. An admission guard sits between the tuner and the servers. It knows the response-time limit the team promised. During a burst, it rejects any batch size that would break that limit. It sets the largest safe size instead and logs the change.
5. **What would disprove it:** Compare a pure end-to-end AI tuner with a hybrid tuner that adds a classical guard. Run both through calm traffic and through bursts. Train the pure tuner without any explicit safety limits. If it has zero tail-latency or capacity violations across all bursts, and matches the hybrid's throughput, classical guards are not needed. Tail latency means the slowest response times.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A storage team runs a learned controller that picks how many background copy jobs run at once. More jobs finish copies sooner but slow down user reads. Engineers know from past incidents that disks stall past a certain queue depth. That rule is written nowhere in the controller's training data. They add a fixed limit on queue depth in front of the controller. When the controller asks for more jobs than the limit allows, the limit holds the job count down. The team reviews a log of every capped request.
- **Where the analogy breaks:** This example shows one limit on one setting. Large computer systems have many limits that affect each other. These include response time, memory, power, and contention for locks. The example also assumes engineers already know the limit. A limit no one has written down stays unguarded.
- **Boundary / counterexample:** Classical guards protect only the limits that engineers write down and enforce. Failure modes left out of the guard stay exposed to unusual AI actions.
- **Transfer puzzle:** An online store removes its fixed admission limits from the checkout service. It replaces them with a pure AI controller trained only on normal weekday traffic. *What happens during a rare holiday sales burst, and how should the AI controller be set up instead?*
  - *Strong answer:* Predicts response-time and capacity limits breaking in a chain during the unseen burst, because the controller lacked the unwritten limits. Proposes keeping the AI's proposals inside fixed classical admission and capacity guards.
  - *Common misconception:* Thinks a pure AI will handle rare emergencies smoothly if it is a larger model trained on more normal-day logs.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Tacit Knowledge Problem** (unwritten know-how about systems, and site-specific failure points, that are missing from training data), **Hybrid AI + Classical Tools** (pairing an AI proposer with a fixed classical guard that caps unsafe choices), **Safe-Set Projection** (moving an out-of-bounds AI choice back to the nearest setting known to be safe, before it runs), **Tail-Latency SLO Bound** (a hard upper limit on the slowest response times during a burst; SLO stands for service-level objective, a target the team sets)
- **Source:** `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md` (SHA-256: `670a5245d8abc931…`)
- **What proof does not establish:** The source does not show that classical guards can stop failures from limits that engineers left out of the guard.
