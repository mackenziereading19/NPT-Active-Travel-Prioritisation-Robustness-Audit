from pathlib import Path
import csv
import hashlib
import math
import statistics

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

COMMUNITY = P / "02_Data/community_normalised_evidence_matrix.csv"
ROUTE = P / "02_Data/route_normalised_evidence_matrix.csv"
WEIGHTS = P / "00_Control/WEIGHT_SCENARIO_ARCHITECTURE.csv"
NORM_QA = P / "04_QA/NORMALISATION_ARCHITECTURE_FREEZE.txt"
WEIGHT_QA = P / "04_QA/WEIGHT_SCENARIO_ARCHITECTURE_FREEZE.txt"

SCORES_OUT = P / "02_Data/community_scenario_scores.csv"
STABILITY_OUT = P / "04_QA/SCENARIO_RANK_STABILITY.tsv"
REPORT = P / "04_QA/SCENARIO_RANK_STABILITY.txt"

EXPECTED = {
    COMMUNITY:
        "788070fb62fb321eaf6c09a994c0278a0ac15692479b3c29715705ddd777daaf",
    ROUTE:
        "9fc54b7e25e2e1f1f252913042a3985bac5a4a2d7ddd8715e6cd44e9701a948d",
    WEIGHTS:
        "b4b566da147b81db02ffb530bd5c05f50dff3627150bd563ad509fea66a8d8b2",
    NORM_QA:
        "3cda98227bc18a6a2324261cd54afc16b8b0d4bcec622ffd68098fd40f340760",
    WEIGHT_QA:
        "c1499022890b7b4d543efe6985ff33ab149342b31d619d69a4507de840f188c3",
}

CRITERIA = {
    "c1_weight": "c1_priority_rank_pct",
    "c2_weight": "c2_priority_rank_pct",
    "c5_weight": "c5_priority_rank_pct",
    "c10_weight": "c10_priority_rank_pct",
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

def average_descending_ranks(values):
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

    num = sum(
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

    return num / math.sqrt(
        dx * dy
    )

def spearman_from_ranks(x, y):
    return pearson(x, y)

print("=" * 60)
print("NPT — SCENARIO SCORES AND RANK STABILITY")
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
    SCORES_OUT,
    STABILITY_OUT,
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

if len(communities) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(communities)}"
    )

if len(scenarios) != 5:
    raise SystemExit(
        f"EXPECTED_5_SCENARIOS_ACTUAL_{len(scenarios)}"
    )

scenario_ids = [
    row["scenario_id"]
    for row in scenarios
]

if len(
    set(scenario_ids)
) != 5:
    raise SystemExit(
        "DUPLICATE_SCENARIO_ID"
    )

for scenario in scenarios:
    total = sum(
        float(
            scenario[field]
        )
        for field in CRITERIA
    )

    if not math.isclose(
        total,
        1.0,
        rel_tol=0.0,
        abs_tol=1e-9,
    ):
        raise SystemExit(
            f"SCENARIO_WEIGHT_SUM_FAIL="
            f"{scenario['scenario_id']}|{total}"
        )

for row in communities:
    for field in CRITERIA.values():
        value = float(
            row[field]
        )

        if not (
            0.0 <= value <= 1.0
        ):
            raise SystemExit(
                f"NORMALISED_VALUE_OUT_OF_RANGE="
                f"{row['community']}|{field}|{value}"
            )

score_by_scenario = {}
rank_by_scenario = {}

for scenario in scenarios:
    sid = scenario[
        "scenario_id"
    ]

    scores = []

    for row in communities:
        score = sum(
            float(
                scenario[weight_field]
            )
            * float(
                row[criterion_field]
            )
            for weight_field, criterion_field
            in CRITERIA.items()
        )

        scores.append(
            score
        )

    ranks = average_descending_ranks(
        scores
    )

    score_by_scenario[
        sid
    ] = scores

    rank_by_scenario[
        sid
    ] = ranks

score_rows = []

for i, community in enumerate(
    communities
):
    output = {
        "community":
            community["community"],
        "route_n":
            community["route_n"],
        "c1_priority_rank_pct":
            community[
                "c1_priority_rank_pct"
            ],
        "c2_priority_rank_pct":
            community[
                "c2_priority_rank_pct"
            ],
        "c5_priority_rank_pct":
            community[
                "c5_priority_rank_pct"
            ],
        "c10_priority_rank_pct":
            community[
                "c10_priority_rank_pct"
            ],
    }

    for sid in scenario_ids:
        output[
            f"{sid}_score"
        ] = (
            f"{score_by_scenario[sid][i]:.6f}"
        )

        output[
            f"{sid}_rank"
        ] = (
            f"{rank_by_scenario[sid][i]:.1f}"
        )

    score_rows.append(
        output
    )

with SCORES_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=list(
            score_rows[0].keys()
        ),
    )

    writer.writeheader()
    writer.writerows(
        score_rows
    )

stability_rows = []

for i, community in enumerate(
    communities
):
    ranks = [
        rank_by_scenario[
            sid
        ][i]
        for sid in scenario_ids
    ]

    scores = [
        score_by_scenario[
            sid
        ][i]
        for sid in scenario_ids
    ]

    stability_rows.append({
        "community":
            community["community"],
        "route_n":
            community["route_n"],
        "best_rank":
            min(ranks),
        "worst_rank":
            max(ranks),
        "rank_range":
            max(ranks) - min(ranks),
        "mean_rank":
            statistics.mean(ranks),
        "rank_sd":
            statistics.pstdev(ranks),
        "mean_score":
            statistics.mean(scores),
        "score_sd":
            statistics.pstdev(scores),
        "top3_scenario_n":
            sum(
                1
                for rank in ranks
                if rank <= 3
            ),
        "top5_scenario_n":
            sum(
                1
                for rank in ranks
                if rank <= 5
            ),
        "bottom5_scenario_n":
            sum(
                1
                for rank in ranks
                if rank >= 12
            ),
    })

with STABILITY_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = list(
        stability_rows[0].keys()
    )

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
        delimiter="\t",
    )

    writer.writeheader()

    for row in stability_rows:
        out = dict(row)

        for field in (
            "best_rank",
            "worst_rank",
            "rank_range",
            "mean_rank",
            "rank_sd",
            "mean_score",
            "score_sd",
        ):
            out[field] = (
                f"{row[field]:.6f}"
            )

        writer.writerow(
            out
        )

scenario_winners = {}

for sid in scenario_ids:
    ranks = rank_by_scenario[
        sid
    ]

    winners = [
        communities[i][
            "community"
        ]
        for i, rank in enumerate(
            ranks
        )
        if math.isclose(
            rank,
            1.0,
            rel_tol=0.0,
            abs_tol=1e-12,
        )
    ]

    scenario_winners[
        sid
    ] = winners

pairwise = []

for i, left in enumerate(
    scenario_ids
):
    for right in scenario_ids[
        i + 1:
    ]:
        rho = spearman_from_ranks(
            rank_by_scenario[left],
            rank_by_scenario[right],
        )

        pairwise.append(
            (
                left,
                right,
                rho,
            )
        )

stable_top5 = [
    row["community"]
    for row in stability_rows
    if row[
        "top5_scenario_n"
    ] == 5
]

stable_top3 = [
    row["community"]
    for row in stability_rows
    if row[
        "top3_scenario_n"
    ] == 5
]

never_top5 = [
    row["community"]
    for row in stability_rows
    if row[
        "top5_scenario_n"
    ] == 0
]

most_sensitive = sorted(
    stability_rows,
    key=lambda row: (
        row["rank_range"],
        row["rank_sd"],
    ),
    reverse=True,
)

most_stable = sorted(
    stability_rows,
    key=lambda row: (
        row["rank_range"],
        row["rank_sd"],
    ),
)

print()
print("=== SCENARIO TOP 5 ===")

for sid in scenario_ids:
    order = sorted(
        range(
            len(communities)
        ),
        key=lambda i: (
            rank_by_scenario[sid][i],
            communities[i]["community"],
        ),
    )

    print()
    print(sid)

    for i in order[:5]:
        print(
            f"{rank_by_scenario[sid][i]:.1f}"
            f"\t{communities[i]['community']}"
            f"\tscore={score_by_scenario[sid][i]:.6f}"
        )

print()
print("=== PAIRWISE SCENARIO RANK CORRELATIONS ===")

for left, right, rho in pairwise:
    print(
        f"{left} vs {right}"
        f"\tSpearman={rho:.6f}"
    )

print()
print("=== MOST WEIGHT-SENSITIVE COMMUNITIES ===")

for row in most_sensitive[:5]:
    print(
        f"{row['community']}"
        f"\tbest={row['best_rank']:.1f}"
        f"\tworst={row['worst_rank']:.1f}"
        f"\trange={row['rank_range']:.1f}"
        f"\trank_sd={row['rank_sd']:.6f}"
    )

print()
print("=== MOST STABLE COMMUNITIES ===")

for row in most_stable[:5]:
    print(
        f"{row['community']}"
        f"\tbest={row['best_rank']:.1f}"
        f"\tworst={row['worst_rank']:.1f}"
        f"\trange={row['rank_range']:.1f}"
        f"\trank_sd={row['rank_sd']:.6f}"
    )

lines = []

def add(text=""):
    lines.append(text)

add("NPT SCENARIO SCORE AND RANK STABILITY")
add()
add("ANALYSIS_LEVEL=COMMUNITY")
add("COMMUNITY_N=16")
add("ROUTE_LEVEL_PRECISE_RANKING_CALCULATED=NO")
add("SCENARIO_N=5")
add("NORMALISATION=COMMUNITY_PRIORITY_RANK_PERCENTILE")
add()
add("SCENARIO_ROLE=ROBUSTNESS_STRESS_TEST")
add("AUTHORITATIVE_POLICY_WEIGHT_VECTOR_USED=NO")
add()
add("SCENARIO_WINNERS")

for sid in scenario_ids:
    add(
        f"{sid}="
        + "|".join(
            scenario_winners[sid]
        )
    )

add()
add("PAIRWISE_SCENARIO_RANK_CORRELATIONS")

for left, right, rho in pairwise:
    add(
        f"{left} vs {right}"
        f"\tSpearman={rho:.6f}"
    )

add()
add("STABLE_TOP3_ALL_SCENARIOS")

if stable_top3:
    for community in stable_top3:
        add(community)
else:
    add("NONE")

add()
add("STABLE_TOP5_ALL_SCENARIOS")

if stable_top5:
    for community in stable_top5:
        add(community)
else:
    add("NONE")

add()
add("NEVER_TOP5")

if never_top5:
    for community in never_top5:
        add(community)
else:
    add("NONE")

add()
add("WEIGHT_SENSITIVITY")

for row in most_sensitive:
    add(
        f"{row['community']}"
        f"\tbest_rank={row['best_rank']:.1f}"
        f"\tworst_rank={row['worst_rank']:.1f}"
        f"\trank_range={row['rank_range']:.1f}"
        f"\tmean_rank={row['mean_rank']:.6f}"
        f"\trank_sd={row['rank_sd']:.6f}"
    )

add()
add("INTERPRETATION_BOUNDARY")
add("SCENARIO_SCORE_IS_WEIGHTED_CONTEXT_SCORE=YES")
add("SCENARIO_SCORE_IS_ROUTE_BENEFIT_ESTIMATE=NO")
add("SCENARIO_SCORE_IS_CAUSAL_EFFECT_ESTIMATE=NO")
add("SCENARIO_SCORE_IS_OFFICIAL_NPT_PRIORITY_SCORE=NO")
add("SCENARIO_RANKS_TEST_VALUE_WEIGHT_SENSITIVITY=YES")
add("COMMUNITY_CONTEXT_VALUES_ARE_REPEATED_ACROSS_ROUTES=YES")
add("ROUTES_WITHIN_SAME_COMMUNITY_REMAIN_TIED_ON_NUMERIC_CONTEXT=YES")
add("C8_HAS_NOT_BEEN_CONVERTED_TO_NUMERIC_SCORE=YES")
add("C5_RAIL_PRESENCE_HAS_NOT_BEEN_CONVERTED_TO_NUMERIC_SCORE=YES")
add("OFFICIAL_IMPACT_RANKING_USED_AS_INPUT=NO")
add()
add("COMMUNITY_SCENARIO_SCORES_CALCULATED=YES")
add("COMMUNITY_RANK_STABILITY_CALCULATED=YES")
add("ROUTE_PRECISE_RANKING_CALCULATED=NO")
add("MINMAX_ROBUSTNESS_RUN_CALCULATED=NO")
add("OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=NO")
add("NEXT=RUN_NORMALISATION_ROBUSTNESS_AND_ROUTE_TIE_ANALYSIS")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print("=== HASHES ===")
print(
    "community_scenario_scores_sha256="
    + sha256(SCORES_OUT)
)
print(
    "scenario_rank_stability_table_sha256="
    + sha256(STABILITY_OUT)
)
print(
    "scenario_rank_stability_report_sha256="
    + sha256(REPORT)
)

print()
print("=" * 60)
print("COMMUNITY_SCENARIO_SCORES_CALCULATED=YES")
print("COMMUNITY_RANK_STABILITY_CALCULATED=YES")
print("ROUTE_PRECISE_RANKING_CALCULATED=NO")
print("MINMAX_ROBUSTNESS_RUN_CALCULATED=NO")
print("OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=NO")
print("NEXT=RUN_NORMALISATION_ROBUSTNESS_AND_ROUTE_TIE_ANALYSIS")
print("=" * 60)
