# Companion Frontier Brief: Optical Circuit Switches (Palomar), 800 VDC Power (OCP Mt. Diablo) & High-Level Synthesis (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Published Google Jupiter / Apollo / Palomar Optical Circuit Switch (OCS) papers (SIGCOMM 2022–2024, ISCA TPU v4/v5p/v6e architecture disclosures), Open Compute Project (OCP) 800-Volt Direct Current (800 VDC) and Project Mt. Diablo sidecar power-rack specifications (2025–2026), and Google XLS / High-Level Synthesis (HLS) toolchain disclosures.

## 1. Optical Circuit Switches (Google Project Apollo / Palomar)
- **What happens:** Traditional data-center switches convert incoming light pulses into electrical signals, route packets through silicon, and convert them back into light. Palomar Optical Circuit Switches (OCS) use tiny tilting Micro-Electro-Mechanical Systems (MEMS) mirrors to steer laser beams directly between fiber ports with zero optical-electrical-optical conversions.
- **Why it works:** Steering light directly cuts switch power draw and heat, avoids transceiver bottlenecks, and lets Google's TPU v4, v5p, and v6e supercomputers dynamically rewire 3D torus topologies around failed chips or changing training jobs in milliseconds.
- **Where it breaks (`waiting_or_movement`):** MEMS mirrors reconfigure circuits on millisecond timescales rather than per-packet nanoseconds. Traffic patterns that shift faster than mirror switching time still require electrical packet switches or careful traffic scheduling.

## 2. 800-Volt Direct Current (800 VDC) & Open Compute Project (OCP) Mt. Diablo Sidecar Power Rack
- **What happens:** Modern AI racks draw 100 kilowatts to over 500 kilowatts per cabinet. At standard 48-Volt Direct Current (48 VDC), carrying that power requires thick, heavy copper busbars that waste energy as heat (`I^2 R` resistive loss) and crowd out compute trays. Moving power distribution to 800 Volts Direct Current (800 VDC) cuts electrical current by more than 16x for the same wattage, slashing resistive loss and copper mass.
- **Why it works:** In the Open Compute Project (OCP) Mt. Diablo architecture, AC-to-DC rectifiers, high-voltage power shelves, and battery backup move out of the compute rack into a dedicated sidecar power rack feeding 400 VDC or 800 VDC busbars into adjacent liquid-cooled accelerator racks.
- **Where it breaks (`boundary_constraint`):** Higher DC voltage demands stricter electrical clearance, arc-fault protection, isolation monitoring, and technician safety interlocks across every connector and service procedure.

## 3. High-Level Synthesis (HLS), XLS & Automated Register Transfer Level (RTL) Design
- **What happens:** Writing cycle-accurate hardware in Verilog takes months of manual timing and pipeline engineering. High-Level Synthesis (HLS) toolchains such as Google XLS let engineers describe hardware behavior in higher-level languages and compile it into verified Register Transfer Level (RTL) circuits, which AI search agents can then iteratively tune.
- **Why it works:** Raising the abstraction level shrinks the code surface an AI agent must edit while keeping deterministic synthesis and formal equivalence checks in the loop.
- **Where it breaks (`feedback_or_delay`):** High-level code hides physical wire length and floorplan congestion; timing violations often appear only hours later during place-and-route.
