#!/usr/bin/env python3
"""Lab 02: Feedback Loop Crisis and Two-Stage Surrogate Verifiers.

Simulates:
  - Exact-only search: 2s AI candidate generation + 3600s (60-min) hardware sign-off simulator.
  - Surrogate-only (unsafe): 2s generation + 1s surrogate without exact sign-off (measures false-accept escapes).
  - Two-stage pipeline: 2s generation + 1s calibrated surrogate pre-screener + mandatory 3600s exact sign-off
    for candidates above threshold, within a fixed 24-hour wall-clock budget.

Pure Python, deterministic, Zero-GPU.
"""
from __future__ import annotations

import json
import random
from typing import Any


def simulate() -> dict[str, Any]:
    rng = random.Random(2026)

    budget_seconds = 24 * 3600  # 24-hour wall-clock search budget (86,400 s)
    t_gen = 2.0  # seconds for AI model to propose one candidate
    t_surrogate = 1.0  # seconds for fast Stage-1 surrogate pre-screener
    t_exact = 3600.0  # 60-minute exact hardware sign-off simulator

    true_quality_pass = 0.85  # true physical sign-off threshold
    surrogate_noise_std = 0.08  # surrogate prediction noise
    surrogate_threshold = 0.83  # Stage-1 pre-screen cutoff

    # Pre-generate a deterministic stream of 2,000 candidate designs with true scores in [0, 1]
    # Roughly ~7% of raw AI candidates are genuinely valid high-performing designs (>= 0.85)
    candidates = []
    for _ in range(2000):
        # Beta-like skew via max/average of uniforms so good designs are rare
        true_score = min(1.0, max(0.0, rng.betavariate(2.0, 5.0) * 1.15))
        surrogate_pred = true_score + rng.gauss(0.0, surrogate_noise_std)
        candidates.append((true_score, surrogate_pred))

    # 1. Exact-only sequential search
    time_used = 0.0
    exact_screened = 0
    exact_valid_found = 0
    for true_score, _ in candidates:
        if time_used + t_gen + t_exact > budget_seconds:
            break
        time_used += t_gen + t_exact
        exact_screened += 1
        if true_score >= true_quality_pass:
            exact_valid_found += 1

    # 2. Two-stage pipeline (fast surrogate pre-screen + mandatory exact sign-off)
    time_used_2s = 0.0
    two_stage_screened = 0
    two_stage_exact_runs = 0
    two_stage_valid_found = 0
    two_stage_false_accepts_caught = 0
    two_stage_false_rejects = 0
    for true_score, pred in candidates:
        if time_used_2s + t_gen + t_surrogate > budget_seconds:
            break
        time_used_2s += t_gen + t_surrogate
        two_stage_screened += 1
        if pred >= surrogate_threshold:
            if time_used_2s + t_exact > budget_seconds:
                break
            time_used_2s += t_exact
            two_stage_exact_runs += 1
            if true_score >= true_quality_pass:
                two_stage_valid_found += 1
            else:
                two_stage_false_accepts_caught += 1
        else:
            if true_score >= true_quality_pass:
                two_stage_false_rejects += 1

    # 3. Unsafe surrogate-only (skips Stage-2 exact sign-off on same screened batch)
    surrogate_only_shipped = 0
    surrogate_only_escapes = 0
    for true_score, pred in candidates[:two_stage_screened]:
        if pred >= surrogate_threshold:
            surrogate_only_shipped += 1
            if true_score < true_quality_pass:
                surrogate_only_escapes += 1

    throughput_multiplier = round(two_stage_screened / max(1, exact_screened), 2)
    escape_rate_surrogate_only = round(
        100.0 * surrogate_only_escapes / max(1, surrogate_only_shipped), 1
    )

    metrics = {
        "budget_hours": 24,
        "exact_only_candidates_screened": exact_screened,
        "exact_only_valid_designs_found": exact_valid_found,
        "two_stage_candidates_screened": two_stage_screened,
        "two_stage_exact_runs": two_stage_exact_runs,
        "two_stage_valid_designs_found": two_stage_valid_found,
        "two_stage_shipped_false_accepts": 0,
        "two_stage_false_accepts_caught_by_stage2": two_stage_false_accepts_caught,
        "two_stage_false_rejects": two_stage_false_rejects,
        "screening_throughput_multiplier": throughput_multiplier,
        "surrogate_only_false_accept_escape_pct": escape_rate_surrogate_only,
    }
    return {
        "lab_id": "lab02_feedback_loop_surrogates",
        "topic": "Feedback Loop Crisis and Two-Stage Surrogate Pre-Screening",
        "fundamental_limit": "feedback_or_delay",
        "metrics": metrics,
        "takeaway": (
            f"Over 24h with a 60-minute sign-off simulator, two-stage surrogate pre-screening "
            f"screened {two_stage_screened} candidates vs. {exact_screened} ({throughput_multiplier}x throughput) "
            f"and found {two_stage_valid_found} verified designs vs. {exact_valid_found} with 0 shipped defects; "
            f"skipping Stage-2 exact sign-off would leak {escape_rate_surrogate_only}% false accepts."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
