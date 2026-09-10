from pathlib import Path
import csv
import hashlib
import statistics

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

CLASSIFICATION = P / "02_Data/community_alignment_mismatch_classification.csv"
NORMALISED = P / "02_Data/community_normalised_evidence_matrix.csv"
SCENARIO_FILE = P / "02_Data/community_scenario_scores.csv"
BENCHMARK = P / "02_Data/official_benchmark_community_summary.csv"

OUT = P / "02_Data/community_decision_support_synthesis.csv"
REPORT = P / "04_QA/MISMATCH_DRIVER_AND_DECISION_SUPPORT_SYNTHESIS.txt"

EXPECTED = {
    CLASSIFICATION:
        "da0bd175be29b97219de2bc1829973706acff2942c0094c879d585dc32dcdaff",
    NORMALISED:
        "788070fb62fb321eaf6c09a994c0278a0ac15692479b3c29715705ddd777daaf",
    SCENARIO_FILE:
        "3092e047b4b90506a135a1dc2ac903138d8f7924200b6edc812e595059c6ba09",
    BENCHMARK:
        "45c5caaa63324fbea40886f3da52bf5f34a426c178cd4908e674a6950787e0a1",
}

CRITERIA = {
    "C1_POPULATION": "c1_priority_rank_pct",
    "C2_EQUITY": "c2_priority_rank_pct",
    "C5_PT_DEFICIT": "c5_priority_rank_pct",
    "C10_ROAD_SAFETY": "c10_priority_rank_pct",
}

SCENARIO_IDS = [
    "S0_BALANCED",
    "S1_POPULATION_EMPHASIS",
    "S2_EQUITY_EMPHASIS",
    "S3_PT_DEFICIT_EMPHASIS",
    "S4_SAFETY_EMPHASIS",
]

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

print("=" * 60)
print("NPT — MISMATCH DRIVER / DECISION SUPPORT SYNTHESIS")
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

classification = read_csv(
    CLASSIFICATION
)

normalised = read_csv(
    NORMALISED
)

scenario_rows = read_csv(
    SCENARIO_FILE
)

benchmark = read_csv(
    BENCHMARK
)

for name, rows in {
    "classification": classification,
    "normalised": normalised,
    "scenarios": scenario_rows,
    "benchmark": benchmark,
}.items():
    if len(rows) != 16:
        raise SystemExit(
            f"{name.upper()}_EXPECTED_16_ACTUAL_{len(rows)}"
        )

classification_by = {
    row["community"]: row
    for row in classification
}

normalised_by = {
    row["community"]: row
    for row in normalised
}

scenarios_by = {
    row["community"]: row
    for row in scenario_rows
}

benchmark_by = {
    row["community"]: row
    for row in benchmark
}

sets = [
    set(classification_by),
    set(normalised_by),
    set(scenarios_by),
    set(benchmark_by),
]

if not all(
    s == sets[0]
    for s in sets[1:]
):
    raise SystemExit(
        "COMMUNITY_SET_MISMATCH"
    )

rows = []

for community in sorted(
    classification_by
):
    cls = classification_by[
        community
    ]

    norm = normalised_by[
        community
    ]

    scenario = scenarios_by[
        community
    ]

    benchmark_row = benchmark_by[
        community
    ]

    criterion_values = {
        criterion: float(
            norm[field]
        )
        for criterion, field
        in CRITERIA.items()
    }

    ordered = sorted(
        criterion_values.items(),
        key=lambda x: (
            -x[1],
            x[0],
        ),
    )

    strongest_criterion = ordered[0][0]
    strongest_value = ordered[0][1]

    weakest_criterion = ordered[-1][0]
    weakest_value = ordered[-1][1]

    top5_scenarios = []

    for sid in SCENARIO_IDS:
        rank = float(
            scenario[
                f"{sid}_rank"
            ]
        )

        if rank <= 5:
            top5_scenarios.append(
                sid
            )

    mean_context = statistics.mean(
        criterion_values.values()
    )

    spread = (
        max(
            criterion_values.values()
        )
        - min(
            criterion_values.values()
        )
    )

    rows.append({
        "community":
            community,
        "classification":
            cls[
                "classification"
            ],
        "route_n":
            int(
                cls[
                    "route_n"
                ]
            ),
        "model_top5_scenario_n":
            int(
                cls[
                    "model_top5_scenario_n"
                ]
            ),
        "model_top5_scenarios":
            "|".join(
                top5_scenarios
            )
            if top5_scenarios
            else "NONE",
        "model_best_rank":
            float(
                cls[
                    "model_best_rank"
                ]
            ),
        "model_worst_rank":
            float(
                cls[
                    "model_worst_rank"
                ]
            ),
        "official_high_or_very_high_share":
            float(
                cls[
                    "official_high_or_very_high_share"
                ]
            ),
        "official_high_share_rank":
            float(
                cls[
                    "official_high_share_rank"
                ]
            ),
        "c1_population_priority":
            criterion_values[
                "C1_POPULATION"
            ],
        "c2_equity_priority":
            criterion_values[
                "C2_EQUITY"
            ],
        "c5_pt_deficit_priority":
            criterion_values[
                "C5_PT_DEFICIT"
            ],
        "c10_road_safety_priority":
            criterion_values[
                "C10_ROAD_SAFETY"
            ],
        "mean_context_score":
            mean_context,
        "criterion_spread":
            spread,
        "strongest_independent_driver":
            strongest_criterion,
        "strongest_driver_score":
            strongest_value,
        "weakest_independent_driver":
            weakest_criterion,
        "weakest_driver_score":
            weakest_value,
        "official_very_high_n":
            int(
                benchmark_row[
                    "very_high_n"
                ]
            ),
        "official_high_n":
            int(
                benchmark_row[
                    "high_n"
                ]
            ),
        "official_medium_n":
            int(
                benchmark_row[
                    "medium_n"
                ]
            ),
        "official_low_n":
            int(
                benchmark_row[
                    "low_n"
                ]
            ),
        "official_very_low_n":
            int(
                benchmark_row[
                    "very_low_n"
                ]
            ),
    })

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
            "official_high_or_very_high_share",
            "official_high_share_rank",
            "c1_population_priority",
            "c2_equity_priority",
            "c5_pt_deficit_priority",
            "c10_road_safety_priority",
            "mean_context_score",
            "criterion_spread",
            "strongest_driver_score",
            "weakest_driver_score",
        ):
            out[field] = (
                f"{float(row[field]):.6f}"
            )

        writer.writerow(
            out
        )

category_order = [
    "ROBUST_ALIGNMENT",
    "CONDITIONAL_ALIGNMENT",
    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH",
    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH",
    "NEITHER_HIGH_RESIDUAL",
]

print()
print("=== DRIVER SYNTHESIS ===")

for category in category_order:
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

    for row in sorted(
        members,
        key=lambda x: (
            -x[
                "model_top5_scenario_n"
            ],
            x[
                "model_best_rank"
            ],
            x[
                "community"
            ],
        ),
    ):
        print(
            f"{row['community']}"
            f"\ttop5={row['model_top5_scenario_n']}/5"
            f"\tbest={row['model_best_rank']:.1f}"
            f"\tworst={row['model_worst_rank']:.1f}"
            f"\tofficial_high_share="
            f"{row['official_high_or_very_high_share']:.3f}"
            f"\tC1={row['c1_population_priority']:.3f}"
            f"\tC2={row['c2_equity_priority']:.3f}"
            f"\tC5={row['c5_pt_deficit_priority']:.3f}"
            f"\tC10={row['c10_road_safety_priority']:.3f}"
            f"\tstrongest={row['strongest_independent_driver']}"
        )

lines = []

def add(text=""):
    lines.append(text)

add("NPT MISMATCH DRIVER AND DECISION SUPPORT SYNTHESIS")
add()
add("ANALYSIS_LEVEL=COMMUNITY")
add("COMMUNITY_N=16")
add("CRITERION_VALUES=CANONICAL_PRIORITY_RANK_PERCENTILES")
add()
add("CRITERIA")
add("C1_POPULATION=COMMUNITY_POPULATION_CONTEXT")
add("C2_EQUITY=WIMD_2025_DEPRIVATION_CONTEXT")
add("C5_PT_DEFICIT=LOW_BUS_ACCESS_NODE_PROVISION_CONTEXT")
add("C10_ROAD_SAFETY=REPORTED_INJURY_COLLISION_CONTEXT")
add()

for category in category_order:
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
        add()
        continue

    for row in sorted(
        members,
        key=lambda x: (
            -x[
                "model_top5_scenario_n"
            ],
            x[
                "model_best_rank"
            ],
            x[
                "community"
            ],
        ),
    ):
        add(
            f"{row['community']}"
            f"\tmodel_top5={row['model_top5_scenario_n']}/5"
            f"\tbest={row['model_best_rank']:.1f}"
            f"\tworst={row['model_worst_rank']:.1f}"
            f"\tofficial_high_share="
            f"{row['official_high_or_very_high_share']:.6f}"
            f"\tC1={row['c1_population_priority']:.6f}"
            f"\tC2={row['c2_equity_priority']:.6f}"
            f"\tC5={row['c5_pt_deficit_priority']:.6f}"
            f"\tC10={row['c10_road_safety_priority']:.6f}"
            f"\tstrongest="
            f"{row['strongest_independent_driver']}"
            f"\ttop5_scenarios="
            f"{row['model_top5_scenarios']}"
        )

    add()

add("DECISION_SUPPORT_INTERPRETATION")
add("ROBUST_ALIGNMENT_MEANS_HIGH_INDEPENDENT_CONTEXT_AND_HIGH_OFFICIAL_IMPACT_PROFILE=YES")
add("CONDITIONAL_ALIGNMENT_MEANS_ALIGNMENT_DEPENDS_ON_VALUE_WEIGHTING=YES")
add("HIGH_CONTEXT_LOW_OFFICIAL_IDENTIFIES_CONTEXT_NOT_REFLECTED_IN_HIGH_OFFICIAL_IMPACT_SHARE=YES")
add("LOW_CONTEXT_HIGH_OFFICIAL_IDENTIFIES_OFFICIAL_ROUTE_IMPACT_NOT_EXPLAINED_BY_CURRENT_CONTEXT_CRITERIA=YES")
add("MISMATCH_IS_EVIDENCE_OF_OFFICIAL_ERROR=NO")
add("MISMATCH_IS_EVIDENCE_OF_MODEL_ERROR=NO")
add("MISMATCH_CAN_REFLECT_ROUTE_SPECIFIC_FACTORS_ABSENT_FROM_COMMUNITY_CONTEXT_MODEL=YES")
add()
add("STRUCTURAL_LIMITATIONS")
add("C1_C2_C5_C10_ARE_COMMUNITY_LEVEL=YES")
add("ROUTE_GEOMETRY_FOR_2026_CANDIDATES_AVAILABLE=NO")
add("WITHIN_COMMUNITY_ROUTE_DIFFERENCES_EXPLAINED=NO")
add("COST_RESOURCE_CONSTRAINT_INCLUDED=NO")
add("ROUTE_GAP_QUALITY_INCLUDED=NO")
add("EMPLOYMENT_ACCESS_INCLUDED=NO")
add("SCHOOL_ACCESS_INCLUDED=NO")
add("OFFICIAL_IMPACT_INCLUDED_AS_INPUT=NO")
add()
add("DECISION_SUPPORT_SYNTHESIS_COMPLETE=YES")
add("NEXT=BUILD_FINAL_ROBUSTNESS_FINDINGS_AND_PROJECT_OUTPUTS")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print("=== HASHES ===")
print(
    "community_decision_support_synthesis_sha256="
    + sha256(
        OUT
    )
)
print(
    "mismatch_driver_synthesis_report_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print("DECISION_SUPPORT_SYNTHESIS_COMPLETE=YES")
print("NEW_RANKING_CREATED=NO")
print("OFFICIAL_IMPACT_USED_AS_MODEL_INPUT=NO")
print("PRECISE_ROUTE_RANKING_CALCULATED=NO")
print("NEXT=BUILD_FINAL_ROBUSTNESS_FINDINGS_AND_PROJECT_OUTPUTS")
print("=" * 60)
