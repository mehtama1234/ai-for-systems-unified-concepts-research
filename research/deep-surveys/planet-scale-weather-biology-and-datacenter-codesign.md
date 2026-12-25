---
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# How Direct Satellite Feeds, Site-Level Weather Models, and Precomputed Gene Atlases Overcome Sparse, Delayed Measurements

## Primary sources and draft review status behind this synthesis

**Evidence Status:** Draft synthesis grounded in inspected primary screenshots of Partha Ranganathan's Days 21–22 *AI for Systems* posts (`raw-material/uploaded/Screenshot_20261223_115801_LinkedIn.jpg` through `Screenshot_20261223_115828_LinkedIn.jpg`), OCP 2026 Prometheus case context, and `arXiv:2602.15241`.

In plain words: this survey is a draft. It draws directly on screenshots of two posts by Partha Ranganathan. It also uses the Prometheus case from the OCP (Open Compute Project) 2026 summit and one research paper. No person has reviewed this draft yet.

## Why do weather forecasting, data-center cooling, and gene mapping all hit the same measurement limit?

Three very different fields face the same physical problem. Each studies a huge natural system with millions of moving parts. In all three, real measurements arrive late, cover too little ground, or cost too much to repeat.

- **Weather forecasting:** Standard **numerical weather prediction (NWP)** solves physics equations (**partial differential equations**) for air motion, heat, and moisture. It runs on supercomputers in 6-hour cycles (Measured, Day 21 post). Each cycle waits for **assimilation**—folding new readings into a coarse grid. That delay blurs fast-growing local storms.
- **Data-center cooling:** A **data center** is a building packed with hot computers. It runs for 15+ years (Assumed). Google's Prometheus system uses weather forecasts to size cooling. Coarse local records leave engineers unsure about rare heat waves (the **tails**). To stay safe, they overbuild cooling plants and lock in high upfront costs (**capital expenditure**).
- **Gene regulation:** Living cells pack millions of active parts into tiny, low-power spaces. Roughly 98% of human DNA is **non-coding regulatory sequence** (Measured, Day 22 post). It does not build proteins. Instead, it switches genes on and off across cell types, and most effects remain unmapped.

## Why does waiting six hours to start a weather forecast multiply storm errors?

The atmosphere is **chaotic**. Tiny errors in starting air measurements grow rapidly over time. Let $\delta_0$ be the starting error, and let $\lambda_L$ be the error growth rate (the **leading Lyapunov exponent**). After time $t$:

$$\delta(t) \approx \delta_0 \, e^{\lambda_L t}$$

In plain words: error multiplies by the same factor in every equal stretch of time. Here $e$ is the fixed math constant for natural growth.

Why is a 6-hour wait so costly? Suppose a system waits $\tau_{\text{lag}}$ hours to gather readings before launching a forecast. By launch time ($t = 0$), the starting error has already grown by $e^{\lambda_L \tau_{\text{lag}}}$.

Compare standard NWP with SatWeave, which takes in satellite images directly every hour:

- NWP waits $\tau_{\text{NWP}} = 6\text{ hr}$ (Measured, Day 21 post).
- SatWeave waits $\tau_{\text{SatWeave}} = 1\text{ hr}$ (Measured, Day 21 post).

The starting error shrinks by this exact factor:

$$\frac{\delta_{\text{NWP}}(0)}{\delta_{\text{SatWeave}}(0)} = e^{\lambda_L (6 - 1)} = e^{5 \lambda_L}$$

In plain words: cutting 5 hours of delay stops 5 hours of runaway error growth before the forecast starts.

There is a second causal gain. Older AI weather models trained on **reanalysis grids**. Those are smoothed maps built by numerical models. Smoothing adds steady one-sided errors called **discretization bias**. Training directly on raw satellite, radar, and ground-station readings removes that bias.

## Why do coarse local weather records force engineers to overbuild data-center cooling?

A data center gives off steady computer heat $Q_{\text{IT}}$ (IT means information technology). Evaporative and hybrid cooling work worse when outdoor air is hot and humid. **Wet-bulb temperature** $T_{\text{wb}}(t)$ combines heat and humidity. It is the lowest temperature evaporating water can reach.

Over a 15-year lifetime (Assumed), the site runs for $H = 15 \times 8{,}760 = 131{,}400$ hours. Engineers pick a cooling rating $T_{\text{design}}$. Outdoor wet-bulb heat may pass that rating in at most a tiny share $\alpha_{\text{target}}$ of hours. One example target is $\alpha_{\text{target}} \le 10^{-3}$ (Assumed), or one hour in a thousand.

Let $\hat{q}_{1-\alpha}$ be the estimated rare-heat level (**quantile**). Readings stay below it except for share $\alpha$ of hours. That estimate has uncertainty $\sigma_q(n, \Delta x)$ (**standard error**). Two things drive it:

- $n$, the count of local readings (**sample support**). Fewer readings mean larger error.
- $\Delta x$, the spacing between weather grid points. Coarser grids mean larger error.

To stay safe despite uncertainty, engineers add a margin $z \cdot \sigma_q$ (where $z$ is a chosen multiplier):

$$T_{\text{design}} = \hat{q}_{1-\alpha} + z \cdot \sigma_q(n, \Delta x)$$

In plain words: higher uncertainty forces a higher design temperature rating.

Every extra degree of safety margin raises upfront building cost:

$$C_{\text{cool}}(T_{\text{design}}) = C_0 + \kappa \cdot Q_{\text{IT}} \cdot \max\!\left(0,\; T_{\text{design}} - T_{\text{base}}\right)$$

In plain words: cooling cost equals base cost $C_0$ plus an extra term. That extra term multiplies cost rate $\kappa$, heat load $Q_{\text{IT}}$, and how far $T_{\text{design}}$ sits above base temperature $T_{\text{base}}$.

Why do sharper site forecasts save real money? A $0.05^\circ \approx 5\text{ km}$ local weather grid (Measured, Day 21 post) shrinks $\sigma_q$. Engineers can size cooling to true local heat risk while keeping outage risk below $\alpha_{\text{target}}$.

## Why does storing nine billion DNA answers once beat running a large model for every question?

A **single-nucleotide variant** changes one DNA letter. The human genome has $N_{\text{var}} \approx 9 \times 10^9$ possible single-letter changes (Measured, Day 22 post).

To judge one change, AlphaGenome reads $L = 10^6$ **base pairs** (DNA letters on both strands) around it (Measured, Day 22 post). It reads one letter at a time. Running a trained model (**inference**) fresh for every researcher question $Q$ costs $O(Q \cdot C_{\text{infer}})$. In words, cost scales with questions times one full model run.

Why is repeating that run wasteful? Millions of labs ask about the same fixed set of human DNA letters.

AlphaGenome Atlas ran the model once across all $9 \times 10^9$ variants. It stored every answer in a 1-petabyte lookup index (Measured, Day 22 post). A petabyte is a million gigabytes. Total cost becomes:

$$C_{\text{total}}(Q) = N_{\text{var}} \cdot C_{\text{infer}} + Q \cdot C_{\text{lookup}}$$

In plain words: pay one model run per variant upfront. Then pay only a tiny lookup cost per question.

Lookup is vastly cheaper than inference ($C_{\text{lookup}} \ll C_{\text{infer}}$). Once worldwide queries pass $Q^* = N_{\text{var}}$, cost per question drops by factors of ten. Storage replaces repeated computation.

## Why did direct satellite feeds and precomputed biology maps produce large measured gains?

### WeatherNext 3 and SatWeave (Day 21 screenshots)

Read directly from `Screenshot_20261223_115817_LinkedIn.jpg`, `115821`, `115824`, and `115828` (all numbers Measured, as reported):

- **Direct satellite ingestion (SatWeave):** Joins **5 geostationary satellites** (each fixed over one equator spot) across **17 spectral channels** (bands of light). Images arrive every **60 minutes**, plus ground readings. Forecasts launch hourly instead of waiting 6 hours.
- **5× sharper spatial detail:** Roughly **5× sharper** than WeatherNext 2. Station temperature and humidity run at **$0.05^\circ$ (~5 km)**. Surface wind and sunlight run at **$0.1^\circ$ (~10 km)**.
- **Half the rain error:** Trained directly on real satellite, radar, and **PARDIG** rainfall data. Global rain error fell **by up to 50%** on **Brier score** (yes/no rain error) and **CRPS** (rain-amount error) versus traditional and earlier AI models.
- **Live deployment:** Ranked among top global models on **Brightband's Operational WeatherBench**. It runs in Google Search, Maps, Gemini, Earth Engine, Google Cloud, and **Prometheus**.

### AlphaFold and AlphaGenome (Day 22 screenshots)

Read directly from `Screenshot_20261223_115801_LinkedIn.jpg`, `115806`, `115809`, and `115812` (all numbers Measured, as reported):

- **AlphaFold 2:** Solved the 50-year protein-shape challenge and won a Nobel Prize. It published **over 200 million structures** used by **3+ million researchers across 190+ countries**.
- **AlphaFold 3:** Uses a **diffusion** method (removing noise step by step). It predicts shapes and binding for proteins, DNA, RNA, and small drug molecules (**ligands**).
- **AlphaGenome:** Reads **1-million-base DNA sequences at single-base resolution** across the roughly **98% non-coding regulatory sequence**. It predicts how DNA changes alter gene control.
- **AlphaGenome Atlas:** Precomputed a **1-petabyte map of all 9 billion possible single-nucleotide variants**.
- **AlphaGenome 2:** Trained on **107+ million single-cell profiles across 68 tissues**. It predicts how each cell type reads DNA during disease and vaccine responses.

## Why can sparse measurements still break these systems when the real world shifts?

The root limit across all three domains is **`sample_support`**. Sparse, late, or coarse physical measurements cap how accurately any model can estimate rare extremes.

Three physical break points remain:

- **Shifting climate:** Past weather records may understate future 15-year heat waves. If extremes shift faster than history, right-sized cooling loses its margin. The site can then breach uptime promises (**SLAs**, service-level agreements).
- **Sensor gaps and drift:** Satellite cameras drift out of tune. Geostationary satellites also see poorly near Earth's poles. Raw-input models must handle missing channels safely.
- **Unmeasured biology:** A single-variant atlas misses **epistatic interactions**, where several DNA changes act together. It also cannot guarantee accuracy outside the 68 training tissues.

## SHA-256 fingerprints of every inspected screenshot and local simulation script

Each row lists a file and the first 16 characters of its SHA-256 fingerprint. Any single-byte edit changes the fingerprint. Numbers in the role column are Measured, as the posts report.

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
| `labs/lab07_weather_datacenter_codesign.py` | local script | Local zero-GPU simulation modeling weather delay and 15-year cooling sizing; repeatable every run |
