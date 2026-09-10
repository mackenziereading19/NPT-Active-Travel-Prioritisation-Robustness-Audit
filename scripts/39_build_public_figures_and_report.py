from pathlib import Path
from collections import Counter, defaultdict
from html import escape
import csv
import hashlib
import statistics

P = (
    Path.home()
    / "Documents"
    / "NPT_Active_Travel_Prioritisation"
)

FINAL_SUMMARY = (
    P
    / "02_Data"
    / "community_final_robustness_summary.csv"
)

SCENARIO_STABILITY = (
    P
    / "04_QA"
    / "SCENARIO_RANK_STABILITY.tsv"
)

NORM_COMPARE = (
    P
    / "04_QA"
    / "NORMALISATION_SCENARIO_RANK_COMPARISON.tsv"
)

BENCHMARK_COMPARE = (
    P
    / "04_QA"
    / "OFFICIAL_BENCHMARK_SCENARIO_COMPARISON.tsv"
)

FINAL_FINDINGS = (
    P
    / "04_QA"
    / "FINAL_ROBUSTNESS_FINDINGS.txt"
)

CLASSIFICATION = (
    P
    / "02_Data"
    / "community_alignment_mismatch_classification.csv"
)

WEIGHTS = (
    P
    / "00_Control"
    / "WEIGHT_SCENARIO_ARCHITECTURE.csv"
)

SOURCE_README = (
    P
    / "01_Source"
    / "README.md"
)

REQUIREMENTS = (
    P
    / "requirements.txt"
)

OUTDIR = P / "05_Output"
FIGDIR = OUTDIR / "figures"

REPORT = OUTDIR / "REPORT.md"
KEY_TABLE = OUTDIR / "KEY_FINDINGS.csv"

FIG_WEIGHT = (
    FIGDIR
    / "01_weight_sensitivity.svg"
)

FIG_NORM = (
    FIGDIR
    / "02_normalisation_robustness.svg"
)

FIG_BENCH = (
    FIGDIR
    / "03_official_alignment.svg"
)

FIG_CLASS = (
    FIGDIR
    / "04_alignment_classification.svg"
)

QA = (
    P
    / "04_QA"
    / "PUBLIC_OUTPUT_BUILD.txt"
)

EXPECTED = {
    FINAL_SUMMARY:
        "eb628b0c50dda62eba245f19b550cec8ccc3b6441f65a594c722e7a3b51c0221",

    SCENARIO_STABILITY:
        "ebf059faeb9ed1154c379bd9107320b2a09462342586c00c02d8a8ccfb647e2c",

    NORM_COMPARE:
        "057dbe88c58b950e49459c8ad0fd203c6b6e91fcc796576c9412e7bf0bed10f7",

    BENCHMARK_COMPARE:
        "debab6cbca1170c3773d71679e281c39c35e9edd22d153094c9b02e840fb2468",

    FINAL_FINDINGS:
        "335da8bb7620bcb33bbab32d9adcc7e7a0cc3067a32124ed0ba3e21bddd1be76",

    CLASSIFICATION:
        "da0bd175be29b97219de2bc1829973706acff2942c0094c879d585dc32dcdaff",

    WEIGHTS:
        "b4b566da147b81db02ffb530bd5c05f50dff3627150bd563ad509fea66a8d8b2",

    SOURCE_README:
        "2498ffa8637bfb5317c9ec8efc4bd070e3c391e6237008f27cc6c96b866274ce",

    REQUIREMENTS:
        "02b6b1b5eb1595a5958f2dfe8c7992bc32856b785d04a0859e5bbfb4b93b9cfc",
}

SCENARIO_LABELS = {
    "S0_BALANCED":
        "Balanced",

    "S1_POPULATION_EMPHASIS":
        "Population",

    "S2_EQUITY_EMPHASIS":
        "Equity",

    "S3_PT_DEFICIT_EMPHASIS":
        "PT deficit",

    "S4_SAFETY_EMPHASIS":
        "Road safety",
}

CLASS_LABELS = {
    "ROBUST_ALIGNMENT":
        "Robust alignment",

    "CONDITIONAL_ALIGNMENT":
        "Conditional alignment",

    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH":
        "High-context / lower-official",

    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH":
        "Lower-context / high-official",

    "NEITHER_HIGH_RESIDUAL":
        "Neither-high residual",
}

def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as fh:
        for chunk in iter(
            lambda: fh.read(
                1024 * 1024
            ),
            b"",
        ):
            h.update(chunk)

    return h.hexdigest()

def read_csv(
    path,
    delimiter=",",
):
    with path.open(
        encoding="utf-8",
        newline="",
    ) as fh:
        return list(
            csv.DictReader(
                fh,
                delimiter=delimiter,
            )
        )

def write_text(
    path,
    text,
):
    path.write_text(
        text,
        encoding="utf-8",
    )

def svg_open(
    width,
    height,
    title,
):
    return [
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" '
            f'role="img" aria-label="{escape(title)}">'
        ),
        '<rect width="100%" height="100%" fill="white"/>',
    ]

def svg_text(
    lines,
    x,
    y,
    text,
    size=14,
    weight="normal",
    anchor="start",
    fill="#111111",
):
    lines.append(
        (
            f'<text x="{x}" y="{y}" '
            f'font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{size}" '
            f'font-weight="{weight}" '
            f'text-anchor="{anchor}" '
            f'fill="{fill}">'
            f'{escape(str(text))}'
            f'</text>'
        )
    )

def svg_line(
    lines,
    x1,
    y1,
    x2,
    y2,
    stroke="#333333",
    width=1,
):
    lines.append(
        (
            f'<line x1="{x1}" y1="{y1}" '
            f'x2="{x2}" y2="{y2}" '
            f'stroke="{stroke}" '
            f'stroke-width="{width}"/>'
        )
    )

def svg_circle(
    lines,
    cx,
    cy,
    r,
    fill,
):
    lines.append(
        (
            f'<circle cx="{cx}" cy="{cy}" '
            f'r="{r}" fill="{fill}"/>'
        )
    )

def svg_rect(
    lines,
    x,
    y,
    width,
    height,
    fill,
    stroke="none",
):
    lines.append(
        (
            f'<rect x="{x}" y="{y}" '
            f'width="{width}" height="{height}" '
            f'fill="{fill}" stroke="{stroke}"/>'
        )
    )

print("=" * 60)
print("NPT — BUILD PUBLIC FIGURES AND REPORT")
print("=" * 60)

for path, expected in EXPECTED.items():
    if not path.is_file():
        raise SystemExit(
            f"REQUIRED_FILE_MISSING={path}"
        )

    actual = sha256(path)

    if actual != expected:
        raise SystemExit(
            f"HASH_GUARD_FAIL={path}\n"
            f"EXPECTED={expected}\n"
            f"ACTUAL={actual}"
        )

print("ALL_INPUT_HASH_GUARDS=PASS")

outputs = [
    REPORT,
    KEY_TABLE,
    FIG_WEIGHT,
    FIG_NORM,
    FIG_BENCH,
    FIG_CLASS,
    QA,
]

for path in outputs:
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

OUTDIR.mkdir(
    parents=True,
    exist_ok=True,
)

FIGDIR.mkdir(
    parents=True,
    exist_ok=True,
)

summary = read_csv(
    FINAL_SUMMARY
)

stability = read_csv(
    SCENARIO_STABILITY,
    delimiter="\t",
)

norm = read_csv(
    NORM_COMPARE,
    delimiter="\t",
)

benchmark = read_csv(
    BENCHMARK_COMPARE,
    delimiter="\t",
)

classification = read_csv(
    CLASSIFICATION
)

weights = read_csv(
    WEIGHTS
)

if len(summary) != 16:
    raise SystemExit(
        f"EXPECTED_16_SUMMARY_ROWS_ACTUAL_{len(summary)}"
    )

if len(stability) != 16:
    raise SystemExit(
        f"EXPECTED_16_STABILITY_ROWS_ACTUAL_{len(stability)}"
    )

if len(norm) != 80:
    raise SystemExit(
        f"EXPECTED_80_NORMALISATION_ROWS_ACTUAL_{len(norm)}"
    )

if len(benchmark) != 5:
    raise SystemExit(
        f"EXPECTED_5_BENCHMARK_ROWS_ACTUAL_{len(benchmark)}"
    )

if len(classification) != 16:
    raise SystemExit(
        f"EXPECTED_16_CLASSIFICATION_ROWS_ACTUAL_{len(classification)}"
    )

if len(weights) != 5:
    raise SystemExit(
        f"EXPECTED_5_WEIGHT_ROWS_ACTUAL_{len(weights)}"
    )

summary_by = {
    row["community"]: row
    for row in summary
}

stability_by = {
    row["community"]: row
    for row in stability
}

if set(summary_by) != set(stability_by):
    raise SystemExit(
        "SUMMARY_STABILITY_COMMUNITY_SET_MISMATCH"
    )

weight_order = sorted(
    summary,
    key=lambda row: (
        -float(
            row[
                "model_rank_range"
            ]
        ),
        row["community"],
    ),
)

width = 1000
height = 650

lines = svg_open(
    width,
    height,
    "Community rank sensitivity across weight scenarios",
)

svg_text(
    lines,
    45,
    38,
    "Community rank sensitivity across five weight scenarios",
    size=24,
    weight="bold",
)

svg_text(
    lines,
    45,
    64,
    "Horizontal span = best to worst community rank; lower rank is better.",
    size=13,
    fill="#555555",
)

left = 300
right = 950
top = 100
bottom = 600

for rank in range(1, 17):
    x = (
        left
        + (
            (rank - 1)
            / 15
        )
        * (
            right - left
        )
    )

    svg_line(
        lines,
        x,
        top - 10,
        x,
        bottom,
        stroke="#dddddd",
        width=1,
    )

    svg_text(
        lines,
        x,
        top - 18,
        str(rank),
        size=11,
        anchor="middle",
        fill="#555555",
    )

row_h = (
    bottom - top
) / 16

for i, row in enumerate(
    weight_order
):
    y = (
        top
        + i * row_h
        + row_h / 2
    )

    community = row[
        "community"
    ]

    best = float(
        row[
            "model_best_rank"
        ]
    )

    worst = float(
        row[
            "model_worst_rank"
        ]
    )

    x_best = (
        left
        + (
            (best - 1)
            / 15
        )
        * (
            right - left
        )
    )

    x_worst = (
        left
        + (
            (worst - 1)
            / 15
        )
        * (
            right - left
        )
    )

    svg_text(
        lines,
        left - 12,
        y + 4,
        community,
        size=12,
        anchor="end",
    )

    svg_line(
        lines,
        x_best,
        y,
        x_worst,
        y,
        stroke="#657786",
        width=4,
    )

    svg_circle(
        lines,
        x_best,
        y,
        5,
        "#1665a7",
    )

    svg_circle(
        lines,
        x_worst,
        y,
        5,
        "#b5473c",
    )

svg_text(
    lines,
    left,
    628,
    "Blue = best observed rank",
    size=12,
    fill="#1665a7",
)

svg_text(
    lines,
    left + 190,
    628,
    "Red = worst observed rank",
    size=12,
    fill="#b5473c",
)

lines.append("</svg>")

write_text(
    FIG_WEIGHT,
    "\n".join(lines) + "\n",
)

norm_by_scenario = defaultdict(
    list
)

for row in norm:
    norm_by_scenario[
        row["scenario_id"]
    ].append(
        float(
            row[
                "absolute_rank_change"
            ]
        )
    )

norm_stats = []

for scenario_id in SCENARIO_LABELS:
    values = norm_by_scenario[
        scenario_id
    ]

    if len(values) != 16:
        raise SystemExit(
            f"NORM_SCENARIO_N_FAIL={scenario_id}"
        )

    norm_stats.append(
        (
            scenario_id,
            statistics.mean(
                values
            ),
            max(values),
        )
    )

width = 900
height = 480

lines = svg_open(
    width,
    height,
    "Normalisation sensitivity by scenario",
)

svg_text(
    lines,
    45,
    40,
    "Normalisation sensitivity by scenario",
    size=24,
    weight="bold",
)

svg_text(
    lines,
    45,
    66,
    "Absolute community-rank change: canonical rank-percentile vs min-max.",
    size=13,
    fill="#555555",
)

left = 230
right = 840
top = 105
row_h = 62
scale_max = 6.0

for tick in range(0, 7):
    x = (
        left
        + (
            tick
            / scale_max
        )
        * (
            right - left
        )
    )

    svg_line(
        lines,
        x,
        top - 12,
        x,
        top + row_h * 5 - 12,
        stroke="#e0e0e0",
    )

    svg_text(
        lines,
        x,
        top - 20,
        str(tick),
        size=11,
        anchor="middle",
        fill="#555555",
    )

for i, (
    scenario_id,
    mean_change,
    max_change,
) in enumerate(norm_stats):
    y = (
        top
        + i * row_h
    )

    svg_text(
        lines,
        left - 14,
        y + 17,
        SCENARIO_LABELS[
            scenario_id
        ],
        size=13,
        anchor="end",
    )

    mean_w = (
        mean_change
        / scale_max
    ) * (
        right - left
    )

    max_x = (
        left
        + (
            max_change
            / scale_max
        )
        * (
            right - left
        )
    )

    svg_rect(
        lines,
        left,
        y,
        mean_w,
        25,
        "#4f81bd",
    )

    svg_line(
        lines,
        max_x,
        y - 3,
        max_x,
        y + 28,
        stroke="#b5473c",
        width=4,
    )

    svg_text(
        lines,
        left + mean_w + 8,
        y + 18,
        f"mean {mean_change:.2f}",
        size=11,
        fill="#333333",
    )

svg_text(
    lines,
    left,
    438,
    "Bar = mean absolute change",
    size=12,
    fill="#4f81bd",
)

svg_text(
    lines,
    left + 200,
    438,
    "Red marker = maximum change",
    size=12,
    fill="#b5473c",
)

lines.append("</svg>")

write_text(
    FIG_NORM,
    "\n".join(lines) + "\n",
)

benchmark_rows = {
    row["scenario_id"]: row
    for row in benchmark
}

width = 900
height = 470

lines = svg_open(
    width,
    height,
    "Association with official high-impact route share",
)

svg_text(
    lines,
    45,
    40,
    "Independent context vs official high-impact route share",
    size=24,
    weight="bold",
)

svg_text(
    lines,
    45,
    66,
    "Community-level Spearman association; official impact is an external benchmark only.",
    size=13,
    fill="#555555",
)

left = 230
right = 840
top = 105
row_h = 62
scale_max = 0.75

for tick in (
    0.0,
    0.15,
    0.30,
    0.45,
    0.60,
    0.75,
):
    x = (
        left
        + (
            tick
            / scale_max
        )
        * (
            right - left
        )
    )

    svg_line(
        lines,
        x,
        top - 12,
        x,
        top + row_h * 5 - 12,
        stroke="#e0e0e0",
    )

    svg_text(
        lines,
        x,
        top - 20,
        f"{tick:.2f}",
        size=11,
        anchor="middle",
        fill="#555555",
    )

for i, scenario_id in enumerate(
    SCENARIO_LABELS
):
    row = benchmark_rows[
        scenario_id
    ]

    rho = float(
        row[
            "community_spearman_score_vs_high_or_very_high_share"
        ]
    )

    y = (
        top
        + i * row_h
    )

    svg_text(
        lines,
        left - 14,
        y + 17,
        SCENARIO_LABELS[
            scenario_id
        ],
        size=13,
        anchor="end",
    )

    bar_w = (
        rho
        / scale_max
    ) * (
        right - left
    )

    svg_rect(
        lines,
        left,
        y,
        bar_w,
        25,
        "#4f81bd",
    )

    svg_text(
        lines,
        left + bar_w + 8,
        y + 18,
        f"ρ = {rho:.3f}",
        size=12,
    )

lines.append("</svg>")

write_text(
    FIG_BENCH,
    "\n".join(lines) + "\n",
)

class_counts = Counter(
    row[
        "classification"
    ]
    for row in classification
)

class_order = [
    "ROBUST_ALIGNMENT",
    "CONDITIONAL_ALIGNMENT",
    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH",
    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH",
    "NEITHER_HIGH_RESIDUAL",
]

class_colours = {
    "ROBUST_ALIGNMENT":
        "#2e7d32",

    "CONDITIONAL_ALIGNMENT":
        "#4f81bd",

    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH":
        "#d28b26",

    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH":
        "#b5473c",

    "NEITHER_HIGH_RESIDUAL":
        "#7f7f7f",
}

width = 900
height = 470

lines = svg_open(
    width,
    height,
    "Community alignment and mismatch classification",
)

svg_text(
    lines,
    45,
    40,
    "Community alignment and mismatch classification",
    size=24,
    weight="bold",
)

svg_text(
    lines,
    45,
    66,
    "Comparison of independent context signals with official VERY_HIGH/HIGH route-share position.",
    size=13,
    fill="#555555",
)

left = 310
right = 830
top = 105
row_h = 62
scale_max = 7

for tick in range(0, 8):
    x = (
        left
        + (
            tick
            / scale_max
        )
        * (
            right - left
        )
    )

    svg_line(
        lines,
        x,
        top - 12,
        x,
        top + row_h * 5 - 12,
        stroke="#e0e0e0",
    )

    svg_text(
        lines,
        x,
        top - 20,
        str(tick),
        size=11,
        anchor="middle",
        fill="#555555",
    )

for i, category in enumerate(
    class_order
):
    count = class_counts.get(
        category,
        0,
    )

    y = (
        top
        + i * row_h
    )

    svg_text(
        lines,
        left - 14,
        y + 17,
        CLASS_LABELS[
            category
        ],
        size=12,
        anchor="end",
    )

    bar_w = (
        count
        / scale_max
    ) * (
        right - left
    )

    svg_rect(
        lines,
        left,
        y,
        bar_w,
        25,
        class_colours[
            category
        ],
    )

    svg_text(
        lines,
        left + bar_w + 8,
        y + 18,
        str(count),
        size=12,
    )

lines.append("</svg>")

write_text(
    FIG_CLASS,
    "\n".join(lines) + "\n",
)

key_rows = [
    {
        "finding":
            "Robust alignment community",
        "value":
            "Port Talbot",
        "interpretation":
            "Top five under all five synthetic weight scenarios and first by official VERY_HIGH/HIGH route share.",
    },
    {
        "finding":
            "Largest weight-driven rank range",
        "value":
            "11 places",
        "interpretation":
            "Observed for Blaengwrach, Gwynfi and Croeserw, Margam, and Tonna.",
    },
    {
        "finding":
            "Largest normalisation-driven change",
        "value":
            "6 places",
        "interpretation":
            "Normalisation matters locally but less than policy-weight choice overall.",
    },
    {
        "finding":
            "Official benchmark association",
        "value":
            "Spearman 0.408 to 0.707",
        "interpretation":
            "Positive but incomplete community-level alignment across all five scenarios.",
    },
    {
        "finding":
            "Routes in multi-route context ties",
        "value":
            "415 of 416 (99.76%)",
        "interpretation":
            "A precise independent 1-to-416 route ranking is not defensible.",
    },
]

with KEY_TABLE.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=[
            "finding",
            "value",
            "interpretation",
        ],
    )

    writer.writeheader()
    writer.writerows(
        key_rows
    )

robust_alignment = [
    row["community"]
    for row in summary
    if row[
        "classification"
    ] == "ROBUST_ALIGNMENT"
]

conditional = [
    row["community"]
    for row in summary
    if row[
        "classification"
    ] == "CONDITIONAL_ALIGNMENT"
]

high_context_mismatch = [
    row["community"]
    for row in summary
    if row[
        "classification"
    ]
    == "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH"
]

low_context_mismatch = [
    row["community"]
    for row in summary
    if row[
        "classification"
    ]
    == "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH"
]

max_rank_range = max(
    float(
        row[
            "model_rank_range"
        ]
    )
    for row in summary
)

largest_movers = sorted(
    row["community"]
    for row in summary
    if float(
        row[
            "model_rank_range"
        ]
    ) == max_rank_range
)

norm_max = max(
    float(
        row[
            "absolute_rank_change"
        ]
    )
    for row in norm
)

rhos = [
    float(
        row[
            "community_spearman_score_vs_high_or_very_high_share"
        ]
    )
    for row in benchmark
]

report = f"""# NPT Active Travel Prioritisation Robustness Audit

## Executive summary

This independent reproducible audit tests how sensitive public active-travel
priority conclusions in Neath Port Talbot are to alternative value weights and
normalisation choices using public contextual evidence.

The analysis does **not** reproduce the official NPT or Transport for Wales
prioritisation method and does not claim to identify one uniquely correct
route ordering.

The central finding is that priority conclusions are materially
**value-dependent**.

- The largest observed best-to-worst community rank range across the five
  frozen weight scenarios is **{max_rank_range:.0f} places**.
- The communities with that largest movement are
  **{", ".join(largest_movers)}**.
- Changing from canonical rank-percentile normalisation to min-max produces a
  maximum local movement of **{norm_max:.0f} places**.
- Independent community context and the official share of
  `VERY_HIGH`/`HIGH` routes remain positively associated across all five
  scenarios, with community-level Spearman coefficients from
  **{min(rhos):.3f} to {max(rhos):.3f}**.
- **{robust_alignment[0]}** is the sole robust-alignment case.
- **415 of 416 routes (99.76%)** sit inside multi-route community-context
  ties. A precise independent route ranking from 1 to 416 would therefore be
  artificial.

The useful decision-support question is consequently not “which route is
objectively first?” but **which priority conclusions survive plausible
changes in values and methods, and where is additional route-level evidence
most needed?**

## 1. Research question

> How robust are public active-travel priority conclusions in Neath Port
> Talbot to alternative policy weights, equity objectives, normalisation
> choices, resource or cost proxies, budget constraints and uncertainty
> assumptions?

The final feasible audit is narrower than the initial question because
credible route-specific 2026 geometry and cost evidence were not publicly
recoverable. The implemented model therefore concentrates on defensible
community-context evidence and explicitly preserves those limitations.

## 2. Analytical universe

The frozen universe contains **416 published routes**.

Independent numeric evidence is available at the level of **16 route
communities**, so routes in the same community inherit the same numeric
context values.

Four independent numeric criteria were retained:

1. **C1 — population context:** Census 2021 usual-resident population.
2. **C2 — equity context:** population-weighted WIMD 2025 overall score.
3. **C5 — public-transport deficit context:** active NaPTAN bus/coach access
   nodes per 1,000 residents, with lower provision mapped to higher priority
   context.
4. **C10 — road-safety context:** reported STATS19 personal-injury collisions
   during 2021–2025 per 1,000 residents.

Route use is retained as a categorical attribute only. It is not converted
into a numeric preference.

## 3. Normalisation

The canonical transformation is **community priority rank percentile**.

A min-max transformation is retained as a robustness alternative.

Rank percentile was selected to avoid assigning strong cardinal meaning to
relative WIMD spacing and to reduce leverage from extreme community values.

![Normalisation robustness](figures/02_normalisation_robustness.svg)

Across the five weight scenarios, rank-percentile and min-max community
rankings remain broadly similar, but local changes are material. The maximum
observed normalisation-driven movement is **{norm_max:.0f} places**.

Normalisation is therefore a secondary source of uncertainty rather than a
negligible modelling choice.

## 4. Weight scenarios

Five synthetic scenarios were frozen before the outcome comparison:

| Scenario | C1 population | C2 equity | C5 PT deficit | C10 safety |
|---|---:|---:|---:|---:|
| Balanced | 0.25 | 0.25 | 0.25 | 0.25 |
| Population emphasis | 0.55 | 0.15 | 0.15 | 0.15 |
| Equity emphasis | 0.15 | 0.55 | 0.15 | 0.15 |
| PT-deficit emphasis | 0.15 | 0.15 | 0.55 | 0.15 |
| Safety emphasis | 0.15 | 0.15 | 0.15 | 0.55 |

These are **stress-test weights**, not Welsh Government, NPT or Transport for
Wales policy weights.

![Weight sensitivity](figures/01_weight_sensitivity.svg)

The largest best-to-worst movement is **{max_rank_range:.0f} places**. This
occurs for **{", ".join(largest_movers)}**.

The ordering of communities therefore depends materially on the value
judgement embedded in weighting.

## 5. External official benchmark

Official published impact classes are kept entirely outside the independent
model.

The benchmark compares each community's independent context position with its
share of published routes classified `VERY_HIGH` or `HIGH`.

![Official benchmark alignment](figures/03_official_alignment.svg)

The association remains positive under every frozen scenario, ranging from
**Spearman {min(rhos):.3f} to {max(rhos):.3f}**.

This indicates broad but incomplete alignment. It does **not** validate either
system as a causal or uniquely correct measure of route benefit.

## 6. Alignment and mismatch

![Alignment classification](figures/04_alignment_classification.svg)

### Robust alignment

**{", ".join(robust_alignment)}**

Port Talbot enters the model top five under all five weight scenarios and has
the highest official `VERY_HIGH`/`HIGH` route share.

### Conditional alignment

**{", ".join(conditional)}**

These communities align strongly with the published impact profile under
several, but not all, value structures. Their apparent priority is therefore
conditional on the objective being emphasised.

### High-context / lower-official mismatch

**{", ".join(high_context_mismatch)}**

These communities enter the independent top five under at least one scenario
but sit outside the official top-five communities by high-impact route share.

This is **not evidence that the official assessment is wrong**. It identifies
contexts where population, deprivation, public-transport deficit or reported
road-safety evidence creates a stronger priority signal than is apparent in
the published route-impact composition.

### Lower-context / high-official mismatch

**{", ".join(low_context_mismatch)}**

Cwmavon is the sole case. Its relatively strong official route-impact profile
is not reproduced by the four community-context criteria, indicating that
route-specific factors absent from the independent model may matter.

## 7. Why a precise route ranking is not produced

Of the 416 routes, **415 are members of communities containing more than one
candidate route**.

C1, C2, C5 and C10 are constant within community.

Consequently the available independent evidence cannot distinguish, for
example, one Neath candidate from another Neath candidate. Assigning unique
positions from 1 to 416 would require arbitrary tie-breaking or importing the
official outcome into the model.

Neither is done.

The resulting route-level file therefore contains **community-context scores
propagated to routes**, not precise route-priority estimates.

## 8. Deferred evidence

Five initially considered dimensions remain deferred:

- **C3 — schools:** route geometry is required for defensible route
  attribution.
- **C4 — employment:** route geometry is required.
- **C6 — existing active-travel network relationship:** historical/approved
  geometry cannot substitute for exact 2026 candidate geometry.
- **C7 — gap quality:** no reproducible classification rule was frozen.
- **C9 — cost/resource:** no credible route-specific cost or complete length
  proxy was available.

No construction cost has been invented and no knapsack/budget optimisation is
reported.

## 9. Interpretation

The audit supports four main conclusions.

First, **policy-value weighting materially changes priority conclusions**.
This is the dominant source of instability tested here.

Second, **normalisation matters locally**. It does not overturn the broad
structure of every scenario, but individual communities can move several
places.

Third, there is **real but incomplete agreement** between independent
community context and the published official impact profile.

Fourth, the most important remaining information gap is **route-level
evidence**. Community-context indicators can identify where additional
scrutiny may be valuable, but they cannot determine which specific route
inside a community should be delivered first.

## 10. Decision-support use

The most defensible use of this analysis is to ask:

- Which communities remain high priority under materially different value
  assumptions?
- Which communities emerge only when equity, public-transport deficit,
  population or safety is emphasised?
- Where do independent contextual signals and the published route-impact
  profile diverge?
- Which decisions would benefit most from additional route-level geometry,
  destination, network-gap or cost evidence?

The analysis should not be used as an automated replacement for scheme
appraisal.

## 11. Reproducibility

The repository records:

- frozen source hashes;
- criterion construction decisions;
- normalisation rules;
- synthetic weight scenarios;
- sensitivity analyses;
- benchmark rules;
- route-tie limitations;
- canonical Python scripts;
- final analytical QA.

The frozen environment used **Python 3.14.6** and **GDAL 3.13.0**.

Large upstream source datasets are not intended to be committed to the public
repository by default. Their provenance and hashes are documented in
`01_Source/README.md`.

## 12. Key claim boundaries

This project does **not** claim:

- to reproduce the official NPT or Transport for Wales prioritisation method;
- that synthetic weights are official policy weights;
- that community context scores estimate route-level benefits;
- that mismatch demonstrates official error;
- that reported collisions represent causal route-safety effects;
- that exact construction costs are known;
- that one uniquely correct 1-to-416 route ranking exists.

## Compact outputs

- `KEY_FINDINGS.csv`
- `figures/01_weight_sensitivity.svg`
- `figures/02_normalisation_robustness.svg`
- `figures/03_official_alignment.svg`
- `figures/04_alignment_classification.svg`

The detailed analytical lineage is preserved under `00_Control/`,
`02_Data/`, `04_QA/` and `scripts/`.

---

**Status:** analytical findings frozen; public packaging only.
"""

write_text(
    REPORT,
    report,
)

created = [
    REPORT,
    KEY_TABLE,
    FIG_WEIGHT,
    FIG_NORM,
    FIG_BENCH,
    FIG_CLASS,
]

qa_lines = [
    "NPT PUBLIC OUTPUT BUILD",
    "",
    "ANALYTICAL_MODEL_REOPENED=NO",
    "ANALYTICAL_RESULTS_RECALCULATED=NO",
    "NEW_WEIGHT_SCENARIO_CREATED=NO",
    "PRECISE_ROUTE_RANKING_CREATED=NO",
    "",
    "PUBLIC_REPORT_CREATED=YES",
    "PUBLIC_FIGURE_N=4",
    "PUBLIC_KEY_FINDINGS_TABLE_CREATED=YES",
    "",
]

for path in created:
    qa_lines.append(
        f"{path.relative_to(P)}"
        f"\tsha256={sha256(path)}"
    )

qa_lines.extend([
    "",
    "PUBLIC_OUTPUT_BUILD_COMPLETE=YES",
    "GIT_INITIALISED=NO",
    "NEXT=WRITE_ROOT_README_LICENSE_CITATION_AND_RUN_RELEASE_QA",
])

write_text(
    QA,
    "\n".join(qa_lines) + "\n",
)

print()
print("=== CREATED PUBLIC OUTPUTS ===")

for path in created:
    print(
        f"{path.relative_to(P)}"
        f"\t{sha256(path)}"
    )

print()
print(
    f"{QA.relative_to(P)}"
    f"\t{sha256(QA)}"
)

print()
print("=" * 60)
print("PUBLIC_OUTPUT_BUILD_COMPLETE=YES")
print("PUBLIC_REPORT_CREATED=YES")
print("PUBLIC_FIGURE_N=4")
print("PUBLIC_KEY_FINDINGS_TABLE_CREATED=YES")
print("ANALYTICAL_MODEL_REOPENED=NO")
print("GIT_INITIALISED=NO")
print("NEXT=WRITE_ROOT_README_LICENSE_CITATION_AND_RUN_RELEASE_QA")
print("=" * 60)
