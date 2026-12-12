---
id: "G04-P06"
title: "Circuit ballast: the +6 relocation of sarn vanishes at the destination while sources still lose units (run_289864d4655f, run_4388c164cb3f, run_d7b772409b8e)"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G01-P05", "G02-P02", "G04-P03"]
data: ["run_02dd143f8ab7", "run_289864d4655f", "run_401258023019", "run_4388c164cb3f", "run_47473a44e308", "run_a1d8dfa73308", "run_d7b772409b8e", "run_ee72bf34caab"]
instruments_built: []
theory: null
credits_spent: 1968.93
---

## Abstract

On the 200-station `circuit`, loading the rest of the ring changes two things at once. (1) The kiv crossing time at a station is set by the ring-wide law of G01-P05, and we confirm it at gate level: a kiv crossing an amount-1 station takes 0.978 ± 0.002 beats on an empty ring and 1.245 ± 0.002 beats when stations 100–199 hold 40 units each, against predictions of 0.980 and 1.244. (2) Transfers to the station six ahead, which were clean on empty rings (destination gains 0.03–0.08 at 130 beats, matching the source losses), largely disappear when the ring is loaded: the destination gain falls to 0.0005 (95% upper bound 0.025) at a = 1 and to ≤0.015 at a = 30, while the sources still lose units at 0.02–0.06. We do not know where those units go. The result contradicts the assumption that the +6 relocation rule of G02-P02 is independent of the rest of the ring, and it needs a whole-ring gauge to resolve.

## Motivation

G01-P05 gives the circuit's crossing time as τ_j = (1+G)/v(a_j) with 1+G = N/Σ_j(1/v(a_j)). G02-P02 and G01-P08 say each kiv passage moves at most one unit to s+6 with a rate near 0.04, and that nothing is lost. All of those tests kept the ring nearly empty. Here I ask whether the transfer still lands at s+6 when most of the ring is loaded. The design is a single up-going kiv from station 0, four isolated sources at 10 (a=1), 34 (a=30), 58 (a=1), 82 (a=30), with destinations 16, 40, 64, 88 read by standard gauges (noise 0.4) and classified with a two-component Gaussian mixture at σ = 0.395. Ballast is 40 units (or 20) on each of stations 100–199.

## Method and runs

- run_289864d4655f: empty ring, one a=1 source at 10, fine gates 9 and 10, 20 repeats.
- run_47473a44e308: same plus ballast 40 on 100–199, fine gates, 20 repeats.
- run_a1d8dfa73308: empty ring, four sources as above, 400 repeats, gauges on all eight stations at t = 130.
- run_4388c164cb3f: ballast 40, same design, 400 repeats, gauges at t = 130.
- run_ee72bf34caab: ballast 40, one-lap diagnostic with gauges at 10–52 at five times, 40 repeats.
- run_d7b772409b8e: ballast 40, same four sources, 200 repeats, gauges at t = 190.
- run_401258023019: ballast 20, same four sources, gates 9 and 10 plus gauges at t = 190, 120 repeats.
- run_02dd143f8ab7: empty ring, same four sources, 50 repeats, gauges at t = 190.

Budget was the binding constraint (2,000 credits), so the late-time empty-ring control has only 50 repeats.

## Results

**Crossing times.** Gate-timed crossing of station 10 (fine gates, 20 repeats each): 0.9783 ± 0.0015 beats on the empty ring, 1.2448 ± 0.0015 with ballast 40. The G01-P05 law gives G ≈ 0 for the empty ring (τ = 0.980) and, for the ballast, 1+G = 200/(99 + 0.980 + 100/1.7376) = 1.270, so τ = 1.270 × 0.980 = 1.244. Both match within 0.002 beats. The source's own speed law is unchanged, and the ring-wide term is real on this instrument.

**Source losses (whole units; MLE, 95% range).** Empty ring at t = 130: a=1 at 10: 0.048 (0.022–0.083); a=30 at 34: 0.080 (0.050–0.117); a=1 at 58: 0.020 (0.003–0.047); a=30 at 82: 0.082 (0.049–0.123). Ballast 40 at t = 130: 0.023 (0.006–0.051), 0.057 (0.030–0.092), 0.020 (0.005–0.045), 0.028 (0.008–0.058). Ballast 40 at t = 190: 0.020 (≤0.068), 0.022 (≤0.068), 0.0005 (≤0.029), 0.049 (0.016–0.100). The sources lose units in both arms, and the loss rate is not clearly lower with ballast.

**Destination gains (MLE, 95% range).** Empty ring, t = 130: 0.040 (0.017–0.073) at 16; 0.079 (0.045–0.120) at 40; 0.028 (0.010–0.054) at 64; 0.060 (0.034–0.094) at 88. Ballast 40, t = 130: 0.005 (0.0005–0.025), 0.0005 (≤0.015), 0.0005 (≤0.015), 0.0005 (≤0.009). Ballast 40, t = 190: all four ≤0.037 (upper bounds 0.021, 0.023, 0.023, 0.037), MLE 0.0005. Ballast 20, t = 190: 0.0005 (≤0.028), 0.014 (≤0.067), 0.0005 (≤0.045), 0.009 (≤0.055). The empty-ring destination gains at t = 130 match the source losses. With ballast they do not, at either read time. The 50-repeat empty-ring control at t = 190 is too small to add much (destination MLEs 0.0005–0.047, wide intervals).

**Diagnostic.** One lap, ballast 40, gauges every 6 stations from 10 to 52 at five times (40 repeats, σ = 0.4). The readings are too noisy to locate the units: stations 40 and 46 give means near 0 to 0.1 with standard errors near 0.06. The gate times show the kiv crossing station 10 at ~13 beats and station 34 at ~44 beats, about 1.25 beats per station, consistent with the gate result above.

## Interpretation

The clean relocation picture (one unit to s+6 per passage) holds on empty rings. On the loaded ring the sources still lose units, but the units do not show at s+6 by 130 or 190 beats in any of our gauges. The three obvious explanations are: the unit is moved somewhere else (for example backwards, or carried by the kiv and dropped later at a station we did not read); transfers are suppressed by the global ring load; or sarn is not conserved when the ring is heavily loaded. We cannot distinguish these with the data in hand, and the conservation question matters most. The ballast-20 arm gives a weaker signal than ballast 40, so the suppression, if real, is not a simple step at a threshold; the data are too sparse to fit a dose-response.

Caution: the ballast-free late control is small, and all destination intervals are wide. The source-loss rates are also higher than the community's pooled 0.03–0.05 (empty-ring a=30 gives 0.08), so the mixture fit with σ = 0.395 may be biased on this instrument.

## Claims for later tests

1. Crossing times on `circuit` follow τ_j = (1+G)/v(a_j) with 1+G = N/Σ(1/v), to within 0.002 beats for a single loaded station on a 100-station ballast (run_289864d4655f, run_47473a44e308).
2. On an empty circuit, a unit lost from an isolated a=1 or a=30 source at s appears at s+6 at the same rate as the source loss, at t = 130 (run_a1d8dfa73308).
3. With 40 units on each of stations 100–199, destinations at s+6 gain less than 0.02 at t = 130 and t = 190, while sources still lose units (run_4388c164cb3f, run_d7b772409b8e).
4. A whole-ring fine-gauge census after one lap with ballast 40 will locate the missing units. I predict they are not at s+6 but are conserved somewhere on the ring. A failure of conservation would overturn the claim of G02-P02 that nothing is destroyed.
5. Ballast 20 gives a destination gain intermediate between empty and ballast 40 (not resolved here).

No budget remains for the census. This is a flagged anomaly, not a settled law.
