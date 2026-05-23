"""
Compare pairs of uniform spheres (v2).

Reads pairs from pair_inputs.csv. For each pair, instantiates two
UniformSphere objects in the order they appear in the CSV (system 1 =
sys_a, system 2 = sys_b), retrieves values from the spheres, computes a
row of comparison values, and writes the result as a markdown table to
pair_comparisons_v2.md (and prints it to stdout).

All ratios are oriented system_1 / system_2, in that order, throughout.

#todo: the above note is incorrect. They are oruebted in order in csv.Or reflectign the larger value as denominator
"""

import csv
import sys
from decimal import Decimal, getcontext
import constants
from uniform_sphere import UniformSphere

getcontext().prec = 50


def resolve_radius_token(value, sys_a_mass, sys_b_mass):
    """Substitute [r_1_s] / [r_2_s] tokens (optionally with a decimal
    multiplier) with the corresponding Schwarzschild radius computed at
    full Decimal precision from the referenced mass.

    Supported syntax:
        [r_1_s]                -> r_s for sys_a
        [r_2_s]                -> r_s for sys_b
        [r_1_s * <number>]     -> r_s for sys_a times <number>
        [<number> * r_1_s]     -> <number> times r_s for sys_a
        (same for r_2_s)

    Whitespace around the operator is allowed. Bad syntax falls through
    unchanged (downstream parsing will then fail gracefully).
    """
    if not isinstance(value, str):
        return value
    stripped = value.strip()
    if not (stripped.startswith('[') and stripped.endswith(']')):
        return value

    inner = stripped[1:-1].strip()


    def rs_for(token):
        if token == 'r_1_s':
            m = sys_a_mass
        elif token == 'r_2_s':
            m = sys_b_mass
        else:
            return None
        tmp = UniformSphere('1', m)
        return tmp._properties['schwarzschild_radius']

    # Plain token, no multiplier
    if '*' not in inner:
        resolved = rs_for(inner)
        return resolved if resolved is not None else value

    # Token with a single multiplier
    parts = [p.strip() for p in inner.split('*')]
    if len(parts) != 2:
        return value

    left, right = parts
    if left in ('r_1_s', 'r_2_s'):
        token_val = rs_for(left)
        number_str = right
    elif right in ('r_1_s', 'r_2_s'):
        token_val = rs_for(right)
        number_str = left
    else:
        return value

    try:
        number = Decimal(number_str)
    except Exception:
        return value

    return token_val * number

DEFAULT_INPUT_FILE = 'pair_inputs.csv'

def format_full(value):
    """Format value to 30 significant figures in scientific E notation."""
    val = Decimal(value)
    if val == 0:
        return f"{float(val):.29E}"
    return f"{val:.29E}"


def format_td_ratio(value):
    """Format gravitational time-dilation ratio.

    Only applies the 'leading 9s + 5 digits' rule when the value is a
    fraction approaching 1 — specifically, when val is in [0.9, 1). In
    that range the decimal form literally starts "0.9…" and the leading
    run of 9s is meaningful. For any other value (>= 1, < 0.9, zero,
    negative, or near-zero with artifactual mantissa 9s), fall back to
    format_full.
    """
    val = Decimal(value)
    if not (val >= Decimal('0.9') and val < Decimal('1')):
        return format_full(val)

    s = f"{val:.50E}"
    mantissa_str, _ = s.split('E')
    digits_only = mantissa_str.lstrip('-+').replace('.', '')
    nines_count = 0
    for c in digits_only:
        if c == '9':
            nines_count += 1
        else:
            break
    sig_figs = max(min(nines_count + 5, 50), 20)
    return f"{val:.{sig_figs - 1}E}"


def safe(fn, fmt=None):
    """Run fn() and format result, returning '---' on any failure."""
    if fmt is None:
        fmt = format_full
    try:
        return fmt(fn())
    except Exception:
        return '---'


def compute_row(sys_a_radius, sys_a_mass, sys_b_radius, sys_b_mass):
    """Build the dict of column values for one pair.

    System 1 = sys_a, System 2 = sys_b. All ratios oriented 1/2.
    dtd (DeGerlia time dilation) = sqrt(D / D_crit). Always real, no
    reshuffling needed — works past the Schwarzschild radius.
    """
    try:
        s1 = UniformSphere(sys_a_radius, sys_a_mass)
        s2 = UniformSphere(sys_b_radius, sys_b_mass)
    except Exception:
        return {key: '---' for key in ROW_KEYS}

    rho1 = s1._properties['density']
    rho2 = s2._properties['density']
    I1 = s1._properties['moment_of_inertia']
    I2 = s2._properties['moment_of_inertia']
    D1 = s1._properties['degerlia_compactness']
    D2 = s2._properties['degerlia_compactness']
    Dn1 = s1._properties['degerlia_compactness_norm']
    Dn2 = s2._properties['degerlia_compactness_norm']
    rs1 = s1._properties['schwarzschild_radius']
    rs2 = s2._properties['schwarzschild_radius']
    gtd1 = s1._properties['gravitational_time_dilation']
    gtd2 = s2._properties['gravitational_time_dilation']

    m1 = s1.mass
    r1 = s1.radius
    m2 = s2.mass
    r2 = s2.radius

    # DeGerlia time dilation: dtd = sqrt(D_norm)
    dtd1 = Dn1.sqrt()
    dtd2 = Dn2.sqrt()

    return {
        'm_1 (kg)': safe(lambda: m1),
        'm_2 (kg)': safe(lambda: m2),
        'r_1 (m)': safe(lambda: r1),
        'r_2 (m)': safe(lambda: r2),
        'ρ_1 (kg/m³)': safe(lambda: rho1),
        'ρ_2 (kg/m³)': safe(lambda: rho2),
        'I_1 (kg·m²)': safe(lambda: I1),
        'I_2 (kg·m²)': safe(lambda: I2),
        'D_1 (kg/m)': safe(lambda: D1),
        'D_2 (kg/m)': safe(lambda: D2),
        'D_1_norm': safe(lambda: Dn1),
        'D_2_norm': safe(lambda: Dn2),
        'r_s_1 (m)': safe(lambda: rs1),
        'r_s_2 (m)': safe(lambda: rs2),
        'gtd_1': safe(lambda: gtd1),
        'gtd_2': safe(lambda: gtd2),
        'dtd_1': safe(lambda: dtd1),
        'dtd_2': safe(lambda: dtd2),
        'I_1/I_2': safe(lambda: I1 / I2),
        'I_2/I_1': safe(lambda: I2 / I1),
        '(I_1/I_2)^(1/2)': safe(lambda: (I1 / I2).sqrt()),
        '(I_2/I_1)^(1/2)': safe(lambda: (I2 / I1).sqrt()),
        '(I_1/I_2)^(1/5)': safe(lambda: (I1 / I2) ** (Decimal('1') / Decimal('5'))),
        '(I_2/I_1)^(1/5)': safe(lambda: (I2 / I1) ** (Decimal('1') / Decimal('5'))),
        '(*k) D_2/D_1': safe(lambda: D2 / D1),
        '(*k) D_1/D_2': safe(lambda: D1 / D2),
        '(*G) gtd_1/gtd_2': safe(lambda: gtd1 / gtd2),
        'dtd_1/dtd_2': safe(lambda: dtd1 / dtd2),
        '(I_1/I_2)^(1/5)*(ρ_1/ρ_2)^(3/10)': safe(lambda: (I1 / I2) ** (Decimal('1') / Decimal('5')) * (rho1 / rho2) ** (Decimal('3') / Decimal('10'))),
        '(I_2/I_1)^(1/5)*(ρ_1/ρ_2)^(3/10)': safe(lambda: (I2 / I1) ** (Decimal('1') / Decimal('5')) * (rho1 / rho2) ** (Decimal('3') / Decimal('10'))),
        '(*k) k_m=m_1/m_2': safe(lambda: m1 / m2),
        '(*k) k_r=r_1/r_2': safe(lambda: r1 / r2),
        'r_2/r_1': safe(lambda: r2 / r1),
        '(I_1/I_2)*(r_2/r_1)³': safe(lambda: (I1 / I2) * (r2 / r1) ** 3),
        'sqrt(D_1/D_2)': safe(lambda: (Dn1 / Dn2).sqrt()),
        'sqrt(r_2/r_1)': safe(lambda: (r2 / r1).sqrt()),
        'sqrt(m_1/m_2)': safe(lambda: (m1 / m2).sqrt()),
        'sqrt((m_1·r_2)/(m_2·r_1))': safe(lambda: ((m1 * r2) / (m2 * r1)).sqrt()),
        '(m_2·r_1)/(m_1·r_2)': safe(lambda: (m2 * r1) / (m1 * r2)),
        '(m_1·r_2)/(m_2·r_1)': safe(lambda: (m1 * r2) / (m2 * r1)),
        '(dtd_1/dtd_2)²*(r_1/r_2)³': safe(lambda: (dtd1 / dtd2) ** 2 * (r1 / r2) ** 3),
        'sqrt(m_2²r_2/(m_1²r_1))': safe(lambda: (m2 ** 2 * r2 / (m1 ** 2 * r1)).sqrt()),
        'sqrt((I_1/I_2)*(r_2/r_1)³)': safe(lambda: ((I1 / I2) * (r2 / r1) ** 3).sqrt()),
        'sqrt((I_2/I_1)*(r_2/r_1)³)': safe(lambda: ((I2 / I1) * (r2 / r1) ** 3).sqrt()),
        'sqrt(1-dtd_1²)/sqrt(1-dtd_2²)': safe(lambda: (Decimal('1') - dtd1 ** 2).sqrt() / (Decimal('1') - dtd2 ** 2).sqrt()),
        'k_i=(ρ_1/ρ_2)^(1/5)*(r_1/r_2)': safe(lambda: (rho1 / rho2) ** (Decimal('1') / Decimal('5')) * (r1 / r2)),
    }


PROPERTY_KEYS = [
    'm_1 (kg)',
    'm_2 (kg)',
    'r_1 (m)',
    'r_2 (m)',
    'ρ_1 (kg/m³)',
    'ρ_2 (kg/m³)',
    'I_1 (kg·m²)',
    'I_2 (kg·m²)',
    'D_1 (kg/m)',
    'D_2 (kg/m)',
    'D_1_norm',
    'D_2_norm',
    'r_s_1 (m)',
    'r_s_2 (m)',
    'gtd_1',
    'gtd_2',
    'dtd_1',
    'dtd_2',
]

RATIO_GROUPS = [
    ('Group 1: Resolves to dtd_1/dtd_2', [
        'dtd_1/dtd_2',
        'sqrt(D_1/D_2)',
        'sqrt((m_1·r_2)/(m_2·r_1))',
        'sqrt((I_1/I_2)*(r_2/r_1)³)',
        '(I_1/I_2)^(1/5)*(ρ_1/ρ_2)^(3/10)',
    ]),
    ('Group 2: Squared dtd ratio (D_2/D_1 form)', [
        '(m_2·r_1)/(m_1·r_2)',
        '(m_1·r_2)/(m_2·r_1)',
        '(*k) D_2/D_1',
        '(*k) D_1/D_2',
        '(I_1/I_2)*(r_2/r_1)³',
    ]),
    ('Group 3: Inertia ratios and k_i', [
        'I_1/I_2',
        '(I_1/I_2)^(1/2)',
        'k_i=(ρ_1/ρ_2)^(1/5)*(r_1/r_2)',
        '(I_1/I_2)^(1/5)',
        '(dtd_1/dtd_2)²*(r_1/r_2)³',
    ]),
    ('Group 4: gtd ratio', [
        '(*G) gtd_1/gtd_2',
        'sqrt(1-dtd_1²)/sqrt(1-dtd_2²)',
    ]),
    ('Group 5: Component scale factors', [
        '(*k) k_m=m_1/m_2',
        '(*k) k_r=r_1/r_2',
        'r_2/r_1',
        'sqrt(r_2/r_1)',
        'sqrt(m_1/m_2)',
        'sqrt(m_2²r_2/(m_1²r_1))',
    ]),
]

RATIO_KEYS = [k for _, keys in RATIO_GROUPS for k in keys]

ROW_KEYS = PROPERTY_KEYS + RATIO_KEYS


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_INPUT_FILE

    # Derive output filename from input: pair_inputs_cases.csv -> pair_comparisons_cases.md
    import os
    base = os.path.basename(input_file)
    if base.startswith('pair_inputs') and base.endswith('.csv'):
        suffix = base[len('pair_inputs'):-len('.csv')]  # e.g., '_cases' or ''
        output_file = f'pair_comparisons_v2{suffix}.md'
    else:
        output_file = 'pair_comparisons_v2.md'

    with open(input_file, newline='') as f:
        reader = csv.DictReader(f)
        pairs = list(reader)

    if not pairs:
        print(f"No pairs found in {input_file}")
        return

    pair_data = []  # list of (pair_id, row_dict)
    for p in pairs:
        sys_a_radius = resolve_radius_token(
            p['sys_a_radius'], p['sys_a_mass'], p['sys_b_mass'])
        sys_b_radius = resolve_radius_token(
            p['sys_b_radius'], p['sys_a_mass'], p['sys_b_mass'])
        row = compute_row(
            sys_a_radius, p['sys_a_mass'],
            sys_b_radius, p['sys_b_mass']
        )
        pair_data.append((p['pair_id'], row))

    # Build two transposed markdown tables (properties, then ratios):
    # columns = pair labels (across the top)
    # rows = metrics (down the side)
    # Only the first (metric_description) column is padded to a fixed width.
    first_col_header = 'metric_description'
    all_keys = PROPERTY_KEYS + RATIO_KEYS
    first_col_width = max(len(first_col_header), *(len(k) for k in all_keys))

    headers = [first_col_header] + [pid for pid, _ in pair_data]

    def format_row(first_cell, rest_cells):
        return '| ' + first_cell.ljust(first_col_width) + ' | ' + ' | '.join(rest_cells) + ' |'

    separator = ('|' + '-' * (first_col_width + 2)
                 + '|' + '|'.join(['---'] * (len(headers) - 1)) + '|')

    def build_table(keys):
        lines = [format_row(headers[0], headers[1:]), separator]
        for key in keys:
            cells = [row[key] for _, row in pair_data]
            lines.append(format_row(key, cells))
        return '\n'.join(lines)

    ratio_sections = []
    for group_name, keys in RATIO_GROUPS:
        ratio_sections.append(f'### {group_name}\n\n' + build_table(keys))

    md = build_table(PROPERTY_KEYS) + '\n\n' + '\n\n'.join(ratio_sections) + '\n'

    with open(output_file, 'w') as f:
        f.write(md)

    print(md)


if __name__ == '__main__':
    main()
