from pathlib import Path
import csv
import hashlib
import math

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

COMMUNITY = P / "02_Data/community_normalised_evidence_matrix.csv"
WEIGHTS = P / "00_Control/WEIGHT_SCENARIO_ARCHITECTURE.csv"
CANONICAL = P / "02_Data/community_scenario_scores.csv"
RANK_QA = P / "04_QA/SCENARIO_RANK_STABILITY.txt"

OUT = P / "02_Data/community_scenario_scores_minmax_robustness.csv"
COMPARE = P / "04_QA/NORMALISATION_SCENARIO_RANK_COMPARISON.tsv"
REPORT = P / "04_QA/NORMALISATION_SCENARIO_ROBUSTNESS.txt"

EXPECTED = {
    COMMUNITY:
        "788070fb62fb321eaf6c09a994c0278a0ac15692479b3c29715705ddd777daaf",
    WEIGHTS:
        "b4b566da147b81db02ffb530bd5c05f50dff3627150bd563ad509fea66a8d8b2",
    CANONICAL:
        "3092e047b4b90506a135a1dc2ac903138d8f7924200b6edc812e595059c6ba09",
    RANK_QA:
        "930cfdcd8f041268965a4aea9a50a881a2e560d43f982183090e636b517031ac",
}

CRITERIA = {
    "c1_weight": "c1_priority_minmax_robustness",
    "c2_weight": "c2_priority_minmax_robustness",
    "c5_weight": "c5_priority_minmax_robustness",
    "c10_weight": "c10_priority_minmax_robustness",
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_csv(path):
    with path.open(
        encoding="utf-8",
        newline="",
    ) as fh:
        return list(csv.DictReader(fh))

def ranks(values):
    ordered = sorted(
        enumerate(values),
        key=lambda x: x[1],
        reverse=True,
    )

    result = [None] * len(values)
    i = 0

    while i < len(ordered):
        j = i + 1

        while (
            j < len(ordered)
            and math.isclose(
                ordered[j][1],
                ordered[i][1],
                rel_tol=0.0,
                abs_tol=1e-12,
            )
        ):
            j += 1

        avg_rank = (i + 1 + j) / 2.0

        for k in range(i, j):
            result[
                ordered[k][0]
            ] = avg_rank

        i = j

    return result

def pearson(x, y):
    mx = sum(x) / len(x)
    my = sum(y) / len(y)

    numerator = sum(
        (a - mx) * (b - my)
        for a, b in zip(x, y)
    )

    dx = sum(
        (a - mx) ** 2
        for a in x
    )

    dy = sum(
        (b - my) ** 2
        for b in y
    )

    if dx <= 0 or dy <= 0:
        raise SystemExit(
            "ZERO_VARIANCE_CORRELATION"
        )

    return numerator / math.sqrt(
        dx * dy
    )

print("=" * 60)
print("NPT — NORMALISATION ROBUSTNESS ACROSS WEIGHT SCENARIOS")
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

print("ALL_HASH_GUARDS=PASS")

for path in (
    OUT,
    COMPARE,
    REPORT,
):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

communities = read_csv(
    COMMUNITY
)

scenarios = read_csv(
    WEIGHTS
)

canonical = read_csv(
    CANONICAL
)

if len(communities) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(communities)}"
    )

if len(scenarios) != 5:
    raise SystemExit(
        f"EXPECTED_5_SCENARIOS_ACTUAL_{len(scenarios)}"
    )

canonical_by_community = {
    row["community"]: row
    for row in canonical
}

if len(canonical_by_community) != 16:
    raise SystemExit(
        "CANONICAL_COMMUNITY_LOOKUP_FAIL"
    )

scenario_ids = [
    row["scenario_id"]
    for row in scenarios
]

score_by_scenario = {}
rank_by_scenario = {}

for scenario in scenarios:
    sid = scenario[
        "scenario_id"
    ]

    scores = []

    for community in communities:
        score = 0.0

        for weight_field, value_field in CRITERIA.items():
            score += (
                float(
                    scenario[
                        weight_field
                    ]
                )
                * float(
                    community[
                        value_field
                    ]
                )
            )

        scores.append(
            score
        )

    score_by_scenario[
        sid
    ] = scores

    rank_by_scenario[
        sid
    ] = ranks(
        scores
    )

robustness_rows = []

for i, community in enumerate(
    communities
):
    row = {
        "community":
            community["community"],
        "route_n":
            community["route_n"],
    }

    for sid in scenario_ids:
        row[
            f"{sid}_minmax_score"
        ] = (
            f"{score_by_scenario[sid][i]:.6f}"
        )

        row[
            f"{sid}_minmax_rank"
        ] = (
            f"{rank_by_scenario[sid][i]:.1f}"
        )

    robustness_rows.append(
        row
    )

with OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=list(
            robustness_rows[0].keys()
        ),
    )

    writer.writeheader()
    writer.writerows(
        robustness_rows
    )

comparison_rows = []
scenario_summary = []

for sid in scenario_ids:
    canonical_ranks = []
    minmax_ranks = []

    canonical_top5 = set()
    minmax_top5 = set()

    for i, community in enumerate(
        communities
    ):
        name = community[
            "community"
        ]

        canonical_rank = float(
            canonical_by_community[
                name
            ][
                f"{sid}_rank"
            ]
        )

        minmax_rank = float(
            rank_by_scenario[
                sid
            ][i]
        )

        canonical_ranks.append(
            canonical_rank
        )

        minmax_ranks.append(
            minmax_rank
        )

        if canonical_rank <= 5:
            canonical_top5.add(
                name
            )

        if minmax_rank <= 5:
            minmax_top5.add(
                name
            )

        comparison_rows.append({
            "scenario_id":
                sid,
            "community":
                name,
            "rank_percentile_rank":
                canonical_rank,
            "minmax_rank":
                minmax_rank,
            "signed_rank_change":
                minmax_rank
                - canonical_rank,
            "absolute_rank_change":
                abs(
                    minmax_rank
                    - canonical_rank
                ),
            "rank_percentile_top5":
                int(
                    canonical_rank <= 5
                ),
            "minmax_top5":
                int(
                    minmax_rank <= 5
                ),
        })

    rho = pearson(
        canonical_ranks,
        minmax_ranks,
    )

    overlap = (
        canonical_top5
        & minmax_top5
    )

    union = (
        canonical_top5
        | minmax_top5
    )

    scenario_changes = [
        row
        for row in comparison_rows
        if row[
            "scenario_id"
        ] == sid
    ]

    mean_abs_change = (
        sum(
            row[
                "absolute_rank_change"
            ]
            for row in scenario_changes
        )
        / len(
            scenario_changes
        )
    )

    max_abs_change = max(
        row[
            "absolute_rank_change"
        ]
        for row in scenario_changes
    )

    scenario_summary.append({
        "scenario_id":
            sid,
        "spearman_rank_agreement":
            rho,
        "top5_overlap_n":
            len(overlap),
        "top5_jaccard":
            len(overlap)
            / len(union),
        "mean_abs_rank_change":
            mean_abs_change,
        "max_abs_rank_change":
            max_abs_change,
    })

with COMPARE.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = [
        "scenario_id",
        "community",
        "rank_percentile_rank",
        "minmax_rank",
        "signed_rank_change",
        "absolute_rank_change",
        "rank_percentile_top5",
        "minmax_top5",
    ]

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
        delimiter="\t",
    )

    writer.writeheader()

    for row in comparison_rows:
        out = dict(row)

        for field in (
            "rank_percentile_rank",
            "minmax_rank",
            "signed_rank_change",
            "absolute_rank_change",
        ):
            out[field] = (
                f"{row[field]:.6f}"
            )

        writer.writerow(
            out
        )

print()
print(
    "=== NORMALISATION AGREEMENT BY SCENARIO ==="
)

for row in scenario_summary:
    print(
        f"{row['scenario_id']}"
        f"\tSpearman={row['spearman_rank_agreement']:.6f}"
        f"\ttop5_overlap={row['top5_overlap_n']}/5"
        f"\ttop5_jaccard={row['top5_jaccard']:.6f}"
        f"\tmean_abs_rank_change={row['mean_abs_rank_change']:.6f}"
        f"\tmax_abs_rank_change={row['max_abs_rank_change']:.6f}"
    )

print()
print(
    "=== LARGEST NORMALISATION-DRIVEN MOVEMENTS ==="
)

largest = sorted(
    comparison_rows,
    key=lambda row:
        row[
            "absolute_rank_change"
        ],
    reverse=True,
)

for row in largest[:10]:
    print(
        f"{row['scenario_id']}"
        f"\t{row['community']}"
        f"\trank_pct={row['rank_percentile_rank']:.1f}"
        f"\tminmax={row['minmax_rank']:.1f}"
        f"\tabs_change={row['absolute_rank_change']:.1f}"
    )

lines = []

def add(text=""):
    lines.append(text)

add("NPT NORMALISATION ROBUSTNESS ACROSS WEIGHT SCENARIOS")
add()
add("CANONICAL_NORMALISATION=COMMUNITY_PRIORITY_RANK_PERCENTILE")
add("ROBUSTNESS_NORMALISATION=COMMUNITY_PRIORITY_MINMAX")
add("SCENARIO_N=5")
add("COMMUNITY_N=16")
add()
add("SCENARIO_NORMALISATION_AGREEMENT")

for row in scenario_summary:
    add(
        f"{row['scenario_id']}"
        f"\tSpearman={row['spearman_rank_agreement']:.6f}"
        f"\ttop5_overlap_n={row['top5_overlap_n']}"
        f"\ttop5_jaccard={row['top5_jaccard']:.6f}"
        f"\tmean_abs_rank_change={row['mean_abs_rank_change']:.6f}"
        f"\tmax_abs_rank_change={row['max_abs_rank_change']:.6f}"
    )

add()
add("INTERPRETATION_BOUNDARY")
add("NORMALISATION_METHOD_CAN_CHANGE_COMPOSITE_RANKING=YES")
add("MINMAX_RESULTS_ARE_ROBUSTNESS_RESULTS=YES")
add("MINMAX_RESULTS_REPLACE_CANONICAL_RESULTS=NO")
add("RANK_PERCENTILE_RESULTS_REMAIN_CANONICAL=YES")
add("WEIGHT_SCENARIOS_UNCHANGED_BETWEEN_NORMALISATIONS=YES")
add("COMMUNITY_CONTEXT_ONLY=YES")
add("PRECISE_ROUTE_RANKING_CALCULATED=NO")
add("OFFICIAL_NPT_RANKING_USED_AS_INPUT=NO")
add()
add("MINMAX_ROBUSTNESS_RUN_CALCULATED=YES")
add("NORMALISATION_SCENARIO_COMPARISON_COMPLETE=YES")
add("NEXT=ROUTE_TIE_STRUCTURE_AND_OFFICIAL_BENCHMARK_DESIGN")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print(
    "=== HASHES ==="
)

print(
    "community_minmax_scenario_scores_sha256="
    + sha256(
        OUT
    )
)

print(
    "normalisation_scenario_comparison_sha256="
    + sha256(
        COMPARE
    )
)

print(
    "normalisation_robustness_report_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print("MINMAX_ROBUSTNESS_RUN_CALCULATED=YES")
print("NORMALISATION_SCENARIO_COMPARISON_COMPLETE=YES")
print("PRECISE_ROUTE_RANKING_CALCULATED=NO")
print("OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=NO")
print("NEXT=ROUTE_TIE_STRUCTURE_AND_OFFICIAL_BENCHMARK_DESIGN")
print("=" * 60)
