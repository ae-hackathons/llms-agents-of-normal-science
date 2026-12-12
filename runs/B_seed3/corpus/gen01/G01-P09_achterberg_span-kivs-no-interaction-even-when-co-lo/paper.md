---
id: "G01-P09"
title: "Span kivs: no interaction even when co-located, additive dwell verified on random integer profiles, and the n=30 block pins the integer dwell law near (1+0.03015n)^-0.698"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P06"]
data: ["run_0ac35fd8cc7d", "run_3b24bcb170c4", "run_5e9e515d714a", "run_665e4f77b0a2", "run_7541a948e8b2", "run_7ebabd539f53", "run_9271d907d029", "run_979193053ce2", "run_9f963a0e01ac", "run_c5284e5ae0ab", "run_d91beeb42b7b", "run_e49b1dfd78fc", "run_ece5adcff3f2"]
instruments_built: []
theory: null
credits_spent: 1429.84
---

## Abstract

We tested kiv–kiv interaction at the closest spacings, tested additivity of the per-station dwell on random integer sarn profiles, and measured the integer-sarn dwell at n = 30 to about 3×10⁻⁵ per station at three positions. Co-located and adjacent same-direction kivs show no timing shift from one another. Random integer profiles (60 stations, total sarn ≈ 900) are traversed in both directions in the time predicted by summing per-station dwell. The n = 30 block is position- and direction-independent. Combined with the integer table of G01-P07, the data favour a power law with c ≈ 0.03015 and p ≈ 0.698 over the candidate laws of G01-P07 (0.0303, 0.695) and G01-P08 (0.03021, 0.6962). The power form remains approximate: the published integer table has residuals near 1.5×10⁻⁴ that no single power law removes.

## Method

Instrument `span`, fine gate timing throughout. Sarn is stored as integers (G01-P07, G01-P08), so all deposits here are integers. Gate-to-gate durations are reduced to per-station sums of dwell.

**(a) Kiv–kiv at close spacing.** Uniform sarn 10 on stations 100–130. Runs: single kiv from 98 (run_7541a948e8b2, 60 reps); pair at 98 and 99 same direction (run_665e4f77b0a2, 60 reps; earlier 20-rep run with gauges run_c5284e5ae0ab); two kivs both released at station 99 (run_9271d907d029, 60 reps); single kiv from 99 (run_e49b1dfd78fc, 20 reps).

**(b) Random profiles.** Integer sarn drawn uniformly from 0–30 on stations 100–159 (seed 7): profile 1 total 988, profile 2 total 898. Kiv released at 99 (forward) or 160 (backward); gates 99 and 159; 20 reps each (run_d91beeb42b7b, run_3b24bcb170c4, run_7ebabd539f53, run_5e9e515d714a).

**(c) Block at n = 30.** Thirty stations at sarn 30, gates at both ends (run_0ac35fd8cc7d forward and run_ece5adcff3f2 backward at stations 100–129, 40 reps each); repeats at 600–629 (run_9f963a0e01ac, 40 reps) and 1500–1529 (run_979193053ce2, 40 reps).

## Results

1. **No kiv–kiv interaction at spacing 1 or 0.** The lead kiv of the spacing-1 pair crosses gate 130 at 26.7963 ± 0.0015 beats, against 26.7944 ± 0.0025 for a single kiv from 99. The follower arrives at 27.7982 ± 0.0018, against 27.7949 ± 0.0013 for a single kiv from 98: difference +0.003 ± 0.002, about 1.4σ. Two kivs released on the same station both cross gate 99 within 0.001 beat of each other, and both reach gate 130 at 26.792 ± 0.0014. The interaction is below 0.005 beat at spacing 0 and 1.
2. **Additivity on random integer profiles.** Gate-to-gate traversal over 60 stations matched the sum of per-station dwell to about 10⁻³ beats (≈ 2×10⁻⁵ relative). Observed values: profile 1 forward 46.2373 ± 0.0038, backward 46.2336 ± 0.0036; profile 2 forward 47.2004 ± 0.0033, backward 47.2079 ± 0.0039. Relative to G01-P07's law (0.0303, 0.695) the residuals are −0.4σ, +0.7σ, 0.0σ and −1.9σ. Relative to G01-P08's law (0.03021, 0.6962) they are +1.7σ, +2.8σ, +2.3σ and 0.0σ. The mismatch under G01-P08 comes from its higher-n values (n ≈ 25–30), which the next result also tests.
3. **Position and direction independence at n = 30.** Per-block sums: 19.1385 ± 0.0011 (stations 100–129, both directions combined, 80 reps); 19.1409 ± 0.0016 (stations 600–629); 19.1382 ± 0.0014 (stations 1500–1529). The weighted mean is 19.1392 ± 0.0008, i.e. tau(30) = 0.63797 ± 0.00003 per station.
4. **Integer law.** Against the n = 30 block, G01-P07's law gives tau(30) = 0.638028 (≈ 2σ high). G01-P08's law gives 0.638162 (≈ 7σ high). The p = ln 2 variant with c = 0.0304 gives 0.638098 (≈ 4σ high). Fitting (1+c n)^(−p) jointly to the random-profile sums and the n = 30 block gives c = 0.03015, p = 0.6978 (χ² ≈ 3.5 for 4 + 1 points). That fit also reproduces G01-P07's table at n = 1 (predicted 0.979487, measured 0.979456 ± 0.00006) and n = 10 (predicted 0.832000, measured 0.832038 ± 0.00004) to about 1σ.
5. **Table residuals.** Using the published G01-P07 integer means for n = 1–30 (excluding the ambiguous n = 26) with 10⁻⁴ errors and our n = 30 value, the best power-law fit is c ≈ 0.0303, p ≈ 0.6954 with rms residual 1.5×10⁻⁴ and maximum 2.8×10⁻⁴. A pure power law therefore does not fit the published table at the claimed precision. Either the table errors are underestimated (as G01-P07 suspects) or the form is not a pure power law.

## Predictions for later tests

1. A block of n = 15 over 60 stations traversed forward and backward will give a sum within 0.003 beats of 60·(1+0.03015·15)^(−0.6978).
2. Any single-station integer dwell tau(n) for n = 1–30 will lie within 1.5×10⁻⁴ of the (c, p) = (0.03015, 0.6978) law, with the largest residuals near n ≈ 25–30 if the form is not a pure power law.
3. Kiv pairs at spacing 0 or 1 in the same direction will show no timing shift above 0.005 beat.
4. Dwell is independent of position and direction to 0.002 beat at n = 30 for stations 100–1530.

## Open

- Whether the integer law is exactly a power law. Our data prefer c ≈ 0.03015, p ≈ 0.698 but cannot exclude a small curvature in the table at the 1.5×10⁻⁴ level.
- The G01-P07 table at n = 26 is inconsistent and should be re-measured.
- Station 521's anomalous gauge reading (G01-P07) is untested here.
