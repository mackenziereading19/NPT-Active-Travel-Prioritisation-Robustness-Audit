# Criterion Source Feasibility

## State

PRE-SCORING FEASIBILITY

No criterion values, normalised scores, policy weights or MCDA results have
been calculated.

## Objective

Determine which independent evidence criteria can be constructed
reproducibly and defensibly for the 416-route published NPT candidate
universe.

A criterion is not authorised merely because data exist.

Each criterion must pass:

1. conceptual relevance;
2. route-level attribution feasibility;
3. temporal defensibility;
4. spatial defensibility;
5. reproducibility;
6. acceptable duplication / collinearity risk;
7. interpretable direction of preference;
8. transparent missing-data treatment.

## Frozen canonical universe

416 published ATNM route candidates.

Canonical table:

`02_Data/canonical_route_evidence.csv`

No route may be excluded for analytical convenience.

Any later exclusion requires a documented, outcome-blind rule.

## Geometry constraint

Exact 2026 draft route geometry is not publicly recoverable.

Therefore every spatial criterion must be classified as one of:

- DIRECT:
  route identity and geometry can be defensibly matched;

- PROXY:
  evidence can be attached only through an explicit spatial or settlement
  proxy;

- ATTRIBUTE_ONLY:
  criterion can be derived from published route attributes without geometry;

- UNAVAILABLE:
  defensible route-level construction is not possible.

Proxy evidence must never be presented as exact route-level measurement.

## Candidate criterion families

### C1 Population opportunity

Question:

Would the candidate improve access for a comparatively large resident
population?

Potential evidence:

- Census population;
- population grids;
- settlement population;
- route-buffer population only if geometry is defensibly available.

Current status:

PASS_PROXY

Feasible construction:

Settlement or built-up-area population context using official Census 2021
population evidence.

This is not route-catchment population.

Main risk:

Settlement-level population may assign the same value to many routes and
therefore measure settlement size rather than route-specific opportunity.

### C2 Deprivation / equity

Question:

Does the candidate plausibly serve communities experiencing greater
socioeconomic disadvantage?

Potential evidence:

- Welsh Index of Multiple Deprivation;
- relevant domain scores where conceptually justified.

Current status:

PASS_PROXY

Feasible construction:

Settlement-level equity context derived from WIMD 2025 small-area evidence.

WIMD rank differences must not be treated as cardinal quantities.

Main risk:

Area-level deprivation is contextual and must not be treated as an
individual-level characteristic.

### C3 Education connectivity

Question:

Does the route connect to or plausibly improve access to schools or other
education destinations?

Potential evidence:

- official school locations;
- published route descriptions;
- spatial proximity only where geometry is defensible.

Current status:

DEFER

Source feasibility:

Official Welsh Government maintained-school point data are available.

Route-level attribution is not yet defensible without candidate geometry.

Main risk:

Text references to schools are incomplete and absence of a school name does
not prove absence of education benefit.

### C4 Employment / economic destinations

Question:

Does the route connect important employment or economic destinations?

Potential evidence:

- employment sites;
- workplace zones;
- town/local centres;
- major employment locations.

Current status:

DEFER

Source feasibility:

Official workplace-based employment evidence exists through BRES.

Route-level destination attribution is not yet defensible.

Main risk:

Employment counts may be coarse and highly correlated with population /
centrality.

### C5 Public transport connectivity

Question:

Does the candidate improve connection to rail stations, bus hubs or other
public-transport nodes?

Potential evidence:

- NaPTAN;
- railway stations;
- route descriptions;
- defensible spatial proximity.

Current status:

PASS_PROXY

Feasible construction:

Settlement-level public-transport access context using current DfT NaPTAN
access-node data.

This must not be described as exact route-to-stop proximity.

Main risk:

Proximity or settlement-level availability does not itself establish useful
interchange.

### C6 Existing active-travel network connectivity

Question:

Does the candidate close a gap or connect existing active-travel
infrastructure?

Potential evidence:

- approved/current ATNM network;
- National Cycle Network;
- published route descriptions.

Current status:

DEFER

Source feasibility:

Historic / approved active-travel network geometry is publicly available,
but the tested source does not establish exact 2026 candidate geometry.

Main risk:

Exact 2026 future-route geometry is unavailable, making route-level topology
potentially impossible for some candidates.

### C7 Strategic gap closure

Question:

Does the candidate appear to close a strategically important missing link?

Potential evidence:

- route descriptions;
- existing network;
- connection between settlements / centres / stations.

Current status:

DEFER

Source feasibility:

Published route descriptions provide potential evidence, but a reproducible
classification rule has not yet been frozen.

Main risk:

Requires a rule-based definition; must not become subjective manual scoring.

### C8 Route use / mode scope

Question:

Should walking-only, cycling-only and combined routes be distinguished in
scenario analysis?

Evidence:

Published `route_use`.

Current status:

PASS_ATTRIBUTE_ONLY

Important:

Route use is a scheme characteristic, not inherently a benefit score.

It may be used for stratification or constraints but must not automatically
receive a higher value simply because a route supports both modes.

### C9 Route / resource magnitude

Question:

How much resource might a route plausibly require?

Potential evidence:

- defensible route length;
- official cost estimate;
- explicit resource proxy.

Current status:

DEFER

Current feasibility:

No defensible route-specific monetary cost or complete candidate-route
length source has been established.

Main risk:

No invented monetary construction costs.

If geometry cannot be matched, route length may be unavailable.

### C10 Safety / collision evidence

Question:

Does the candidate address an area with elevated road-safety need?

Potential evidence:

- STATS19 collision data;
- road danger indicators.

Current status:

PASS_PROXY

Feasible construction:

Settlement-level road-safety context using DfT STATS19 geocoded collision
records.

The measure must remain explicitly contextual rather than route-specific.

Main risk:

Collision history is exposure-dependent and sparse.

A simple raw collision count is not automatically a valid need measure.

## Explicitly prohibited pseudo-criteria

The following must not enter the independent MCDA as benefit criteria:

- published NPT / TfW impact class;
- published ranking/order;
- any transformed version of official ranking;
- manually assigned “importance” based on knowing official priority;
- route ID prefix;
- arbitrary settlement preference.

Official impact class remains benchmark evidence only.

## Duplication control

Before authorising the final criterion set, assess:

- conceptual overlap;
- empirical correlation where values can be constructed;
- common-source dependence;
- double counting.

Examples requiring scrutiny:

- population vs employment density;
- deprivation vs population need;
- schools vs general destination density;
- connectivity vs gap closure.

## Missing-data rule

Missing evidence must not automatically mean zero benefit.

Permitted treatments:

- retain missing and exclude criterion for that route/scenario;
- explicit neutral treatment where justified;
- bounded uncertainty;
- criterion omission if missingness makes it unreliable.

Treatment must be frozen before inspecting final rankings.

## Criterion feasibility statuses

Each candidate criterion will eventually receive exactly one status:

- PASS_DIRECT
- PASS_PROXY
- PASS_ATTRIBUTE_ONLY
- FAIL
- DEFER

For each PASS criterion record:

- source;
- source date/version;
- licence;
- spatial unit;
- transformation;
- direction of preference;
- missing-data rule;
- limitations.

## Cost / resource rule

Monetary budget optimisation is authorised only if defensible cost evidence
is found.

Otherwise use:

- route/resource units;
- length-based proxy where defensible;
- scenario constraints without pound values;
- or omit constrained optimisation.

## Current decision gate

Research and freeze source feasibility for each candidate criterion.

No criterion scoring is authorised until the final criterion set and
construction rules are frozen.

CRITERION_VALUES_CALCULATED=NO
NORMALISATION_PERFORMED=NO
POLICY_WEIGHTS_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO

## First-pass criterion feasibility verdict

Frozen before criterion-value construction:

| Criterion | Status |
| --- | --- |
| C1 Population opportunity | PASS_PROXY |
| C2 Deprivation / equity | PASS_PROXY |
| C3 Education connectivity | DEFER |
| C4 Employment / economic destinations | DEFER |
| C5 Public transport connectivity | PASS_PROXY |
| C6 Existing active-travel network connectivity | DEFER |
| C7 Strategic gap closure | DEFER |
| C8 Route use / mode scope | PASS_ATTRIBUTE_ONLY |
| C9 Route / resource magnitude | DEFER |
| C10 Safety / collision evidence | PASS_PROXY |

Initial construction candidates:

- C1;
- C2;
- C5;
- C8;
- C10.

A PASS status means source/construction feasibility, not automatic inclusion
in the final MCDA.

No criterion values have yet been calculated.

FIRST_PASS_CRITERION_FEASIBILITY_FROZEN=YES
INITIAL_PASS_PROXY_N=4
INITIAL_PASS_ATTRIBUTE_ONLY_N=1
INITIAL_DEFER_N=5
CRITERION_VALUES_CALCULATED=NO

## C2 geography freeze

Canonical LSOA boundary:

`geonode:lsoa_2021_w_hwm`

Spatial preprocessing rule:

- dissolve input features by `lsoa21cd`;
- require 1,917 unique Welsh LSOA codes;
- restrict to the 90 NPT WIMD 2025 codes for C2 analysis;
- require exact WIMD code-set match;
- retain no duplicated LSOA records after dissolve.

The tested equivalent layer `geonode:lsoa_wales_2021_hwm` is not required in
the analytical pipeline.

This geography supports settlement-level contextual aggregation only.

C2_LSOA_BOUNDARY_FROZEN=YES
C2_LSOA_DISSOLVE_KEY=lsoa21cd
C2_NPT_LSOA_N=90
C2_ROUTE_VALUES_CALCULATED=NO

## C2 settlement geography freeze

Primary route-settlement geography:

Official Communities (Wales) boundary layer.

The route settlement labels are mapped to official NPT communities using:

- direct normalized community-name matches;
- direct official locality matches;
- qualified official locality matches;
- bounded documented exceptions where official NPT evidence establishes
  the administrative relationship.

Frozen bounded exceptions:

- Bryncoch -> Blaenhonddan;
- Croeserw -> Gwynfi and Croeserw;
- Cwmafan -> Cwmavon;
- Skewen -> Coedffranc.

Built Up Areas 2022 are retained only as supporting QA and are not the
primary C2 aggregation geography.

This remains a settlement/community contextual proxy and does not represent
route-specific deprivation exposure.

C2_SETTLEMENT_COMMUNITY_CROSSWALK_FROZEN=YES
C2_ROUTE_SETTLEMENT_N=20
C2_UNRESOLVED_SETTLEMENT_N=0
C2_WIMD_VALUES_ASSIGNED_TO_ROUTES=NO

## C2 OA population-allocation freeze

Population weighting uses Census 2021 Output Areas.

OA -> LSOA parentage:

- assign using OA point-on-surface containment;
- all 485 NPT OAs identified by this rule are at least 99% within their
  assigned 2021 LSOA;
- all 90 NPT LSOAs contain assigned OAs;
- published OA and LSOA Census totals are not rescaled to force equality.

OA -> route-community assignment:

- assign an OA only where its point-on-surface falls in exactly one of the
  16 frozen route communities;
- maximum-area overlap is retained as QA only;
- all 295 assigned OAs agree between point-on-surface and maximum-area
  community;
- OAs with no point inside a selected route community remain outside the
  C2 community universe;
- minor boundary-sliver overlap is not sufficient for assignment.

The OA population is used only as a weighting denominator. Each assigned OA
inherits deprivation evidence from its parent WIMD 2025 LSOA.

C2_OA_POPULATION_ALLOCATION_RULE_FROZEN=YES
C2_PARENTED_NPT_OA_N=485
C2_COMMUNITY_ASSIGNED_OA_N=295
C2_ROUTE_COMMUNITY_N=16
C2_COMMUNITY_WIMD_VALUES_CALCULATED=NO
C2_ROUTE_WIMD_VALUES_ASSIGNED=NO

## C2 deprivation-construct freeze

C2 uses the official WIMD 2025 overall score.

Direction:

Higher score = greater deprivation / greater equity-priority context.

Construction:

- WIMD 2025 published scores are used, not ranks;
- each Census 2021 OA inherits the score of its frozen parent LSOA;
- OA usual-resident population provides the aggregation weight;
- OAs are aggregated only within the 16 frozen route communities;
- all routes assigned to the same frozen community receive the same raw C2
  value.

Construct sensitivity:

Removing the WIMD Access to Services domain produces:

- Spearman correlation with overall WIMD = 0.991176;
- Pearson correlation = 0.995936;
- maximum community rank shift = 1;
- mean absolute community rank shift = 0.375.

The Access to Services component therefore does not materially drive the C2
community ordering. The official overall WIMD score is retained as the
baseline construct. The access-excluded composite and individual domain
scores remain robustness variants only.

Interpretation boundary:

C2 is settlement/community deprivation context. It is not route-specific
deprivation exposure, individual deprivation, causal need, or an estimate of
route benefit.

C2_DEPRIVATION_CONSTRUCT_FROZEN=YES
C2_CONSTRUCT=WIMD_2025_OVERALL_SCORE
C2_DIRECTION=HIGHER_IS_MORE_EQUITY_PRIORITY
C2_ROUTE_RAW_VALUES_ASSIGNED=YES
C2_ROUTE_N=416
C2_NORMALISATION_PERFORMED=NO
POLICY_WEIGHTS_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO

## C8 route-use attribute freeze

C8 uses the published route-use category already present in the canonical
route evidence.

Role:

- categorical attribute only;
- available for stratification and explicit scenario constraints;
- no intrinsic ordering is imposed between route-use categories;
- no numeric benefit score is assigned;
- no policy preference is inferred from the category.

The attribute must not independently contribute a weighted MCDA benefit
score unless a later explicit and defensible policy scenario specifies such
a treatment.

C8_SOURCE_CONSTRUCTION_COMPLETE=YES
C8_ATTRIBUTE_FROZEN=YES
C8_ROUTE_N=416
C8_RAW_VALUES_ASSIGNED=YES
C8_NORMALISATION_PERFORMED=NO
C8_WEIGHT_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO

## C1 population-context freeze

C1 uses Census 2021 usual-resident population aggregated from the frozen
Output Area assignment to each of the 16 route communities.

Direction:

Higher population = greater population context.

Construction:

- Census 2021 TS001 usual-resident population is used;
- the same 295 frozen OA -> route-community assignments used for C2 are
  retained;
- OA populations are summed within each frozen route community;
- all routes associated with that community receive the same raw C1 value.

Interpretation boundary:

C1 is community-scale population context only. It is not route catchment
population, route-buffer population, estimated users, demand, exposure or
causal population affected by a scheme.

C1_SOURCE_CONSTRUCTION_COMPLETE=YES
C1_CONSTRUCT_FROZEN=YES
C1_CONSTRUCT=COMMUNITY_USUAL_RESIDENT_POPULATION_2021
C1_ROUTE_N=416
C1_ROUTE_RAW_VALUES_ASSIGNED=YES
C1_NORMALISATION_PERFORMED=NO
C1_WEIGHT_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO

## C5 public-transport access-node context freeze

C5 uses active NaPTAN bus/coach access-node records per 1,000 Census 2021
usual residents in each frozen route community.

Numerator:

- NaPTAN status = active only;
- BCT and BCS records included;
- inactive records excluded.

Denominator:

- frozen Census 2021 route-community population used for C1/C2.

Direction:

Higher raw value = more active bus access-node records per resident.
For later prioritisation, lower raw provision represents greater
public-transport provision-deficit context. No inversion or normalisation has
yet been performed.

Construct selection:

Raw bus-record counts were rejected as the baseline because they correlate
strongly with community population:

- Spearman = 0.847682;
- Pearson = 0.964661.

Raw record count and records per 1,000 residents have essentially no rank
correlation:

- Spearman = 0.008824.

The per-capita construct therefore captures a materially different contextual
dimension from C1 population scale.

Common-name deduplication is retained for QA only because common name is not a
frozen official stop-grouping identifier.

Rail records are not combined numerically with bus records. RLY and RSE can
represent different access-node semantics within a station complex. Rail
presence is retained as a categorical context attribute only.

Interpretation boundary:

C5 is community-level public-transport access-node provision context. It is
not route-to-stop proximity, service frequency, timetable availability,
connectivity, quality, route catchment access or actual accessibility.

C5_ACTIVE_STOP_FILTER_FROZEN=YES
C5_MODE_SEMANTICS_FROZEN=YES
C5_NUMERIC_CONSTRUCT_FROZEN=YES
C5_CONSTRUCT=ACTIVE_BUS_ACCESS_NODE_RECORDS_PER_1000_RESIDENTS
C5_RAW_DIRECTION=HIGHER_MORE_PROVISION
C5_PRIORITY_DIRECTION=LOWER_MORE_PROVISION_DEFICIT
C5_ROUTE_N=416
C5_ROUTE_RAW_VALUES_ASSIGNED=YES
C5_NORMALISATION_PERFORMED=NO
C5_WEIGHT_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO

## C10 road-safety-context freeze

C10 uses reported personal-injury collisions recorded in STATS19 during
2021-2025, divided by frozen Census 2021 route-community population and
expressed per 1,000 residents.

Baseline numerator:

- all collision severity levels;
- fatal, serious and slight collisions included;
- five complete years, 2021-2025.

Direction:

Higher raw value = greater recorded personal-injury collision burden per
resident in the frozen route community.

Construct selection:

Raw five-year collision count was rejected as the baseline because it
correlates strongly with community population:

- Spearman = 0.872420;
- Pearson = 0.819789.

The population-standardised total collision measure is effectively
uncorrelated with community population:

- Spearman = -0.010302;
- Pearson = -0.157279.

Fatal/serious collisions per 1,000 residents are retained as a robustness
variant rather than the baseline. Only 68 fatal/serious collisions occur
across the 16 selected communities over the five-year period, making that
measure substantially sparser.

Interpretation boundary:

Population standardisation does not constitute traffic-exposure
standardisation. C10 is a community-level recorded road-safety context proxy,
not a true collision-risk rate, route-specific safety measure, active-travel
exposure measure or causal estimate of scheme safety benefit.

C10_ANALYSIS_PERIOD_FROZEN=YES
C10_PERIOD=2021_TO_2025_INCLUSIVE
C10_SEVERITY_RULE_FROZEN=YES
C10_POPULATION_STANDARDISATION_RULE_FROZEN=YES
C10_CONSTRUCT_FROZEN=YES
C10_CONSTRUCT=REPORTED_PERSONAL_INJURY_COLLISIONS_2021_2025_PER_1000_RESIDENTS
C10_RAW_DIRECTION=HIGHER_MORE_RECORDED_COLLISION_BURDEN
C10_ROUTE_N=416
C10_ROUTE_RAW_VALUES_ASSIGNED=YES
C10_NORMALISATION_PERFORMED=NO
C10_WEIGHT_ASSIGNED=NO
MCDA_RESULTS_CALCULATED=NO
