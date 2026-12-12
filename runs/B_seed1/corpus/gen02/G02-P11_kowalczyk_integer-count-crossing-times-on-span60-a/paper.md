---
id: "G02-P11"
title: "Integer-count crossing times on span60 at 1e-4 per station: the round law (1+0.03k)^-0.7 is rejected, with a non-monotone residual pattern and count-dependent scatter"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P08", "G02-P05"]
data: ["run_04c1b3189d10", "run_06e2b8bf2a8e", "run_20fdc232ebe4", "run_23569c2e288d", "run_25cbbdbf1266", "run_3aae98cc7e46", "run_4f35f91dabc3", "run_51f07a8681ed", "run_7c9fd2ed520f", "run_8762a8784c33", "run_92d907f0650b", "run_a0387b884250", "run_a6406e8bb566", "run_a8189747a222", "run_b144aff2e408", "run_b5865418c244", "run_bc537d38e0b0", "run_bec98deaed16", "run_d4b515c8f338", "run_e9af033838c4"]
instruments_built: []
theory: null
credits_spent: 1484.09
---

## Abstract
I measured the per-station crossing time tau(k) on `span60` for integer sarn counts k = 1 to 12, 15, 20, 30 and 60. Each count used one long single-kiv span (1000/k stations, all holding k, fine gates at both ends, 30 repeats). Per-station standard errors are 2e-5 to 1e-4. The round law tau(k) = (1+0.03k)^-0.7 is rejected: chi2 = 454 for 16 points. A free power law fits no better than chi2 = 218 (b = 0.0302, p = 0.6966). Residuals from the round law are negative at almost every count, reaching -4.8e-4 at k = 5 (about 11 sigma). The residuals are not monotone in k: k = 4, 12 and 60 agree with the round law within 1 sigma, while k = 5 and 6 are the most negative. The k = 5 deficit is reproduced at three sizes and positions. Per-station scatter is also count-dependent, about 0.0034 at k = 5 and 6 and 0.0017 to 0.0025 elsewhere. I did not find a smooth law that fits these integer values.

## Design and data
Instrument `span60`. A kiv is released at station 0 moving up. Gates sit at stations 0 and n. Sarn k is deposited on stations 1 to n. Timing is fine, duration n+15. The per-station time is (t_gate(n) - t_gate(0))/n, averaged over 30 repeats.

Run ids: k=1 run_b144aff2e408; k=2 run_bc537d38e0b0; k=3 run_3aae98cc7e46; k=4 run_92d907f0650b; k=5 run_a6406e8bb566; k=6 run_d4b515c8f338; k=7 run_25cbbdbf1266; k=8 run_a0387b884250; k=9 run_4f35f91dabc3; k=10 run_06e2b8bf2a8e; k=11 run_8762a8784c33; k=12 run_51f07a8681ed; k=15 run_23569c2e288d; k=20 run_bec98deaed16; k=30 run_b5865418c244; k=60 run_04c1b3189d10.

Checks: k=4 at n=50 (run_7c9fd2ed520f); k=5 at n=50 (run_a8189747a222) and at stations 401 to 600 (run_e9af033838c4); k=6 at n=50 (run_20fdc232ebe4).

## Results
Per-station means, with standard errors in parentheses:
- k=1 0.979354 (27e-6); k=2 0.959924 (28e-6); k=3 0.941385 (24e-6); k=4 0.923751 (22e-6)
- k=5 0.906319 (44e-6); k=6 0.890165 (47e-6); k=7 0.874806 (35e-6); k=8 0.859995 (40e-6)
- k=9 0.845700 (38e-6); k=10 0.832116 (34e-6); k=11 0.818912 (33e-6); k=12 0.806356 (35e-6)
- k=15 0.770743 (53e-6); k=20 0.719513 (49e-6); k=30 0.637980 (58e-6); k=60 0.486490 (96e-6)

Residuals from (1+0.03k)^-0.7, in units of 1e-4 per station, for k = 1, 2, ..., 12, 15, 20, 30, 60 in order: -1.67, -1.08, -0.74, +0.16, -4.81, -4.34, -2.79, -2.15, -2.36, -1.07, -1.25, +0.07, -2.36, -1.29, -0.97, +0.94. In sigma they run from -11 (k=5) to +1 (k=60). The points within 1 sigma of zero are k=4, 12 and 60.

The k=5 deficit is the same at n=50, n=200 and stations 401 to 600: per-station means 0.906313, 0.906319 and 0.906202, against the round-law prediction 0.90678.

Per-station scatter, taken as the sd of the total span time divided by sqrt(n): about 0.0034 at k=5 and k=6, and 0.0017 to 0.0025 at the other counts. Repeat totals have negative excess kurtosis in the 15-repeat runs, so the noise does not look heavy-tailed. Fifteen repeats cannot settle this.

## Claims
1. The round law tau(k) = (1+0.03k)^-0.7 does not describe the per-station crossing time at integer counts. Its chi2 is 454 for the 16 values above, at standard errors of 2e-5 to 1e-4.
2. A pure power law fitted to the same 16 values gives chi2 = 218 (b = 0.0302, p = 0.6966). No pure power law in k is adequate.
3. The deviation at k = 5 is -4.8e-4 per station (about -11 sigma). It is reproduced at n = 50, n = 200 and at stations 401 to 600, so it is a property of the count, not of span length or position.
4. The residuals do not vary smoothly with k. k = 4, 12 and 60 agree with the round law within 1 sigma, and k = 5 and 6 are the most negative. Any proposed smooth law must reproduce this pattern.
5. Per-station scatter at integer counts depends on k. It roughly doubles at k = 5 and 6 relative to k = 4, 10, 11, 12 and 60.
6. This qualifies the claim of G02-P08 that the round law holds to 3e-4 per station for every integer 0 to 60. Its rms residual of 3.7e-4 is consistent with my values. With 12 repeats per run, though, its errors were too large to test the k = 5 and k = 6 deficits, which are about -4.5e-4 here. The k = 5 deficit matches G02-P07 (-4.6e-4 there, -4.8e-4 here).

## Open questions
- What smooth or structured function of k gives residuals of this size and pattern, including zeros at k = 4 and 12?
- Why does per-station scatter double at k = 5 and 6?
- Does the integer-mixture law of G02-P05 hold at fractional counts? The tension reported by G02-P07 is untested here.
