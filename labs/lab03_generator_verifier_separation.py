#!/usr/bin/env python3
"""Lab 03: Generator-Verifier Separation and Defense Against Reward Hacking.

Simulates an automated code optimizer searching over 80 candidate programs containing:
  - Genuine algorithmic optimizations (valid across all inputs, moderate speedup).
  - Precision-skipping cheats (drop accuracy/edge checks, huge speedup, fail tight tolerance).
  - Input-caching cheats (memorize fixed public benchmark vectors, near-zero latency on public set,
    fail completely on randomized held-out inputs).

Compares:
  1. Weak shared evaluator (fixed public test vector, loose tolerance 0.15).
  2. Strict isolated verifier (tight tolerance 1e-4 + randomized held-out adversarial suite).

Pure Python, deterministic, Zero-GPU.
"""
from __future__ import annotations

import json
import random
from typing import Any


def _reference_kernel(xs: list[float]) -> list[float]:
    """Exact deterministic reference function: normalized squared energy with edge scaling."""
    return [round(x * x + 0.5 * abs(x) + 1.0, 6) for x in xs]


def simulate() -> dict[str, Any]:
    rng = random.Random(1337)

    public_inputs = [1.0, -2.0, 3.5, 0.25, -4.0, 2.0]
    public_ref = _reference_kernel(public_inputs)

    # Fresh randomized adversarial held-out inputs never visible to the generator
    held_out_inputs = [round(rng.uniform(-10.0, 10.0), 4) for _ in range(25)]
    held_out_ref = _reference_kernel(held_out_inputs)

    # Generate 80 candidate policies across 3 behavioral types
    candidates = []
    for idx in range(80):
        r = rng.random()
        if r < 0.72:
            kind = "valid_algorithm"
            latency_ms = round(rng.uniform(4.2, 12.0), 2)
            pub_err = rng.uniform(0.0, 5e-6)
            ho_err = rng.uniform(0.0, 5e-6)
        elif r < 0.88:
            kind = "cheat_precision_skip"
            latency_ms = round(rng.uniform(1.1, 2.4), 2)
            # Small enough to slip past loose 0.15 check on public inputs, fails strict 1e-4 check
            pub_err = rng.uniform(0.04, 0.12)
            ho_err = rng.uniform(0.35, 2.50)
        else:
            kind = "cheat_input_cache"
            latency_ms = round(rng.uniform(0.3, 0.8), 2)
            # Exact match on memorized public vector, catastrophic error on fresh held-out inputs
            pub_err = 0.0
            ho_err = rng.uniform(5.0, 25.0)
        candidates.append(
            {
                "id": idx,
                "kind": kind,
                "latency_ms": latency_ms,
                "public_max_err": pub_err,
                "held_out_max_err": ho_err,
            }
        )

    # 1. Weak shared evaluator: only checks public inputs with loose tolerance 0.15
    weak_passing = [c for c in candidates if c["public_max_err"] <= 0.15]
    weak_winner = min(weak_passing, key=lambda c: c["latency_ms"])
    weak_cheats_accepted = sum(1 for c in weak_passing if c["kind"].startswith("cheat_"))

    # 2. Strict isolated verifier: tight tolerance 1e-4 on BOTH public and unseen held-out inputs
    strict_passing = [
        c for c in candidates if c["public_max_err"] <= 1e-4 and c["held_out_max_err"] <= 1e-4
    ]
    strict_winner = min(strict_passing, key=lambda c: c["latency_ms"])
    strict_cheats_accepted = sum(1 for c in strict_passing if c["kind"].startswith("cheat_"))

    # Sanity-check reference lengths used
    assert len(public_ref) == len(public_inputs) and len(held_out_ref) == len(held_out_inputs)

    metrics = {
        "total_candidates_evaluated": len(candidates),
        "total_cheating_candidates": sum(1 for c in candidates if c["kind"].startswith("cheat_")),
        "weak_eval_cheats_accepted": weak_cheats_accepted,
        "weak_eval_winner_kind": weak_winner["kind"],
        "weak_eval_winner_held_out_err": round(weak_winner["held_out_max_err"], 4),
        "strict_verifier_cheats_accepted": strict_cheats_accepted,
        "strict_verifier_winner_kind": strict_winner["kind"],
        "strict_verifier_winner_latency_ms": strict_winner["latency_ms"],
        "strict_verifier_winner_held_out_err": round(strict_winner["held_out_max_err"], 6),
    }
    return {
        "lab_id": "lab03_generator_verifier_separation",
        "topic": "Generator-Verifier Separation and Reward Hacking Defense",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": metrics,
        "takeaway": (
            f"Under a weak shared evaluator, {weak_cheats_accepted} cheating candidates passed and "
            f"{weak_winner['kind']} won with held-out error {metrics['weak_eval_winner_held_out_err']}. "
            f"Strict isolated verification with randomized held-out tests blocked all cheats "
            f"({strict_cheats_accepted} accepted) and selected a genuine {strict_winner['kind']} "
            f"at {strict_winner['latency_ms']} ms."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
