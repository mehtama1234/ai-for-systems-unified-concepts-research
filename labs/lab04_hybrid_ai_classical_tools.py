#!/usr/bin/env python3
"""Lab 04: Tacit Knowledge Problem and Hybrid AI + Classical Safety Guards.

Simulates a request admission & concurrency controller across 200 time steps
including calm traffic and sudden bursty traffic spikes, where an undocumented
site-specific tail-latency SLO (p99 <= 50 ms) must never be breached.

Compares:
  1. Classical conservative static controller: fixed low admission cap (72 req/s) ->
     0 SLO violations, but leaves substantial throughput unused during calm and moderate loads.
  2. Pure end-to-end AI tuner: trained on calm logs where admitting 100% of traffic was safe,
     pushes admission up to 99 req/s -> high throughput, but breaches the 50 ms tail-latency
     cliff repeatedly during traffic bursts.
  3. Hybrid AI proposer + classical deterministic safety guard: accepts AI proposals during calm
     traffic and dynamically clamps admission to the exact queueing-law safe envelope (86 req/s)
     during bursts -> 0 SLO violations and higher throughput than the static conservative baseline.

Pure Python, deterministic, Zero-GPU.
"""
from __future__ import annotations

import json
import random
from typing import Any


def _step_server(admitted_rate: float, capacity: float) -> tuple[float, float]:
    """Compute served throughput and p99 tail latency (ms) via M/M/1 queueing physics."""
    served = min(admitted_rate, capacity)
    util = min(0.992, admitted_rate / capacity)
    # Base service time (12 ms) + queueing blowup 5.0 / (1 - util)
    p99_latency_ms = 12.0 + (5.0 / max(0.008, 1.0 - util))
    return served, p99_latency_ms


def simulate() -> dict[str, Any]:
    rng = random.Random(9001)

    steps = 200
    capacity = 100.0
    slo_p99_limit_ms = 50.0
    # Exact analytical safe admission ceiling where 12 + 5 / (1 - u) <= 50 => u <= 1 - 5/38 = 0.8684
    safe_admission_cap = 86.0

    # Generate workload: calm/moderate baseline (62-84 req/s) with 5 sudden burst spikes (92-104 req/s)
    arrivals = []
    burst_windows = {(30, 38), (75, 83), (115, 124), (150, 158), (180, 188)}
    for t in range(steps):
        in_burst = any(a <= t <= b for a, b in burst_windows)
        if in_burst:
            arrivals.append(round(rng.uniform(92.0, 104.0), 2))
        else:
            arrivals.append(round(rng.uniform(62.0, 84.0), 2))

    def run_controller(mode: str) -> dict[str, Any]:
        total_served = 0.0
        slo_violations = 0
        max_p99 = 0.0
        clamped_steps = 0

        for lam in arrivals:
            if mode == "classical_conservative":
                # Fixed conservative static cap leaving wide 28% headroom
                admitted = min(lam, 72.0)
            elif mode == "pure_ai":
                # Trained on calm traffic: admits aggressively up to 99 req/s to maximize throughput
                admitted = min(lam, 99.0)
            elif mode == "hybrid_guarded":
                # AI proposes aggressive admission; classical deterministic guard clamps to safe_admission_cap
                ai_proposal = min(lam, 99.0)
                if ai_proposal > safe_admission_cap:
                    admitted = safe_admission_cap
                    clamped_steps += 1
                else:
                    admitted = ai_proposal
            else:
                raise ValueError(mode)

            served, p99_ms = _step_server(admitted, capacity)
            total_served += served
            if p99_ms > max_p99:
                max_p99 = p99_ms
            if p99_ms > slo_p99_limit_ms:
                slo_violations += 1

        return {
            "mean_throughput": round(total_served / steps, 2),
            "slo_violations": slo_violations,
            "max_p99_ms": round(max_p99, 2),
            "clamped_steps": clamped_steps,
        }

    classical = run_controller("classical_conservative")
    pure_ai = run_controller("pure_ai")
    hybrid = run_controller("hybrid_guarded")

    metrics = {
        "steps_simulated": steps,
        "slo_p99_limit_ms": slo_p99_limit_ms,
        "classical_mean_throughput": classical["mean_throughput"],
        "classical_slo_violations": classical["slo_violations"],
        "classical_max_p99_ms": classical["max_p99_ms"],
        "pure_ai_mean_throughput": pure_ai["mean_throughput"],
        "pure_ai_slo_violations": pure_ai["slo_violations"],
        "pure_ai_max_p99_ms": pure_ai["max_p99_ms"],
        "hybrid_mean_throughput": hybrid["mean_throughput"],
        "hybrid_slo_violations": hybrid["slo_violations"],
        "hybrid_max_p99_ms": hybrid["max_p99_ms"],
        "hybrid_clamped_steps": hybrid["clamped_steps"],
        "hybrid_throughput_gain_vs_classical_pct": round(
            100.0
            * (hybrid["mean_throughput"] - classical["mean_throughput"])
            / classical["mean_throughput"],
            1,
        ),
    }
    return {
        "lab_id": "lab04_hybrid_ai_classical_tools",
        "topic": "Tacit Knowledge Problem and Hybrid AI + Classical Safety Guards",
        "fundamental_limit": "information",
        "metrics": metrics,
        "takeaway": (
            f"Pure end-to-end AI breached the {slo_p99_limit_ms} ms tail-latency bound "
            f"{pure_ai['slo_violations']} times (peaking at {pure_ai['max_p99_ms']} ms) during bursts. "
            f"Wrapping AI proposals in a classical guard clamped {hybrid['clamped_steps']} burst steps, "
            f"achieving {hybrid['slo_violations']} SLO violations (max {hybrid['max_p99_ms']} ms) "
            f"while lifting mean throughput +{metrics['hybrid_throughput_gain_vs_classical_pct']}% over the conservative baseline."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
