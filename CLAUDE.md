# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Newtonian physics modeling library using Python's `Decimal` type for high-precision calculations. Models three system types: uniform orbital systems (two-body), uniform spheres, and uniform discs. Each system computes derived physical properties from input parameters.

## Running Code

```bash
python3 main.py                          # Run full demo (all three system types)
python3 orbital_system.py                # Run orbital system standalone
python3 uniform_sphere.py                # Run sphere standalone
python3 uniform_disc.py                  # Run disc standalone
python3 property_getters_setters_test.py # Test property modification/recalculation
python3 precision_test.py                # Verify high-precision calculations
python3 custom_input_test.py             # Custom input validation tests
```

No formal test framework — tests are standalone scripts run directly with `python3`. No requirements.txt; dependencies are managed manually in a local venv.

## Architecture

**Class hierarchy:** `BasePhysicalSystem` → `UniformOrbitalSystem`, `UniformSphere`, `UniformDisc`

- `base_system.py` — Abstract base providing `_to_decimal()`, `_format_output()`, property dict management, data series generation, and CSV export
- `orbital_system.py` — Two-body orbital system (inputs: m1, m2, r1, r2, r_o, optional rfreq1/rfreq2). Computes ~20+ properties including barycenter, orbital period, Schwarzschild radii, gravitational time dilation
- `uniform_sphere.py` — Solid sphere (inputs: radius, mass, optional rfreq). Computes volume, density, moment of inertia, surface gravity, escape velocity
- `uniform_disc.py` — Flat disc (inputs: radius, thickness, mass, rfreq). Computes moment of inertia, angular momentum, rotational KE
- `constants.py` — Physical constants at 50-digit Decimal precision (G, PI, c, Bohr radius)
- `utils.py` — Decimal conversion and scientific notation formatting

**Data pipeline files** (`*_dataprep.py`, `*_plotter.py`, `*_properties.py`) generate parameter-variation datasets and plots. Output goes to `data/` (CSV) and `plots/` (PNG).

## Critical Rules (from projectBrief.md)

These rules govern all work in this repo:

- **Full Newtonian/Keplerian equations** for all calculations — no approximations
- **Maximum precision constants** — use `Decimal` with 50-digit precision (`getcontext().prec = 50`)
- **Integer inputs are infinite precision** (e.g., `1` = `1.00000000...`)
- **Never truncate or round intermediate values** — only format at final output (scientific notation, 8 digits past decimal)
- **No unsolicited improvements** — only create/modify code per explicit user request
- **Literal interpretation** — do exactly what is asked, nothing more
