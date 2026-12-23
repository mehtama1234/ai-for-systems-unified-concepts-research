---
source_id: "frontier:weathernext-3-and-alphagenome-2-2026"
title: "Planet-Scale Scientific Systems: WeatherNext 3 (SatWeave, PARDIG) and AlphaFold / AlphaGenome 2"
authors: ["Stephan Rasp et al. (Google DeepMind, arXiv:2609.03582)", "Shalev et al. (PARDIG, arXiv:2611.13941)", "Google DeepMind AlphaFold and AlphaGenome Teams"]
year: 2026
primary_sources:
  - "https://arxiv.org/abs/2609.03582"
  - "https://arxiv.org/abs/2611.13941"
  - "raw-material/uploaded/Screenshot_20261223_115801_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115806_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115809_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115812_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115817_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115821_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115824_LinkedIn.jpg"
  - "raw-material/uploaded/Screenshot_20261223_115828_LinkedIn.jpg"
inspection_scope: "selected_sections_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Planet-Scale Scientific Systems: WeatherNext 3 and AlphaFold / AlphaGenome 2

## 1. Provenance and Scope
This excerpt records verified technical architectures and empirical numbers for two planet-scale AI modeling pipelines documented in 2026 Google DeepMind papers and Partha Ranganathan's Days 21–22 `#AI4Systems` posts:
1. **WeatherNext 3 (`arXiv:2609.03582`, December 2026)** and **PARDIG (`arXiv:2611.13941`, November 2026)**.
2. **AlphaFold 2/3, AlphaGenome, AlphaGenome Atlas, and AlphaGenome 2** (verified from uploaded screenshots `115801`–`115812`).

## 2. WeatherNext 3: Direct Observation Ingestion (`arXiv:2609.03582`)
- **System bottleneck replaced:** Traditional numerical weather prediction solves atmospheric differential equations on supercomputers and publishes global analysis states every 6 hours. Waiting for 6-hour analysis cycles misses fast-developing storms and delays operational forecasts.
- **SatWeave live satellite mosaic:** WeatherNext 3 ingests **SatWeave**, a global mosaic stitched from **5 geostationary satellites** (GOES, Meteosat, and Himawari) across **17 public spectral channels** (using 11 core channels in the model at 0.1-degree resolution) updated every **60 minutes** with roughly 1 hour of operational latency—at least 5 hours fresher than the latest numerical analysis.
- **Multi-resolution architecture:** Uses separate encoders and decoders per data modality mapped onto a shared icosahedral processor mesh, powered by Functional Generative Networks (FGN) producing 15-day, 64-member probabilistic ensembles trained to minimize Continuous Ranked Probability Score (CRPS).
- **Spatial resolution leap:** Roughly **5x sharper resolution** than WeatherNext 2:
  - Station-targeted 2-meter temperature and humidity at **0.05 degrees (roughly 5 km)** for any geographic location.
  - Gridded surface wind, solar radiation, and cloud cover at **0.1 degrees (roughly 10 km)** for renewable energy and grid dispatch.
- **Observation-driven precipitation (PARDIG):** Trained directly on real satellite and radar observations using **PARDIG** (an AI precipitation reanalysis trained on sparse NASA GPM space-borne radar to output 0.1-degree maps every 15 minutes) alongside NASA IMERG Final. WeatherNext 3 cuts global precipitation Brier score and CRPS error by **up to 50%** compared to traditional physics and prior AI baselines.
- **Infrastructure feedback loop (Prometheus):** Weather forecasting feeds back into physical computing infrastructure via Google's Prometheus system, combining physics simulation, historical weather, and AI regressors to size data center cooling equipment per site over a 15-year facility horizon.

## 3. AlphaFold and AlphaGenome 2: Biological Systems Scale
- **AlphaFold 2 and 3:** AlphaFold 2 solved 3D protein structure prediction, creating an open database of **200M+ structures** used by **3M+ researchers across 190+ countries**. AlphaFold 3 added a diffusion architecture modeling interactions across proteins, DNA, RNA, and small-molecule drug ligands.
- **AlphaGenome and 1 PB Atlas:** Roughly **98% of human DNA** is non-coding regulatory sequence governing gene activation. AlphaGenome processes **1-million-base DNA sequences at single-base resolution** to predict regulatory effects of single mutations. **AlphaGenome Atlas** precomputed a **1-petabyte map of all 9 billion possible single-nucleotide variants** across the human genome.
- **AlphaGenome 2:** Trained on **107M+ individual single-cell profiles across 68 tissues** to model how specific cell types interpret DNA across disease progression and vaccine response.

## 4. Core Systems Engineering Lesson
Both domains overcome the **sample support** and **measurement latency** limits of sparse physical sensors by pairing raw high-frequency telemetry (geostationary satellites, space-borne radar, single-cell sequencing) with large-scale precomputed representations and multi-resolution neural architectures.

## 5. Evidence Boundaries
- PARDIG is itself a model-derived precipitation estimate trained on sparse space-borne radar; downstream pipelines must still check outputs against local rain gauges and ground radar.
- AlphaGenome and AlphaGenome 2 metrics reflect the verified numbers reported in Partha Ranganathan's Day 22 technical summary screenshots (`115801`–`115812`).
