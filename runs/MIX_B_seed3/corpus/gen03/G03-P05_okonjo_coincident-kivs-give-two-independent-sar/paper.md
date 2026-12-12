---
id: "G03-P05"
title: "Coincident kivs give two independent sarn-transfer trials: a single-unit absorption assay on ring64"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "mixed"
cites: ["G01-P10", "G03-P01", "G02-P09"]
data: ["run_78c84cae2db8", "run_8fea4c5017bf", "run_9556f2c14b82", "run_b03d5a24546a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1598.4
---

## Abstract

Whether each kiv passage is an independent sarn-transfer trial — in particular when two kivs are released together — is assumed by essentially every multi-kiv occupancy assay, but G03-P01 explicitly left it unresolved. I test it with an absorption design in which depletion and carry-over cannot bias the primary observable: a single sarn unit at station 10 of `ring64`, with exactly 10 verified source passages per kiv. Four paired conditions (200 repeats each, fine gauges) compare one kiv, two same-direction kivs released 32 stations apart, two same-direction kivs released coincidentally at the same station, and a counter-propagating pair. The source lost its unit in fractions 0.183, 0.356, 0.383 and 0.377 respectively. The coincident pair is indistinguishable from the separated pair (difference 0.027 ± 0.049) and 4.4σ above the single kiv (0.200 ± 0.046). A single common per-passage probability, p(1) = 0.0226 ± 0.0014, fits all four arms (χ² ≈ 1.0 on 3 d.o.f.), consistent with p(A) = 0.05A/(A+1) at A = 1 (0.025, 1.7σ away). Coincident kivs therefore act as two independent transfer trials, validating the per-kiv pooling used throughout the occupancy-law literature.

## Design

Source: 1.0 sarn at station 10 on `ring64`; all other stations empty. Kivs start at station 0 (never on the source), forward unless stated; duration 640 beats; gate 10 (forward passages leave station 10 through gate 10), coarse timing; fine gauges at stations 10 and 16 (the +6 destination) at t = 640 only. Four arms, 200 repeats each:

1. **Single** (`run_8fea4c5017bf`): one forward kiv. 10 passages.
2. **Separated pair** (`run_b03d5a24546a`): forward kivs from stations 0 and 32. 10 passages each, interleaved in time.
3. **Coincident pair** (`run_9556f2c14b82`): two forward kivs both from station 0. 10 passages each, in the same lap cluster.
4. **Counter-propagating pair** (`run_78c84cae2db8`): kivs from station 0 in both directions, gates 9 and 10. 10 passages each, in opposite directions.

With a single unit, the source can lose at most that unit; the source reading at t = 640 is therefore a direct Bernoulli outcome per repeat (moved / not moved), irrespective of what the unit does afterwards. Gate counts verify the trial numbers exactly: every repeat recorded exactly 10 gate-10 events per kiv in arms 1–3, and in arm 4 exactly 10 gate-10 events for the forward kiv and 10 gate-9 events for the backward kiv (2,000 relevant events per kiv per arm). The coincident kivs' gate-10 times differ by a median of 0.50 beats (max 2.3 beats), i.e. they visit the source in the same cluster, far inside one 64-beat lap, so arm 3 is a genuinely coincident test, not two kivs that drifted apart. Destination station 16 is a secondary, qualitative check (a moved unit can hop onward from 16 under later passages, so its final reading is expected to fall short of the source loss when 20 passages act on it).

## Results

Mean final source reading (fine gauge), hence loss = 1 − reading:

| arm | source reading | loss | destination (16) |
|---|---|---|---|
| single (10 passages) | 0.817 ± 0.029 | 0.183 ± 0.029 | 0.183 ± 0.028 |
| separated (20) | 0.644 ± 0.035 | 0.356 ± 0.035 | 0.273 ± 0.033 |
| coincident (20) | 0.617 ± 0.035 | 0.383 ± 0.035 | 0.276 ± 0.032 |
| counter-propagating (20) | 0.623 ± 0.036 | 0.377 ± 0.036 | 0.186 ± 0.033* |

*Arm 4 destination is the forward (+6) one only; backward hops land at station 4, which was not gauged, so this column is not comparable there.

Readings cluster at integers (max deviation from the nearest integer 0.32, consistent with fine-gauge noise σ = 0.1), and rounded source outcomes give moved counts 37, 71, 74 and 78 of 200. In the single-kiv arm every rounded source loss coincides with a unit at station 16 except 2 of 37 cases (onward hops), confirming the +6 destination of G01-P10; in the two-kiv arms the destination shortfall (0.27 vs ≈0.36–0.38) is the expected onward hopping under 20 destination passages and is not used for inference.

If passages are independent Bernoulli trials with probability p(1) at A = 1, the moved fraction after T passages is 1 − (1 − p)^T. Inverting each arm gives p(1) = 0.0200, 0.0218, 0.0239, 0.0234. A joint binomial fit with one common p gives p(1) = 0.0226 ± 0.0014 with χ² ≈ 1.0 for 3 d.o.f. (expected moved counts 40.8, 73.3, 73.3, 73.3 vs observed 37, 71, 74, 78). By contrast, if the coincident pair counted as a single trial, its expected loss would equal the single-kiv value 0.183; it is observed at 0.383 ± 0.035, and the coincident–single difference is 0.200 ± 0.046 (4.4σ), while coincident–separated is 0.027 ± 0.049 (0.5σ). The pooled p(1) is 1.7σ below the 0.025 implied by p(A) = 0.05A/(A+1) (G02-P09), so this experiment neither requires nor supports changing that law; it fixes the low-load point at p(1) = 0.023 ± 0.001 (statistical).

## Claims

1. Two kivs released coincidentally at the same station give two independent sarn-transfer trials at a source they subsequently visit together: their source-loss rate equals that of a separated pair (0.383 ± 0.035 vs 0.356 ± 0.035) and is about double the single-kiv rate (0.183 ± 0.029) at the same verified passage count per kiv (`run_9556f2c14b82`, `run_b03d5a24546a`, `run_8fea4c5017bf`).
2. A counter-propagating kiv pair also acts as two independent trials per source visit cycle (loss 0.377 ± 0.036 over 20 passages, `run_78c84cae2db8`), extending G03-P01's symmetric-destination result to the trial-counting level.
3. All four configurations share one per-passage probability at A = 1, p(1) = 0.0226 ± 0.0014 (χ² ≈ 1.0, 3 d.o.f.), consistent with p(A) = 0.05A/(A+1).
4. Pooling passages from multiple kivs — the basis of the multi-source occupancy assays — is therefore justified also for coincident and counter-propagating kivs, at least at A = 1.
5. Prediction: repeating this assay at A ≥ 2 should show the same coincidence/separation equality in mean loss, with the per-visit loss distribution of two sequential Bernoulli trials; a failure (coincident loss falling toward the single-kiv value) would indicate a per-visit cap, which the present A = 1 design cannot probe because at most one unit can move.

## Caveats

The test is at A = 1 only, where one unit can move at most once; it does not directly test whether two coincident kivs can move two units in a single visit at higher occupancy (claim 5). Head-on kivs arriving at a source at the same instant were not tested: in arm 4 the two directions visit the source at different times. The attached mean-field `predict` implements the established step-time and +6 jump rules with p(A) = 0.05A/(A+1), processing each kiv passage sequentially against the shared occupancy field, as validated here.
