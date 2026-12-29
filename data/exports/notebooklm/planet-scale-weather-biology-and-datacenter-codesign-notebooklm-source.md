# ai-for-systems-unified-concepts-research — Planet-scale weather, biology, and data-center co-design: fresh local data and precomputed tables

# Planet-Scale Weather, Biology, and Data-Center Co-Design

## Evidence status

**Review Status:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`  
**Evidence Status:** Draft synthesis grounded in inspected primary screenshots of Partha Ranganathan's Days 21–22 *AI for Systems* posts (`raw-material/uploaded/Screenshot_20261223_115801_LinkedIn.jpg` through `Screenshot_20261223_115828_LinkedIn.jpg`), OCP 2026 Prometheus case context, and `arXiv:2602.15241`.

In plain words: this survey is a draft. It draws on screenshots of two of Partha Ranganathan's posts, which were read directly. It also draws on the Prometheus case from the OCP (Open Compute Project) 2026 summit, and on one paper. No person has reviewed it yet.

**Why do planet-scale weather forecasting, 15-year data-center cooling design, and genome-wide variant prediction all hit the same sample-support wall, and how do hourly satellite assimilation, fine-grained local grids, and one-time precomputation solve them?**

## 1. The core systems problem

Three different fields share one problem. Each one studies a large natural system with many moving parts. Each gets only a few measurements of that system, and those measurements arrive late.

### Weather forecasting for the whole planet

**Numerical weather prediction** (NWP) is the standard way to forecast weather. It solves linked equations for how air moves, heats and holds water. These are **partial differential equations**, which describe how quantities change across space and time. NWP runs them on dedicated supercomputers.

NWP works in cycles of 6 hours (Measured, as the Day 21 post reports). Each cycle starts with **assimilation**. That is the step that folds new measurements into a best guess of the current state of the air. The forecast must wait for this slow analysis. It also works on a coarse grid of points. So storms that grow fast, and extreme weather in small local areas, get blurred or missed.

### Cooling design for data centers (Prometheus)

A **data center** is a building full of computers. It must be cooled. Prometheus is a Google system that uses weather forecasts to help design data centers.

A data center runs for 15+ years (Assumed, used as the design lifetime here). Over that time it faces the local extremes of outdoor heat and humidity.

Local climate forecasts may be coarse, covering large areas with one value. They may also be unsure about rare extreme events, the **tails** of the range. In either case, engineers must build extra cooling to guard against rare heat waves. That extra cooling locks in a high **capital expenditure**, the upfront cost of building.

### How living cells control their genes

Living cells hold many parts that work together, packed close and using little power. Knowing the 3D shapes of proteins is not enough to understand them.

Roughly 98% of human DNA is **non-coding regulatory sequence** (Measured, as the Day 22 post reports). This DNA does not build proteins. It controls when and where genes turn on. Across the many types of cells, most of its effects are still unmapped.

## 2. The physics, statistics and system maths

### 2.1 Waiting for measurements, and error growth in chaotic systems

The atmosphere is **chaotic**. That means small errors in the starting state grow fast over time. The starting error is $\delta_0$. It grows at a rate set by the **leading Lyapunov exponent** $\lambda_L$, a number that measures how fast errors grow in that system:

$$\delta(t) \approx \delta_0 \, e^{\lambda_L t}$$

In words: the error at time $t$ is about the starting error times $e$ raised to $\lambda_L$ times $t$. Here $e$ is the fixed mathematical constant used for natural growth. So the error grows by the same factor in each equal stretch of time.

Suppose the forecast system waits $\tau_{\text{lag}}$ hours to take in measurements and start a forecast. By the time the forecast starts, at $t = 0$, the error has already grown by a factor of $e^{\lambda_L \tau_{\text{lag}}}$.

#### Cutting the wait from 6 hours to 1 hour

SatWeave is a system that takes in satellite images directly, every hour. Compare it with NWP.

- NWP waits $\tau_{\text{NWP}} = 6\text{ hr}$ (Measured, as the Day 21 post reports).
- SatWeave waits $\tau_{\text{SatWeave}} = 1\text{ hr}$ (Measured, as the Day 21 post reports).

The growth of error before launch shrinks by this factor:

$$\frac{\delta_{\text{NWP}}(0)}{\delta_{\text{SatWeave}}(0)} = e^{\lambda_L (6 - 1)} = e^{5 \lambda_L}$$

In words: the NWP starting error divided by the SatWeave starting error equals $e$ raised to $\lambda_L$ times the 5 hours saved. The sooner the forecast starts, the less the error has grown.

There is a second gain. Many AI weather models learn only from **reanalysis grids**. These are smoothed maps that a numerical model makes from past measurements. Smoothing onto a grid adds steady, one-sided errors, called **discretization bias**. Training straight on raw satellite, radar and ground-station measurements removes that bias.

### 2.2 Sizing cooling for extreme heat when data are few (Prometheus)

A data center gives off heat from its computers. That heat load is $Q_{\text{IT}}$. IT means information technology.

Many data centers cool with water that evaporates, or with a mix of methods. These work less well when the outdoor air is hot and humid. The **wet-bulb temperature** $T_{\text{wb}}(t)$ measures heat and humidity together. It is the lowest temperature that evaporating water can cool air to.

#### The design rule

The facility lifetime is 15 years (Assumed). That is $H = 15 \times 8{,}760 = 131{,}400$ hours. In words: the lifetime in hours is 15 years times the number of hours in one year.

The cooling plant has a design rating, $T_{\text{design}}$. To stay reliable, the hourly wet-bulb temperature may go above this rating only rarely. The chance of that must be at most $\alpha_{\text{target}}$. An example target is $\alpha_{\text{target}} \le 10^{-3}$ (Assumed), meaning one hour in a thousand.

#### Adding a safety margin for uncertainty

A **quantile** is a value that a set share of readings stays below. Let $\hat{q}_{1-\alpha}$ be the estimated $(1-\alpha)$ quantile of wet-bulb temperature at this site. It is the temperature that readings stay below except for the share $\alpha$ of hours.

This estimate has an uncertainty, its **standard error**, written $\sigma_q(n, \Delta x)$. It depends on two things:

- $n$, the number of local readings available. This is the **sample support**. More readings shrink the error.
- $\Delta x$, the spacing between grid points in the weather model. Closer spacing shrinks the error.

Engineers add a safety margin of $z \cdot \sigma_q$, where $z$ is a chosen multiplier. This keeps the outage risk below $\alpha_{\text{target}}$ even though the estimate is uncertain:

$$T_{\text{design}} = \hat{q}_{1-\alpha} + z \cdot \sigma_q(n, \Delta x)$$

In words: the design temperature equals the estimated rare-heat level plus $z$ times its uncertainty.

#### Cost of cooling

The cost to build cooling rises as the required margin rises:

$$C_{\text{cool}}(T_{\text{design}}) = C_0 + \kappa \cdot Q_{\text{IT}} \cdot \max\!\left(0,\; T_{\text{design}} - T_{\text{base}}\right)$$

In words: cooling cost equals a fixed base cost $C_0$, plus an extra part. The extra part is a cost rate $\kappa$, times the heat load, times how far the design temperature sits above a base temperature $T_{\text{base}}$. If the design temperature is below the base, the extra part is zero.

#### Why finer forecasts lower cost

A coarse grid (large $\Delta x$) or a short local weather record (small $n$) makes $\sigma_q$ large. That forces engineers to build for the worst case.

High-resolution weather modeling for one site uses a grid of $0.05^\circ \approx 5\text{ km}$ (Measured, as the Day 21 post reports). This shrinks $\sigma_q$. Engineers can then build only the cooling they need. The real outage risk still stays below $\alpha_{\text{target}}$.

### 2.3 Computing once and reusing the answers in biology (AlphaFold and AlphaGenome)

A **single-nucleotide variant** is a change of one letter in the DNA code. The human genome has $N_{\text{var}} \approx 9 \times 10^9$ possible single-letter changes (Measured, as the Day 22 post reports).

To predict the effect of each change, the model reads a long stretch of DNA around it. That stretch is $L = 10^6$ base pairs, read one letter at a time (Measured, as the Day 22 post reports). A **base pair** is one letter of DNA on both strands.

**Inference** means running a trained model to get a prediction. If the model runs fresh for every researcher question, the cost grows with the number of questions $Q$. That cost is written $O(Q \cdot C_{\text{infer}})$. In words: it is in proportion to the number of questions times the cost of one model run.

#### Precomputing every variant

AlphaGenome Atlas ran the model once on all $9 \times 10^9$ variants. It stored the answers in a lookup index of 1 petabyte (Measured, as the Day 22 post reports). A petabyte is a million gigabytes. The total cost then becomes:

$$C_{\text{total}}(Q) = N_{\text{var}} \cdot C_{\text{infer}} + Q \cdot C_{\text{lookup}}$$

In words: total cost equals one model run per variant, paid once, plus one cheap lookup per question.

Looking up an answer costs far less than running the model. In symbols, $C_{\text{lookup}} \ll C_{\text{infer}}$. Once the number of questions worldwide passes $Q^* = N_{\text{var}}$, the cost per question drops by orders of magnitude. An order of magnitude is a factor of ten.

This is a standard trade-off in computer systems. You spend storage, and the speed of reading it, to avoid doing the same computation again and again.

## 3. Evidence read directly from the primary sources

### 3.1 WeatherNext 3 and SatWeave (Partha Ranganathan, Day 21)

These points were read directly from `Screenshot_20261223_115817_LinkedIn.jpg`, `115821`, `115824`, and `115828`. All numbers in this list are Measured, as the Day 21 post reports.

- **Taking in satellite images directly (SatWeave):** It takes in a world-wide patchwork of images from **5 geostationary satellites**. A geostationary satellite stays above one spot on the equator. The images cover **17 spectral channels**, meaning 17 bands of light. They update every **60 minutes**. It also takes in ground-station readings. This lets the model start fresh and forecast every hour, instead of waiting on 6-hour NWP analysis.
- **5× sharper detail in space:** The forecasts are roughly **5× sharper** than WeatherNext 2. Temperature and humidity at target stations are forecast at **$0.05^\circ$ (~5 km)**. Surface wind and sunlight values are forecast on a grid of **$0.1^\circ$ (~10 km)**.
- **Rain forecasts learned from real measurements:** The model trained straight on real satellite and radar measurements. It also used the **PARDIG** rainfall dataset. The **Brier score** measures error in yes-or-no rain chances. The **CRPS** (continuous ranked probability score) measures error in forecasts of how much rain falls. The post reports world-wide rain error on both cut **by up to 50%**. The comparison is against traditional models and earlier AI models.
- **Tested and in real use:** The post reports it ranked among the top world weather models on **Brightband's Operational WeatherBench**, a public scoreboard. It runs in Google Search, Maps, Gemini, Earth Engine and Google Cloud. It also feeds **Prometheus**, which helps design data centers.

### 3.2 AlphaFold and AlphaGenome (Partha Ranganathan, Day 22)

These points were read directly from `Screenshot_20261223_115801_LinkedIn.jpg`, `115806`, `115809`, and `115812`. All numbers in this list are Measured, as the Day 22 post reports.

- **AlphaFold 2 and 3, the 3D shapes of molecules:** AlphaFold 2 solved the 50-year challenge of predicting protein shapes. It won a Nobel Prize. It opened a database of **over 200 million structures**. That database is used by **3+ million researchers across 190+ countries**.
- **AlphaFold 3:** It uses a **diffusion** design, a method that builds a result by removing noise step by step. It predicts shapes and how molecules bind. That covers proteins, DNA, RNA and small drug molecules, called **ligands**.
- **AlphaGenome, the gene control switches:** Roughly **98% of human DNA** is non-coding regulatory sequence. AlphaGenome reads **1-million-base DNA sequences at single-base resolution**. It predicts how a change in the DNA alters gene control.
- **AlphaGenome Atlas:** It precomputed a **1-petabyte map of all 9 billion possible single-nucleotide variants** across the human genome.
- **AlphaGenome 2:** It trained on **107+ million single-cell profiles across 68 tissues**. A single-cell profile records what one cell is doing. The model predicts how each cell type reads its DNA. That includes changes as disease progresses and as the body responds to vaccines.

## 4. The basic limit, and where the approach breaks

- **Basic limit:** `sample_support`. Measurements of the physical world may be few, late or too coarse. That limits how well rare extremes can be estimated. This holds for chaotic weather and for biology with many interacting parts.
- **Break point 1, a climate that keeps changing:** The rare-heat estimate uses past satellite and station readings. Future heat extremes over 15 years may shift faster than those past readings show. Then the right-sized cooling will have too little margin. The site could then break its uptime promises, its SLAs (service-level agreements).
- **Break point 2, sensor gaps and failures:** Satellite patchworks can drift out of tune. Geostationary satellites also see poorly near the poles. Models trained on raw measurements must cope with missing channels.
- **Break point 3, biology not yet measured:** The precomputed atlas covers one change at a time. It does not capture **epistatic interactions**, where several changes at once act together. It also does not cover cell states outside the 68 training tissues.

## 5. Pinned evidence table

Each row names a file and the first 16 characters of its SHA-256 hash. A SHA-256 hash is a fingerprint of a file; any change to the file changes it. Numbers in the role column are Measured, as the posts report.

| Artifact / Citation | SHA-256 (first 16 hex) | Role in this survey |
| --- | --- | --- |
| `raw-material/uploaded/Screenshot_20261223_115817_LinkedIn.jpg` | `b1f0e598e9a3acf6` | Day 21: WeatherNext 3 compared with 6-hour supercomputer NWP forecasts |
| `raw-material/uploaded/Screenshot_20261223_115821_LinkedIn.jpg` | `4e39fa21c7b15e85` | Day 21: SatWeave (5 satellites, 17 channels, every 60 minutes), 5× sharper detail |
| `raw-material/uploaded/Screenshot_20261223_115824_LinkedIn.jpg` | `cd90246de3c85811` | Day 21: 5 km and 10 km grids, 50% cut in Brier and CRPS error, Prometheus |
| `raw-material/uploaded/Screenshot_20261223_115828_LinkedIn.jpg` | `b1532c290238e57f` | Day 21: WeatherNext 3 summary picture and paper citation |
| `raw-material/uploaded/Screenshot_20261223_115801_LinkedIn.jpg` | `a1a1f9163c3ea62e` | Day 22: overview of AlphaFold and AlphaGenome |
| `raw-material/uploaded/Screenshot_20261223_115806_LinkedIn.jpg` | `c568371b30636d3c` | Day 22: over 200 million structures, AlphaFold 3 diffusion design, 98% non-coding DNA |
| `raw-material/uploaded/Screenshot_20261223_115809_LinkedIn.jpg` | `e9adf0c0151154b3` | Day 22: Atlas of 9 billion variants in 1 petabyte, 107 million+ cells across 68 tissues |
| `raw-material/uploaded/Screenshot_20261223_115812_LinkedIn.jpg` | `41b2198de88aee92` | Day 22: "Decoding Biology's Distributed System" summary picture |
| `labs/lab07_weather_datacenter_codesign.py` | local script | Simulation that runs on an ordinary computer with no graphics card; gives the same output every run; models weather delay and 15-year cooling sizing |

---

# Planet-scale weather, biology, and data-center co-design: fresh local data and precomputed tables

> Why does reading fresh raw measurements every hour let builders cut wasted data-center cooling cost without risking heat outages?

## The Core Answer

A weather forecast that waits six hours for blurry, widely spaced data misses fast local heat. Without fresh local data, builders must add a large safety margin. That margin covers rare, extreme heat waves. Sharp local forecasts shrink the doubt about how hot it will get. A table of answers worked out once also saves cost. People look up the answer instead of repeating costly runs. This answer changes if the climate shifts faster than past records show. Then tight margins leave the building under-protected.

## Five Steps Down to the Root Limit (Sample Support)
1. **What changed:** WeatherNext 3 is a weather forecasting model. Older forecasts started from a supercomputer physics run every 6 hours (Measured). WeatherNext 3 instead reads raw satellite data directly every hour. Its satellite input system is called SatWeave. The source reports these figures (Measured): 5 geostationary satellites, 17 spectral channels, and a 60-minute combined image. Spectral channels are bands of light the satellites record. Resolution is 5x sharper (Measured), at ~5 km for temperature and humidity. These forecasts feed Prometheus, a plan for sizing data-center cooling over 15-year (Assumed) lifetimes. Separately, AlphaGenome Atlas worked out in advance a 1-petabyte (Measured) table of all 9 billion (Measured) human DNA variants. A variant is a one-letter change in DNA.
2. **Why it helps:** Cutting the data delay from 6 hours to 1 hour removes five hours of error growth before the forecast starts. Weather errors grow fast, so this matters. A 5 km local grid narrows the likely range of extreme wet-bulb temperatures. Wet-bulb temperature combines heat and humidity, and it limits how well water-based cooling works. A narrower range lets engineers buy less extra cooling equipment. They still stay inside their heat-outage limits. The 9-billion-variant table turns repeated model runs into fast lookups.
3. **Why that matters:** Delayed, coarse, or sparse measurements force builders to plan for the worst case and overbuild. They also leave rare DNA switches unmeasured. Dense, fresh measurements add data exactly where decisions about rare extremes are made. This is called better sample support.
4. **Concrete picture:** A data-center planning team must choose how much cooling equipment to install for a new site. The equipment must handle the hottest, most humid hours over the building's life. With only coarse forecasts, the team cannot tell how hot that exact site gets. So it adds a large safety margin and overbuilds. With hourly forecasts at ~5 km spacing, the team sees the site's own extreme hours. It sizes the cooling to those hours and still meets its outage limit.
5. **What would disprove it:** Compare two sets of 15-year cooling designs. One set is sized from 5 km hourly forecasts driven by direct measurements. The other is sized from coarse 6-hour physics grids. If the first set has more heat outages than its target, this explanation is wrong. It is also wrong if the first set saves no equipment cost.

## Where This Applies — and Where It Stops
- **Familiar situation:** A genetics researcher wants to know how one DNA variant changes gene activity. Running AlphaGenome for that variant takes costly computing time. Instead, the researcher looks up the variant in the AlphaGenome Atlas. The atlas already holds predictions for all 9 billion single-letter variants. The lookup returns the stored prediction at once. The heavy computing was done once and is shared by every user.
- **Where this stops matching:** This example covers one variant at a time. Many traits depend on several DNA changes acting together. The atlas does not hold those combinations. The example also does not show the one-time computing and storage cost of building the table.
- **Boundary / counterexample:** Climate warming may push future 15-year heat extremes beyond anything in past satellite records. Then data from past records no longer covers the future. In biology, traits may depend on several mutations acting together. A table of single variants does not cover those cases.
- **Transfer check:** A cloud company sets spare server capacity at many regional sites. It uses a coarse demand average across wide areas, updated twice a day. Small sites still run out of capacity during sudden local demand jumps. Quiet large sites pay for spare servers that sit idle. *Why does the coarse plan fail in both directions, and how does fresh local measurement change the spare capacity at each site?*
  - *Strong answer:* Explains that coarse spacing and slow updates widen the doubt about each site's extremes. That causes waste at quiet sites and shortages at sites with sharp local jumps. Proposes hourly per-site measurements to size each site's spare margin, while keeping the risk of running out below target.
  - *Common misconception:* Thinks adding a uniform 30% (Assumed) safety buffer everywhere fixes the blind spots of coarse data cheaply.

## Technical Terms & Sources
- **Technical terms:** **WeatherNext 3 & SatWeave** (reading 5 (Measured) geostationary satellites and 17 (Measured) spectral channels directly every hour at ~5 km (Measured) resolution (Partha Ranganathan Day 21)), **Prometheus Data-Center Cooling Co-Design** (using sharp local weather forecasts to shrink extra cooling capacity over a 15-year (Assumed) horizon (OCP 2026 / Day 21)), **AlphaFold & AlphaGenome Atlas** (200M+ (Measured) 3D protein structures, and a 1-petabyte (Measured) table, worked out in advance, of 9 billion (Measured) DNA switch variants (Day 22)), **Brier Score & CRPS Error** (error scores for forecasts that give chances, cut by up to 50% (Measured) for global rain and snow by training directly on observations)
- **Source:** `research/deep-surveys/planet-scale-weather-biology-and-datacenter-codesign.md` (SHA-256: `e1fc06bf543cb0c3…`)
- **Scope limits:** Tuning designs on past and simulated extremes does not guarantee safety if the climate shifts in ways the models leave out. It also does not cover power grid outages that hit many sites at once.

*Draft under human review.*
