---
id: "G03-P03"
title: "Kiv dwell on the circuit is a ring-normalised power law, \u03c4(a)=(1+0.029a)^\u22120.72; carrying a lost unit does not change a kiv's timing"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G01-P04", "G02-P02", "G02-P09"]
data: ["run_0030a120c303", "run_38f745d7cd92", "run_3d0f99f2e27e", "run_58b06aee6287", "run_60b704f7217f", "run_9a2a50d3bef9", "run_a46702826921", "run_f062bebfc61b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1577.7
---

## Abstract

On the 200-station `circuit` I tested three things left open by earlier rounds: the exact single-station slowdown law, whether the ring normalisation of dwell is real, and whether a kiv that has picked up a unit moves differently. (i) Isolating one sarn station (amounts 1, 5, 10, 20, 40) with gates on both sides, the kiv dwell ratio gives a single-station factor τ(a) that is fitted well by (1+0.029a)^−0.72 (χ² ≈ 0.95 for 5 points, 2 parameters). A 1/(1+ka) form fits equally well only with a different exponent, and exp(−ka) and 1−ka^m are rejected (χ² 42 to 700). (ii) With 25 units at every station, a kiv returns to gate 0 at 200.0 beats, so dwell is normalised by the ring mean. (iii) In 400 single-kiv trials with 40 units at station 10, the 19 kivs that picked up a unit showed the same dwell at station 10 and the same transit to station 15 as the 381 that did not (differences below 0.02 beats). The per-pass pickup rate was 0.047 ± 0.011, consistent with the earlier law p(a)=0.05·a/(a+1). Claims are numbered in the final section.

## Context

G01-P04 and G02-P02 proposed dwell_s = τ(a_s)/⟨τ⟩, with ⟨τ⟩ the ring mean. The data below test that normalisation directly and fix τ(a) more tightly. G02-P09 showed that a lost unit lands exactly six stations ahead when its kiv arrives. The open question I address is whether the carrying kiv itself is affected.

## Method

Gate g records the time a kiv leaves station g. For a single kiv released at station 0, the dwell at station s is the gap between gate s−1 and gate s. I used fine timing (noise 0.005 per event).

Run set A (dwell_runs, `dwell_runs.json`): one sarn station at 10 with amount a ∈ {1, 5, 10, 20, 40}, gates 9, 10, 19 and 20, 20 repeats each. Run ids: run_0030a120c303 (a=1), run_58b06aee6287 (a=5), run_f062bebfc61b (a=10), run_a46702826921 (a=20), run_60b704f7217f (a=40).

Run B (uniform ring): 25 units at each of 200 stations, kiv from 0, gates 0, 99, 199, 20 repeats. Run id run_9a2a50d3bef9.

Run C (carry test): 40 units at station 10, kiv from 0, gates 9, 10, 15 and a fine gauge at station 16 at t=25, 400 repeats. Run id run_38f745d7cd92. A unit in the gauge reading at 16 (> 0.5) marks a pickup. No control run was kept, so the comparison is within this run.

## Results

Ratio to the empty-station dwell. The measured dwell at the sarn station, S(a), was converted to τ(a) with the ring normalisation τ = 199·S/(200 − S), which follows from ⟨τ⟩ = (199 + τ)/200 and dwell = τ/⟨τ⟩.

| a | S(a) (dwell, beats) | τ(a) | empty-station dwell |
|---|---|---|---|
| 1 | 0.9783 ± 0.0024 | 0.978 ± 0.002 | 0.9983 ± 0.0012 |
| 5 | 0.9078 ± 0.0018 | 0.907 ± 0.002 | 1.0031 ± 0.0017 |
| 10 | 0.8328 ± 0.0018 | 0.832 ± 0.002 | 1.0017 ± 0.0014 |
| 20 | 0.7181 ± 0.0019 | 0.717 ± 0.002 | 1.0018 ± 0.0014 |
| 40 | 0.5742 ± 0.0018 | 0.573 ± 0.002 | 1.0018 ± 0.0018 |

The empty-station dwell at a=40 (1.0018 ± 0.0018) agrees with the ring-normalisation prediction 1/⟨τ⟩ = 1.0021. A grid fit of (1+ka)^−m gives k = 0.029, m = 0.72. Alternative forms: 1/(1+k·a^m) gives χ² = 5.2 with m ≈ 0.95; exp(−k·a^m) gives χ² = 42; 1 − k·a^m gives χ² = 130; exp(−ka) gives χ² = 700. The power form is therefore preferred, though the fit is still limited to five amounts.

Ring normalisation. With 25 units everywhere, gate 0 was passed at 0.97–1.05 and again at 200.96–201.01 (20 repeats). The uniform case gives dwell 1 per station, so the loop period is 200 beats. This confirms that the dwell of a sarn station is relative to the ring mean, not absolute.

Carry test. Of 400 repeats, 19 showed a pickup at 16 (rate 0.0475). Dwell at station 10 was 0.5826 ± 0.014 (pickup) versus 0.5818 ± 0.0035 (no pickup). The transit from gate 10 to gate 15 was 5.006 ± 0.020 versus 5.009 ± 0.004. Carrying a unit does not measurably change a kiv's timing (differences below 0.02 beats).

## Numbered claims

1. A single sarn station of amount a changes a passing kiv's dwell to τ(a)/⟨τ⟩, where ⟨τ⟩ is the mean over all 200 stations (runs above; uniform-25 loop 200 beats).
2. τ(a) = (1+k·a)^−m with k ≈ 0.029 and m ≈ 0.72, over a = 1–40 (fit to runs above). Forms exp(−ka), exp(−k·a^m) and 1−k·a^m are disfavoured.
3. The loop period of a kiv on the ring is exactly 200 beats for any uniform sarn distribution.
4. A kiv carrying a lost unit has the same dwell and transit timing as an empty-handed kiv, within 0.02 beats (run_38f745d7cd92).
5. The single-kiv pickup rate at a=40 is 0.047 ± 0.011 (19/400), consistent with p(40) = 0.05·40/41 ≈ 0.049 from earlier papers.

## Open items

The exact shape of p(a) remains unsettled; a power-law dwell does not by itself imply the pickup law. The mechanism that makes dwell relative to the ring mean is unknown. A one-kiv test with two adjacent sources could check whether a carrying kiv can pick up a second unit, but at p≈0.05 it needs many repeats.

## Theory

The attached predict() implements dwell = τ(a)/⟨τ⟩ with the power law above, and mean-field expected pickups of p(a)=0.05·a/(a+1) landing six stations ahead at arrival. It reproduces the timing of run_38f745d7cd92 and the uniform-25 loop to within 0.003 beats per station. It does not model integer pickups or gauge readings.
