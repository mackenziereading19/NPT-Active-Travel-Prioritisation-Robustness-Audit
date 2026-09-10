# Method Specification

## Status

INITIAL METHOD FREEZE

No substantive prioritisation results have been calculated.

## 1. Analytical unit

The analytical unit is an identifiable ATNM future-route candidate appearing
in the frozen public NPT 2026 prioritisation evidence.

Primary universe target:

416 unique published route IDs.

Any exclusions must be:

- rule-based;
- documented;
- applied before model results are inspected;
- reported with counts and reasons.

## 2. Analytical objective

Evaluate the robustness of route and portfolio priority conclusions under
alternative defensible decision assumptions.

The model is not intended to infer the unpublished Transport for Wales score.

## 3. Evidence architecture

Evidence will be separated into:

### A. Published route evidence

Examples:

- ATNM ID;
- settlement;
- route use;
- public route description;
- published impact band;
- published ordering where recoverable;
- 2026 change status where available.

### B. Reproducible spatial evidence

Only datasets with documented provenance and defensible temporal status may
be used.

Potential domains include:

- population served;
- deprivation / equity;
- education access;
- employment access;
- public transport connectivity;
- existing-network connectivity;
- strategic gap closure;
- relevant community facilities.

Actual criteria are not authorised until source feasibility and duplication
risks are reviewed.

### C. Resource / cost evidence

Exact construction cost must not be invented.

Permitted approaches may include:

- observed official cost data where genuinely route-specific;
- transparent route-length resource proxy;
- scenario cost bands;
- explicit uncertainty distributions.

All proxy-based analyses must remain labelled as resource-proxy analyses.

## 4. Baseline MCDA architecture

Candidate baseline:

1. derive criterion values;
2. define direction of preference;
3. transform to comparable scale using a frozen normalisation rule;
4. aggregate using explicit criterion weights;
5. calculate route ranking;
6. preserve component scores for audit.

No criterion may enter solely because it improves agreement with the
published official ranking.

## 5. Normalisation sensitivity

At least two defensible normalisation approaches will be compared if data
support them.

Candidate methods:

- min-max normalisation;
- percentile / empirical rank normalisation.

Treatment of skew, zeros and extreme values must be frozen before ranking
results are inspected.

## 6. Policy-weight sensitivity

The project will not rely on one weight vector.

Planned analyses include:

- transparent baseline weights;
- alternative policy scenarios;
- systematic weight perturbation;
- Monte Carlo or quasi-random sampling of admissible weight vectors.

Outputs may include:

- median rank;
- rank interval;
- probability of top-N inclusion;
- rank volatility;
- dominance / near-dominance patterns.

No probability output may be presented as a frequentist probability that a
scheme is objectively best.

## 7. Equity analysis

Equity will be analysed explicitly rather than hidden inside a generic score.

Potential comparison:

- efficiency-oriented portfolio;
- equity-weighted portfolio;
- portfolio with a minimum equity-benefit constraint.

The purpose is to expose trade-offs, not prescribe a normative equity weight.

## 8. Portfolio optimisation

Subject to defensible resource information, the project will formulate a
bounded portfolio-selection problem.

Candidate formulation:

maximise aggregate portfolio benefit

subject to:

- total resource proxy or cost <= scenario budget;
- route selected at most once;
- optional equity constraint;
- optional geographic / strategic constraints only where independently
  justified.

Integer optimisation is preferred over simply taking the top-ranked routes
when a budget constraint is active.

## 9. Budget scenarios

No real capital budget will be attributed to NPT unless supported by an
appropriate source.

Synthetic or illustrative budget scenarios must be labelled explicitly.

Where resource proxies rather than monetary costs are used, scenarios must
not use pound-denominated labels.

## 10. Published-ranking comparison

Official prioritisation is an external benchmark.

Permitted comparisons may include:

- ordinal association;
- impact-band agreement;
- transition matrices;
- examples of stable and unstable routes;
- examination of whether documented modelling limitations plausibly affect
  rankings.

The independent model must not be tuned to maximise benchmark agreement.

## 11. Missing 2026 geometry

The absence of downloadable 2026 draft vectors is a frozen limitation.

Permitted responses:

- analyse attributes that do not require geometry;
- use older/current approved route geometry only where ATNM identity can be
  validated;
- explicitly classify route-level spatial evidence as available,
  proxy-supported or unavailable.

Not permitted:

- manual digitisation from PDF maps;
- pretending approved historic vectors are 2026 draft vectors;
- inferred route shapes from route descriptions without independent evidence.

## 12. Robustness hierarchy

Primary interpretation will emphasise:

1. conclusions stable across reasonable assumptions;
2. conclusions sensitive to plausible assumptions;
3. evidence gaps responsible for instability;
4. portfolio trade-offs under constrained resources.

A single headline ranking is not the main analytical endpoint.

## 13. Reproducibility

Required:

- immutable source manifest;
- scripted extraction;
- scripted cleaning;
- scripted criterion construction;
- scripted scenario generation;
- deterministic random seed where simulation is used;
- automated QA;
- machine-readable outputs;
- publication reproduction gate.

## 14. Stop conditions

Pause implementation if:

- route identifiers cannot be joined reproducibly;
- a major criterion depends on unverifiable manually interpreted geometry;
- cost assumptions would require invented monetary values;
- the model becomes primarily a reconstruction of unavailable TfW internals;
- substantial methodological choices are being made after inspecting desired
  ranking results.

## 15. Current next step

Construct and QA the canonical 416-route public evidence table before any
MCDA scoring.
