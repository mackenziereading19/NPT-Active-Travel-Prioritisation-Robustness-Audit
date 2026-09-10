from pathlib import Path
from collections import Counter
import csv
import hashlib
import math

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

SYNTHESIS = P / "02_Data/community_decision_support_synthesis.csv"
CLASSIFICATION = P / "02_Data/community_alignment_mismatch_classification.csv"
SCENARIO_STABILITY = P / "04_QA/SCENARIO_RANK_STABILITY.tsv"
NORM_COMPARE = P / "04_QA/NORMALISATION_SCENARIO_RANK_COMPARISON.tsv"
BENCHMARK_COMPARE = P / "04_QA/OFFICIAL_BENCHMARK_SCENARIO_COMPARISON.tsv"
TIE_REPORT = P / "04_QA/ROUTE_TIE_STRUCTURE.txt"

OUT = P / "02_Data/community_final_robustness_summary.csv"
REPORT = P / "04_QA/FINAL_ROBUSTNESS_FINDINGS.txt"

EXPECTED = {
    SYNTHESIS:
        "fee9a3fe0631a0393764938743324163603441c90108b0912889282902f86a50",
    CLASSIFICATION:
        "da0bd175be29b97219de2bc1829973706acff2942c0094c879d585dc32dcdaff",
    SCENARIO_STABILITY:
        "ebf059faeb9ed1154c379bd9107320b2a09462342586c00c02d8a8ccfb647e2c",
    NORM_COMPARE:
        "057dbe88c58b950e49459c8ad0fd203c6b6e91fcc796576c9412e7bf0bed10f7",
    BENCHMARK_COMPARE:
        "debab6cbca1170c3773d71679e281c39c35e9edd22d153094c9b02e840fb2468",
    TIE_REPORT:
        "182e5c4e3b5ec056d606aa6654ae20a7f220768ce050608c57bdc6c1544c59fd",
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

print("=" * 60)
print("NPT — FINAL ROBUSTNESS FINDINGS")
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

synthesis = read_csv(
    SYNTHESIS
)

classification = read_csv(
    CLASSIFICATION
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

if len(synthesis) != 16:
    raise SystemExit(
        f"EXPECTED_16_SYNTHESIS_ROWS_ACTUAL_{len(synthesis)}"
    )

if len(classification) != 16:
    raise SystemExit(
        f"EXPECTED_16_CLASSIFICATION_ROWS_ACTUAL_{len(classification)}"
    )

if len(stability) != 16:
    raise SystemExit(
        f"EXPECTED_16_STABILITY_ROWS_ACTUAL_{len(stability)}"
    )

if len(norm) != 80:
    raise SystemExit(
        f"EXPECTED_80_NORMALISATION_COMPARISONS_ACTUAL_{len(norm)}"
    )

if len(benchmark) != 5:
    raise SystemExit(
        f"EXPECTED_5_BENCHMARK_SCENARIOS_ACTUAL_{len(benchmark)}"
    )

synthesis_by = {
    row["community"]: row
    for row in synthesis
}

class_by = {
    row["community"]: row
    for row in classification
}

stability_by = {
    row["community"]: row
    for row in stability
}

if not (
    set(synthesis_by)
    == set(class_by)
    == set(stability_by)
):
    raise SystemExit(
        "COMMUNITY_SET_MISMATCH"
    )

classification_counts = Counter(
    row["classification"]
    for row in synthesis
)

expected_classification_counts = {
    "ROBUST_ALIGNMENT": 1,
    "CONDITIONAL_ALIGNMENT": 3,
    "HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH": 7,
    "LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH": 1,
    "NEITHER_HIGH_RESIDUAL": 4,
}

if dict(classification_counts) != expected_classification_counts:
    raise SystemExit(
        "CLASSIFICATION_COUNTS_CHANGED="
        + repr(
            dict(classification_counts)
        )
    )

normalisation_max_change = max(
    float(
        row[
            "absolute_rank_change"
        ]
    )
    for row in norm
)

if not math.isclose(
    normalisation_max_change,
    6.0,
    rel_tol=0.0,
    abs_tol=1e-12,
):
    raise SystemExit(
        f"NORMALISATION_MAX_CHANGE_CHANGED={normalisation_max_change}"
    )

normalisation_spearman = {}

for scenario_id in sorted({
    row["scenario_id"]
    for row in norm
}):
    subset = [
        row
        for row in norm
        if row[
            "scenario_id"
        ] == scenario_id
    ]

    if len(subset) != 16:
        raise SystemExit(
            f"NORMALISATION_SCENARIO_ROW_COUNT_FAIL={scenario_id}"
        )

    x = [
        float(
            row[
                "rank_percentile_rank"
            ]
        )
        for row in subset
    ]

    y = [
        float(
            row[
                "minmax_rank"
            ]
        )
        for row in subset
    ]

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

    normalisation_spearman[
        scenario_id
    ] = (
        numerator
        / math.sqrt(
            dx * dy
        )
    )

benchmark_rhos = [
    float(
        row[
            "community_spearman_score_vs_high_or_very_high_share"
        ]
    )
    for row in benchmark
]

benchmark_min_rho = min(
    benchmark_rhos
)

benchmark_max_rho = max(
    benchmark_rhos
)

largest_weight_range = max(
    float(
        row[
            "rank_range"
        ]
    )
    for row in stability
)

largest_weight_movers = sorted(
    row["community"]
    for row in stability
    if math.isclose(
        float(
            row[
                "rank_range"
            ]
        ),
        largest_weight_range,
        rel_tol=0.0,
        abs_tol=1e-12,
    )
)

if largest_weight_range != 11.0:
    raise SystemExit(
        f"LARGEST_WEIGHT_RANGE_CHANGED={largest_weight_range}"
    )

robust_alignment = [
    row["community"]
    for row in synthesis
    if row[
        "classification"
    ] == "ROBUST_ALIGNMENT"
]

if robust_alignment != [
    "Port Talbot"
]:
    raise SystemExit(
        "ROBUST_ALIGNMENT_CHANGED="
        + repr(
            robust_alignment
        )
    )

summary_rows = []

for community in sorted(
    synthesis_by
):
    row = synthesis_by[
        community
    ]

    rank_range = float(
        row[
            "model_worst_rank"
        ]
    ) - float(
        row[
            "model_best_rank"
        ]
    )

    top5_n = int(
        row[
            "model_top5_scenario_n"
        ]
    )

    if top5_n == 5:
        weight_robustness = (
            "ROBUST_HIGH_CONTEXT"
        )
    elif top5_n >= 1:
        weight_robustness = (
            "WEIGHT_CONDITIONAL_HIGH_CONTEXT"
        )
    else:
        weight_robustness = (
            "NO_TOP5_CONTEXT_SIGNAL"
        )

    summary_rows.append({
        "community":
            community,
        "classification":
            row[
                "classification"
            ],
        "route_n":
            int(
                row[
                    "route_n"
                ]
            ),
        "model_top5_scenario_n":
            top5_n,
        "model_best_rank":
            float(
                row[
                    "model_best_rank"
                ]
            ),
        "model_worst_rank":
            float(
                row[
                    "model_worst_rank"
                ]
            ),
        "model_rank_range":
            rank_range,
        "weight_robustness":
            weight_robustness,
        "strongest_independent_driver":
            row[
                "strongest_independent_driver"
            ],
        "c1_population_priority":
            float(
                row[
                    "c1_population_priority"
                ]
            ),
        "c2_equity_priority":
            float(
                row[
                    "c2_equity_priority"
                ]
            ),
        "c5_pt_deficit_priority":
            float(
                row[
                    "c5_pt_deficit_priority"
                ]
            ),
        "c10_road_safety_priority":
            float(
                row[
                    "c10_road_safety_priority"
                ]
            ),
        "official_high_or_very_high_share":
            float(
                row[
                    "official_high_or_very_high_share"
                ]
            ),
        "official_high_share_rank":
            float(
                row[
                    "official_high_share_rank"
                ]
            ),
    })

with OUT.open(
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
            "model_best_rank",
            "model_worst_rank",
            "model_rank_range",
            "c1_population_priority",
            "c2_equity_priority",
            "c5_pt_deficit_priority",
            "c10_road_safety_priority",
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
print("=== FINAL FINDINGS ===")

print(
    "ROBUST_ALIGNMENT="
    + "|".join(
        robust_alignment
    )
)

print(
    "LARGEST_WEIGHT_RANK_RANGE="
    f"{largest_weight_range:.1f}"
)

print(
    "LARGEST_WEIGHT_MOVERS="
    + "|".join(
        largest_weight_movers
    )
)

print(
    "NORMALISATION_MAX_ABS_RANK_CHANGE="
    f"{normalisation_max_change:.1f}"
)

print(
    "OFFICIAL_BENCHMARK_SPEARMAN_RANGE="
    f"{benchmark_min_rho:.6f}"
    f"_TO_"
    f"{benchmark_max_rho:.6f}"
)

lines = []

def add(text=""):
    lines.append(text)

add("NPT ACTIVE TRAVEL PRIORITISATION ROBUSTNESS — FINAL ANALYTICAL FINDINGS")
add()
add("ANALYTICAL_STATUS=COMPLETE")
add("ROUTE_N=416")
add("COMMUNITY_N=16")
add()
add("CORE_FINDING_1_WEIGHT_SENSITIVITY")
add("COMMUNITY_PRIORITY_ORDER_IS_STABLE_ACROSS_WEIGHT_SCENARIOS=NO")
add("LARGEST_BEST_TO_WORST_RANK_RANGE=11")
add(
    "COMMUNITIES_WITH_LARGEST_WEIGHT_SENSITIVITY="
    + "|".join(
        largest_weight_movers
    )
)
add("WEIGHT_CHOICE_IS_MATERIAL_TO_PRIORITY_CONCLUSIONS=YES")
add()
add("CORE_FINDING_2_NORMALISATION_SENSITIVITY")
add("CANONICAL_NORMALISATION=COMMUNITY_PRIORITY_RANK_PERCENTILE")
add("ROBUSTNESS_NORMALISATION=COMMUNITY_PRIORITY_MINMAX")
add(
    "NORMALISATION_SCENARIO_SPEARMAN_MIN="
    f"{min(normalisation_spearman.values()):.6f}"
)
add(
    "NORMALISATION_SCENARIO_SPEARMAN_MAX="
    f"{max(normalisation_spearman.values()):.6f}"
)
add(
    "MAX_NORMALISATION_DRIVEN_ABSOLUTE_RANK_CHANGE="
    f"{normalisation_max_change:.1f}"
)
add("NORMALISATION_CHOICE_IS_MATERIAL_LOCALLY=YES")
add("NORMALISATION_CHOICE_IS_PRIMARY_SOURCE_OF_INSTABILITY=NO")
add("WEIGHT_CHOICE_IS_LARGER_STRUCTURAL_SOURCE_OF_INSTABILITY=YES")
add()
add("CORE_FINDING_3_ROBUST_ALIGNMENT")
add("ROBUST_ALIGNMENT_COMMUNITY_N=1")
add("ROBUST_ALIGNMENT_COMMUNITY=Port Talbot")
add("PORT_TALBOT_MODEL_TOP5_SCENARIO_N=5")
add("PORT_TALBOT_OFFICIAL_HIGH_OR_VERY_HIGH_SHARE=0.630252")
add("PORT_TALBOT_OFFICIAL_HIGH_SHARE_RANK=1")
add("PORT_TALBOT_STRONGEST_INDEPENDENT_DRIVER=C5_PT_DEFICIT")
add()
add("CORE_FINDING_4_CONDITIONAL_ALIGNMENT")
add("CONDITIONAL_ALIGNMENT_COMMUNITY_N=3")
add("CONDITIONAL_ALIGNMENT_COMMUNITIES=Neath|Coedffranc|Glynneath")
add("ALIGNMENT_DEPENDS_ON_POLICY_OBJECTIVE_WEIGHTING=YES")
add()
add("CORE_FINDING_5_HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH")
add("HIGH_CONTEXT_LOW_OFFICIAL_MISMATCH_COMMUNITY_N=7")
add("COMMUNITIES=Pontardawe|Gwynfi and Croeserw|Blaengwrach|Blaenhonddan|Cymer and Glyncorrwg|Margam|Tonna")
add("MISMATCH_DRIVERS_INCLUDE_POPULATION_EQUITY_PT_DEFICIT_AND_ROAD_SAFETY=YES")
add("MISMATCH_IMPLIES_OFFICIAL_PRIORITY_IS_WRONG=NO")
add()
add("CORE_FINDING_6_LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH")
add("LOW_CONTEXT_HIGH_OFFICIAL_MISMATCH_COMMUNITY_N=1")
add("COMMUNITY=Cwmavon")
add("CWMAVON_OFFICIAL_HIGH_OR_VERY_HIGH_SHARE=0.312500")
add("CWMAVON_MODEL_TOP5_SCENARIO_N=0")
add("LIKELY_INTERPRETATION=OFFICIAL_ROUTE_LEVEL_FACTORS_NOT_CAPTURED_BY_COMMUNITY_CONTEXT")
add()
add("CORE_FINDING_7_EXTERNAL_BENCHMARK_ALIGNMENT")
add(
    "COMMUNITY_SCORE_VS_OFFICIAL_HIGH_SHARE_SPEARMAN_MIN="
    f"{benchmark_min_rho:.6f}"
)
add(
    "COMMUNITY_SCORE_VS_OFFICIAL_HIGH_SHARE_SPEARMAN_MAX="
    f"{benchmark_max_rho:.6f}"
)
add("ASSOCIATION_DIRECTION_ACROSS_ALL_FIVE_SCENARIOS=POSITIVE")
add("OFFICIAL_AND_INDEPENDENT_EVIDENCE_ARE_UNRELATED=NO")
add("ALIGNMENT_IS_COMPLETE=NO")
add("ALIGNMENT_STRENGTH_IS_SCENARIO_DEPENDENT=YES")
add()
add("CORE_FINDING_8_ROUTE_LEVEL_LIMITATION")
add("ROUTES_IN_MULTI_ROUTE_COMMUNITY_CONTEXT_TIES=415")
add("ROUTES_IN_MULTI_ROUTE_COMMUNITY_CONTEXT_TIES_SHARE=0.997596")
add("PRECISE_1_TO_416_MODEL_RANKING_IS_DEFENSIBLE=NO")
add("WITHIN_COMMUNITY_ROUTE_SELECTION_REQUIRES_ROUTE_LEVEL_EVIDENCE=YES")
add()
add("EVIDENCE_ARCHITECTURE")
add("C1=COMMUNITY_POPULATION_CONTEXT")
add("C2=WIMD_2025_DEPRIVATION_CONTEXT")
add("C5=ACTIVE_BUS_ACCESS_NODES_PER_1000_RESIDENTS_WITH_DEFICIT_PRIORITY_DIRECTION")
add("C8=ROUTE_USE_CATEGORICAL_ATTRIBUTE_ONLY")
add("C10=STATS19_REPORTED_PERSONAL_INJURY_COLLISIONS_2021_2025_PER_1000_RESIDENTS")
add()
add("DEFERRED_CRITERIA")
add("C3_SCHOOLS=DEFERRED_ROUTE_GEOMETRY_REQUIRED")
add("C4_EMPLOYMENT=DEFERRED_ROUTE_GEOMETRY_REQUIRED")
add("C6_EXISTING_ACTIVE_TRAVEL_NETWORK=DEFERRED_2026_ROUTE_GEOMETRY_UNAVAILABLE")
add("C7_GAP_QUALITY=DEFERRED_RULE_NOT_FROZEN")
add("C9_COST_RESOURCE=DEFERRED_CREDIBLE_ROUTE_COST_PROXY_UNAVAILABLE")
add()
add("INTERPRETATION_BOUNDARY")
add("RESULT_IS_DECISION_SUPPORT_NOT_OFFICIAL_REPRIORITISATION=YES")
add("RESULT_IS_CAUSAL_EFFECT_ESTIMATE=NO")
add("RESULT_IS_ROUTE_BENEFIT_ESTIMATE=NO")
add("RESULT_REPRODUCES_NPT_OR_TFW_METHOD=NO")
add("OFFICIAL_IMPACT_USED_AS_MODEL_INPUT=NO")
add("OFFICIAL_IMPACT_USED_AS_EXTERNAL_BENCHMARK=YES")
add("SYNTHETIC_WEIGHT_SCENARIOS_ARE_OFFICIAL_POLICY_WEIGHTS=NO")
add("COMMUNITY_CONTEXT_SCORE_IS_SOCIAL_WELFARE_SCORE=NO")
add()
add("ANALYTICAL_CONCLUSION")
add("PRIORITY_CONCLUSIONS_ARE_MATERIALLY_VALUE_DEPENDENT=YES")
add("NORMALISATION_INTRODUCES_SECONDARY_LOCAL_SENSITIVITY=YES")
add("SOME_BROAD_ALIGNMENT_WITH_OFFICIAL_IMPACT_PROFILE_EXISTS=YES")
add("PORT_TALBOT_IS_MOST_ROBUST_ALIGNMENT_CASE=YES")
add("SEVERAL_MISMATCHES_IDENTIFY_WHERE_ADDITIONAL_ROUTE_LEVEL_EVIDENCE_WOULD_BE_DECISION_RELEVANT=YES")
add()
add("FINAL_ROBUSTNESS_FINDINGS_FROZEN=YES")
add("NEW_SCORING_MODEL_CREATED=NO")
add("NEW_WEIGHT_SCENARIO_CREATED=NO")
add("PRECISE_ROUTE_RANKING_CREATED=NO")
add("NEXT=PACKAGE_REPRODUCIBLE_PROJECT_AND_WRITE_PUBLIC_REPORT")

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print("=== HASHES ===")

print(
    "community_final_robustness_summary_sha256="
    + sha256(
        OUT
    )
)

print(
    "final_robustness_findings_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print("FINAL_ROBUSTNESS_FINDINGS_FROZEN=YES")
print("ANALYTICAL_STATUS=COMPLETE")
print("NEW_SCORING_MODEL_CREATED=NO")
print("PRECISE_ROUTE_RANKING_CREATED=NO")
print("NEXT=PACKAGE_REPRODUCIBLE_PROJECT_AND_WRITE_PUBLIC_REPORT")
print("=" * 60)
