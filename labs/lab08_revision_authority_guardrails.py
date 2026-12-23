#!/usr/bin/env python3
"""Lab 08: AI-Native Revision Authority (L1-L4) & Runtime Fallback Guardrails.

Deterministic Zero-GPU verification of:
  1. Cheng Tan's L1-L4 Revision Authority (arXiv:2607.21659) paired with Partha Ranganathan's
     4-stage adoption ladder (Replicate -> Recombine -> Reimagine -> Reinvent).
  2. Queue stability and SLA-violation duration during an out-of-distribution (OOD) workload spike
     at L4 runtime control: comparing automated sub-second watchdog + deterministic fallback (with
     cooldown hysteresis) against human-in-the-loop paging rollback.
"""
from __future__ import annotations

import json
from typing import Any


def _run_l4_episode(
    total_steps: int,
    spike_start: int,
    spike_end: int,
    detect_plus_switch_steps: int,
    cooldown_steps: int,
    sla_queue_limit: float,
) -> dict[str, Any]:
    """Simulate 1-second ticks of a service queue under an L4 runtime policy + fallback."""
    queue = 0.0
    max_queue = 0.0
    sla_violation_steps = 0
    dropped_requests = 0.0
    queue_cap = 2500.0  # memory/timeout saturation cap

    # Policy state: "ai_l4" or "deterministic_fallback"
    mode = "ai_l4"
    breach_streak = 0
    cooldown_left = 0
    fallback_activations = 0

    for t in range(total_steps):
        in_spike = spike_start <= t < spike_end
        arrival_rate = 140.0 if in_spike else 85.0  # req/s

        # Service capacity (req/s):
        # - In-distribution: AI L4 policy outperforms static deterministic policy (135 vs 130 req/s)
        # - During OOD spike: AI L4 misallocates (80 req/s < 140 arrival!), while deterministic
        #   fallback stays safe and provisioned (155 req/s > 140 arrival).
        if mode == "ai_l4":
            service_rate = 80.0 if in_spike else 135.0
        else:
            service_rate = 155.0 if in_spike else 130.0

        queue = max(0.0, queue + arrival_rate - service_rate)
        if queue > queue_cap:
            dropped_requests += queue - queue_cap
            queue = queue_cap

        if queue > max_queue:
            max_queue = queue

        if queue > sla_queue_limit:
            sla_violation_steps += 1
            breach_streak += 1
        else:
            breach_streak = 0

        # Watchdog / rollback controller
        if mode == "ai_l4" and breach_streak >= detect_plus_switch_steps:
            mode = "deterministic_fallback"
            cooldown_left = cooldown_steps
            fallback_activations += 1
            breach_streak = 0
        elif mode == "deterministic_fallback":
            if cooldown_left > 0:
                cooldown_left -= 1
            elif queue == 0.0 and not in_spike:
                mode = "ai_l4"

    return {
        "max_queue_depth": round(max_queue, 1),
        "sla_violation_seconds": sla_violation_steps,
        "dropped_requests": round(dropped_requests, 1),
        "fallback_activations": fallback_activations,
    }


def simulate() -> dict[str, Any]:
    total_steps = 300       # 5-minute window (1-second ticks)
    spike_start = 60        # OOD spike starts at t=60s
    spike_end = 150         # OOD spike lasts 90s
    sla_queue_limit = 80.0  # SLA breached when queued backlog > 80 requests

    # Regime A: Automated L4 watchdog + deterministic fallback (2s detection+switch, 30s cooldown)
    auto_guard = _run_l4_episode(
        total_steps=total_steps,
        spike_start=spike_start,
        spike_end=spike_end,
        detect_plus_switch_steps=2,
        cooldown_steps=30,
        sla_queue_limit=sla_queue_limit,
    )

    # Regime B: Human-in-the-loop paging rollback (60s detection+paging+switch delay)
    human_paging = _run_l4_episode(
        total_steps=total_steps,
        spike_start=spike_start,
        spike_end=spike_end,
        detect_plus_switch_steps=60,
        cooldown_steps=30,
        sla_queue_limit=sla_queue_limit,
    )

    # Regime C: Unguarded L4 runtime policy (no fallback during spike)
    unguarded = _run_l4_episode(
        total_steps=total_steps,
        spike_start=spike_start,
        spike_end=spike_end,
        detect_plus_switch_steps=9999,
        cooldown_steps=0,
        sla_queue_limit=sla_queue_limit,
    )

    # Revision Authority x Adoption Ladder mapping summary
    authority_stages = {
        "L1_design": "Reinvent",
        "L2_implementation": "Replicate",
        "L3_policy": "Recombine",
        "L4_runtime": "Reimagine",
    }

    sla_reduction_vs_human_x = round(
        human_paging["sla_violation_seconds"] / max(auto_guard["sla_violation_seconds"], 1), 2
    )
    queue_reduction_vs_human_x = round(
        human_paging["max_queue_depth"] / max(auto_guard["max_queue_depth"], 1.0), 2
    )

    metrics = {
        "auto_guard_max_queue": auto_guard["max_queue_depth"],
        "auto_guard_sla_violation_s": auto_guard["sla_violation_seconds"],
        "auto_guard_dropped_reqs": auto_guard["dropped_requests"],
        "human_paging_max_queue": human_paging["max_queue_depth"],
        "human_paging_sla_violation_s": human_paging["sla_violation_seconds"],
        "human_paging_dropped_reqs": human_paging["dropped_requests"],
        "unguarded_max_queue": unguarded["max_queue_depth"],
        "unguarded_sla_violation_s": unguarded["sla_violation_seconds"],
        "unguarded_dropped_reqs": unguarded["dropped_requests"],
        "sla_violation_reduction_vs_human_x": sla_reduction_vs_human_x,
        "peak_queue_reduction_vs_human_x": queue_reduction_vs_human_x,
        "authority_ladder_levels": len(authority_stages),
    }

    return {
        "lab_id": "lab08_revision_authority_guardrails",
        "topic": "AI-Native Revision Authority and Maturity Stages",
        "fundamental_limit": "feedback_or_delay",
        "metrics": metrics,
        "takeaway": (
            f"Cutting L4 fallback feedback delay from 60 s (human paging) to 2 s (automated watchdog) "
            f"reduced peak queue backlog from {metrics['human_paging_max_queue']} to "
            f"{metrics['auto_guard_max_queue']} ({metrics['peak_queue_reduction_vs_human_x']}x lower), "
            f"cut SLA violation time from {metrics['human_paging_sla_violation_s']} s to "
            f"{metrics['auto_guard_sla_violation_s']} s ({metrics['sla_violation_reduction_vs_human_x']}x lower), "
            f"and eliminated all {metrics['human_paging_dropped_reqs']} dropped requests."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
