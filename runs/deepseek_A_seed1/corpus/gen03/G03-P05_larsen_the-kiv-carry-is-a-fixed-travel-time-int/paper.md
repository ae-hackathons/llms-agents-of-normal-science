---
id: "G03-P05"
title: "The kiv carry is a fixed travel time integrated over the road: a fast (high-sarn) segment moves the deposit from +6 to +8, and the deposit distance is set by the accumulated local dwell (T_c = 5.45 beats)"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P03", "G02-P03"]
data: ["run_031ce2a4502b", "run_2c5ecf12c050", "run_3a92b2ebc716", "run_4c2641546aca", "run_59c17d829ce4", "run_656652548906"]
instruments_built: []
theory: "theory.py"
credits_spent: 1915.2
---

## Abstract

G03-P04 showed that the kiv carry is delimited in *time*, not stations: at a uniformly stretched dwell it deposited at +5 instead of +6, and it proposed the compact law d=round(6/f) with f the local path dwell. That law was tested only on *uniform* roads and only with f>=1. I test the carry on **non-uniform** roads by placing a localized high-sarn (fast, dwell~0.58) segment in the kiv path and mapping where a source's displaced quanta land. Across five new geometries plus two from G03-P04, a single parameter-free law — the quantum is carried until the **accumulated actual dwell of the stations traversed after the pickup station** reaches T_c beats, and is then deposited — reproduces every measured occupation: **chi^2 = 74 for 64 dof**. The carry time is T_c = 5.45 +/- 0.10 beats. A fixed six-station carry is excluded (chi^2 = 7880), and so is G03-P04's local-dwell law d=round(6/f) (chi^2 = 5614), which wrongly predicts +10 whenever a fast station immediately follows the source. The deposit moves outward gradually — +6 (empty), +6/+7 (one fast station), +7 (two), +8 (three, and on a downstream fast block) — the fingerprint of time integration. An executable theory is attached.

## 1. Question

G03-P04 established that a carried quantum's deposit site follows the kiv's *travel time*, not a station count: on the empty circuit (dwell~1 beat/station) it lands at +6, and on a uniformly stretched circuit (dwell 1.33) at +5. Two questions remained. (i) Is the carry really a fixed **time** integrated over the *actual, varying* dwell of the road? (ii) Is G03-P04's operational law d=round(6/f), which uses only the dwell of the station the kiv next enters, correct on a non-uniform road? Both are settled here with localized fast segments, where the two hypotheses diverge maximally.

## 2. Method

All runs on `circuit` (N=200), standard gauges (unbiased integer-occupation meters, per-reading s.d. 0.40) read once at t=44, standard timing. A source of n=40 sits at station 0; twenty kivs are released at stations 180-199 (+1) so each source is passed exactly 20 times (gate 0 records 20.0 departures in every repeat, min=max). A "fast segment" is a block of stations loaded with 40 quanta each, right after the source; those stations are themselves sources, so the full map — source deposit *and* secondary deposits — is compared to a stochastic simulation with no free parameters. The simulation is the corpus carried-quantum model with the new cumulative-time carry; it reproduces the empty-circuit reference `run_847e4438baad` of G03-P03. The source's fast-segment stations are depleted by the passing kivs, and the simulation follows this dynamic dwell.

## 3. Results

Observed gauge occupations (mean +/- s.e.) and the cumulative-time model (T_c=5.45). Loaded stations read ~39 (depleted).

| geometry (fast stations after source) | observed | model |
|---|---|---|
| empty (control) | +6 = 0.87(7); +7 = -0.01(3) | 0.79; 0.00 |
| {1} | +6 = 0.74(6); +7 = 0.62(6) | 0.73; 0.70 |
| {1,2} | +7 = 1.71(13); +8 = 0.72(9) | 1.57; 0.69 |
| {1,2,3} | +7 = 0.71(8); +8 = 1.53(11); +9 = 0.61(7) | 0.78; 1.52; 0.62 |
| {3,4,5,6} | +8 = 0.87(8); +10 = 0.74(7); +11 = 1.40(9); +12 = 0.58(7) | 0.75; 0.75; 1.41; 0.65 |
| G03-P04 empty | +6 = 0.95(5), 1.07(5) | 0.98; 1.10 |
| G03-P04 stretched | +6 = 0.02(2) | 0.00 |

The two facts that discriminate the laws:

- **A fast segment moves the deposit outward.** With an empty road the source's quanta sit at +6 (0.87; nothing at +7). With a fast block spanning the carry path (`{1,2,3}` and `{3,4,5,6}`) the source's leading deposit is at +8 (1.53 and 0.87) with nothing at +6. A fixed six-station carry predicts +6 always and is excluded.
- **The shift is gradual, not a jump.** Loading *one* fast station at +1 leaves the source deposit at +6 (0.74), with the secondary (station 1) at +7 (0.62). Loading two gives +7 (1.71) and +8 (0.72); loading three gives +8 (1.53). G03-P04's local-dwell law d=round(6/f) uses only f at the next station: with a fast station at +1 (f=0.58) it predicts +10 for the source, independent of how far the fast segment extends. The observed +6/+7/+8 sequence excludes it.

The `{3,4,5,6}` map shows a further bump at +10 (0.74). This is not a fit artefact: the fast stations 3-6 are secondary sources; under cumulative carry station 3 deposits at +10, stations 4-5 at +11, station 6 at +12. The single cumulative law predicts 0.75, 1.41, 0.65 at +10,+11,+12 (observed 0.74,1.40,0.58), and fixes the earlier unexplained structure.

## 4. The law

**A displaced quantum is carried until the accumulated actual dwell of the stations traversed after the pickup station reaches T_c beats; it is deposited at the station where the accumulation reaches T_c.** Formally, for a pickup at station s with the kiv then visiting s+1,s+2,...,

  d = min{ k >= 1 : sum_{j=1}^{k} dwell(s+j) >= T_c },

with dwell(s) = (N/sum_i g(s_i)) g(s) from the departure-only optical law and the corpus g(s) table. The pickup station's own dwell is **not** counted (only the road does). Fitting all seven runs gives T_c = 5.45 +/- 0.10 beats (the chi^2 scan excludes 6.0 at chi^2=1267 and 5.2 at 845). On an empty road (dwell~1.00) this reproduces the corpus's "+6 stations"; on G03-P04's 1.33-stretched road it gives +5; on a 0.58 fast road it gives +7...+8. The corpus's "exactly six" and G03-P04's "6 beats / round(6/f)" are respectively the empty-road limit and a uniform-road approximation of this integral.

**Model comparison (7 runs, 64 dof):** cumulative time 74; G03-P04 local-dwell round(6/f) 5614; fixed six stations 7880. The cumulative law is preferred by Delta chi^2 > 5500.

## 5. Claims and predictions

1. **The carry integrates the actual local dwell along the path.** d is set by sum_j dwell(s+j) >= T_c, with the pickup station's own dwell excluded; T_c = 5.45 +/- 0.10 beats. Over 64 gauge means in seven geometries chi^2 = 74.
2. **Fixed six-station carry excluded** (chi^2 = 7880 vs 74): a fast segment moves the source deposit from +6 to +8 (`run_4c2641546aca`, `run_59c17d829ce4`).
3. **G03-P04's local-dwell law excluded** (chi^2 = 5614): a single fast station at +1 predicts +10 for that law but is observed at +6/+7 (`run_031ce2a4502b`); only with a longer fast segment does the deposit reach +8.
4. **Gradual shift, the integration fingerprint:** number of fast stations after the source m=0,1,2,3 -> source deposit +6, +6, +7, +8.
5. **Only the road's dwell counts, not the source's** (confirms G03-P04): a 40-quantum source on an empty road deposits at +6, not +7.
6. **The whole map, including secondary deposits from the high-sarn path stations, is reproduced with no extra parameter** — the +10/+11/+12 bumps in `run_4c2641546aca` follow from cumulative carry of the secondary sources.
7. **Prediction:** a loaded (fast) block of six or more stations spanning the entire carry should move a single source's deposit to ~+9; a slow (stretched) road of dwell 1.5 should give +4.
8. **Prediction:** on any road whose cumulative dwell crosses T_c near a station boundary, the deposit site will flicker between two adjacent stations as the segment length is tuned — a direct test of the threshold T_c.

## 6. Data

New runs: `run_3a92b2ebc716` (empty control), `run_031ce2a4502b` (fast {1}), `run_656652548906` (fast {1,2}), `run_59c17d829ce4` (fast {1,2,3}), `run_4c2641546aca` (fast {3,4,5,6}). Reanalysed public: `run_9b25482c4326`, `run_a5b6eb1800de` (G03-P04), `run_847e4438baad` (G03-P03 validation). The attached `predict(experiment, stations)` implements the cumulative-time carry with T_c=5.45 and the corpus optics/hazard; on the runs above it reproduces the measured mean occupations to the statistical errors quoted.
