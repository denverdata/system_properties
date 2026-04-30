# Session Synopsis: Inertial Density Inversion, Axis-Relative Geometry, and Table Restructuring
## April 29, 2026

---

## Overview

Continuing from the prior synopsis. This session refined the conceptual framework around inertial density and axis-relative geometry, clarified the role of the (I_1/I_2)^(1/5) operation in the static-density regime, and reorganized the v2 ratio comparison table into structured groups by what each row resolves to. New formula expressions were added; redundancies were removed; the constant-mass row was reabsorbed into the component scale factors.

---

## 1. Pace of Time Is a Function of Compactness

The clean universal statement: pace of time between two systems is a function of mass-over-radius about the relevant axis. No factors, no constants required:

**(dtd_1/dtd_2)^2 = (m_1·r_2)/(m_2·r_1) = D_1/D_2**

The square root form gives the dtd ratio directly. This is the same structural form as gravitational time dilation in general — gtd computation involves the same m/r ratio against the Schwarzschild condition.

D = m/r (DeGerlia compactness, kg/m)
D_norm = D/D_crit, where D_crit = c²/(2G) ≈ 6.733×10²⁶ kg/m

---

## 2. Inertial Density as Inverted Filling

Inertial density (I/V or equivalently D up to a constant) describes mass distribution in a way that *inverts* the usual gravitational picture. Standard density fills from the core outward — gravity pulls toward the center. Inertial density behaves as if gravity were pointing outward, with a shell at the maximum radius:

- Mass accumulates at the outermost shell first
- Subsequent mass fills the next layer just inside
- The configuration that maximizes I about the axis is mass pushed to the perimeter

In the limit, all mass sits in an infinitely thin shell at r_max, giving I = m·r² (no shape factor). That's the upper bound of inertial density for a given mass and bounding radius. Real shapes achieve some fraction of that maximum depending on actual mass distribution.

So compactness in the inertial-density sense isn't matter packed at the core — it's matter pushed to the perimeter against the bounding shell.

---

## 3. Axis-Relative Geometry

The radius used in any compactness or inertial-density calculation is always:

- **Mean radius about the axis of observation**
- The radial extent of mass perpendicular to that axis
- Reflecting the actual mass distribution viewed along that axis

A disc galaxy face-on and edge-on are not the same calculation — different axes give different mean radii, different I, different D, different time dilation behavior. The mean radius is always axis-relative; the same body computed about a different axis is a different system for these purposes.

---

## 4. Geometry vs Density

Mean radius captures geometry — how mass distributes radially about the axis. Density is independent of that:

- Two systems can share the same mass and mean radius about an axis but differ in density (different volumes).
- Density plays into the calculation but isn't part of the geometric content captured by mean radius alone.
- Whether density is classified as "part of geometry" is a labeling question; what matters is that it's a separate input.

Hence the universal formula needs both terms: dtd_1/dtd_2 = (I_1/I_2)^(1/5) · (ρ_1/ρ_2)^(3/10). At equal density the second term vanishes.

---

## 5. Static Density Is the Operative Condition

The (I_1/I_2)^(1/5) operation gives the dtd ratio exactly when the two systems share density. This is the "static density" condition.

- Static density between two systems happens but is not common.
- Within natural classes where density is approximately constant (aqueous systems, biological tissues, planetary classes, atomic nuclei), the fifth-root inertia relationship is exact and broadly applicable.
- For non-static-density pairs, the universal formula's density correction (ρ_1/ρ_2)^(3/10) bridges the gap, or you can use the equal-footing transformation pathway.

---

## 6. dtd² + gtd² = 1 Is the Architectural Foundation

The two time dilation representations are complementary on a unit circle:

- dtd² + gtd² = 1
- One-to-one correspondence between dtd and gtd at any compactness
- D_norm parameterizes both: dtd = sqrt(D_norm), gtd = sqrt(1 - D_norm)

This architecture lets you switch frameworks for operations:

- dtd for ratio operations and continuity past r_s
- gtd for direct clock-rate interpretation
- D_norm as the underlying quantity

You can move calculations into dtd, do the work, then translate back to gtd when clock-time interpretation is needed.

---

## 7. Reorganized v2 Ratio Table — Five Groups

The v2 ratio comparison output is now organized into five labeled sections, each its own sub-table under a `### Group N` heading. Rows are grouped by what they resolve to.

### Group 1: Resolves to dtd_1/dtd_2

| Row | Form |
|-----|------|
| dtd_1/dtd_2 | direct |
| sqrt(D_1/D_2) | from compactness ratio |
| sqrt((m_1·r_2)/(m_2·r_1)) | pure geometric form |
| sqrt((I_1/I_2)·(r_2/r_1)³) | from inertia and radius |
| (I_1/I_2)^(1/5)·(ρ_1/ρ_2)^(3/10) | universal formula |

### Group 2: Squared dtd ratio (D_2/D_1 form)

| Row | Form |
|-----|------|
| (m_2·r_1)/(m_1·r_2) | geometric form, equals D_2/D_1 |
| (*k) D_2/D_1 | compactness ratio (inverse direction) |

### Group 3: Inertia ratios and k_i

| Row | Form |
|-----|------|
| I_1/I_2 | direct inertia ratio |
| (I_1/I_2)^(1/2) | square root |
| k_i = (ρ_1/ρ_2)^(1/5)·(r_1/r_2) | universal scale factor (density-radius form) |
| (I_1/I_2)^(1/5) | universal scale factor (inertia form) |
| (dtd_1/dtd_2)²·(r_1/r_2)³ | fundamental identity, equals I_1/I_2 |

### Group 4: gtd ratio

| Row | Form |
|-----|------|
| (*G) gtd_1/gtd_2 | direct gtd ratio |
| sqrt(1-dtd_1²)/sqrt(1-dtd_2²) | computed from dtd values |

### Group 5: Component scale factors

| Row | Form |
|-----|------|
| (*k) k_m = m_1/m_2 | mass ratio |
| (*k) k_r = r_1/r_2 | radius ratio |
| sqrt(r_2/r_1) | square root of radius ratio (inverted) |
| sqrt(m_1/m_2) | square root of mass ratio |
| sqrt(m_2²r_2/(m_1²r_1)) | constant-mass family scale form |

---

## 8. Implementation Changes

**compare_pairs_v2.py:**

- Replaced flat `RATIO_KEYS` list with `RATIO_GROUPS` — a list of `(group_name, [keys])` tuples — and derived `RATIO_KEYS` from it.
- Modified the output logic to render each group as a separate sub-table preceded by an `### Group N:` heading.
- Added new compute_row entries: `sqrt((m_1·r_2)/(m_2·r_1))` and `(m_2·r_1)/(m_1·r_2)`.
- Removed `sqrt(D_1)/sqrt(D_2)` as a numeric duplicate of `sqrt(D_1/D_2)`.

The `pair_comparisons_v2_cases.md` output now contains visible group section headers above each ratio sub-table.

---

## 9. Core Conclusions Carried Forward

1. Pace of time between two systems is a function of compactness, computable from mass and mean radius about the comparison axis. No GR machinery required to produce dtd ratio.
2. The fifth-root inertia operation (I_1/I_2)^(1/5) gives the dtd ratio exactly under static density. Beyond that condition, it's the equal-footing component of the universal formula and remains accessible via the transformation pathway.
3. Inertial density and DeGerlia compactness are the same physical quantity, differing only by a shape constant that cancels in ratios.
4. Compactness ratios are convention-invariant: D_1/D_2 = D_norm_1/D_norm_2 = C_GR_1/C_GR_2.
5. dtd is a continuous reformulation of time dilation that does not break at the Schwarzschild radius.
6. The "compact" configuration in the inertial-density sense is mass distributed at the periphery, not packed at the core — the inverse of the usual gravitational picture.
