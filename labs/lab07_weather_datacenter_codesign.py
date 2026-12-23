#!/usr/bin/env python3
"""Lab 07: Planet-Scale Weather (WeatherNext 3 SatWeave), Biology (AlphaGenome), & Prometheus Data-Center Sizing.

Deterministic Zero-GPU verification of:
  1. Chaotic initial-condition error amplification under 6-hr NWP lag vs. 1-hr SatWeave lag.
  2. 15-year (131,400-hour) data-center wet-bulb cooling sizing (Prometheus): comparing coarse
     6-hr regional grids (forced conservative overbuild) against 5 km hourly observation-driven
     forecasts (right-sized cooling capex while keeping thermal outage risk below 0.1% SLA).
  3. AlphaGenome Atlas precomputation amortization across 9 billion DNA variants.
"""
from __future__ import annotations

import json
import math
import random
from typing import Any


def simulate() -> dict[str, Any]:
    rng = random.Random(202607)

    # --- 1. Chaotic atmospheric error growth: delta(t) = delta_0 * exp(lambda_L * t) ---
    # Typical mesoscale convective Lyapunov growth rate ~ 0.18 / hour
    lambda_lyap = 0.18
    nwp_lag_hr = 6.0
    satweave_lag_hr = 1.0
    nwp_error_amp = math.exp(lambda_lyap * nwp_lag_hr)
    satweave_error_amp = math.exp(lambda_lyap * satweave_lag_hr)
    lag_error_reduction_x = nwp_error_amp / satweave_error_amp

    # --- 2. Prometheus 15-year (131,400-hour) site-specific cooling sizing ---
    # Simulate 15 years of hourly site wet-bulb temperatures (deg C) with seasonal cycle + rare heat-wave tail
    hours_15yr = 15 * 8760
    sla_max_outage_prob = 0.001  # <= 0.1% hours exceeding design wet-bulb (<= 131.4 hrs / 15 yrs)
    it_load_mw = 100.0

    # Generate deterministic 15-year ground-truth hourly wet-bulb series
    # Base seasonal wave + local diurnal variation + rare heavy-tail heat-wave excursions
    true_wb: list[float] = []
    for h in range(hours_15yr):
        day_of_year = (h // 24) % 365
        seasonal = 18.0 + 9.0 * math.sin(2.0 * math.pi * (day_of_year - 105) / 365.0)
        diurnal = 2.0 * math.sin(2.0 * math.pi * (h % 24) / 24.0)
        noise = rng.gauss(0.0, 1.8)
        # Rare multi-hour heat spike (1.2% of summer hours)
        spike = rng.expovariate(0.55) if (seasonal > 23.0 and rng.random() < 0.012) else 0.0
        true_wb.append(seasonal + diurnal + noise + spike)

    sorted_wb = sorted(true_wb)
    true_q999 = sorted_wb[int((1.0 - sla_max_outage_prob) * hours_15yr)]

    # Estimation uncertainty sigma_q (deg C) for 99.9th percentile:
    # Coarse 6-hr regional grid (~25 km): wide spatial/temporal uncertainty -> large conservative safety margin
    coarse_sigma_q = 1.95
    # SatWeave 1-hr 5 km site-specific model: tight local sample support -> small margin
    satweave_sigma_q = 0.35
    z_safety = 2.33  # 99% confidence buffer on quantile estimate

    coarse_design_wb = true_q999 + z_safety * coarse_sigma_q
    satweave_design_wb = true_q999 + z_safety * satweave_sigma_q

    coarse_outage_prob = sum(1 for x in true_wb if x > coarse_design_wb) / hours_15yr
    satweave_outage_prob = sum(1 for x in true_wb if x > satweave_design_wb) / hours_15yr

    # Cooling plant capex ($M) for 100 MW IT load: base $42M + $3.8M per deg C above 28 C design rating
    def cooling_capex_musd(design_wb: float) -> float:
        return 42.0 + 3.8 * max(0.0, design_wb - 28.0) * (it_load_mw / 100.0)

    coarse_capex = cooling_capex_musd(coarse_design_wb)
    satweave_capex = cooling_capex_musd(satweave_design_wb)
    capex_saved_musd = coarse_capex - satweave_capex
    capex_saved_pct = 100.0 * capex_saved_musd / coarse_capex

    # --- 3. AlphaGenome Atlas amortization (9B variants precomputed once into 1 PB vs. on-demand inference) ---
    n_variants = 9_000_000_000
    c_infer_unit = 1.0          # normalized compute cost per 1M-base sequence forward pass
    c_lookup_unit = 0.0001      # normalized cost per precomputed Atlas lookup
    global_research_queries = 90_000_000_000  # 10x total variants queried across global researchers
    ondemand_cost = global_research_queries * c_infer_unit
    atlas_amortized_cost = n_variants * c_infer_unit + global_research_queries * c_lookup_unit
    atlas_cost_reduction_x = ondemand_cost / atlas_amortized_cost

    metrics = {
        "nwp_6hr_error_amp": round(nwp_error_amp, 2),
        "satweave_1hr_error_amp": round(satweave_error_amp, 2),
        "lag_error_reduction_x": round(lag_error_reduction_x, 2),
        "true_15yr_q999_wetbulb_c": round(true_q999, 2),
        "coarse_design_wetbulb_c": round(coarse_design_wb, 2),
        "satweave_design_wetbulb_c": round(satweave_design_wb, 2),
        "coarse_outage_prob": round(coarse_outage_prob, 6),
        "satweave_outage_prob": round(satweave_outage_prob, 6),
        "sla_target_outage_prob": sla_max_outage_prob,
        "coarse_cooling_capex_musd": round(coarse_capex, 2),
        "satweave_cooling_capex_musd": round(satweave_capex, 2),
        "cooling_capex_saved_musd": round(capex_saved_musd, 2),
        "cooling_capex_saved_pct": round(capex_saved_pct, 2),
        "alphagenome_atlas_cost_reduction_x": round(atlas_cost_reduction_x, 2),
    }

    return {
        "lab_id": "lab07_weather_datacenter_codesign",
        "topic": "Planet-Scale Weather, Biology, and Data-Center Co-Design",
        "fundamental_limit": "sample_support",
        "metrics": metrics,
        "takeaway": (
            f"Cutting assimilation lag from 6 hr to 1 hr reduced initial chaotic error amplification by "
            f"{metrics['lag_error_reduction_x']}x, and 5 km hourly site sizing saved "
            f"${metrics['cooling_capex_saved_musd']}M ({metrics['cooling_capex_saved_pct']}%) in 100 MW cooling "
            f"capex while holding 15-year thermal outage risk ({metrics['satweave_outage_prob']:.5f}) below "
            f"the {sla_max_outage_prob} SLA target."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
