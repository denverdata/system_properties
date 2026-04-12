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
python3 compare_pairs.py                 # Compare pairs of spheres (default input: pair_inputs.csv)
python3 compare_pairs.py pair_inputs_cases.csv  # Same, with a specific input CSV
python3 run_sphere_cases.py              # Run a hardcoded set of sphere cases
python3 run_sphere_cases_extra.py        # Additional sphere cases, separate file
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

**Pair comparison tool** — `compare_pairs.py` reads pairs of systems from a CSV (default `pair_inputs.csv`, or pass a path as the first CLI arg), instantiates two `UniformSphere` objects per pair, and writes two transposed markdown tables (properties + ratios) to `pair_comparisons.md`. System 1 = `sys_a`, System 2 = `sys_b`, ratios oriented 1/2 throughout. Supports `[r_1_s]` / `[r_2_s]` tokens in the radius columns, which resolve to `2·G·m/c²` computed at full Decimal precision from the corresponding mass — useful for pinning a system to its own Schwarzschild radius without hand-approximating it.

**`compare_pairs.py` display conventions:**
- All calculations run at full 50-digit Decimal precision. Rounding happens only at the final display step.
- Default formatter (`format_full`): 6 significant figures, scientific E notation, via `float()` conversion so zero displays as `0.00000E+00` rather than Decimal's internal-exponent artifact.
- Gravitational-time-dilation-class rows (`format_td_ratio`): keep the leading run of 9s in the mantissa plus 5 more significant digits; fall back to full precision when there are no leading 9s. Used for rows whose values cluster close to 1.
- Failed cells (division by zero, sqrt of negative, bad parse) display as `---` via a `safe()` wrapper rather than raising.

## Critical Rules (from projectBrief.md)

These rules govern all work in this repo:

- **Full Newtonian/Keplerian equations** for all calculations — no approximations
- **Maximum precision constants** — use `Decimal` with 50-digit precision (`getcontext().prec = 50`)
- **Integer inputs are infinite precision** (e.g., `1` = `1.00000000...`)
- **Never truncate or round intermediate values** — only format at final output (scientific notation, 8 digits past decimal)
- **No unsolicited improvements** — only create/modify code per explicit user request
- **Literal interpretation** — do exactly what is asked, nothing more

### Precision notes

- **`G` is stored at 6 significant figures** (`Decimal('6.67430e-11')` in `constants.py`). Any quantity derived via `G` — including `r_s = 2GM/c²`, `gtd = sqrt(1 − 2GM/(rc²))`, and the `gravitational_time_dilation` property on `UniformSphere` — inherits a ~6-sig-fig precision floor, regardless of the 50-digit Decimal context. This becomes visible when a radius is within a few parts per million of `r_s` (e.g., near-horizon setups).
- **`D_crit` is a 6-sig-fig literal** (`Decimal('6.73295e26')` in `compare_pairs.py`), not `c²/(2G)` computed at full precision. This is deliberate — it matches `G`'s precision ceiling. The two values agree to about 1 part in 10⁸.
- **`UniformSphere` clamps `gtd = Decimal('0')`** in `uniform_sphere.py:163-169` when `r ≤ r_s` (i.e., when the sphere is at or inside its own Schwarzschild radius). Any pair-level calculation involving such a system gets the singular value straight through.
- **Ratios of same-type values strip constants.** `D_1/D_2 = D_1_norm/D_2_norm = (m_1·r_2)/(m_2·r_1)` — `D_crit` cancels in the ratio. But ratios of `gtd` values (which involve a subtraction `1 − D/D_crit` inside a square root) do *not* fully strip `G`; the precision floor persists through them.
