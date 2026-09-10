from pathlib import Path
import csv
import hashlib
import math

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

STABILITY = P / "04_QA/SCENARIO_RANK_STABILITY.tsv"
BENCHMARK = P / "02_Data/official_benchmark_community_summary.csv"
SCORES = P / "02_Data/community_scenario_scores.csv"
BENCHMARK_QA = P / "04_QA/OFFICIAL_BENCHMARK_COMPARISON.txt"

OUT = P / "02_Data/community_alignment_mismatch_classification.csv"
REPORT = P / "04_QA/ALIGNMENT_MISMATCH_CLASSIFICATION.txt"

EXPECTED = {
    STABILITY:
        "ebf059faeb9ed1154c379bd9107320b2a09462342586c00c02d8a8ccfb647e2c",
    BENCHMARK:
        "45c5caaa63324fbea40886f3da52bf5f34a426c178cd4908e674a6950787e0a1",
    SCORES:
        "3092e047b4b90506a135a1dc2ac903138d8f7924200b6edc812e595059c6ba09",
    BENCHMARK_QA:
        "dce9874ae490c48719d35191f9b59c911296b6efa1265674c89835fb92117622",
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

def average_descending_ranks(values):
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

        rank = (i + 1 + j) / 2.0

        for k in range(i, j):
            result[
                ordered[k][0]
            ] = rank

        i = j

    return result

print("=" * 60)
print("NPT — ALIGNMENT / MISMATCH CLASSIFICATION")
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

for path in (OUT, REPORT):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

stability = read_csv(
    STABILITY,
    delimiter="\t",
)

benchmark = read_csv(
    BENCHMARK,
)

scores = read_csv(
    SCORES,
)

if len(stability) != 16:
    raise SystemExit(
        f"EXPECTED_16_STABILITY_ROWS_ACTUAL_{len(stability)}"
    )

if len(benchmark) != 16:
    raise SystemExit(
        f"EXPECTED_16_BENCHMARK_ROWS_ACTUAL_{len(benchmark)}"
    )

if len(scores) != 16:
    raise SystemExit(
        f"EXPECTED_16_SCORE_ROWS_ACTUAL_{len(scores)}"
    )

stability_by = {
    row["community"]: row
    for row in stability
}

benchmark_by = {
    row["community"]: row
    for row in benchmark
}

scores_by = {
    row["community"]: row
    for row in scores
}

community_sets = [
    set(stability_by),
    set(benchmark_by),
    set(scores_by),
]

if not (
    community_sets[0]
    == community_sets[1]
    == community_sets[2]
):
    raise SystemExit(
        "COMMUNITY_SET_MISMATCH"
    )

communities = sorted(
    stability_by
)

official_high_shares = [
    float(
        benchmark_by[community][
            "high_or_very_high_share"
        ]
    )
    for community in communities
]

official_ranks = average_descending_ranks(
    official_high_shares
)

official_rank_by = {
    community: official_ranks[i]
    for i, community in enumerate(
        communities
    )
}

official_top5 = {
    community
    for community in communities
    if official_rank_by[
        community
    ] <= 5
}

if len(official_top5) != 5:
    raise SystemExit(
        f"EXPECTED_EXACTLY_5_OFFICIAL_TOP5_ACTUAL_{len(official_top5)}"
    )

rows = []

for community in communities:
    stable = stability_by[
        community
    ]

    benchmark_row = benchmark_by[
        community
    ]

    top5_n = int(
        stable[
            "top5_scenario_n"
        ]
    )

    official_rank = official_rank_by[
        community
    ]

    official_is_top5 = (
        official_rank <= 5
    )

    if (
        top5_n == 5
        and official_is_top5
    ):
        classification = (
            "ROBUST_ALIGNMENT"
        )

    elif (
        1 <= top5_n <= 4
        and official_is_top5
    ):
        classification = (
            "CONDITIONAL_ALIGNMENT"
        )

    elif (
        top5_n >= 1
        and not official_is_top5
    ):
        classification = (
            "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH"
        )

    elif (
        top5_n == 0
        and official_is_top5
    ):
        classification = (
            "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH"
        )

    else:
        classification = (
            "NEITHER_HIGH_RESIDUAL"
        )

    rows.append({
        "community":
            community,
        "route_n":
            int(
                benchmark_row[
                    "route_n"
                ]
            ),
        "model_top5_scenario_n":
            top5_n,
        "model_best_rank":
            float(
                stable[
                    "best_rank"
                ]
            ),
        "model_worst_rank":
            float(
                stable[
                    "worst_rank"
                ]
            ),
        "model_rank_range":
            float(
                stable[
                    "rank_range"
                ]
            ),
        "official_high_or_very_high_share":
            float(
                benchmark_row[
                    "high_or_very_high_share"
                ]
            ),
        "official_high_or_very_high_n":
            int(
                benchmark_row[
                    "high_or_very_high_n"
                ]
            ),
        "official_high_share_rank":
            official_rank,
        "official_top5_high_share":
            int(
                official_is_top5
            ),
        "classification":
            classification,
    })

counts = {}

for row in rows:
    counts[
        row["classification"]
    ] = (
        counts.get(
            row["classification"],
            0,
        )
        + 1
    )

with OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = list(
        rows[0].keys()
    )

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
    )

    writer.writeheader()

    for row in rows:
        out = dict(row)

        for field in (
            "model_best_rank",
            "model_worst_rank",
            "model_rank_range",
            "official_high_or_very_high_share",
            "official_high_share_rank",
        ):
            out[field] = (
                f"{float(row[field]):.6f}"
            )

        writer.writerow(
            out
        )

print()
print("=== OFFICIAL TOP-FIVE HIGH-IMPACT SHARE ===")

for row in sorted(
    rows,
    key=lambda x: (
        x["official_high_share_rank"],
        x["community"],
    ),
):
    if row[
        "official_top5_high_share"
    ]:
        print(
            f"{row['official_high_share_rank']:.1f}"
            f"\t{row['community']}"
            f"\thigh_share="
            f"{row['official_high_or_very_high_share']:.6f}"
            f"\tmodel_top5_n="
            f"{row['model_top5_scenario_n']}"
        )

print()
print("=== CLASSIFICATIONS ===")

classification_order = [
    "ROBUST_ALIGNMENT",
    "CONDITIONAL_ALIGNMENT",
    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH",
    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH",
    "NEITHER_HIGH_RESIDUAL",
]

for category in classification_order:
    members = [
        row
        for row in rows
        if row[
            "classification"
        ] == category
    ]

    print()
    print(
        f"{category}"
        f"\tn={len(members)}"
    )

    if not members:
        print("NONE")
        continue

    for row in sorted(
        members,
        key=lambda x: (
            -x[
                "model_top5_scenario_n"
            ],
            x[
                "official_high_share_rank"
            ],
            x[
                "community"
            ],
        ),
    ):
        print(
            f"{row['community']}"
            f"\tmodel_top5_n="
            f"{row['model_top5_scenario_n']}"
            f"\tmodel_best="
            f"{row['model_best_rank']:.1f}"
            f"\tmodel_worst="
            f"{row['model_worst_rank']:.1f}"
            f"\tofficial_high_share="
            f"{row['official_high_or_very_high_share']:.6f}"
            f"\tofficial_share_rank="
            f"{row['official_high_share_rank']:.1f}"
        )

lines = []

def add(text=""):
    lines.append(text)

add("NPT ALIGNMENT / MISMATCH CLASSIFICATION")
add()
add("ANALYSIS_LEVEL=COMMUNITY")
add("COMMUNITY_N=16")
add()
add("MODEL_HIGH_SIGNAL_DEFINITION=TOP5_IN_AT_LEAST_ONE_OF_FIVE_WEIGHT_SCENARIOS")
add("MODEL_ROBUST_HIGH_SIGNAL_DEFINITION=TOP5_IN_ALL_FIVE_WEIGHT_SCENARIOS")
add("OFFICIAL_HIGH_SIGNAL_DEFINITION=TOP5_COMMUNITIES_BY_VERY_HIGH_OR_HIGH_ROUTE_SHARE")
add()
add("CLASSIFICATION_RULES")
add("ROBUST_ALIGNMENT=MODEL_TOP5_5_OF_5_AND_OFFICIAL_TOP5")
add("CONDITIONAL_ALIGNMENT=MODEL_TOP5_1_TO_4_OF_5_AND_OFFICIAL_TOP5")
add("HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH=MODEL_TOP5_AT_LEAST_1_AND_OFFICIAL_NOT_TOP5")
add("LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH=MODEL_TOP5_0_AND_OFFICIAL_TOP5")
add("NEITHER_HIGH_RESIDUAL=MODEL_TOP5_0_AND_OFFICIAL_NOT_TOP5")
add()
add("CLASSIFICATION_COUNTS")

for category in classification_order:
    add(
        f"{category}="
        f"{counts.get(category, 0)}"
    )

for category in classification_order:
    add()
    add(category)

    members = [
        row
        for row in rows
        if row[
            "classification"
        ] == category
    ]

    if not members:
        add("NONE")
        continue

    for row in sorted(
        members,
        key=lambda x: (
            -x[
                "model_top5_scenario_n"
            ],
            x[
                "official_high_share_rank"
            ],
            x[
                "community"
            ],
        ),
    ):
        add(
            f"{row['community']}"
            f"\tmodel_top5_n="
            f"{row['model_top5_scenario_n']}"
            f"\tbest_rank="
            f"{row['model_best_rank']:.1f}"
            f"\tworst_rank="
            f"{row['model_worst_rank']:.1f}"
            f"\tofficial_high_share="
            f"{row['official_high_or_very_high_share']:.6f}"
            f"\tofficial_share_rank="
            f"{row['official_high_share_rank']:.1f}"
        )

add()
add("INTERPRETATION_BOUNDARY")
add("CLASSIFICATION_IS_DESCRIPTIVE_DECISION_SUPPORT=YES")
add("CLASSIFICATION_IS_CAUSAL_VALIDATION=NO")
add("OFFICIAL_IMPACT_IS_MODEL_INPUT=NO")
add("OFFICIAL_TOP5_THRESHOLD_IS_RANK_BASED=YES")
add("ARBITRARY_PERCENTAGE_IMPACT_THRESHOLD_USED=NO")
add("MODEL_TOP5_SIGNAL_DEPENDS_ON_WEIGHT_SCENARIOS=YES")
add("HIGH_CONTEXT_LOW_OFFICIAL_MEANS_OFFICIAL_ASSESSMENT_IS_WRONG=NO")
add("LOW_CONTEXT_HIGH_OFFICIAL_MEANS_MODEL_INVALID=NO")
add("MISMATCH_IDENTIFIES_DIFFERENT_EVIDENCE_OR_OBJECTIVES=YES")
add("WITHIN_COMMUNITY_ROUTE_VARIATION_REMAINS_UNEXPLAINED=YES")
add()
add("ALIGNMENT_MISMATCH_CLASSIFICATION_COMPLETE=YES")
add("NEXT=INTERPRET_MISMATCH_DRIVERS_AND_BUILD_DECISION_SUPPORT_SYNTHESIS")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print("=== HASHES ===")
print(
    "alignment_mismatch_classification_sha256="
    + sha256(
        OUT
    )
)
print(
    "alignment_mismatch_report_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print("ALIGNMENT_MISMATCH_CLASSIFICATION_COMPLETE=YES")
print("OFFICIAL_IMPACT_USED_AS_MODEL_INPUT=NO")
print("PRECISE_ROUTE_RANKING_CALCULATED=NO")
print("NEXT=INTERPRET_MISMATCH_DRIVERS_AND_BUILD_DECISION_SUPPORT_SYNTHESIS")
print("=" * 60)
