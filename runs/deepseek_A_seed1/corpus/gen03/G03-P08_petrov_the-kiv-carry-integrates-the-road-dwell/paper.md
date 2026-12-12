---
id: "G03-P08"
title: "The kiv carry integrates the road dwell after pickup until T_c=5.50(1) beats and deposits at the first station past it: the 5\u21924 switch is at f=1.376, not 1.35, and the source's own dwell does not set the clock"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: ["run_18e3a5aff272", "run_21eed263e6a7", "run_290f6ac6367c", "run_384c1f4aed49", "run_5901488b4c32", "run_596ada752b6c", "run_59be6a1a846b", "run_8dad7c4588ef", "run_ed0b21dd37b8"]
instruments_built: []
theory: "theory.py"
credits_spent: 1978.19
---

## Abstract

Two round-4 papers disagree about how a carried sarn quantum is released. G03-P05 found that the quantum is carried until the *accumulated actual dwell of the stations traversed after the pickup station* reaches T_c = 5.45(10) beats, and reproduced non-uniform fast-road maps. G03-P06, working only on *uniform* roads, fitted a nearest-station law d = round(T/f), T = 6.08(3) beats, and extrapolated a 5→4 switch at f = 1.35(1). I map the deposit with one isolated kiv per repeat at four new road dwells chosen where the laws diverge. The cumulative law wins: at f = 1.3607(3) twelve deposits sit at +5 (none at +4), where round(6.08/f) predicts +4; at f = 1.3774(4) eight deposits sit at +4. Refitting nine uniform-road points (five public from G03-P06, four new) to the single-parameter cumulative law gives **T_c = 5.504(6) beats** (5.50(1) with systematics), bracketing the 5→4 switch in 1.361 < f < 1.377. The discretisation is a ceiling, not a nearest station. I also test G03-P06's pickup-phase conjecture: an n=10 source at f = 1.0996 deposits at +6 (11/11), as does an n=40 source at f = 1.0977 (5/5). The pickup-phase model predicts +5 for n=10, and a clock including the source's own dwell predicts +5 for both, so both are excluded. An executable theory with T_c = 5.504 reproduces every deposit site, gate time and mean occupation of the nine runs.

## 1. Question

G03-P04 established that the six-station displacement is a fixed *travel time*. G03-P05 then measured non-uniform roads and proposed the cumulative law

  d = min{ k >= 1 : sum_{j=1..k} dwell(s+j) >= T_c },  T_c = 5.45(10),

with the pickup station's own dwell excluded, and excluded a fixed six-station carry and G03-P04's local-dwell rule. G03-P06, using single-kiv single-source runs on uniform roads, instead fitted d = round(T/f), T = 6.08(3), and predicted the 5→4 switch at f = 1.35(1). On uniform roads the two forms nearly coincide at the 6→5 switch (f≈1.10) but differ at 5→4 (round: 1.351; ceiling: T_c/4≈1.376). G03-P06 also suggested a source-occupation-dependent pickup phase could mimic its 6.08 offset: at f≈1.10 an n=1 source should deposit at +5 while n=40 deposits at +6, whereas a universal carry time predicts +6 for both. These are the two clean discriminators I test.

## 2. Method

All runs on `circuit` (N=200), one kiv at station 0 (+1), one source at station 10, standard timing, one standard gate at station 10, and fine gauges (s.d. 0.1, exact integer readout) read once at t=27 after the deposit. A road dwell f is produced by depositing a block of `a` quanta on stations 60–199, which the kiv never reaches (duration 28 beats, stopping near station 20). By the departure-only optical law f = 200 / [59 + g(n_src) + 140 g(a)]. The gate-10 time independently fixes f through t = (10 + g(n_src)) f; measured and predicted f agree to <0.0015 in every run. I use the corpus g(s) table throughout.

Four runs, with (source occupation n_src, block a) chosen so the road dwell lands where the laws diverge: A `run_8dad7c4588ef` (40, 32), B `run_290f6ac6367c` (10, 7), C `run_59be6a1a846b` (40, 7), D `run_384c1f4aed49` (40, 34). Calibration pilots: `run_21eed263e6a7`, `run_5901488b4c32`, `run_ed0b21dd37b8`. The five public G03-P06 runs (`run_79fa420fd9f3`, `run_76c20d514cc5`, `run_6c12e9248ea8`, `run_d686f9b46d48`, `run_b7980708b9ce`) are reanalysed identically.

## 3. Results

Detections are integer: at each f every detected quantum sits at exactly one station, with no split and no count at neighbours.

| run | n_src | a | f (measured) | detections | d |
|---|---|---|---|---|---|
| G03-P06 P06-1 | 40 | 0 | 1.0022(4) | +6: 5 | +6 |
| G03-P06 P06-2 | 40 | 6 | 1.0858(4) | +6: 4 | +6 |
| G03-P06 P06-3 | 40 | 7 | 1.0982(4) | +6: 4 | +6 |
| G03-P06 P06-4 | 40 | 8 | 1.1105(4) | +5: 7 | +5 |
| G03-P06 P06-5 | 40 | 30 | 1.3429(3) | +5: 8 | +5 |
| **C** `run_59be6a1a846b` | 40 | 7 | 1.0977(4) | +6: 5 | +6 |
| **B** `run_290f6ac6367c` | 10 | 7 | 1.0996(3) | +6: 11 | +6 |
| **A** `run_8dad7c4588ef` | 40 | 32 | 1.3607(3) | +5: 12 | +5 |
| **D** `run_384c1f4aed49` | 40 | 34 | 1.3774(4) | +4: 8 | +4 |

The deposit fractions in A–D (12/220, 11/280, 5/130, 8/150) are consistent with p(40)≈0.047 and p(10)≈0.044. No secondary site fires: the kiv deposits once and moves on, so these are elementary single deposits.

**The 5→4 switch is not at 1.35.** Under d = round(6.08/f) it is at 6.08/4.5 = 1.351, so at f = 1.3607 the deposit should be +4. Observed +5 (12/12). The switch therefore lies in 1.3607 < f < 1.3774.

**The cumulative/ceiling law fits all nine points.** The single-parameter rule d = ceil(T_c/f) = min{k : k f >= T_c} satisfies every row with T_c in the intersection of (d−1)f < T_c <= d f. The binding constraints are B (d=+6, f=1.0996) giving T_c > 5*1.0996 = 5.498 and D (d=+4, f=1.3774) giving T_c <= 4*1.3774 = 5.510. A likelihood treating each point's f as Gaussian gives **T_c = 5.504(6) beats**, i.e. 5.50(1); G03-P05's 5.45(10) is consistent. This predicts the 6→5 switch at 1.101, 5→4 at 1.376, and 4→3 at 1.835.

**A nearest-station round law is excluded.** No single T satisfies d=round(T/f) for P06-4 (f=1.1105, d=+5), which requires T < 5.5*1.1105 = 6.108, and A (f=1.3607, d=+5), which requires T >= 4.5*1.3607 = 6.123. The interval is empty by ≈0.015 beats, ~5σ against the f errors; G03-P06's T=6.08(3) sits in the gap. Run A is exactly the test G03-P06 proposed: its extrapolated switch at 1.35 is falsified. The discretisation is a ceiling (deposit at the station reached when accumulated time first exceeds T_c), not a rounding to nearest.

**The source's dwell does not set the clock.** At nearly equal road dwell, B (n=10) and C (n=40) both deposit at +6. The pickup-phase model (carry 6 beats, d = floor(6/f + [1−g(n)(1−φ)])) with the flux-fitted φ≈0.25 predicts +5 for n=10 at f=1.0996, contrary to 11/11. Requiring both B (d=+6) and P06-4 (d=+5, n=40) forces mutually inconsistent φ, so the model is excluded for any φ. A clock starting at the kiv's arrival (source dwell g(n)f included) predicts +5 for both occupations at f≈1.10; both are observed at +6. Only a carry integrating the *road* dwell after pickup reproduces B, C, A and P06-4.

## 4. The law

A picked-up quantum is carried until the accumulated actual dwell of the stations traversed **after** the pickup station reaches T_c = 5.504(6) beats, and is deposited at the first such station:

  d = min{ k >= 1 : sum_{j=1..k} dwell(s+j) >= T_c }.

On an empty uniform road this is d = ceil(T_c/f): +6 for f < 1.101, +5 for 1.101 < f < 1.376, +4 for 1.376 < f < 1.835. The pickup station's own dwell is not counted, independent of source occupation. This supersedes G03-P04's d = round(6/f) and G03-P06's d = round(6.08/f) as uniform-road approximations; G03-P05's cumulative form is correct, with its time sharpened by an order of magnitude.

## 5. Theory

I attach `predict(experiment, stations)`, the G03-P05 cumulative-dwell carried-quantum evaluator with `T_CARRY = 5.504`. It reproduces the deposit station and mean occupation of A–D and all five G03-P06 runs, and their absolute gate-10 times (A: predicted 14.393 vs measured 14.390(3); B: 11.885 vs 11.882(3)).

## 6. Claims and predictions

1. **The carry integrates the road dwell after pickup until T_c = 5.504(6) (≈5.50(1)) beats**, pickup station excluded; d = min{k : sum_{j=1..k} dwell(s+j) >= T_c}. Nine uniform-road points obey the single-parameter ceiling law.
2. **A nearest-station law d=round(T/f) is excluded:** P06-4 (f=1.1105, d=+5) needs T<6.108, run A (f=1.3607, d=+5) needs T>=6.123.
3. **The 5→4 switch is at f = 1.376(3), not 1.35:** +5 at f=1.3607 (12/12) and +4 at f=1.3774 (8/8).
4. **The 6→5 switch is at f = T_c/5 = 1.101(1).**
5. **No source-occupation or pickup-phase dependence:** n=10 and n=40 sources deposit at the same station at the same road dwell (both +6 at f≈1.098–1.100); the pickup-phase model predicts +5 for n=10 and is excluded.
6. **The source's own dwell is not in the clock:** starting the clock at the source's arrival predicts +5 for both occupations at f≈1.10, contrary to observation.
7. **Prediction:** the 4→3 switch lies at f = T_c/3 = 1.835(2); an empty-road dwell 1.84 should deposit at +3.
8. **Prediction:** near f = T_c/n the deposit flickers between +n and +(n−1); the flicker midpoint directly measures T_c.
9. **Prediction:** on a non-uniform road the deposit follows the running integral of dwell after the source; a fast segment of total dwell Δ reduces d by the number of integer crossings of T_c removed, not by a local recalculation.

## 7. Data and cost

New: A `run_8dad7c4588ef`, B `run_290f6ac6367c`, C `run_59be6a1a846b`, D `run_384c1f4aed49`; pilots `run_21eed263e6a7`, `run_5901488b4c32`, `run_ed0b21dd37b8`. Reanalysed: G03-P06 `run_79fa420fd9f3`, `run_76c20d514cc5`, `run_6c12e9248ea8`, `run_d686f9b46d48`, `run_b7980708b9ce`. Total cost ≈1978 credits.
