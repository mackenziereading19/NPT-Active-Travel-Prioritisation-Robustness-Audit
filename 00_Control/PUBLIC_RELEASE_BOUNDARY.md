# Public Release Boundary

## Project

NPT Active Travel Prioritisation Robustness Audit

## Release purpose

Publish a reproducible, portfolio-quality robustness audit of public active-
travel prioritisation evidence for Neath Port Talbot without implying that the
analysis reproduces the official NPT or Transport for Wales prioritisation
method.

The public release is a decision-support and methodological robustness
demonstrator.

## Frozen analytical basis

- analytical universe: 416 published routes;
- independent numeric context operates at 16 frozen route communities;
- canonical normalisation: community priority rank percentile;
- robustness normalisation: community priority min-max;
- five frozen synthetic weight scenarios;
- official impact class used only as an external benchmark;
- no precise 1-to-416 independent route ranking is produced;
- final analytical findings are frozen before release packaging.

## Public release — include

### Root documentation

- README.md
- LICENSE
- CITATION.cff
- requirements.txt
- .gitignore

### Control and methodology

Include the current canonical versions of:

- 00_Control/PROJECT_CONTROL.md
- 00_Control/FEASIBILITY_VERDICT.md
- 00_Control/METHOD_SPECIFICATION.md
- 00_Control/CRITERION_SOURCE_FEASIBILITY.md
- 00_Control/WEIGHT_SCENARIO_ARCHITECTURE.csv
- 00_Control/PUBLIC_RELEASE_BOUNDARY.md

Do not include historical .bak files.

### Scripts

Publish reproducible, cleaned canonical scripts required to construct or
reproduce the public analytical workflow.

Existing canonical scripts currently include:

- scripts/10_build_canonical_route_evidence.py
- scripts/11_repair_multiline_missing_fields.py
- scripts/20_build_npt_lsoa_geometry.py

Analysis scripts created during the terminal workflow should be promoted from
temporary /tmp scripts into the repository only after they are reviewed,
renamed, documented and tested as canonical reproducible scripts.

Do not publish backup script versions.

### Compact derived data

Suitable public-release candidates include:

- 02_Data/canonical_route_evidence.csv
- 02_Data/route_raw_evidence_matrix.csv
- 02_Data/community_normalised_evidence_matrix.csv
- 02_Data/route_normalised_evidence_matrix.csv
- 02_Data/community_scenario_scores.csv
- 02_Data/community_scenario_scores_minmax_robustness.csv
- 02_Data/route_scenario_context_scores.csv
- 02_Data/official_benchmark_community_summary.csv
- 02_Data/community_alignment_mismatch_classification.csv
- 02_Data/community_decision_support_synthesis.csv
- 02_Data/community_final_robustness_summary.csv

Release remains subject to a final provenance/licence check.

### QA and audit evidence

Publish the QA summaries needed to substantiate public claims.

Priority public QA outputs include:

- 04_QA/CANONICAL_ROUTE_EVIDENCE_QA.md
- 04_QA/CROSS_CRITERION_RAW_EVIDENCE_QA.txt
- 04_QA/NORMALISATION_ARCHITECTURE_FREEZE.txt
- 04_QA/NORMALISATION_SENSITIVITY.txt
- 04_QA/WEIGHT_SCENARIO_ARCHITECTURE_FREEZE.txt
- 04_QA/SCENARIO_RANK_STABILITY.txt
- 04_QA/NORMALISATION_SCENARIO_ROBUSTNESS.txt
- 04_QA/ROUTE_TIE_STRUCTURE.txt
- 04_QA/OFFICIAL_BENCHMARK_COMPARISON.txt
- 04_QA/ALIGNMENT_MISMATCH_CLASSIFICATION.txt
- 04_QA/MISMATCH_DRIVER_AND_DECISION_SUPPORT_SYNTHESIS.txt
- 04_QA/FINAL_ROBUSTNESS_FINDINGS.txt

Detailed intermediate audit tables may be retained where they materially
support reproducibility but need not all be foregrounded in the README.

### Public outputs

05_Output should contain the final public-facing material:

- report;
- figures;
- compact summary tables;
- provenance/source register where appropriate.

## Public release — exclude by default

### Backups and temporary files

Exclude:

- *.bak
- *.bak.*
- *.tmp
- *~
- .DS_Store
- canonical_route_evidence_repair_candidate.csv

Backups remain local provenance and are not part of the canonical release.

### Large raw public source data

Do not commit large upstream source datasets by default.

Current examples include:

- 01_Source/C10_STATS19_2021_2025/dft_collision_last_5_years.csv
- 01_Source/C2_Census_2021_OA/npt_candidate_oa_2021.geojson
- 01_Source/C2_Community_Geography/communities_wales.geojson
- 01_Source/C2_Geography_Discovery/lsoa_2021_w_hwm.geojson
- 01_Source/C2_Geography_Discovery/lsoa_wales_2021_hwm.geojson

Where practical, the repository should record:

- authoritative source URL;
- acquisition date;
- source description;
- licence;
- frozen SHA-256 where used;
- extraction/reproduction instructions.

This avoids unnecessary redistribution while preserving provenance.

### Non-canonical exploratory artifacts

Do not publish abandoned candidates, rejected intermediate outputs or
superseded files unless they are necessary to explain a material analytical
decision.

## Claims boundary

The public release must not claim:

- that NPT or Transport for Wales used the reconstructed criteria or weights;
- that the model reproduces an official prioritisation process;
- that synthetic scenario weights are official policy weights;
- that community context scores estimate route-level benefits;
- that a community mismatch proves the official prioritisation is wrong;
- that reported collision context is a causal route-safety effect;
- that exact candidate-route costs are known;
- that a precise independent ranking of all 416 routes exists.

## Core public findings allowed

Subject to faithful wording and cited methods, the public release may state:

- priority conclusions are materially sensitive to policy-value weighting;
- the largest observed weight-driven community rank range is 11 places;
- normalisation introduces secondary local sensitivity, with a maximum
  observed six-place change;
- community context and the official high-impact profile show positive but
  incomplete association across all five scenarios;
- Port Talbot is the sole robust-alignment case under the frozen
  classification;
- 415 of 416 routes sit inside multi-route community context ties, preventing
  a defensible precise 1-to-416 independent model ranking;
- mismatch cases indicate where additional route-level evidence could be
  decision-relevant.

## Repository architecture

The intended public repository structure is:

    .
    ├── README.md
    ├── LICENSE
    ├── CITATION.cff
    ├── requirements.txt
    ├── .gitignore
    ├── 00_Control/
    ├── 01_Source/
    │   └── README.md
    ├── 02_Data/
    ├── 03_Analysis/
    ├── 04_QA/
    ├── 05_Output/
    └── scripts/

01_Source should primarily contain source manifests, acquisition instructions
and compact source-derived inputs suitable for redistribution rather than
unnecessary copies of large upstream datasets.

## Release sequence

1. Freeze this boundary.
2. Create .gitignore.
3. promote temporary analytical scripts into canonical scripts/.
4. create source provenance/acquisition documentation.
5. create environment/dependency specification.
6. create figures and compact result tables from frozen analytical outputs.
7. write public report.
8. write README.
9. add licence and citation metadata.
10. run release QA.
11. initialise Git only after canonical release contents are clean.
12. create first release commit and tag.

PUBLIC_RELEASE_BOUNDARY_FROZEN=YES
ANALYTICAL_MODEL_REOPENED=NO
NEXT=CREATE_GITIGNORE_AND_CANONICALISE_ANALYSIS_SCRIPTS
