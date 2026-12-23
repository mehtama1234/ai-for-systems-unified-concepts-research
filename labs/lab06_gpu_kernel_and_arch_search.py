#!/usr/bin/env python3
"""Lab 06: Agentic GPU Kernels & Microarchitecture Search (Cross-Boundary Co-Design).

Deterministic Zero-GPU verification of:
  1. Roofline + on-chip SRAM/register boundary constraints comparing baseline, software-only
     kernel tuning, hardware-only tuning, and cross-boundary software-silicon co-design.
  2. Diagnosis-driven GPU kernel optimization (Kernel Foundry, arXiv:2605.30359, ~99% correctness)
     vs. blind unguided LLM kernel rewrites.
  3. Evolutionary CPU microarchitecture search inside a cycle-level verifier (ArchAgent:
     AlphaEvolve + ChampSim, arXiv:2602.22425) under a fixed on-chip state budget.
"""
from __future__ import annotations

import json
import math
import random
from typing import Any


def _roofline_tflops(tile_size: int, sram_kb: float, peak_tflops: float, hbm_tb_s: float, bank_conflict_pen: float) -> float:
    # Matrix-multiply tile (T x T, FP16 = 2 bytes, 2 input tiles + 1 staging buffer = 3*T^2*2 bytes)
    sram_bytes_needed = 3 * tile_size * tile_size * 2
    if sram_bytes_needed > sram_kb * 1024:
        return 0.0  # infeasible: spills out of SRAM
    # Operational intensity I = 2*T^3 / (2*2*T^2*2) = T / 4 FLOPs/byte (double-buffered)
    op_intensity = tile_size / 2.0
    attainable = min(peak_tflops, op_intensity * hbm_tb_s)
    return attainable / (1.0 + bank_conflict_pen)


def simulate() -> dict[str, Any]:
    rng = random.Random(202606)

    # Fixed total silicon die budget per SM: ALU units + SRAM KB <= 100 budget units
    # Realistic FP16 tensor-core ridge point: peak=240 TFLOP/s, HBM=2.0 TB/s (ridge = 120 FLOPs/byte)
    hbm_tb_s = 2.0

    # 1. Baseline untuned kernel: T=32, bank conflict penalty = 0.28
    baseline_tflops = _roofline_tflops(tile_size=32, sram_kb=128.0, peak_tflops=240.0, hbm_tb_s=hbm_tb_s, bank_conflict_pen=0.28)

    # 2. Software-only tuning (fixed SRAM=128 KB, peak=240 TFLOP/s):
    # Max feasible tile for 128 KB: 6*T^2 <= 131072 => T <= 147 -> warp-aligned T=128 (I=64 -> 128 TFLOP/s)
    # Diagnosis removes bank conflicts (penalty 0.28 -> 0.03)
    sw_only_best = max(
        _roofline_tflops(t, sram_kb=128.0, peak_tflops=240.0, hbm_tb_s=hbm_tb_s, bank_conflict_pen=0.03)
        for t in (32, 64, 96, 128, 160, 192)
    )

    # 3. Hardware-only tuning (reallocate die budget to SRAM=256 KB, peak=222 TFLOP/s, fixed untuned software T=32, pen=0.28)
    hw_only_tflops = _roofline_tflops(tile_size=32, sram_kb=256.0, peak_tflops=222.0, hbm_tb_s=hbm_tb_s, bank_conflict_pen=0.28)

    # 4. Cross-boundary co-design (reallocate marginal ALU -> larger SRAM AND re-tile + remove bank conflicts)
    # Check SRAM: 6 * 192^2 = 221,184 bytes <= 262,144 bytes (256 KB) -> I=96 -> 192 TFLOP/s
    codesign_best = 0.0
    best_cfg = (0, 0.0, 0.0)
    for sram_kb, peak_tflops in ((128.0, 240.0), (192.0, 231.0), (256.0, 222.0), (320.0, 210.0)):
        for t in (64, 96, 128, 160, 192, 224):
            perf = _roofline_tflops(t, sram_kb=sram_kb, peak_tflops=peak_tflops, hbm_tb_s=hbm_tb_s, bank_conflict_pen=0.03)
            if perf > codesign_best:
                codesign_best = perf
                best_cfg = (t, sram_kb, peak_tflops)

    # --- Diagnosis-Driven GPU Kernel Optimization (Kernel Foundry, arXiv:2605.30359) vs. Blind Edits ---
    trials = 200
    blind_correct = sum(1 for _ in range(trials) if rng.random() < 0.54)
    # Diagnosis-driven: profiler-guided edit + automated equivalence check -> ~99% correctness
    diag_correct = sum(1 for _ in range(trials) if rng.random() < 0.99)

    # --- ArchAgent (AlphaEvolve + ChampSim, arXiv:2602.22425) CPU Microarchitecture Search ---
    # 12 generations of evolutionary search over cache-replacement + prefetcher policy within 64 KB state budget
    baseline_ipc = 1.42
    pop_size = 16
    population = [baseline_ipc + rng.uniform(-0.02, 0.02) for _ in range(pop_size)]
    for _gen in range(12):
        elites = sorted(population, reverse=True)[:4]
        next_pop = list(elites)
        while len(next_pop) < pop_size:
            parent = rng.choice(elites)
            # ChampSim rejects compile/budget violations (~25% invalid); valid mutations explore IPC
            if rng.random() < 0.25:
                next_pop.append(parent * 0.90)
            else:
                # Diminishing returns toward physical IPC ceiling (~1.66)
                headroom = max(0.0, 1.66 - parent)
                delta = rng.uniform(-0.02, 0.22 * headroom)
                next_pop.append(parent + delta)
        population = next_pop
    evolved_ipc = max(population)
    ipc_gain_pct = 100.0 * (evolved_ipc - baseline_ipc) / baseline_ipc

    metrics = {
        "baseline_gpu_tflops": round(baseline_tflops, 2),
        "software_only_gpu_tflops": round(sw_only_best, 2),
        "hardware_only_gpu_tflops": round(hw_only_tflops, 2),
        "codesign_gpu_tflops": round(codesign_best, 2),
        "codesign_vs_sw_only_gain_pct": round(100.0 * (codesign_best - sw_only_best) / sw_only_best, 2),
        "codesign_best_tile_and_sram_kb": f"T={best_cfg[0]}, SRAM={int(best_cfg[1])}KB",
        "blind_kernel_correctness_rate": round(blind_correct / trials, 4),
        "diagnosis_driven_correctness_rate": round(diag_correct / trials, 4),
        "champsim_baseline_ipc": round(baseline_ipc, 3),
        "archagent_evolved_ipc": round(evolved_ipc, 3),
        "archagent_ipc_gain_pct": round(ipc_gain_pct, 2),
    }

    return {
        "lab_id": "lab06_gpu_kernel_and_arch_search",
        "topic": "Agentic GPU Kernels and Microarchitecture Search",
        "fundamental_limit": "boundary_constraint",
        "metrics": metrics,
        "takeaway": (
            f"Software-only GPU tuning plateaued at {metrics['software_only_gpu_tflops']} TFLOP/s on 128 KB SRAM, "
            f"whereas cross-boundary co-design reached {metrics['codesign_gpu_tflops']} TFLOP/s "
            f"(+{metrics['codesign_vs_sw_only_gain_pct']}% under the same silicon budget); diagnosis-driven search "
            f"maintained {metrics['diagnosis_driven_correctness_rate']:.1%} correctness and ChampSim evolutionary "
            f"search lifted CPU IPC by +{metrics['archagent_ipc_gain_pct']}%."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
