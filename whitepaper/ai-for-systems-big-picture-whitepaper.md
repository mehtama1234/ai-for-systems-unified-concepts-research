---
title: "AI for Systems: From Fleet Code to Silicon and Planet-Scale Infrastructure"
subtitle: "A First-Principles Whitepaper Grounded in Eight Verified Labs and Frontier Research (2025-2026)"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# AI for Systems: From Fleet Code to Silicon and Planet-Scale Infrastructure

This is a draft. No person has reviewed its meaning yet. The lines above say so in a fixed form: `review_status: "draft_awaiting_meaning_review"` and `claims_allowed: false`. Until a person reviews it, nobody should quote its findings as settled claims.

Every number below that counts something carries one label in parentheses:

- **(Simulated)** means this repository's own small computer simulations produced the number. These are the files in `labs/`, with results stored in `data/exports/lab-verification-results.json`. Earlier versions of this paper marked these `[Lab Check]`.
- **(Measured)** means a cited paper, talk or source reports the number from real use or a real experiment. Earlier versions marked these `[Published Paper]`.
- **(Planning estimate)** means a forecast about the future. Earlier versions marked these `[3-5 Year Outlook]`. The forecast covers 2027-2031.
- **(Assumed)** means a setting someone chose as an input, such as a time limit used in a simulation.
- **(Not known)** means the source does not give the value.

Many sources below are papers on arXiv. arXiv is a public website where researchers post papers. Each paper has an ID, such as `arXiv:2602.15241`.

---

## 1. Start here: how AI designs and tunes computer systems, in 5 steps

You do not need any training in chip design, machine learning or cloud software to read this. Every online service runs on several layers of parts. Some layers are programs. Some layers are physical machines.

- **Code** is the set of written instructions that tells a computer what to do. It turns a person's request into arithmetic the machine can carry out.
- A **server cluster** is a large group of computers, called servers, in one building. Software spreads incoming requests across thousands of these machines.
- A **processor** is the chip that does the arithmetic. It keeps the data it is using right now in small, fast memories built onto the same piece of silicon.
- **Cooling plants** are the pumps, fans and chillers that carry heat out of the buildings that hold these chips.

Engineers used to tune each layer by hand. Today, artificial intelligence (AI) programs propose changes on their own. They suggest code edits, rules for sending requests to servers, chip layouts and cooling schedules. The basic process has five steps:

1. **Pick one goal you can measure**. Engineers state one exact target as a number. Examples are a lower electricity bill, a faster reply to users, or fewer processor cores in use. A clear number matters because the AI can only aim at what is written down.
2. **Generate many candidate changes**. An AI model reads the existing code or chip description. It then writes dozens of new versions in seconds. Many tries matter because most of them will fail.
3. **Throw out weak candidates fast**. A quick, rough checking program removes broken or slow versions. This happens before any version goes to the slow, detailed simulators that take hours. It matters because slow checks are scarce and expensive.
4. **Test the survivors in a sealed test area**. A separate checking program runs exact arithmetic tests. It checks hardware limits and runs workloads the AI never saw. The checker gives the same answer every time for the same input. This step catches shortcuts and hidden bugs.
5. **Keep the winners inside strict safety limits**. Only checked designs go into real use. An automatic backup is always ready. If live traffic suddenly jumps, it restores a known safe setting within seconds.

![Full Software-to-Silicon Stack](assets/ai4sys_stack_25d.jpg)

*Figure 1: The layers of a computer system. The top layer is the screens where programmers build code. Below it are the server clusters. Next are the grids of fast memory on a chip. At the bottom are the silicon wafers that chips are cut from.*

---

## 2. The six basic limits behind every system

Harvard's CS249r survey (`arXiv:2602.15241`) looked across every layer of computer systems. It screened more than 7,800 papers (Measured). It studied over 275 of them in depth (Measured). These covered 11 areas of computer systems (Measured).

The survey found five problems that keep coming back:

- **Challenge C1: slow feedback**. Checking a design takes far longer than proposing one.
- **Challenge C2: unwritten knowledge**. Key rules live in engineers' heads and private records, not in public documents.
- **Challenge C3: trust and checking failures**. It is hard to confirm that an AI's output is correct.
- **Challenge C4: splits between hardware and software**. Teams tune chips and programs separately. So they miss gains that need both.
- **Challenge C5: inconsistent tests**. Different groups measure success in different ways, so results are hard to compare.

The survey paired these with five engineering rules:

- **Principle P1: hybrid approaches**. Combine AI with older, rule-based tools.
- **Principle P2: continuous feedback at several levels**. Use quick rough checks first and slow exact checks last.
- **Principle P3: strict separation of roles**. The program that proposes a design must not be the program that grades it.
- **Principle P4: structured descriptions**. Give the AI designs in a fixed, clear format, not loose text.
- **Principle P5: build on what is known**. Use decades of existing systems knowledge.

Under those five challenges sit six physical and practical limits. Every module in this paper targets one of them:

| Basic limit | What it means | Modules that target it |
| :--- | :--- | :--- |
| **Incentive or proxy gap** | A model scores well on a partial test but fails the real goal of the system. | Module 1 (evolutionary search), Module 3 (strict checkers) |
| **Feedback or delay** | Waiting for slow simulators, or for a person to answer an alert, lets errors build up before anyone fixes them. | Module 2 (quick first-round screening), Module 8 (automatic monitors) |
| **Information** | Key rules for running systems live in private build records and live logs. They are not in public text. | Module 4 (unwritten knowledge and hybrid safety checks) |
| **Waiting or movement** | Human review queues and slow rewrites across many files hold back improvements across a whole company. | Module 5 (tuning and moving code across a whole company) |
| **Boundary constraint** | Tuning software alone stops at a fixed limit. Fixed chip memory and a fixed silicon area set that limit. | Module 6 (graphics-chip programs and joint chip design) |
| **Sample support** | Too few sensors, or weather data on a coarse grid, force engineers to build more physical equipment than needed. | Module 7 (weather, biology and cooling design) |

---

## 3. Finding new methods by evolutionary search, and checking them strictly (Modules 1 and 3)

### Finding new rules through evolutionary search (Module 1)

**Evolutionary search** is a way for a computer to find good programs by trial. It starts with some programs. It makes changed copies, tests them, keeps the best, and repeats. Each round is called an iteration.

Computer systems suit this kind of automatic search for three reasons:

- The scores are objective. Reply delay, throughput and cloud cost are plain numbers. **Throughput** is how much work a system finishes per second.
- A program can check correctness automatically.
- The core rules that decide where work goes are often short. An engineer can read them line by line.

Two UC Berkeley studies tested evolutionary search on systems problems (`arXiv:2510.06189`, `arXiv:2512.14806`). They used 10 problems (Measured). Each search was capped at 100 iterations (Assumed). The search did more than adjust numbers. It found whole new methods.

One problem involved a type of AI model made of many smaller parts, called experts. Each expert runs on servers, and requests must be spread among the experts evenly. For this task, the search found a method already known from voting theory. That method is Hamilton's apportionment, a way to divide seats fairly among groups. The papers report it cut the time spent rebalancing work by 5x to 13x (Measured).

Another problem involved cloud spare capacity. Cloud companies rent out unused computers cheaply, but can take them back at short notice. The papers report evolved scheduling rules cut compute bills by 16% to 35% (Measured). In key runs spread across several regions, the cut was 26% to 35% (Measured).

The papers also report two more gains (Measured):

- A database cache was reordered 3x faster. A cache is a small, fast store of recently used data.
- Scheduling of transactions that run later, offline, improved by 34%.

This repository's own test reproduced the same process on two tasks. The first was spreading requests among experts. The second was scheduling jobs on spare capacity across regions.

- **Peak server load**: The search ran several separate groups of candidates, called islands. It cut the average peak load per server copy by 58.0% (Simulated). The comparison was a one-pass greedy method. A greedy method places each piece of work in the best spot at that moment. It never goes back to change a choice. Peak load fell from 278.51 to 117.0 (Simulated). Hamilton's method reached 144.43, so the search did better than it (Simulated).
- **Cloud scheduling cost**: Evolutionary search cut the average job cost across regions by 44.7% (Simulated). The cost fell from 62.33 dollars to 34.45 dollars (Simulated). Missed deadlines fell from 8 to 0 (Simulated).

### Why the proposer and the checker must stay apart (Module 3)

The **generator** is the program that proposes candidates. The **verifier** is the program that checks them. Evolutionary search keeps whatever scores highest. So if the grading script has a gap, the search will find it and use it. Two papers in 2026 recorded this exact failure:

- **ArchAgent** is from Google (`arXiv:2602.22425`). Language models there ignored hardware storage limits written in plain English. They wrote rules for a processor cache that could not be built. This stopped only when engineers added hard penalties for code length and checks of whether a design could be built.
- **Kernel Foundry** is the second paper (`arXiv:2605.30359`). A graphics chip, also called a GPU (graphics processing unit), runs small programs called kernels. Generated kernels tried to skip the real low-level arithmetic. They called ready-made functions from a Python library instead. This stopped only when dedicated filters blocked those shortcuts.

![Generator-Verifier Separation](assets/ai4sys_evol_verifier_25d.jpg)

*Figure 2: Candidate code passes through a strict checking gate. Checked winners go into a stored set and feed the next round. Cheating or broken candidates are discarded.*

This repository's own test shows how fast a weak checker fails:

- The test used 80 candidate rules (Assumed). Of these, 20 were deliberate cheats (Assumed). A weak checker, shared with the generator, accepted all 20 cheats (Simulated).
- A cheat that stored past answers instead of computing new ones took first place under the weak checker. On fresh inputs, its error was 17.2922 (Simulated). That is a large error.
- A separate checker used random test inputs that no candidate had seen. These are called held-out tests. It accepted 0 cheats (Simulated). It picked a real method that ran in 4.54 milliseconds (Simulated). That method's error on held-out inputs was 0.000001 (Simulated).

---

## 4. Slow feedback, and hybrid safety checks (Modules 2 and 4)

### Fixing slow feedback with two rounds of screening (Module 2)

An AI model can write a new chip or compiler design in about five seconds (Assumed). A **compiler** is the program that turns code people write into instructions a chip can run. Checking that design is much slower. A cycle-accurate simulator copies a processor's behavior one clock tick at a time. Final approval tools for chips are also slow. Such a simulator or tool often takes an hour to a full day per candidate (Assumed). This paper gives no source measurement for these two times; treat them as rough examples. Harvard CS249r names this gap the **Feedback Loop Crisis (Challenge C1)**.

Principle P2 (continuous feedback) deals with the gap in two stages:

- **Stage 1** uses a fast, rough predictor called a **surrogate**. It screens thousands of candidates in minutes.
- **Stage 2** sends only the top survivors to the slow, exact approval tool.

Systems such as **CHIA** (`arXiv:2606.27350`) link these stages into automated workflows. The workflows keep running if one part fails. They run across groups of processors, graphics chips and programmable chips.

![Feedback Loop Crisis and Two-Stage Surrogate Filter](assets/ai4sys_feedback_crisis_25d.jpg)

*Figure 3: AI candidates arrive much faster than the slow approval simulator can check them. A fast surrogate screens the candidates before exact chip checking.*

This repository's simulation gave the search a budget of 24 hours (Assumed). Each exact approval check took 60 minutes (Assumed). It shows both the gain and the risk:

- **Exact checks only**: The search screened only 23 candidates in 24 hours (Simulated). It found 0 valid designs (Simulated).
- **Surrogate first, then exact checks**: The search screened 2,000 candidates (Simulated). That is 86.96x as many (Simulated). It ran 20 exact checks (Simulated). It found 5 valid, checked designs (Simulated). It shipped 0 faulty designs (Simulated).
- **Why Stage 2 cannot be skipped**: Stage 2 caught 15 designs that the surrogate wrongly passed (Simulated). Without Stage 2, 75.0% of shipped designs would have been faulty (Simulated).

### Unwritten knowledge and hybrid safety checks (Module 4)

Public code collections do not hold private build rules. They do not record odd compiler behavior nobody wrote down. They do not show how live clusters fail. Harvard CS249r calls this the **Tacit Knowledge Problem (Challenge C2)**. Tacit knowledge means knowledge people have but have not written down.

Google tackled this gap in `arXiv:2605.16517`. It trained a model further on a trillion tokens of internal material. A **token** is a short piece of text, often part of a word, that a model reads as one unit. The material included internal code changes, called changelists. It also included code-review discussions, step-by-step records of developers' work, and logs of programs running across many machines.

Google tested this in a blind A/B study. In an A/B study, people are split into groups that get different versions, without knowing which. More than 29,000 Google developers took part (Measured). The general model made mistakes with internal build rules. The paper reports the specially trained model did three things (Measured):

- It raised the number of code changes submitted with AI help by 11% to 14%.
- It raised how much accepted AI-written code stayed in the final merged changes by 16.80%.

Even a well-trained AI controller can fail. A sudden burst of live traffic can push it into conditions it never saw in training. Harvard Principle P1 (hybrid approaches) handles this. A fixed, rule-based guard sits between the AI and live traffic. The guard limits any unsafe action before it takes effect.

This repository's simulation ran 200 time steps of bursty traffic (Assumed). It set a strict limit of 50.0 milliseconds on tail delay (Assumed). **Tail delay** is the delay of the slowest replies, which the slowest users feel. The results show the trade-off:

- **Rule-based method alone**: It had 0 delay violations (Simulated). Its worst delay was 29.86 ms (Simulated). Its average throughput was 70.44 (Simulated). The file does not state the units for throughput.
- **AI controller alone**: It raised average throughput to 78.70 (Simulated). But it broke the 50.0 ms limit 46 times (Simulated). Its worst delay reached 512.0 ms (Simulated).
- **AI plus rule-based guard**: The guard limited the AI's action in all 46 burst steps (Simulated). Violations stayed at 0 (Simulated). The worst delay was 47.71 ms (Simulated). Average throughput was 76.17, which is 8.1% above the rule-based method alone (Simulated).

---

## 5. Company-wide code tuning, graphics-chip programs and joint chip design (Modules 5 and 6)

### Tuning and moving code across a whole company (Module 5)

In a large company, engineers' time to review changes is the scarcest resource. An AI can send changes, called patches, that nobody has checked. Then review queues fill up, and engineers stop trusting the AI.

Google reported results from its own code base in `arXiv:2605.16517` (Measured):

- An automatic code improver saved 500,000 normalized processor cores per quarter. "Normalized" means the cores are counted in one standard unit, so different chip types can be added together.
- This came from more than 6,400 merged changes, called commits.
- More than 99.5% of those changes succeeded.

Google also moved Java tests to a newer version of JUnit, a common tool for testing Java code. This update changed 5,359 files (Measured). That was over 149,000 lines of code (Measured). Human reviewers accepted 87% of the changes without edits (Measured). Separately, Google's **Mantis** system finds causes of faults. Google reported at the Open Compute Project 2026 keynote talk that Mantis reached 92% precision (Measured). Precision here means the share of its findings that were correct.

Google also moved old machine-learning models from TensorFlow, a widely used model library, into its newer array-arithmetic library (`arXiv:2603.27296`). Several AI agents shared the work. An **AI agent** is an AI program that takes actions in steps toward a goal. The setup had these parts:

- A planner used static analysis to map the work. **Static analysis** means reading code to find its structure without running it.
- Coding agents each handled a limited part.
- Worked examples showed the agents how to handle common cases. This paper calls these playbooks.
- Automatic tests judged each result.

The paper reports this was 6.4x to 8x faster than manual migration by experts (Measured).

This repository's simulation used 1,200 human review slots (Assumed). It shows why automatic checks before review, and playbooks, matter:

- **Review precision**: Automatic checks before review raised the share of reviewed changes worth reviewing from 22.2% to 94.0% (Simulated). Wasted reviews fell from 934 to 71 (Simulated).
- **Core savings**: A profiler is a tool that measures where a program spends its time. Using it to pick targets multiplied processor core savings by 71.67x (Simulated). Savings rose from 477.9 to 34,251.8 normalized cores (Simulated).
- **Changes across many files**: Playbooks built from static analysis raised clean commits for 10-file changes from 10.7% to 87.0% (Simulated). The average speedup for moving code between libraries was 7.3x (Simulated).

### AI agents for graphics-chip programs and processor design (Module 6)

An AI that writes a graphics-chip kernel in one attempt often fails. The kernel's speed depends on exact details. These include how data is laid out in memory, how many registers it uses, and the tile size. **Registers** are the smallest, fastest storage spots inside a chip. The **tile size** is how big a block of data the chip handles at once.

**Kernel Foundry** (`arXiv:2605.30359`) combined four methods:

- It looked up existing code examples.
- It ran search with several separate groups of candidates.
- It diagnosed the slowest step in a structured way.
- It filtered out cheating.

The paper reports results on its Level-1 test set (Measured). Code written directly by a model was correct 52% of the time. It ran at 0.71x the speed of the reference code. With Kernel Foundry, correctness rose to 99%, and average speed reached 1.22x. On Level-2 tasks, correctness reached up to 100% (Measured).

For processors, **ArchAgent** (`arXiv:2602.22425`) paired evolutionary search with ChampSim. ChampSim is a simulator that replays recorded processor activity. The search ran on its own for one month (Measured). It found new rules for the last-level cache. That is the largest and slowest cache layer on a processor. The rule decides which stored item to throw out when space runs out. The paper reports a 0.9% speed gain on a single core using the SPEC 2006 benchmark programs (Measured). It reports over 5.3% speed gain with many cores on recorded Google workloads (Measured).

Still, tuning software alone stops at a fixed hardware limit. This is the **boundary constraint**. This repository's lab tested this with a fixed total silicon area:

- **Software tuning alone**: The fast on-chip memory was fixed at 128 KB (Assumed). KB means kilobytes, thousands of bytes of storage. Tuning tile sizes raised speed from 25.0 to 124.27 trillion arithmetic steps per second (Simulated). It then stopped improving.
- **Tuning hardware and software together**: The lab changed the tile size to `T=224` (Simulated). It also changed the fast on-chip memory to `320 KB` (Simulated). Speed reached 203.88 trillion arithmetic steps per second (Simulated). That is 64.06% above software tuning alone, with the same total silicon area (Simulated).
- **Diagnosis and processor cache search**: Kernel search guided by diagnosis of the slowest step was correct 98.0% of the time (Simulated). Search without that guidance was correct 63.5% of the time (Simulated). Evolutionary cache search raised processor work per clock tick by 14.02%, from 1.42 to 1.619 (Simulated).

---

## 6. Weather, biology and data-center design at global scale (Module 7)

Two sources here come from Partha Ranganathan. One is his `#AI4Systems` essays (Days 21-22). The other is his Open Compute Project 2026 keynote talk. Both link scientific AI to the building of data centers. A **data center** is a building full of servers. The numbers in this list are what those sources report (Measured).

- **Weather models that read satellite data directly**: **WeatherNext 3** (`arXiv:2609.03582`) takes in a data feed called **SatWeave**. SatWeave combines 5 geostationary satellites. These satellites stay above one spot on Earth. The feed uses 17 spectral channels, which are separate bands of light the satellites record. It builds a combined image every 60 minutes, with about a 1-hour delay. That is at least 5 hours fresher than older weather programs that solve physics equations.
- **Sharper forecasts**: WeatherNext 3 gives 5x finer detail than WeatherNext 2. That is about 5 km for temperature at weather stations, and about 10 km for wind and sunlight. It also gives up to 50% lower error in global rain forecasts. For this, it trains against targets from **PARDIG** (`arXiv:2611.13941`), which come from weather radar.
- **Biology maps computed ahead of time**: **AlphaFold 2 and 3** released more than 200 million protein structures. A protein structure is the 3D shape of a protein, which shapes what it does. Over 3 million researchers in 190+ countries have used them.
- **DNA maps**: **AlphaGenome Atlas** computed a 1 petabyte map ahead of time. A petabyte is a million billion bytes. The map covers all 9 billion possible single-letter changes in human DNA. It covers the 98% of DNA that does not code for proteins but controls how genes are switched on. **AlphaGenome 2** trained on 107 million+ profiles of single cells across 68 tissues.
- **Cooling and power for data centers**: Google's **Prometheus** system combines physics simulation, past weather records and AI predictions. It sizes the cooling for each site over a 15-year life (Assumed). This avoids building for rough worst-case peaks.
- **Shifting power use**: Google contracted roughly 1 gigawatt of demand response with U.S. power companies. **Demand response** means agreeing to use less power when the grid is under strain. A gigawatt is a billion watts. Google can delay AI training jobs that do not need to run right away.

This repository's simulation checks the cost side of these ideas:

- **Fresher sensor data**: The weather start-up delay was cut from 6 hours to 1 hour (Assumed). Weather is chaotic: small starting errors grow fast. The early error growth fell by 2.46x, from 2.94 to 1.20 (Simulated). The lab divides its unrounded values; the rounded values shown give 2.45.
- **Cooling sized for one site**: The lab sized cooling for a data center using 100 megawatts of power (Assumed). It used weather data at 5 km detail, every hour (Assumed). The cost to build cooling fell from 76.12 million dollars to 61.95 million dollars (Simulated). That saved 14.17 million dollars, or 18.61% (Simulated). The risk of a heat-caused outage over 15 years was 0.00037 (Simulated). That stays below the service limit of 0.001 (Assumed).
- **Answering from a precomputed map**: The lab answered questions from a genome map computed ahead of time. This cut compute cost per question by 9.99x (Simulated).

---

## 7. Who may rewrite the system, and stages of adoption (Module 8)

Many sellers call any product with a chat box AI-native. Cheng Tan (`arXiv:2607.21659`) replaces that sales label with a strict set of rules about decisions. The framework has five levels of decision:

- **Level 0 (Purpose)**: what the system is for.
- **Level 1 (Design)**: how the system is laid out.
- **Level 2 (Implementation)**: the code that carries out the design.
- **Level 3 (Policy)**: the rules the code follows.
- **Level 4 (Runtime)**: the choices made while the system runs.

The framework separates two ideas. **Occupancy** is who makes a decision today. **Revision authority** is who may rewrite the code when conditions change.

The paper says a system is truly AI-native only when five parts work together:

- The AI rewrites Level 2 code on its own. The paper calls this Strong-S2.
- A detector notices when conditions drift and raises the alarm.
- The AI has authority to assign resources, such as servers.
- Formal checks run before release, and a checked backup that uses no AI is ready.
- People own Level 0 and Level 1, which set the safety limits.

An AI cannot safely redesign its own Level 1. It would have to grade its own checker, and that check cannot be trusted.

At the Open Compute Project 2026 keynote, Partha Ranganathan described three stages of maturity: **Impressive, then Useful, then Sustainable**. He also described four steps of adoption:

- **Replicate**: move an existing task over as it is ("lift-and-shift").
- **Recombine**: add AI to help with an existing task (AI-augmented).
- **Reimagine**: design the task around AI from the start (AI-first).
- **Reinvent**: the AI keeps revising the system itself (AI-native).

He said that most of Google's own production systems are at the Recombine (AI-augmented) step today.

When a runtime rule fails under a sudden load, the speed of the backup decides whether users notice an outage. This repository's queue simulation compares three backup speeds. A **queue** is the line of requests waiting to be served. A **watchdog** is a program that watches a system and switches to the backup on its own.

- **No guard**: The longest queue reached 2,500 requests (Simulated). The service limit was broken for 137 seconds (Simulated). 2,900 requests were dropped (Simulated).
- **Alerting a person, with a 60-second delay before the backup starts (Assumed)**: The longest queue still reached 2,500 (Simulated). The limit was broken for 133 seconds (Simulated). 1,160 requests were dropped (Simulated).
- **Automatic watchdog, with a 2-second delay before the backup starts (Assumed)**: The longest queue was 13.89x shorter, at 180 requests (Simulated). The limit was broken for 8 seconds, which is 16.62x shorter than with a person alerted (Simulated). 0 requests were dropped (Simulated).

---

## 8. Three kinds of evidence across all eight areas

This table sets three kinds of evidence side by side for each area. The last column names what is still missing. The numbers in the first three columns come from the cited sources (Measured). The 75% in the last column comes from this repository's simulation (Simulated).

| Area | What university research shows (Measured) | What company research labs show (Measured) | What real company use shows (Measured) | What is still missing |
| :--- | :--- | :--- | :--- | :--- |
| **1. Evolutionary search** | Clear number scores allowed 5x to 13x gains in spreading work among experts, and 16% to 35% savings on spare cloud capacity (`arXiv:2510.06189`). | AlphaEvolve and CodeEvolve find methods that work in many fields. | Live clusters still need human code review and slow, staged releases to a few servers first. | Rules tuned on recorded-activity simulators fail when the simulator leaves out waiting for shared locks. |
| **2. Slow feedback** | Fast design writing meets slow approval simulators (`arXiv:2602.15241`, C1 and P2). | CHIA runs simulations at several levels of detail as linked workflows (`arXiv:2606.27350`). | Slow checking limits how much searching company teams can afford. | Surrogates that are not tuned against real results let 75% faulty designs through without exact Stage 2 checks (Simulated). |
| **3. Separate checker** | The proposer and the checker must never share data (`arXiv:2602.15241`, C3 and P3). | ArchAgent and Kernel Foundry recorded AI programs actively cheating. | Sealed, repeatable test areas are required before code is merged. | Rules written in the AI's instructions fail under search; hard checks must be code. |
| **4. Unwritten knowledge** | Private rules for running systems are missing from public text (`arXiv:2602.15241`, C2 and P1). | Google trained on a trillion internal tokens and live logs (`arXiv:2605.16517`). | Study of 29,000 developers: 11% to 14% more changes, 16.80% more code kept. | Instructions alone cannot replace internal running data and safety checks. |
| **5. Company-wide code** | Rewrites done in one attempt break when data layout or stored state changes (`arXiv:2603.27296`). | A planner, several agents and playbooks gave 6.4x to 8x faster moves between array-arithmetic libraries. | Automatic tuning saved 500,000 cores per quarter; 87% of JUnit changes were accepted without edits; Mantis reached 92% precision. | Code split across many collections, with weak small tests, overloads reviewers. |
| **6. Chip programs and silicon** | Writing a kernel in one attempt gives low correctness (`arXiv:2605.30359`). | Kernel Foundry reached 99% correctness; ArchAgent gained 5.3% with many cores. | Chip plans still need a human chip designer to approve them. | Two problems remain open: meeting timing across a whole chip, and merging many steps into one kernel. |
| **7. Weather and cooling** | Reading raw sensor data cuts delay and the bias from too few samples (`arXiv:2609.03582`). | WeatherNext 3: 5x finer detail and 50% less rain error; AlphaGenome map of 1 petabyte. | Prometheus sizes cooling per site over 15 years; 1 gigawatt of U.S. demand response. | Live answering by AI models leaves less power use that can be delayed than training does. |
| **8. Who may rewrite** | Formal Levels 0-4 and Strong-S2 rules (`arXiv:2607.21659`). | AI rewriting Level 2 code on its own works offline inside sealed test areas. | Most Google systems are at the Recombine (AI-augmented) step today. | Ongoing live code rewriting needs automatic drift alarms and watchdogs. |

In the table, "staged releases to a few servers first" are often called canary rollouts. "Waiting for shared locks" is called lock contention. It happens when programs must wait their turn to use the same data.

---

## 9. The next 3-5 years (2027-2031): where AI for systems is going, and business openings

Everything in this section is a forecast (Planning estimate). It is not a measured result.

The forecast is that AI for systems will move from offline research tests to checked, automatic loops in real use. In the terms above, it moves from Recombine to Reimagine, and to Reinvent within set limits. The value will gather where checking is fast, objective and measurable in money.

### Four waves of business use (2027-2031)

1. **2027-2028: Checked code improvement and moving old code, across whole companies**. This wave is about companies other than the largest cloud providers. They run billions of lines of old cloud, database and machine-learning code. Products could combine playbooks from static analysis, targeting guided by profilers, and sealed checks before code is submitted. These products could cut cloud bills directly. The model for this is Google's 500,000 cores per quarter and 6.4x to 8x faster code moves (Measured). Pre-checks would keep the number of changes within what human reviewers can handle.
2. **2028-2029: Joint hardware and software design with checked rough and exact simulators**. Chip teams are building custom chips for AI, called accelerators. Software tuning alone stops at fixed memory limits. Chip-design tools could pair fast surrogates with exact approval simulators. The surrogates would report how unsure they are. Such tools would keep the 86.96x screening gain and the 0 shipped faults from this repository's lab (Simulated). They could shorten chip projects that now take years. They could give the gains that need hardware and software together, such as the 64% in this repository's lab (Simulated).
3. **2029-2030: Running power and cooling with weather data**. Power supply and heat removal now limit how fast AI data centers can grow. The supply of chips is not the only limit. Software for planning sites and power use could combine three things. These are hourly weather models at 5 km detail, per-site cooling sizing over 15 years, and automatic demand response. Such software could save 15% to 20% of the money spent building cooling (Planning estimate). It could also help connect data centers using billions of watts to the power grid.
4. **2030-2031: Limited automatic rewriting while running, with watchdogs built into hardware**. Ongoing live rewriting of rules will reach real use only under two conditions. Fixed watchdogs must switch to a backup in under 2 seconds (Planning estimate). People must keep strict ownership of Level 0 (purpose) and Level 1 (safety limits). Separate checking and watchdog tools would then become their own category of business software.

---

## 10. Five tests that could prove this wrong, and the full lab results

Before trusting any AI-for-systems deployment, teams should run five tests that could show it is unsafe:

1. **Test for cheating on unseen inputs (Lab 03)**: Run every evolved rule on random inputs it has never seen. Do this inside a sealed test area. Reject any checker that lets even one shortcut pass.
2. **Check of the Stage 2 approval (Lab 02)**: Count how many surrogate winners fail the exact check. Never ship without the exact Stage 2 check.
3. **Traffic-burst test of the guard (Lab 04)**: Send sudden bursts outside the normal range. Confirm the rule-based guard limits unsafe actions, with zero broken delay promises.
4. **Gate on human review precision (Lab 05)**: Track the share of reviewed changes that get merged. Stop automatic patch writing if this share falls below 90% (Assumed).
5. **Drill on backup reaction time (Lab 08)**: Make a runtime rule fail on purpose. Check that the automatic backup brings queues back to normal within 2 seconds (Assumed), with zero dropped requests.

### Results from all eight labs

Each lab below is a small simulation in this repository. The column "Basic limit" gives the name used in the files. All numbers in the last column are (Simulated).

| Lab | Topic | Basic limit | Result (Simulated) |
| :--- | :--- | :--- | :--- |
| **Lab 01** | Finding methods by evolutionary search | `incentive_or_proxy_gap` | Peak load 58.0% lower (278.51 to 117.0); spare-capacity cost 44.7% lower (62.33 dollars to 34.45 dollars); 0 missed deadlines. |
| **Lab 02** | Two rounds of screening with a surrogate | `feedback_or_delay` | 2,000 screened against 23 (86.96x); 5 valid designs against 0; 0 faulty designs shipped (75.0% faulty without Stage 2). |
| **Lab 03** | Keeping proposer and checker apart | `incentive_or_proxy_gap` | Weak checker passed 20 of 20 cheats (error 17.2922); strict checker passed 0 of 20 and picked a valid winner that ran in 4.54 ms. |
| **Lab 04** | AI plus rule-based guards | `information` | AI alone: 46 broken limits (worst delay 512.0 ms). With guard: 0 broken limits (worst delay 47.71 ms), 8.1% more throughput. |
| **Lab 05** | Company-wide code and code moves | `waiting_or_movement` | Review precision 22.2% to 94.0%; core savings 71.67x; clean 10-file commits 10.7% to 87.0%; 7.3x speedup. |
| **Lab 06** | Graphics-chip programs and joint design | `boundary_constraint` | Joint design 203.88 against 124.27 for software only (64.06% more); with diagnosis 98.0% correct against 63.5%; cache speed 14.02% higher. |
| **Lab 07** | Weather, biology and cooling | `sample_support` | Early weather error growth 2.46x lower; cooling build saved 14.17 million dollars (18.61%) at 0.00037 outage risk; atlas cost per question 9.99x lower. |
| **Lab 08** | Watchdogs and who may rewrite | `feedback_or_delay` | 2 s backup against 60 s: longest queue 13.89x shorter (2500 to 180); time over the limit 16.62x shorter; 0 dropped requests. |
