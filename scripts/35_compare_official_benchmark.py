from pathlib import Path
from collections import Counter, defaultdict
import csv
import hashlib
import math
import statistics

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

CANONICAL = P / "02_Data/canonical_route_evidence.csv"
ROUTE_CONTEXT = P / "02_Data/route_scenario_context_scores.csv"
COMMUNITY_SCORES = P / "02_Data/community_scenario_scores.csv"
TIE_QA = P / "04_QA/ROUTE_TIE_STRUCTURE.txt"

SUMMARY_OUT = P / "02_Data/official_benchmark_community_summary.csv"
COMPARE_OUT = P / "04_QA/OFFICIAL_BENCHMARK_SCENARIO_COMPARISON.tsv"
REPORT = P / "04_QA/OFFICIAL_BENCHMARK_COMPARISON.txt"

EXPECTED = {
    CANONICAL:
        "b4813743813101cb45e650100bf73739ea4b196bc748388598dea10b76eb7205",
    ROUTE_CONTEXT:
        "45bcbe3cec082181d86f0fc06ec68cc9f60b0f022bdbc55a23eb3fea56734207",
    COMMUNITY_SCORES:
        "3092e047b4b90506a135a1dc2ac903138d8f7924200b6edc812e595059c6ba09",
    TIE_QA:
        "182e5c4e3b5ec056d606aa6654ae20a7f220768ce050608c57bdc6c1544c59fd",
}

SCENARIOS = [
    "S0_BALANCED",
    "S1_POPULATION_EMPHASIS",
    "S2_EQUITY_EMPHASIS",
    "S3_PT_DEFICIT_EMPHASIS",
    "S4_SAFETY_EMPHASIS",
]

IMPACT_CLASSES = [
    "VERY_HIGH",
    "HIGH",
    "MEDIUM",
    "LOW",
    "VERY_LOW",
]

EXPECTED_IMPACT_COUNTS = {
    "VERY_HIGH": 86,
    "HIGH": 84,
    "MEDIUM": 79,
    "LOW": 92,
    "VERY_LOW": 75,
}

def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)

    return h.hexdigest()

def read_csv(path, delimiter=","):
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

def ranks(values):
    ordered = sorted(
        enumerate(values),
        key=lambda item: item[1],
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

        average_rank = (i + 1 + j) / 2.0

        for k in range(i, j):
            result[
                ordered[k][0]
            ] = average_rank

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
        return float("nan")

    return numerator / math.sqrt(
        dx * dy
    )

def spearman(x, y):
    return pearson(
        ranks(x),
        ranks(y),
    )

print("=" * 60)
print("NPT — OFFICIAL IMPACT BENCHMARK COMPARISON")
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
    SUMMARY_OUT,
    COMPARE_OUT,
    REPORT,
):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

canonical = read_csv(
    CANONICAL
)

route_context = read_csv(
    ROUTE_CONTEXT
)

community_scores = read_csv(
    COMMUNITY_SCORES
)

if len(canonical) != 416:
    raise SystemExit(
        f"EXPECTED_416_CANONICAL_ROUTES_ACTUAL_{len(canonical)}"
    )

if len(route_context) != 416:
    raise SystemExit(
        f"EXPECTED_416_CONTEXT_ROUTES_ACTUAL_{len(route_context)}"
    )

if len(community_scores) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(community_scores)}"
    )

canonical_by_id = {}

for row in canonical:
    rid = row["route_id"].strip()

    if rid in canonical_by_id:
        raise SystemExit(
            f"DUPLICATE_CANONICAL_ROUTE_ID={rid}"
        )

    canonical_by_id[rid] = row

context_by_id = {}

for row in route_context:
    rid = row["route_id"].strip()

    if rid in context_by_id:
        raise SystemExit(
            f"DUPLICATE_CONTEXT_ROUTE_ID={rid}"
        )

    context_by_id[rid] = row

if set(canonical_by_id) != set(context_by_id):
    raise SystemExit(
        "CANONICAL_CONTEXT_ROUTE_SET_MISMATCH"
    )

impact_counts = Counter(
    row["impact_class"].strip()
    for row in canonical
)

if dict(impact_counts) != EXPECTED_IMPACT_COUNTS:
    raise SystemExit(
        f"IMPACT_CLASS_COUNTS_CHANGED={dict(impact_counts)}"
    )

published_orders = sorted(
    int(row["published_order"])
    for row in canonical
)

if published_orders != list(
    range(1, 417)
):
    raise SystemExit(
        "PUBLISHED_ORDER_NOT_EXACT_1_TO_416"
    )

expected_section = {
    "VERY_HIGH":
        "HIGH_PRIORITY_SECTION",
    "HIGH":
        "HIGH_PRIORITY_SECTION",
    "MEDIUM":
        "MEDIUM_PRIORITY_SECTION",
    "LOW":
        "LOW_PRIORITY_SECTION",
    "VERY_LOW":
        "LOW_PRIORITY_SECTION",
}

for row in canonical:
    impact = row[
        "impact_class"
    ].strip()

    section = row[
        "section"
    ].strip()

    if impact not in expected_section:
        raise SystemExit(
            f"UNKNOWN_IMPACT_CLASS={impact}"
        )

    if section != expected_section[
        impact
    ]:
        raise SystemExit(
            f"SECTION_IMPACT_MAPPING_FAIL="
            f"{row['route_id']}|{section}|{impact}"
        )

print(
    "SECTION_IS_DETERMINISTIC_COARSENING_OF_IMPACT_CLASS=YES"
)

print(
    "PUBLISHED_ORDER_EXCLUDED_FROM_BENCHMARK_METRIC=YES"
)

community_routes = defaultdict(
    list
)

for rid, context in context_by_id.items():
    official = canonical_by_id[
        rid
    ]

    community = context[
        "community"
    ].strip()

    community_routes[
        community
    ].append(
        {
            "route_id":
                rid,
            "impact_class":
                official[
                    "impact_class"
                ].strip(),
            "section":
                official[
                    "section"
                ].strip(),
        }
    )

if len(community_routes) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(community_routes)}"
    )

summary_rows = []

for community in sorted(
    community_routes
):
    rows = community_routes[
        community
    ]

    counts = Counter(
        row["impact_class"]
        for row in rows
    )

    n = len(rows)

    high_n = (
        counts["VERY_HIGH"]
        + counts["HIGH"]
    )

    low_n = (
        counts["LOW"]
        + counts["VERY_LOW"]
    )

    summary_rows.append({
        "community":
            community,
        "route_n":
            n,
        "very_high_n":
            counts["VERY_HIGH"],
        "high_n":
            counts["HIGH"],
        "medium_n":
            counts["MEDIUM"],
        "low_n":
            counts["LOW"],
        "very_low_n":
            counts["VERY_LOW"],
        "high_or_very_high_n":
            high_n,
        "low_or_very_low_n":
            low_n,
        "very_high_share":
            counts["VERY_HIGH"] / n,
        "high_or_very_high_share":
            high_n / n,
        "medium_share":
            counts["MEDIUM"] / n,
        "low_or_very_low_share":
            low_n / n,
    })

if sum(
    row["route_n"]
    for row in summary_rows
) != 416:
    raise SystemExit(
        "COMMUNITY_ROUTE_TOTAL_FAIL"
    )

with SUMMARY_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = list(
        summary_rows[0].keys()
    )

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
    )

    writer.writeheader()

    for row in summary_rows:
        out = dict(row)

        for field in (
            "very_high_share",
            "high_or_very_high_share",
            "medium_share",
            "low_or_very_low_share",
        ):
            out[field] = (
                f"{row[field]:.6f}"
            )

        writer.writerow(
            out
        )

summary_by_community = {
    row["community"]: row
    for row in summary_rows
}

scores_by_community = {
    row["community"]: row
    for row in community_scores
}

if set(
    summary_by_community
) != set(
    scores_by_community
):
    raise SystemExit(
        "COMMUNITY_SCORE_BENCHMARK_SET_MISMATCH"
    )

comparison_rows = []

print()
print(
    "=== OFFICIAL IMPACT COMPOSITION BY COMMUNITY ==="
)

for row in sorted(
    summary_rows,
    key=lambda x: (
        -x[
            "high_or_very_high_share"
        ],
        -x[
            "very_high_share"
        ],
        x["community"],
    ),
):
    print(
        f"{row['community']}"
        f"\troutes={row['route_n']}"
        f"\tVH={row['very_high_n']}"
        f"\tH={row['high_n']}"
        f"\tM={row['medium_n']}"
        f"\tL={row['low_n']}"
        f"\tVL={row['very_low_n']}"
        f"\thigh_share="
        f"{row['high_or_very_high_share']:.6f}"
    )

print()
print(
    "=== SCENARIO VS OFFICIAL IMPACT ASSOCIATION ==="
)

for sid in SCENARIOS:
    scenario_scores = []
    high_shares = []
    very_high_shares = []
    low_shares = []

    top5 = []
    outside_top5 = []

    for community in sorted(
        summary_by_community
    ):
        benchmark = summary_by_community[
            community
        ]

        model = scores_by_community[
            community
        ]

        score = float(
            model[
                f"{sid}_score"
            ]
        )

        rank = float(
            model[
                f"{sid}_rank"
            ]
        )

        scenario_scores.append(
            score
        )

        high_shares.append(
            benchmark[
                "high_or_very_high_share"
            ]
        )

        very_high_shares.append(
            benchmark[
                "very_high_share"
            ]
        )

        low_shares.append(
            benchmark[
                "low_or_very_low_share"
            ]
        )

        if rank <= 5:
            top5.append(
                benchmark
            )
        else:
            outside_top5.append(
                benchmark
            )

    high_rho = spearman(
        scenario_scores,
        high_shares,
    )

    very_high_rho = spearman(
        scenario_scores,
        very_high_shares,
    )

    low_rho = spearman(
        scenario_scores,
        low_shares,
    )

    top5_route_n = sum(
        row["route_n"]
        for row in top5
    )

    top5_high_n = sum(
        row["high_or_very_high_n"]
        for row in top5
    )

    other_route_n = sum(
        row["route_n"]
        for row in outside_top5
    )

    other_high_n = sum(
        row["high_or_very_high_n"]
        for row in outside_top5
    )

    top5_route_weighted_high_share = (
        top5_high_n
        / top5_route_n
    )

    other_route_weighted_high_share = (
        other_high_n
        / other_route_n
    )

    top5_unweighted_mean_high_share = (
        statistics.mean(
            row[
                "high_or_very_high_share"
            ]
            for row in top5
        )
    )

    other_unweighted_mean_high_share = (
        statistics.mean(
            row[
                "high_or_very_high_share"
            ]
            for row in outside_top5
        )
    )

    comparison_rows.append({
        "scenario_id":
            sid,
        "community_spearman_score_vs_high_or_very_high_share":
            high_rho,
        "community_spearman_score_vs_very_high_share":
            very_high_rho,
        "community_spearman_score_vs_low_or_very_low_share":
            low_rho,
        "top5_community_n":
            len(top5),
        "top5_route_n":
            top5_route_n,
        "top5_high_or_very_high_route_n":
            top5_high_n,
        "top5_route_weighted_high_share":
            top5_route_weighted_high_share,
        "outside_top5_route_n":
            other_route_n,
        "outside_top5_high_or_very_high_route_n":
            other_high_n,
        "outside_top5_route_weighted_high_share":
            other_route_weighted_high_share,
        "top5_unweighted_mean_community_high_share":
            top5_unweighted_mean_high_share,
        "outside_top5_unweighted_mean_community_high_share":
            other_unweighted_mean_high_share,
        "unweighted_mean_high_share_difference":
            top5_unweighted_mean_high_share
            - other_unweighted_mean_high_share,
    })

    print(
        f"{sid}"
        f"\tSpearman_score_vs_high_share="
        f"{high_rho:.6f}"
        f"\tSpearman_score_vs_VH_share="
        f"{very_high_rho:.6f}"
        f"\tSpearman_score_vs_low_share="
        f"{low_rho:.6f}"
        f"\ttop5_route_weighted_high_share="
        f"{top5_route_weighted_high_share:.6f}"
        f"\tother_route_weighted_high_share="
        f"{other_route_weighted_high_share:.6f}"
        f"\ttop5_unweighted_mean_high_share="
        f"{top5_unweighted_mean_high_share:.6f}"
        f"\tother_unweighted_mean_high_share="
        f"{other_unweighted_mean_high_share:.6f}"
    )

with COMPARE_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = list(
        comparison_rows[0].keys()
    )

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
        delimiter="\t",
    )

    writer.writeheader()

    for row in comparison_rows:
        out = dict(row)

        for field in fields:
            if (
                "spearman" in field
                or "share" in field
                or "difference" in field
            ):
                out[field] = (
                    f"{float(row[field]):.6f}"
                )

        writer.writerow(
            out
        )

lines = []

def add(text=""):
    lines.append(text)

add("NPT OFFICIAL IMPACT BENCHMARK COMPARISON")
add()
add("BENCHMARK_SOURCE=CANONICAL_PUBLISHED_NPT_TFW_ROUTE_EVIDENCE")
add("BENCHMARK_PRIMARY_FIELD=IMPACT_CLASS")
add("BENCHMARK_CLASSES=VERY_HIGH|HIGH|MEDIUM|LOW|VERY_LOW")
add()
add("SECTION_IS_INDEPENDENT_BENCHMARK=NO")
add("SECTION_IS_DETERMINISTIC_COARSENING_OF_IMPACT_CLASS=YES")
add("HIGH_PRIORITY_SECTION_EQUIVALENT_TO_VERY_HIGH_OR_HIGH=YES")
add("MEDIUM_PRIORITY_SECTION_EQUIVALENT_TO_MEDIUM=YES")
add("LOW_PRIORITY_SECTION_EQUIVALENT_TO_LOW_OR_VERY_LOW=YES")
add()
add("PUBLISHED_ORDER_USED_AS_BENCHMARK_METRIC=NO")
add("PUBLISHED_ORDER_REASON=SUBSTANTIVE_RANKING_PROVENANCE_NOT_ESTABLISHED")
add()
add("COMMUNITY_N=16")
add("ROUTE_N=416")
add("OFFICIAL_VERY_HIGH_N=86")
add("OFFICIAL_HIGH_N=84")
add("OFFICIAL_MEDIUM_N=79")
add("OFFICIAL_LOW_N=92")
add("OFFICIAL_VERY_LOW_N=75")
add()
add("SCENARIO_ASSOCIATIONS")

for row in comparison_rows:
    add(
        f"{row['scenario_id']}"
        f"\tSpearman_score_vs_high_share="
        f"{row['community_spearman_score_vs_high_or_very_high_share']:.6f}"
        f"\tSpearman_score_vs_VH_share="
        f"{row['community_spearman_score_vs_very_high_share']:.6f}"
        f"\tSpearman_score_vs_low_share="
        f"{row['community_spearman_score_vs_low_or_very_low_share']:.6f}"
        f"\ttop5_route_weighted_high_share="
        f"{row['top5_route_weighted_high_share']:.6f}"
        f"\toutside_top5_route_weighted_high_share="
        f"{row['outside_top5_route_weighted_high_share']:.6f}"
        f"\ttop5_unweighted_mean_high_share="
        f"{row['top5_unweighted_mean_community_high_share']:.6f}"
        f"\toutside_top5_unweighted_mean_high_share="
        f"{row['outside_top5_unweighted_mean_community_high_share']:.6f}"
    )

add()
add("INTERPRETATION_BOUNDARY")
add("OFFICIAL_IMPACT_USED_AS_MODEL_INPUT=NO")
add("OFFICIAL_SECTION_USED_AS_MODEL_INPUT=NO")
add("OFFICIAL_PUBLISHED_ORDER_USED_AS_MODEL_INPUT=NO")
add("OFFICIAL_BENCHMARK_IS_EXTERNAL_OUTCOME_COMPARISON=YES")
add("COMMUNITY_LEVEL_ASSOCIATION_IS_CAUSAL_EVIDENCE=NO")
add("ROUTE_WEIGHTED_SHARE_IS_INDEPENDENT_416_OBSERVATION_TEST=NO")
add("STATISTICAL_SIGNIFICANCE_TEST_PERFORMED=NO")
add("IMPACT_ORDINAL_AVERAGED_AS_CARDINAL_SCORE=NO")
add("PRECISE_MODEL_ROUTE_RANKING_CREATED=NO")
add("WITHIN_COMMUNITY_OFFICIAL_VARIATION_PREDICTED_BY_MODEL=NO")
add()
add("OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=YES")
add("NEXT=IDENTIFY_ROBUST_ALIGNMENT_AND_MISMATCH_COMMUNITIES")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print("=== HASHES ===")

print(
    "official_benchmark_community_summary_sha256="
    + sha256(
        SUMMARY_OUT
    )
)

print(
    "official_benchmark_scenario_comparison_sha256="
    + sha256(
        COMPARE_OUT
    )
)

print(
    "official_benchmark_comparison_report_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print("OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=YES")
print("OFFICIAL_IMPACT_USED_AS_MODEL_INPUT=NO")
print("PUBLISHED_ORDER_USED_AS_BENCHMARK_METRIC=NO")
print("PRECISE_ROUTE_RANKING_CALCULATED=NO")
print("NEXT=IDENTIFY_ROBUST_ALIGNMENT_AND_MISMATCH_COMMUNITIES")
print("=" * 60)
