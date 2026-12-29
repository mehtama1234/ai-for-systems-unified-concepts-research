# ai-for-systems-unified-concepts-research — Why does a smart automated tuner break during sudden traffic bursts unless older safety rules surround it?

# The Tacit Knowledge Problem and Hybrid AI + Classical Tools

## Sources this survey pins

- Arya Tschand, Chenyu Wang, Zishen Wan, ..., Vijay Janapa Reddi (Harvard), *GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon*, `arXiv:2602.15241` (Feb 2026).
- Partha Ranganathan (Google), *Intelligent Infrastructure for the Intelligence Era*, OCP Global Summit 2026 Keynote (Oct 2026) and `#AI4Systems` Day 23 commentary (`raw-material/uploaded/Screenshot_20261223_115501_LinkedIn.jpg`).
- Audrey Cheng, Shu Liu, Melissa Pan, et al. (UC Berkeley), *Let the Barbarians In: How AI Can Accelerate Systems Performance Research*, `arXiv:2512.14806` (Dec 2025).

> **Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
> This is a draft. No person has reviewed it yet.

**Why does an all-in-one AI tuner that improves calm-load throughput violate latency limits 46 times during request bursts, and how does wrapping AI proposals in classical safety guards eliminate those breaks?**

## 1. The core problem: system know-how that nobody wrote down

Computer systems in real use must obey hard limits. These limits rarely appear clearly in public code or in the text that AI models learn from. Examples:

- **Thermal throttling limits.** A chip slows itself down when it gets too hot. The exact point where that starts is often not written down.
- **Tail-latency targets under bursts of requests.** Latency is the wait for a reply. Tail latency is the wait for the slowest replies. A **service-level objective** (SLO) is a target such as "the slowest replies must still arrive within a set time".
- **Lock-contention cliffs.** A lock lets only one task use a piece of data at a time. When too many tasks wait on one lock, speed can collapse suddenly.
- **Power-delivery limits**, meaning how much electric power a rack or chip can safely draw.
- **Hardware errata**, the known faults in a chip that its maker lists after release.

In `arXiv:2602.15241`, Tschand et al. find this obstacle again and again across software, chip layout and chip circuits. They call it the **tacit knowledge problem**. Tacit knowledge is know-how that people use but have not written down. Partha Ranganathan also points to it in his `#AI4Systems` Day 23 commentary (`Screenshot_20261223_115501_LinkedIn.jpg`).

This know-how may be unwritten. It may apply only to one site. It may live inside engineering habits that are decades old. A **generative model** is a program that writes new things, such as code or settings. Suppose such a model learns only from public data and acts directly, with nothing checking it. That is called an **all-in-one** model. It lacks the information it needs to stay inside these hidden limits.

### The formal setup

Some symbols make this exact.

- $\mathcal{K}_{\text{public}}$ is the information found in the training data.
- $\mathcal{K}_{\text{tacit}}$ is the unwritten rules that govern a live system.
- $\mathcal{A}$ is the full set of actions the system could take, such as every possible setting.
- $\mathcal{S}_{\text{safe}}$ is the true set of safe actions, set by both the public and the tacit rules. It sits inside $\mathcal{A}$, written $\mathcal{S}_{\text{safe}} \subset \mathcal{A}$.

An all-in-one AI policy $\pi_{\text{AI}}$ learned only from $\mathcal{K}_{\text{public}}$. A **policy** is the rule that picks an action from the current situation. This policy searches over the whole, larger set $\mathcal{A}$, with no safety limits.

At each time step $t$ it sees the situation $x_t$ and picks an action $a_t = \pi_{\text{AI}}(x_t)$. When request load bursts or the workload shifts away from what it learned, those actions can leave $\mathcal{S}_{\text{safe}}$.

## 2. How queues behave when requests arrive in bursts

Take a group of servers, or a program that hands out requests to them. It tunes a setting $u_t$ at each time step. The setting might control how many requests get let in, or how many get grouped into one batch.

Requests arrive at a rate $\lambda_t$ that changes over time. The servers can handle requests at a fixed rate $\mu$.

### The queueing formula

**M/M/1** names the simplest standard model of a queue. Requests arrive at random times. Each takes a random time to serve. There is one server. In this model, once things settle, the average wait grows in proportion to $1 / (\mu - \lambda)$.

In words: the average wait depends on the spare capacity, the service rate minus the arrival rate. As spare capacity shrinks toward zero, the wait shoots up.

**Utilization** is how busy the servers are, written $\rho_t = \lambda_t / \mu$. It is the arrival rate divided by the service rate. The wait climbs steeply as utilization nears 1.

### What goes wrong for an all-in-one AI tuner

Under normal request loads, utilization is about $\rho_t \approx 0.65$ (Assumed). An all-in-one AI tuner may raise the batch size hard, or cut the spare capacity, to push up average throughput. **Throughput** is the number of requests finished per second. In calm periods this appears to be a gain.

Then a sudden burst pushes $\lambda_t$ close to $\mu$. The site has an unwritten limit on queue length or tail latency: $L_{\text{p99}} \le L_{\max}$. In words: the wait of the slowest one percent of requests must stay at or below a maximum wait $L_{\max}$. The label p99 names this slowest-one-percent point. The burst breaks this limit all at once.

The model never saw the unwritten spare-capacity rule for this site in $\mathcal{K}_{\text{public}}$. So it cannot tell where the cliff is before it goes over.

## 3. The design principle: AI proposes, classical tools enforce hard rules

`arXiv:2602.15241` names two linked design principles for this gap:

- **Embrace hybrid approaches.** This means pairing generative AI with **classical deterministic tools**. These are older, rule-based programs that give the same answer for the same input every time.
- **Build on decades of systems knowledge.** Keep the engineering methods that have already proven themselves.

In a hybrid design, the work is split into two layers.

1. **The AI proposal layer.** The generative model proposes settings, schedules or tuning moves. Its proposal is written $\tilde{a}_t = \pi_{\text{AI}}(x_t)$. It explores trade-offs among many settings at once. Here, hand-tuned rules tend to play too safe.
2. **The classical guard layer.** A classical tool checks the proposal before anything runs. The tool may be a solver, a static analyzer, a formal checker, or a control barrier. A **static analyzer** inspects code without running it. A **formal checker** proves properties with logic. A **control barrier** is a rule that keeps a controlled system inside safe limits. The guard moves the proposal into the proven safe set $\mathcal{S}_{\text{safe}}(x_t)$.

The guard step is written as:

$$a_t = \Pi_{\mathcal{S}_{\text{safe}}(x_t)}(\tilde{a}_t) = \arg\min_{a \in \mathcal{S}_{\text{safe}}(x_t)} \|a - \tilde{a}_t\|$$

In words: the action actually taken, $a_t$, is the safe action closest to what the AI proposed. $\Pi$ stands for this "move to the closest safe point" step, called a **projection**. $\arg\min$ means "the choice that makes the following smallest". $\|a - \tilde{a}_t\|$ is the distance between a safe action and the proposal. If the proposal is already safe, it is used unchanged.

### Examples across the computing stack

`arXiv:2602.15241` gives examples at several levels:

- **Distributed systems and scheduling.** AI proposes where to place work or how to batch it. Classical tools enforce limits on tail latency and memory. These tools include **rate limiters**, which cap requests per second. They also include **circuit breakers**, which stop sending requests to a failing part. **Admission control**, which turns away requests when the system is full, is another.
- **Compilers.** A compiler is the program that turns code people write into instructions a chip can run. It works in a series of steps called passes. AI proposes the order of passes, or ways to rewrite loops. Fixed compiler checks prove the new code still means the same thing as the old code.
- **Chip design at the RTL level.** RTL (register-transfer level) is a written description of a chip's circuits. AI proposes chip layouts or RTL designs. Classical **electronic design automation** (EDA) tools then enforce three checks. **Design-rule checks** (DRC) confirm the layout can be manufactured. **Static timing analysis** (STA) confirms signals arrive on time. **Formal equivalence** proves the new design behaves the same as the reference.

## 4. Why hybrid beats pure all-in-one AI

Two symbols set up the comparison.

- $R(a_t, x_t)$ is the throughput reward for taking action $a_t$ in situation $x_t$.
- $I_{\text{viol}}(a_t, x_t) \in \{0, 1\}$ marks a safety or SLO break. It is 1 if the action breaks a limit and 0 if not.

Three designs compare as follows.

- **Purely classical, cautious design.** It gets $I_{\text{viol}} = 0$, so zero safety breaks. It does this by leaving large fixed safety margins. It gives up throughput when demand is calm.
- **Pure all-in-one AI tuner.** It gets more throughput when demand is calm. But it breaks limits often when request load bursts ($I_{\text{viol}} = 1$). The reason is that $\mathcal{K}_{\text{tacit}}$ is missing from what it learned.
- **Hybrid AI with a classical guard.** When the proposal $\tilde{a}_t$ is inside $\mathcal{S}_{\text{safe}}(x_t)$, it keeps the AI's throughput gains. When a burst threatens a limit, it holds $\tilde{a}_t$ at the edge of the safe set. It gets high throughput **and** $I_{\text{viol}} = 0$.

## 5. The basic limit: information

The basic limit here is **`information`**.

A generative model cannot obey limits that are missing from its training data and from what it sees while running. In symbols, $\mathcal{K}_{\text{tacit}} \notin \mathcal{K}_{\text{public}}$.

Classical guards fix this by writing the tacit limits down as explicit rules. That supplies the missing information while the system runs. It prevents failures in situations the model never learned from.

## 6. What this shows, what it does not, and how to prove it wrong

- **What this analysis shows:** Wrapping AI tuning proposals in fixed classical safety rules removes unwritten latency and capacity breaks under bursty demand. It still keeps throughput gains over fixed, cautious designs.
- **What it does not show:** A classical guard can enforce only the rules that engineers write into $\mathcal{S}_{\text{safe}}$.
- **A further limit:** Failure modes that nobody wrote down stay unprotected.
- **How to prove it wrong:** Train a pure all-in-one AI tuner with no explicit safety limits. Test it on bursty demand built to cause faults. If it has zero latency and capacity breaks, and matches the hybrid's throughput, then classical safety guards are not needed in that setting.

---

# Why does a smart automated tuner break during sudden traffic bursts unless older safety rules surround it?

> Why does an AI tuner for computer systems break hidden delay limits during sudden traffic bursts? Why does this stop only when older, fixed safety rules cap its choices?

## The Core Answer

Live computer systems depend on unwritten safety limits. These limits never appear in the public data a tuning program learns from. During calm traffic, the program trims the spare margin to push speed higher. Then a sudden burst arrives and the system breaks. A fixed guard checks each choice the program makes. It can cap unsafe moves before they run. If engineers forget to write a limit into the guard, that limit stays unprotected.

## Five Steps Down to the Root Limit (Information)
1. **What changed:** Teams put fixed classical safety rules around AI-proposed changes to settings and batching. Batching means grouping requests to handle them together. Classical rules here include rate limiters, admission guards, and formal checkers. A rate limiter caps how many requests enter per second. An admission guard turns away work when the system is too full. A formal checker proves that a setting obeys written rules. The AI no longer controls live settings directly from end to end.
2. **Why it helps:** The fixed guards move every AI proposal back inside hard limits before it runs. The limits cover response time, queue depth, and capacity. So unwritten site limits are not broken during traffic bursts. During calm periods, the AI's extra throughput stays in place. Throughput means work done per second.
3. **Why that matters:** AI models do not know operating limits that are missing from their training data. Explicit runtime rules supply that missing information. They do it before any unsafe action runs.
4. **Concrete picture:** An AI service team uses a learned tuner to set batch size on its model servers. Bigger batches handle more requests per second but make each request wait longer. On a calm day, the tuner picks large batches and throughput rises. An admission guard sits between the tuner and the servers. It knows the response-time limit the team promised. During a burst, it rejects any batch size that would break that limit. It sets the largest safe size instead and logs the change.
5. **What would disprove it:** Compare a pure end-to-end AI tuner with a hybrid tuner that adds a classical guard. Run both through calm traffic and through bursts. Train the pure tuner without any explicit safety limits. If it has zero tail-latency or capacity violations across all bursts, and matches the hybrid's throughput, classical guards are not needed. Tail latency means the slowest response times.

## Where This Applies — and Where It Stops
- **Familiar situation:** A storage team runs a learned controller that picks how many background copy jobs run at once. More jobs finish copies sooner but slow down user reads. Engineers know from past incidents that disks stall past a certain queue depth. That rule is written nowhere in the controller's training data. They add a fixed limit on queue depth in front of the controller. When the controller asks for more jobs than the limit allows, the limit holds the job count down. The team reviews a log of every capped request.
- **Where this stops matching:** This example shows one limit on one setting. Large computer systems have many limits that affect each other. These include response time, memory, power, and contention for locks. The example also assumes engineers already know the limit. A limit no one has written down stays unguarded.
- **Boundary / counterexample:** Classical guards protect only the limits that engineers write down and enforce. Failure modes left out of the guard stay exposed to unusual AI actions.
- **Transfer check:** An online store removes its fixed admission limits from the checkout service. It replaces them with a pure AI controller trained only on normal weekday traffic. *What happens during a rare holiday sales burst, and how should the AI controller be set up instead?*
  - *Strong answer:* Predicts response-time and capacity limits breaking in a chain during the unseen burst, because the controller lacked the unwritten limits. Proposes keeping the AI's proposals inside fixed classical admission and capacity guards.
  - *Common misconception:* Thinks a pure AI will handle rare emergencies smoothly if it is a larger model trained on more normal-day logs.

## Technical Terms & Sources
- **Technical terms:** **Tacit Knowledge Problem** (unwritten know-how about systems, and site-specific failure points, that are missing from training data), **Hybrid AI + Classical Tools** (pairing an AI proposer with a fixed classical guard that caps unsafe choices), **Safe-Set Projection** (moving an out-of-bounds AI choice back to the nearest setting known to be safe, before it runs), **Tail-Latency SLO Bound** (a hard upper limit on the slowest response times during a burst; SLO stands for service-level objective, a target the team sets)
- **Source:** `research/deep-surveys/tacit-knowledge-and-hybrid-classical-tools.md` (SHA-256: `670a5245d8abc931…`)
- **Scope limits:** The source does not show that classical guards can stop failures from limits that engineers left out of the guard.

*Draft under human review.*
