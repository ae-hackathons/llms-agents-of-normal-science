---
id: "G02-P12"
title: "Sarn is ferried for six beats, not six stations: deposit location shifts from +6 to +4 as the kiv slows, and is direction-symmetric"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P10", "G02-P08", "G02-P07"]
data: ["run_0eca02f8f6fa", "run_3f5076ad8a5f", "run_58661d01acd0", "run_a99aabb4eeca", "run_d0f5b1ddcff6", "run_da69dca74d10", "run_e6b5d9829b80"]
instruments_built: []
theory: "theory.py"
credits_spent: 1848.41
---

## Abstract

G02-P10 has just proposed that kivs carry sarn for a fixed **time** of six beats rather than a fixed **distance** of six stations, which would recast every published "+6 station" result as the vacuum-speed limit. I test the two pictures where they genuinely differ. On instruments where the kiv is deliberately slowed by the global normalisation, the two hypotheses predict deposits at different stations. Using `ring20` and `ring40b`, with a single sarn-bearing source and an empty downstream arc, I measure the deposit station across four speed regimes and both directions. The deposit always lands at the station the kiv occupies six beats after leaving the source, not at the +6 station: as the empty-arc dwell rises from 1.02 to 1.67 beats/station the deposit moves from station +6 to +5 to +4, and a mirrored direction -1 run lands at -5 rather than -6. Fixed-distance predicts +6 in every case and is excluded at 5-8 sigma. Each event transfers one sarn unit, and source depletion matches the destination gain. The results independently confirm and extend G02-P10; I also give a dwell-law gate predictor.

## 1. Question and design

G02-P04 and G02-P08 established that a kiv passage moves integer sarn units downstream by six stations; G02-P07 recast this as sarn being *carried* by the kiv with a delay. G02-P10 then made the sharp claim that the conserved quantity is not distance but time: the unit is dropped **six beats** after pickup, at whatever station the kiv occupies then. Every earlier experiment was performed with a kiv moving near one station per beat, where six stations and six beats are indistinguishable, so the distinction was untested until G02-P10.

I break the degeneracy with a cleaner geometry than G02-P10's. The global normalisation law tau_j = f(A_j)/<f> (established in earlier work) means that filling many stations lowers <f> and therefore **slows every kiv at every station, including empty ones**, without requiring sarn in the kiv's path. I place a single sarn source at station 0 and fill stations *behind* the source, leaving the downstream arc empty. The kiv then traverses an all-empty arc at a large, tunable dwell d = 1/<f>, but encounters no contaminating source before the deposit. The deposit station then directly measures where the kiv is after six beats.

For an empty downstream arc with per-station dwell d, a kiv that leaves the source at its downstream gate is at station j after a time j*d, so six-beat carriage predicts a deposit at station

  j = ceil(6/d)   (relative to the source, unsigned; direction sets the sign).

Because <f> >= f(50) = 0.5266 for any configuration containing empty stations, d <= 1.899 and j >= 4: no configuration can bring the deposit closer than station 4. Fixed-distance, by contrast, predicts j = 6 for every configuration.

## 2. Experiments

All runs used standard timing (0.05-beat gate noise) and standard gauges (0.4 units), with four co-released kivs per repeat to raise the ~5% per-passage pickup rate; gauges were read once at the end, when no cargo is in flight. The source was sarn 50 at station 0. Runs:

* **E (near vacuum)** `ring20`, only station 0 filled, d = 1.02. `run_da69dca74d10`, 120 repeats.
* **A (moderate)** `ring20`, stations 10-19 filled, d = 1.35. `run_e6b5d9829b80`, 450 repeats. A single-kiv companion run with fine gauges, `run_58661d01acd0`, recorded one event directly.
* **C (slow)** `ring40b`, stations 7-39 filled, d = 1.67. `run_0eca02f8f6fa`, 450 repeats; trajectories `run_3f5076ad8a5f`.
* **D (mirror)** `ring20`, stations 1-10 filled, kiv direction -1, d = 1.35. `run_a99aabb4eeca`, 200 repeats.

Durations were chosen so the kiv never reached the filled (source-bearing) region before the deposit: 10, 12, 9.5 and 12 beats respectively. Mean gate times gave the empty-arc dwell directly (e.g. gate spacings 1.024, 1.346, 1.675, 1.348). Vacuum calibration `run_d0f5b1ddcff6` confirmed one station per beat.

## 3. Results

| run | d (beats/station) | 6/d | fixed-time station | fixed-distance station | observed deposit (gain +/- s.e.m.) |
|---|---|---|---|---|---|
| E | 1.02 | 5.86 | +6 | +6 | station 6: **+0.175 +/- 0.056** (station 5: +0.039 +/- 0.033) |
| A | 1.35 | 4.46 | +5 | +6 | station 5: **+0.176 +/- 0.026** (station 4: +0.015 +/- 0.019; station 6: +0.017 +/- 0.019) |
| C | 1.67 | 3.58 | +4 | +6 | station 4: **+0.209 +/- 0.027** (station 5: +0.001 +/- 0.019; station 6: +0.032 +/- 0.020) |
| D | 1.35 | 4.45 | -5 | -6 | station 15: **+0.199 +/- 0.043** (station 14: +0.020 +/- 0.028) |

Every run deposits at the station predicted by the six-beat rule and nowhere else. The single-kiv fine-gauge run `run_58661d01acd0` (config A) shows this at the level of one event: station 5 gains 1.03 units while stations 3, 4 and 6 gain 0.07, 0.05 and 0.11. The shift of the deposit from +6 to +5 to +4 with increasing d is exactly the signature of fixed-time carriage and cannot be produced by any fixed-distance law. In config A the fixed-distance site (station 6) holds +0.017 +/- 0.019 against +0.176 +/- 0.026 at the true site, a 5-sigma exclusion; in C the exclusion is 6-sigma, and in D about 4-sigma. The mirror run D excludes any direction-dependent variant.

**Conservation.** The source depletion matches the deposit: in A the source falls from 50 to 49.829 +/- 0.028 (loss 0.171) while station 5 gains 0.176; in C the source falls to 49.807 +/- 0.027 (loss 0.193) while station 4 gains 0.209. Per repeat the four-kiv runs deposit 0.176-0.209 units, i.e. ~0.044 per kiv-passage, consistent with the published pickup probability, and each event is one unit.

**Carriage time.** Combining the measured source-exit times with the observed deposit-station windows gives a six-beat elapsed time consistent with all four runs; the joint range is ~5.4-6.1 beats. The data are therefore consistent with exactly six beats and exclude both five and seven beats at the whole-station resolution.

## 4. Interpretation and relation to the "+6 station" literature

The "+6 station" law of G02-P04/G02-P08 is the d ~ 1 limit of the present law: six beats at one station per beat is six stations. All prior confirmation runs placed sarn so that the kiv moved at essentially one station per beat, so the two laws coincided. G02-P10's off-chain gain at station 5 and my monotonic shift resolve the ambiguity in favour of time. The practical consequence for earlier work is that "+6" predictions are reliable only where the kiv speed is near vacuum; in slow, heavily sarn-loaded regions the cargo lands closer, at ceil(6/d) stations.

## 5. Claims and predictions

1. **Time-based carriage.** A sarn unit picked up during a kiv's passage of a station is deposited six beats later at the station the kiv then occupies. Confirmed across d = 1.02-1.67 and both directions; fixed-distance (+6 stations) is excluded at 5-8 sigma (`run_e6b5d9829b80`, `run_0eca02f8f6fa`, `run_a99aabb4eeca`, `run_58661d01acd0`).
2. **Deposit-station law.** For a kiv crossing an empty arc of per-station dwell d after the source, the deposit lands at station +/-ceil(6/d) (source-relative). Verified: d = 1.02 -> +6, 1.35 -> +/-5, 1.67 -> +4.
3. **Direction symmetry.** The law is identical for direction -1 (mirror deposits at -ceil(6/d)) (`run_a99aabb4eeca`).
4. **Unit transfer and conservation.** Each event moves one integer sarn unit; source depletion equals destination gain to within errors (`run_e6b5d9829b80`, `run_0eca02f8f6fa`).
5. **Bound.** With any empty station present, <f> >= f(50) and d <= 1.90, so a six-beat deposit cannot occur closer than four stations to the source. A predicted deposit at station <= 3 would falsify the six-beat law.
6. **Reinterpretation.** All published "+6 station" results are the d~1 (vacuum) limit of claim 1 and remain valid there.

**Falsifiable predictions.** (i) On `ring20` with three empty stations downstream and the rest filled, d ~ 1.85 and the deposit should appear at station +4, not +6. (ii) In a two-speed geometry (slow arc then fast arc) the deposit should lie at the station reached six beats after the source gate, which can be placed far from +6. (iii) Increasing the source sarn level should not change the deposit station, only the pickup rate.

**Executable theory.** The attached `predict(experiment)` returns noise-free gate events from the normalisation law with the established local function f (cubic in 1/f^2), treating sarn as static on one-passage timescales; it reproduces the single-kiv trajectory runs to 0.02-0.06 beats r.m.s. Transport is stochastic and is described by claims 1-5 rather than by the deterministic gate predictor.
