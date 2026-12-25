# How Direct Satellite Feeds, Site-Level Weather Models, and Precomputed Gene Atlases Overcome Sparse, Delayed Measurements

## Primary Sources and Draft Review Status Behind This Synthesis

**Evidence Status:** Draft synthesis grounded in inspected primary screenshots of Partha Ranganathan's Days 21–22 *AI for Systems* posts (`raw-material/uploaded/Screenshot_20261223_115801_LinkedIn.jpg` through `Screenshot_20261223_115828_LinkedIn.jpg`), OCP 2026 Prometheus case context, and `arXiv:2602.15241`.

In plain words: this survey is a draft. It draws on screenshots of two of Partha Ranganathan's posts, which were read directly. It also draws on the Prometheus case from the OCP (Open Compute Project) 2026 summit, and on one paper. No person has reviewed it yet.

## Weather Forecasting, Data-Center Cooling, and Gene Regulation All Stall When Measurements Are Sparse and Late

Three different fields share one problem. Each one studies a large natural system with many moving parts. Each gets only a few measurements of that system, and those measurements arrive late.

### Six-Hour Supercomputer Weather Cycles Blur Fast-Growing Local Storms

**Numerical weather prediction** (NWP) is the standard way to forecast weather. It solves linked equations for how air moves, heats and holds water. These are **partial differential equations**, which describe how quantities change across space and time. NWP runs them on dedicated supercomputers.

NWP works in cycles of 6 hours (Measured, as the Day 21 post reports). Each cycle starts with **assimilation**. That is the step that folds new measurements into a best guess of the current state of the air. The forecast must wait for this slow analysis. It also works on a coarse grid of points. So storms that grow fast, and extreme weather in small local areas, get blurred or missed.

### Coarse Local Climate Forecasts Force Engineers to Overbuild Data-Center Cooling

A **data center** is a building full of computers. It must be cooled. Prometheus is a Google system that uses weather forecasts to help design data centers.

A data center runs for 15+ years (Assumed, used as the design lifetime here). Over that time it faces the local extremes of outdoor heat and humidity.

Local climate forecasts may be coarse, covering large areas with one value. They may also be unsure about rare extreme events, the **tails** of the range. In either case, engineers must build extra cooling to guard against rare heat waves. That extra cooling locks in a high **capital expenditure**, the upfront cost of building.

### Ninety-Eight Percent of Human DNA Controls Gene Activity That Remains Mostly Unmapped

Living cells hold many parts that work together, packed close and using little power. Knowing the 3D shapes of proteins is not enough to understand them.

Roughly 98% of human DNA is **non-coding regulatory sequence** (Measured, as the Day 22 post reports). This DNA does not build proteins. It controls when and where genes turn on. Across the many types of cells, most of its effects are still unmapped.

## How Delay Multiplies Forecast Error, Uncertainty Inflates Cooling Cost, and Precomputation Cuts Biology Compute

### Waiting Hours to Start a Forecast Lets Small Atmospheric Errors Grow Exponentially

The atmosphere is **chaotic**. That means small errors in the starting state grow fast over time. The starting error is $\delta_0$. It grows at a rate set by the **leading Lyapunov exponent** $\lambda_L$, a number that measures how fast errors grow in that system:

$$\delta(t) \approx \delta_0 \, e^{\lambda_L t}$$

In words: the error at time $t$ is about the starting error times $e$ raised to $\lambda_L$ times $t$. Here $e$ is the fixed mathematical constant used for natural growth. So the error grows by the same factor in each equal stretch of time.

Suppose the forecast system waits $\tau_{\text{lag}}$ hours to take in measurements and start a forecast. By the time the forecast starts, at $t = 0$, the error has already grown by a factor of $e^{\lambda_L \tau_{\text{lag}}}$.

#### Direct Hourly Satellite Ingestion Cuts Launch Delay From Six Hours to One Hour

SatWeave is a system that takes in satellite images directly, every hour. Compare it with NWP.

- NWP waits $\tau_{\text{NWP}} = 6\text{ hr}$ (Measured, as the Day 21 post reports).
- SatWeave waits $\tau_{\text{SatWeave}} = 1\text{ hr}$ (Measured, as the Day 21 post reports).

The growth of error before launch shrinks by this factor:

$$\frac{\delta_{\text{NWP}}(0)}{\delta_{\text{SatWeave}}(0)} = e^{\lambda_L (6 - 1)} = e^{5 \lambda_L}$$

In words: the NWP starting error divided by the SatWeave starting error equals $e$ raised to $\lambda_L$ times the 5 hours saved. The sooner the forecast starts, the less the error has grown.

There is a second gain. Many AI weather models learn only from **reanalysis grids**. These are smoothed maps that a numerical model makes from past measurements. Smoothing onto a grid adds steady, one-sided errors, called **discretization bias**. Training straight on raw satellite, radar and ground-station measurements removes that bias.

### Sparse Weather Records Force Higher Safety Margins in Fifteen-Year Cooling Designs

A data center gives off heat from its computers. That heat load is $Q_{\text{IT}}$. IT means information technology.

Many data centers cool with water that evaporates, or with a mix of methods. These work less well when the outdoor air is hot and humid. The **wet-bulb temperature** $T_{\text{wb}}(t)$ measures heat and humidity together. It is the lowest temperature that evaporating water can cool air to.

#### Cooling Plants Must Keep Rare Over-Temperature Hours Below a Strict Lifetime Risk Target

The facility lifetime is 15 years (Assumed). That is $H = 15 \times 8{,}760 = 131{,}400$ hours. In words: the lifetime in hours is 15 years times the number of hours in one year.

The cooling plant has a design rating, $T_{\text{design}}$. To stay reliable, the hourly wet-bulb temperature may go above this rating only rarely. The chance of that must be at most $\alpha_{\text{target}}$. An example target is $\alpha_{\text{target}} \le 10^{-3}$ (Assumed), meaning one hour in a thousand.

#### Higher Uncertainty in Rare Heat Extremes Directly Raises the Required Cooling Rating

A **quantile** is a value that a set share of readings stays below. Let $\hat{q}_{1-\alpha}$ be the estimated $(1-\alpha)$ quantile of wet-bulb temperature at this site. It is the temperature that readings stay below except for the share $\alpha$ of hours.

This estimate has an uncertainty, its **standard error**, written $\sigma_q(n, \Delta x)$. It depends on two things:

- $n$, the number of local readings available. This is the **sample support**. More readings shrink the error.
- $\Delta x$, the spacing between grid points in the weather model. Closer spacing shrinks the error.

Engineers add a safety margin of $z \cdot \sigma_q$, where $z$ is a chosen multiplier. This keeps the outage risk below $\alpha_{\text{target}}$ even though the estimate is uncertain:

$$T_{\text{design}} = \hat{q}_{1-\alpha} + z \cdot \sigma_q(n, \Delta x)$$

In words: the design temperature equals the estimated rare-heat level plus $z$ times its uncertainty.

#### Every Degree Added to the Cooling Safety Margin Increases Upfront Building Cost

The cost to build cooling rises as the required margin rises:

$$C_{\text{cool}}(T_{\text{design}}) = C_0 + \kappa \cdot Q_{\text{IT}} \cdot \max\!\left(0,\; T_{\text{design}} - T_{\text{base}}\right)$$

In words: cooling cost equals a fixed base cost $C_0$, plus an extra part. The extra part is a cost rate $\kappa$, times the heat load, times how far the design temperature sits above a base temperature $T_{\text{base}}$. If the design temperature is below the base, the extra part is zero.

#### Five-Kilometer Site Forecasts Shrink Uncertainty So Cooling Matches Real Local Risk

A coarse grid (large $\Delta x$) or a short local weather record (small $n$) makes $\sigma_q$ large. That forces engineers to build for the worst case.

High-resolution weather modeling for one site uses a grid of $0.05^\circ \approx 5\text{ km}$ (Measured, as the Day 21 post reports). This shrinks $\sigma_q$. Engineers can then build only the cooling they need. The real outage risk still stays below $\alpha_{\text{target}}$.

### Re-Running Large DNA Models for Every Query Wastes Compute Across Nine Billion Variants

A **single-nucleotide variant** is a change of one letter in the DNA code. The human genome has $N_{\text{var}} \approx 9 \times 10^9$ possible single-letter changes (Measured, as the Day 22 post reports).

To predict the effect of each change, the model reads a long stretch of DNA around it. That stretch is $L = 10^6$ base pairs, read one letter at a time (Measured, as the Day 22 post reports). A **base pair** is one letter of DNA on both strands.

**Inference** means running a trained model to get a prediction. If the model runs fresh for every researcher question, the cost grows with the number of questions $Q$. That cost is written $O(Q \cdot C_{\text{infer}})$. In words: it is in proportion to the number of questions times the cost of one model run.

#### Storing All Nine Billion Single-Letter DNA Variants Once Turns Repeated Model Runs Into Cheap Lookups

AlphaGenome Atlas ran the model once on all $9 \times 10^9$ variants. It stored the answers in a lookup index of 1 petabyte (Measured, as the Day 22 post reports). A petabyte is a million gigabytes. The total cost then becomes:

$$C_{\text{total}}(Q) = N_{\text{var}} \cdot C_{\text{infer}} + Q \cdot C_{\text{lookup}}$$

In words: total cost equals one model run per variant, paid once, plus one cheap lookup per question.

Looking up an answer costs far less than running the model. In symbols, $C_{\text{lookup}} \ll C_{\text{infer}}$. Once the number of questions worldwide passes $Q^* = N_{\text{var}}$, the cost per question drops by orders of magnitude. An order of magnitude is a factor of ten.

This is a standard trade-off in computer systems. You spend storage, and the speed of reading it, to avoid doing the same computation again and again.

## Measured Results Reported Directly in the Primary Weather and Biology Posts

### WeatherNext 3 and SatWeave Cut Global Rain Forecast Error by Up to Fifty Percent

These points were read directly from `Screenshot_20261223_115817_LinkedIn.jpg`, `115821`, `115824`, and `115828`. All numbers in this list are Measured, as the Day 21 post reports.

- **Taking in satellite images directly (SatWeave):** It takes in a world-wide patchwork of images from **5 geostationary satellites**. A geostationary satellite stays above one spot on the equator. The images cover **17 spectral channels**, meaning 17 bands of light. They update every **60 minutes**. It also takes in ground-station readings. This lets the model start fresh and forecast every hour, instead of waiting on 6-hour NWP analysis.
- **5× sharper detail in space:** The forecasts are roughly **5× sharper** than WeatherNext 2. Temperature and humidity at target stations are forecast at **$0.05^\circ$ (~5 km)**. Surface wind and sunlight values are forecast on a grid of **$0.1^\circ$ (~10 km)**.
- **Rain forecasts learned from real measurements:** The model trained straight on real satellite and radar measurements. It also used the **PARDIG** rainfall dataset. The **Brier score** measures error in yes-or-no rain chances. The **CRPS** (continuous ranked probability score) measures error in forecasts of how much rain falls. The post reports world-wide rain error on both cut **by up to 50%**. The comparison is against traditional models and earlier AI models.
- **Tested and in real use:** The post reports it ranked among the top world weather models on **Brightband's Operational WeatherBench**, a public scoreboard. It runs in Google Search, Maps, Gemini, Earth Engine and Google Cloud. It also feeds **Prometheus**, which helps design data centers.

### AlphaFold and AlphaGenome Map Over Two Hundred Million Structures and Nine Billion DNA Variants

These points were read directly from `Screenshot_20261223_115801_LinkedIn.jpg`, `115806`, `115809`, and `115812`. All numbers in this list are Measured, as the Day 22 post reports.

- **AlphaFold 2 and 3, the 3D shapes of molecules:** AlphaFold 2 solved the 50-year challenge of predicting protein shapes. It won a Nobel Prize. It opened a database of **over 200 million structures**. That database is used by **3+ million researchers across 190+ countries**.
- **AlphaFold 3:** It uses a **diffusion** design, a method that builds a result by removing noise step by step. It predicts shapes and how molecules bind. That covers proteins, DNA, RNA and small drug molecules, called **ligands**.
- **AlphaGenome, the gene control switches:** Roughly **98% of human DNA** is non-coding regulatory sequence. AlphaGenome reads **1-million-base DNA sequences at single-base resolution**. It predicts how a change in the DNA alters gene control.
- **AlphaGenome Atlas:** It precomputed a **1-petabyte map of all 9 billion possible single-nucleotide variants** across the human genome.
- **AlphaGenome 2:** It trained on **107+ million single-cell profiles across 68 tissues**. A single-cell profile records what one cell is doing. The model predicts how each cell type reads its DNA. That includes changes as disease progresses and as the body responds to vaccines.

## Sparse Physical Measurements Set the Core Limit—and Rapid Climate Shift, Sensor Gaps, or Multi-Variant Effects Break It

- **Basic limit:** `sample_support`. Measurements of the physical world may be few, late or too coarse. That limits how well rare extremes can be estimated. This holds for chaotic weather and for biology with many interacting parts.
- **Break point 1, a climate that keeps changing:** The rare-heat estimate uses past satellite and station readings. Future heat extremes over 15 years may shift faster than those past readings show. Then the right-sized cooling will have too little margin. The site could then break its uptime promises, its SLAs (service-level agreements).
- **Break point 2, sensor gaps and failures:** Satellite patchworks can drift out of tune. Geostationary satellites also see poorly near the poles. Models trained on raw measurements must cope with missing channels.
- **Break point 3, biology not yet measured:** The precomputed atlas covers one change at a time. It does not capture **epistatic interactions**, where several changes at once act together. It also does not cover cell states outside the 68 training tissues.

## SHA-256 Fingerprints of Every Inspected Screenshot and Local Simulation Script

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
