# NPT Active Travel Investment Prioritisation — Feasibility

## State

FEASIBILITY_ONLY

FORMAL_INDEPENDENT_PROJECT_REGISTERED=NO

IMPLEMENTATION_AUTHORISED=NO

## Candidate question

How robust are active-travel scheme priorities in Neath Port Talbot to
alternative policy weights, equity objectives, delivery constraints and
capital-budget scenarios?

## Candidate capability

Spatial investment prioritisation and constrained decision optimisation.

## Candidate buyer context

Local authorities, regional transport bodies, transport consultancies and
public-sector infrastructure programmes.

## Proposed decision problem

Given a frozen set of candidate active-travel schemes and a constrained
capital budget, identify portfolios that perform well across multiple
policy objectives while quantifying sensitivity to:

- criterion weights;
- budget assumptions;
- equity constraints;
- cost uncertainty;
- alternative normalisation choices.

## Required feasibility gates

1. Candidate route geometries obtainable and reproducibly identifiable.
2. Route identifiers sufficiently stable for analysis.
3. Official prioritisation framework recoverable.
4. Public spatial evidence sufficient for several meaningful criteria.
5. Cost or cost-proxy treatment can be bounded honestly.
6. Proposed model adds capability beyond existing portfolio work.
7. No dependence on private or consultation-response personal data.
8. Reproducible public release appears legally and technically viable.

## Explicit exclusions during feasibility

- no contact with Neath Port Talbot Council;
- no consultation submission;
- no claim to reproduce official council decision making;
- no formal project register entry;
- no invented scheme costs;
- no implementation until feasibility verdict is GO.

## Final feasibility verdict

**Verdict:** GO

**Verdict date:** 2026-09-09

### Evidence established

- Official 2026 NPT prioritisation artefacts were acquired and hash-frozen.
- The published prioritisation universe contains 416 unique ATNM route IDs.
- The 2026 change documentation contains 34 unique route IDs.
- All 34 changed-route IDs occur within the published prioritisation universe.
- Published prioritisation provides route identity, route-use information,
  descriptions and ordered impact classes.
- The documentation states that routes received weighted scores and rankings,
  although route-level numerical weighted scores are not publicly exposed in
  the acquired artefacts.
- Official map services expose the future-route layers through WMS.
- The three future-route layers are queryable through WMS.
- They are not advertised as public WFS feature types.
- The map-specific WFS advertises only leisure-centre data and
  inspire-wg:activetravelDLs.
- inspire-wg:activetravelDLs was successfully retrieved as GeoJSON but contains
  142 BUA MultiPolygon features, not individual ATNM route features.
- No manual geometry transcription was used.

### Geometry verdict

2026_DRAFT_VECTOR_GEOMETRY_PUBLICLY_RECOVERABLE=NO

This is an evidence boundary rather than a project blocker.

The project must not claim to reproduce the exact 2026 route-level spatial
dataset or the internal Transport for Wales scoring implementation.

### Approved project framing

The implementation will be a reproducible robustness audit of public
active-travel prioritisation evidence in Neath Port Talbot.

It will examine how priority conclusions change under alternative:

- policy weights;
- equity objectives;
- normalisation choices;
- cost or resource proxies;
- budget constraints;
- uncertainty assumptions.

Published NPT / Transport for Wales prioritisation will be treated as an
external benchmark rather than a target to reproduce.

### Intended capability demonstrated

- spatial decision support;
- multi-criteria decision analysis;
- sensitivity analysis;
- ranking robustness;
- constrained portfolio optimisation;
- equity / efficiency trade-off analysis;
- transparent treatment of incomplete public evidence.

### Explicit claim boundaries

The project will not claim:

- to reproduce Transport for Wales' internal weighted scores;
- to possess unpublished 2026 route vectors;
- to estimate exact construction costs without suitable source evidence;
- to identify a uniquely correct investment portfolio;
- that disagreement with the published ranking implies official error;
- predicted modal shift from a prioritisation score;
- causal effects of proposed routes.

### Feasibility state

FEASIBILITY_COMPLETE=YES
FEASIBILITY_VERDICT=GO
FORMAL_PROJECT_REGISTRATION_AUTHORISED=YES
IMPLEMENTATION_AUTHORISED=YES

## Pre-analysis source-universe correction

**Correction date:** 2026-09-09

The initial feasibility audit counted only route identifiers beginning `FR-`
and therefore reported 415 unique published route IDs.

Implementation QA identified one additional valid published candidate:

`NPT-PT-SU056`

The official prioritisation table therefore contains:

- 415 `FR-` prefixed route IDs;
- 1 `NPT-` prefixed route ID;
- 416 unique published route IDs in total.

The correction was made before any MCDA scoring or prioritisation results were
calculated. It is therefore outcome-blind.

No route was added through manual interpretation and no published candidate
was excluded to preserve the earlier count.

SOURCE_UNIVERSE_CORRECTION=415_TO_416
MCDA_RESULTS_EXISTED_AT_CORRECTION=NO
CORRECTION_OUTCOME_BLIND=YES
