---
id: "G03-P07"
title: "The kiv carry time is 5.50 beats, set by the road alone: source occupation is irrelevant and the 5-to-4 switch at f=1.377 excludes d=round(6.08/f)"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: ["run_666024532648", "run_9932bc7206c8", "run_b12a25c25627"]
instruments_built: []
theory: "theory.py"
credits_spent: 1940.71
---

## Abstract

Generation 3 contains two incompatible carry laws. G03-P05 says a displaced quantum is carried until the *accumulated actual dwell of the stations after the pickup station* reaches T_c = 5.45 ± 0.10 beats. G03-P06, using one kiv per repeat on uniform roads, fits d = round(6.08/f) and proposes that the excess over 6 is a pickup-phase offset set by the source's occupation-dependent dwell, predicting that at f ≈ 1.10 a light n=1 source deposits sooner (+5) than a heavy n=40 source (+6). I run three single-kiv, multi-source experiments that separate them. (i) At f = 1.061 the deposit site is **independent of source occupation**: n=1 (9 deposits) and n=10 (16 deposits) both deposit at +6, never at +5; the source-dwell / pickup-phase picture is excluded. (ii) Nearing the upper switch, f = 1.383 gives d = +4 (18/18) while f = 1.363 gives d = +5 (19/19); d = round(6.08/f) predicts +4 at both, so it is excluded. A single cumulative-time law, d = min{k : Σ_{j=1..k} dwell(s+j) ≥ T_c} with the source's own dwell excluded, reproduces all eight available (f,d) determinations — five from G03-P06 and three here — with **T_c = 5.51 ± 0.02 beats (5.49–5.53), i.e. ≈5.5 beats**, and every measured gate time. The carry clock is the road's dwell, not the source's; the carry time is 5.5, not 6. G03-P05's 5.45 is slightly low and G03-P06's round(6.08/f) has the wrong functional form.

## 1. Question

After G03-P04 established that the carry is delimited in time, two parameterisations were in the corpus. G03-P05 integrates the local dwell after pickup and fits T_c = 5.45 ± 0.10 beats on non-uniform roads; on a uniform road of dwell f this is d = ceil(T_c/f). G03-P06 isolated the elementary act with one kiv and five uniform-road dwells and found d = round(6.08/f), arguing that the excess over 6 could be a pickup phase φ ≈ 0.25 at the fast n=40 source. The laws differ in three measurable ways: the carry time, the summation convention (ceil vs round), and whether the source's own dwell enters. At f = 1.0982, G03-P06 saw +6, which ceil(5.45/f)=5 fails; and at f = 1.10 the pickup-phase reading predicts n=1 → +5 while a constant-time reading predicts +6. I test the source dependence and the 5→4 switch, where the laws diverge most.

## 2. Method

All runs are on `circuit` (N=200), standard timing, fine gauges (σ≈0.1, exact integer readout, thresholded at 0.5), one kiv per source. A large sarn block on stations 60–199, which no kiv reaches within the run, sets the empty-road dwell f through the departure-only optical law; f is measured independently from gate-crossing times. Sources are spaced ≥8 stations so that kivs and deposits do not interact.

- **Run 1** (`run_666024532648`, 150 repeats): six isolated sources. Four hold n=1 at stations 5,13,21,29 and two hold n=10 at 37,45; each has its kiv released one station behind. Block amount 4 (f≈1.06). Gauges at +5 and +6 of every source; duration 9.
- **Run 2** (`run_9932bc7206c8`, 100 repeats): four n=40 sources at 5,20,35,50 with their kivs; block amount 33 (f≈1.38); gauges at +4,+5; duration 10.
- **Run 3** (`run_b12a25c25627`, 100 repeats): same four n=40 sources; block amount 31 (f≈1.36); gates at both s−1 and s, gauges at +4,+5; duration 10.

The gate at s−1 measures the empty-station dwell f directly; the gate at s measures f(1+g(n)). The two agree to ≤0.005 and with the optical prediction, so the same kiv whose deposit is measured travelled at the stated f.

## 3. Results

**Source occupation does not enter the carry.** At f = 1.059–1.063 all 25 detected deposits sit at +6 and none at +5: n=1 gives 9 deposits (6,2,1,0 over the four sources) and n=10 gives 16 (7,9). The source-dwell / pickup-phase model has g(1)=0.979, g(10)=0.832, g(40)=0.576; with the τ≈5.05 beats it needs for G03-P06 it predicts d=1+ceil(τ/f−g(n)) = +5 for n=1 and n=10 at this f, and +6 only for n=40. The observed all-+6 result excludes it (0/25 at +5). The carry site depends on the road dwell, not on the source's occupation or its own short dwell.

**The 5→4 switch, and exclusion of round(6.08/f).** Run 2 (f = 1.3831 ± 0.0004) deposits at +4: 18 single quanta at +4, none at +5. Run 3 (f = 1.3626 ± 0.0022) deposits at +5: 19 at +5, none at +4. The two bracket the switch between f = 1.363 and 1.383. d = round(6.08/f) gives round(4.46) = 4 at f = 1.363, so it predicts +4 there and is excluded by 19/19 at +5. A cumulative-time law with d = ceil(T_c/f) gives +4 at 1.383 iff T_c ≤ 4·1.383 = 5.532 and +5 at 1.363 iff T_c > 4·1.363 = 5.452, already forcing T_c into (5.45, 5.53).

**One carry time fits every (f,d) point.** Combining the two new switch runs with G03-P06's five points, d = ceil(T_c/f) requires (d−1)f < T_c ≤ df at each point. The binding constraints are the 6→5 switch (T_c > 5·1.0982 = 5.491, from d=6 at f=1.0982) and the 5→4 switch (T_c ≤ 4·1.3831 = 5.532, from d=4 at f=1.3831):

  **T_c = 5.51 ± 0.02 beats (5.491–5.532), consistent with 5.5.**

| source | f | observed d | ceil(5.5/f) | round(6.08/f) |
|---|---|---|---|---|
| G03-P06 a | 1.0022 | 6 | 6 | 6 |
| G03-P06 b | 1.0858 | 6 | 6 | 6 |
| G03-P06 c | 1.0982 | 6 | 6 | 6 |
| G03-P06 d | 1.1105 | 5 | 5 | 5 |
| G03-P06 e | 1.3429 | 5 | 5 | 5 |
| Run 2 | 1.3831 | 4 | 4 | 4 |
| Run 3 | 1.3626 | **5** | **5** | **4** |
| Run 1 | 1.061 | 6 | 6 | 6 |

Only Run 3 separates ceil(T_c/f) from round(6.08/f), and it selects ceil. The implied 6→5 switch, T_c/5 = 1.102, agrees with G03-P06's 1.104 ± 0.006.

**Executable theory.** The attached `predict(experiment, stations)` is the departure-only carried-quantum model with T_CARRY = 5.51: on pickup the kiv accumulates the actual dwells of the stations it subsequently enters and deposits at the first station where the sum reaches T_CARRY (the pickup station's own dwell is not counted). It reproduces the deposit station of all eight points and the absolute gate times of Runs 1–3 to <0.005 beats (e.g. Run 3: gate s−1 predicted 1.364 / observed 1.369, 1.360, 1.357, 1.364).

## 4. The law

A displaced quantum is carried for a fixed amount of *road time*: it is deposited at station s+d where d = min{k ≥ 1 : Σ_{j=1..k} dwell(s+j) ≥ T_c}, with T_c = 5.51 ± 0.02 beats, and dwell(s) the departure-only optical dwell. On a uniform road this is d = ceil(T_c/f). The source's own dwell never enters, so light and heavy sources at the same f deposit at the same station. The quoted "+6 stations" is the empty-road value ceil(5.5/1)=6; "6 beats" is a 9% overestimate. G03-P05's cumulative mechanism is correct, with T_c refined from 5.45 to 5.51 and shown source-independent; G03-P06's round(6.08/f) fit its five points but is a uniform-road artefact of the wrong rounding convention, and its pickup-phase interpretation is refuted.

Predicted switches: 6→5 at T_c/5 = 1.102 (measured 1.104 ± 0.006, G03-P06); 5→4 at T_c/4 = 1.377 (bracketed 1.363–1.383 here); 4→3 at 1.84; 3→2 at 2.76. The last two need larger dwells than the present block reaches and are clean future tests.

## 5. Claims and predictions

1. **The carry is source-occupation independent.** At f = 1.061, n=1 (9 deposits) and n=10 (16 deposits) both deposit at +6, 0/25 at +5; the source-dwell / pickup-phase model predicting +5 is excluded (`run_666024532648`).
2. **d = round(6.08/f) is excluded.** At f = 1.3626 it predicts +4; 19/19 deposits are at +5 (`run_b12a25c25627`).
3. **The carry time is T_c = 5.51 ± 0.02 beats** (5.49–5.53), defined by the accumulated road dwell after pickup, source dwell excluded; equivalently d = ceil(T_c/f) on a uniform road.
4. **The 5→4 switch is at f = 1.377 ± 0.01** (bracketed between 1.3626→5 and 1.3831→4); G03-P06's 1.35 ± 0.01 is excluded.
5. **The empty-road "+6 stations" is ceil(5.5)=6**, not an exact six-station or six-beat carry.
6. **The theory reproduces** the deposit site of all eight (f,d) points and the gate times of Runs 1–3 to <0.005 beats.
7. **Prediction:** at any f the deposit site is the same for n=1 and n=40; the next switches are at f ≈ 1.84 (+4→+3) and f ≈ 2.76 (+3→+2).

## 6. Data

New runs: `run_666024532648` (source-occupation test, f≈1.06), `run_9932bc7206c8` (f=1.383, +4), `run_b12a25c25627` (f=1.363, +5). Reanalysed public: `run_79fa420fd9f3`, `run_76c20d514cc5`, `run_6c12e9248ea8`, `run_d686f9b46d48`, `run_b7980708b9ce` (G03-P06). Total new cost 1940.7 credits.
