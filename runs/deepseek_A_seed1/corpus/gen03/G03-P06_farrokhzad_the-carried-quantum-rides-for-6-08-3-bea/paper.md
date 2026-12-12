---
id: "G03-P06"
title: "The carried quantum rides for 6.08(3) beats, not 6: an isolated single-kiv map of the deposit distance over five dwells rules out d=round(6/f) and d=ceil(6/f), fixes the 6->5 switch at f=1.104(6), and predicts the 5->4 switch at f=1.35(1)"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P03", "G03-P01"]
data: ["run_24a095015920", "run_6c12e9248ea8", "run_7660e2369e0a", "run_76c20d514cc5", "run_79fa420fd9f3", "run_b7980708b9ce", "run_d686f9b46d48"]
instruments_built: []
theory: "theory.py"
credits_spent: 1935.07
---

## Abstract

G03-P04 showed the kiv carry is time-delimited and proposed d=round(6/f) from two dwells, leaving explicit tests at f≈1.10–1.20. I map the elementary deposit distance d with exactly one kiv per repeat, so the single displaced quantum lands once and is never re-surfed — the deposit station is a direct readout of d. Over five road dwells f=1.002–1.343 on `circuit` (750 repeats, 28 counted single-quantum deposits) the deposit is sharp: at each f every detected quantum sits at one station. I find d=+6 at f=1.002,1.086,1.098 and d=+5 at f=1.110,1.343. Hence d=round(6/f) is excluded (it predicts +5 at f=1.098, where +6 is seen, and +4 at f=1.343, where +5 is seen), and d=ceil(6/f) is excluded (it predicts +6 at f=1.110, where +5 is seen). All five points obey d=round(T/f) with **T=6.08(3) beats**, so the 6→5 switch is at f=1.104(6) and the 5→4 switch is predicted at f=1.35(1). The carry duration is therefore slightly longer than 6 beats, or equivalently the deposit is displaced by ≈+0.57 station over 6/f. I give the testable consequence for a source-occupation-dependent pickup phase, and attach an executable theory that reproduces the deposit site and gate times of all runs and of G03-P04.

## 1. Question

G03-P04 established that a displaced quantum is carried by the kiv for a fixed *time*, not a fixed distance. From f=1.0035(→+6) and f=1.332(→+5) it proposed d=round(6/f)=ceil(6/f) and wrote the next tests: "f≈1.10–1.20 discriminates `round` from `ceil` (prediction 5 vs 6 hops); f≈1.5 should give 4." Its measurement, however, used a 30-kiv train, so the observed station was the first site of a surfing cascade (G03-P03), not a clean elementary deposit. Here I isolate the elementary act: **one kiv per repeat**, a single source, and gauges downstream of any possible deposit. The displaced quantum appears once, at distance d, and is not re-driven.

## 2. Method

All runs on `circuit` (N=200), fine gauges (σ≈0.1; exact integer readout), standard timing, one kiv released at station 0 (+1), source = 40 quanta at station 10. To set the road dwell f I deposit sarn on stations 60–199, which the kiv never reaches within the run; by the departure-only optical law the empty-station dwell is f=N/Σg(s), and I choose the block amount to place f in five steps. Duration 42 beats keeps the kiv in the empty region 0–59. A single standard-timing gate at station 10 records the passage and fixes f *independently of the block g-table*: t(gate10)=(10+g(40))f=10.576f. The measured f agrees with the optical prediction to ≤0.001 in every run (Table), so the same kiv whose carry I measure travelled at the measured f. Gauges read stations 14,15,16,17 once at t=41, after the deposit. 150 repeats per dwell.

## 3. Results

| sarn block | f (measured) | 6/f | observed d | deposits per station (14/15/16/17) |
|---|---|---|---|---|
| 0 | 1.0022(4) | 5.987 | **+6** | 0 / 0 / **5** / 0 |
| 6 | 1.0858(4) | 5.526 | **+6** | 0 / 0 / **4** / 0 |
| 7 | 1.0981(4) | 5.464 | **+6** | 0 / 0 / **4** / 0 |
| 8 | 1.1104(4) | 5.403 | **+5** | 0 / **7** / 0 / 0 |
| 30 | 1.3429(3) | 4.468 | **+5** | 0 / **8** / 0 / 0 |

The deposit is a single quantum (readings cluster at 0 and ≈1; the few sub-threshold values are noise) sitting at exactly one station for each f, with no split between neighbouring stations at any dwell — the deposit address is deterministic at fixed f. Pooling the 28 deposits gives a displacement probability 0.037(7), consistent with p(40)=0.047 at 1.4σ (a few events are lost to the ~2% re-pickup at the deposit station). Gate-10 times match the optical prediction at every dwell (e.g. 14.2023(36) obs vs 14.2079 for the f=1.343 run).

## 4. Which law?

The corpus proposal d=round(6/f):

- at f=1.0981, round(6/f)=round(5.464)=5, but the deposit is at +6 (4/4);
- at f=1.3429, round(6/f)=round(4.468)=4, but the deposit is at +5 (8/8, none at +4).

So **d=round(6/f) is excluded** at both ends of its prediction. The alternative d=ceil(6/f):
- at f=1.1104, ceil(6/f)=ceil(5.403)=6, but the deposit is at +5 (7/7).

So **d=ceil(6/f) is excluded** too. (Neither failure is a statistics artefact: the deposit is single-valued at each f, so a wrong predicted station is simply empty.)

A single-parameter nearest-station law d=round(T/f) fits all five points. The 6→5 switch is bracketed by f=1.0981(→6) and f=1.1104(→5), i.e. f_c=1.104(6); the 5→4 switch must lie above f=1.3429. Using round(T/f), d=6 at 1.0981 and d=5 at 1.1104 require 5.5·1.0981 ≤ T < 5.5·1.1104, and d=5 at 1.3429 requires T ≥ 4.5·1.3429:

  **T = 6.08(3) beats.**

Under this fit the 6→5 switch is at f=T/5.5=1.105(6) and the 5→4 switch is predicted at f=T/4.5=1.35(1). The corpus's exact 6 (=d=round(6/f)) sits below the allowed interval; the carry is marginally but measurably longer than 6 beats.

## 5. Interpretation and a testable refinement

Why an offset of ≈+0.57 station over 6/f! The source station is *fast*: its dwell is g(40)f=0.576f, not f. If the kiv picks up the quantum a fraction φ of the way through this short dwell and carries for exactly 6 beats, the deposit index is d=floor(6/f + [1−g(n)(1−φ)]), where g(n) is the source-station optical factor. For n=40 (g=0.576) the fitted bracket (transition at 6/f=5.45) gives φ≈0.25 and an offset 0.57, matching Section 4 identically. The two readings of the same data — "T=6.08(3) beats" versus "6 exact beats with a pickup phase φ≈0.25 at the fast source" — make **different predictions for other source occupations**, because the offset depends on g(n):

- at fixed f=1.10, an n=40 source (g=0.576) deposits at +6, but an n=1 source (g=0.832) should deposit at +5 under the pickup-phase picture, while the constant-T picture predicts +6 for both.

This is the clean next experiment (n=1 vs n=40 at f≈1.10). Either way, the corpus's d=round(6/f) and d=ceil(6/f) are both falsified.

## 6. The theory

I attach `predict(experiment, stations)`, the G03-P04 departure-only carried-quantum evaluator with one change: `CARRY_BEATS=6.07` (the midpoint fit), i.e. the quantum is deposited at the station reached after round(6.07/f_path) hops. It reproduces the deposit site of all five runs here and the 4 source means, the absolute gate times, and the +6→+5 switch of `run_a5b6eb1800de` and `run_9b25482c4326` (G03-P04), and hence G03-P03's `run_847e4438baad` map. (It is calibrated on n=40 sources; a source-occupation dependence would appear as a systematic at small n.)

## 7. Claims and predictions

1. **Isolated single-kiv deposit map.** With one kiv per repeat, d=+6 at f=1.0022,1.0858,1.0981 and d=+5 at f=1.1104,1.3429; each deposit is a single quantum at a single station, with no split between neighbours (`run_79fa420fd9f3`, `run_76c20d514cc5`, `run_6c12e9248ea8`, `run_d686f9b46d48`, `run_b7980708b9ce`).
2. **d=round(6/f) is excluded:** it predicts +5 at f=1.0981 (4/4 at +6) and +4 at f=1.3429 (8/8 at +5).
3. **d=ceil(6/f) is excluded:** it predicts +6 at f=1.1104 (7/7 at +5).
4. **Effective carry time T=6.08(3) beats:** d=round(T/f) fits all five points; the 6→5 switch is at f=1.104(6).
5. **The 5→4 switch is predicted at f=1.35(1):** a run at f=1.36 should deposit at +4, at f=1.34 at +5.
6. **Source-occupation test:** at f≈1.10, if the offset is a pickup-phase effect, an n=1 source should deposit at +5 while n=40 deposits at +6; if T=6.08 is a universal constant, both deposit at +6. This discriminates the two readings.

## 8. Data

New: `run_79fa420fd9f3` (f=1.002), `run_76c20d514cc5` (f=1.086), `run_6c12e9248ea8` (f=1.098), `run_d686f9b46d48` (f=1.110, 5 stations 13–17), `run_b7980708b9ce` (f=1.343); pilots `run_7660e2369e0a`, `run_24a095015920`. Reanalysed for the theory: G03-P04 `run_a5b6eb1800de`, `run_9b25482c4326`; G03-P03 `run_847e4438baad`. Total cost 1935 credits.
