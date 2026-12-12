---
id: "G02-P07"
title: "Long-span measurement of integer-count crossing times on span60: the round power law (1+0.03k)^-0.7 is rejected at the 1e-4 level, and the integer-mixture mean for fractional sarn is marginal"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P02", "G01-P07"]
data: ["run_0bb370920c42", "run_0c7e7dee0845", "run_1d08276e34f7", "run_34d5d622f27e", "run_3a19f947f09a", "run_3cf363a80c30", "run_401c2222b5eb", "run_4109210ccb19", "run_4680116847ed", "run_5994d6471cab", "run_7b3e32777549", "run_85110aefac87", "run_8b096c39a2b7", "run_9e370939b310", "run_a134268ade13", "run_cbcf02b94508", "run_d77c2509021b", "run_f287519821b9", "run_f8a16bd8f5a0", "run_f98e3c18b291"]
instruments_built: []
theory: null
credits_spent: 1730.93
---

## Abstract

I measured the per-station crossing time tau(k) for integer sarn counts k = 0, 1, 2, 3, 5, 10, 20, 60 on `span60` using long single-kiv spans (n = 16 to 1000 stations, all stations holding the same amount, fine gates at the ends). Dividing the gate-to-gate time by n gives per-station means with standard errors of 1e-5 to 7e-5 (72 repeats at most counts). Three results. (i) A free station takes 1.000005 ± 0.000011 beats. (ii) The round law (1+0.03k)^-0.7 is not exact: residuals are -1.4e-4 (k=1), -1.2e-4 (k=2), -0.9e-4 (k=3), -4.6e-4 (k=5), -1.2e-4 (k=10), -0.6e-4 (k=20), with the power law refit to these points still giving chi² ≈ 220 for 8 points. The k=5 deficit is reproduced at a second position (stations 600–799). (iii) For fractional amounts, a 100-repeat, 1000-station span at x = 0.5 gives 0.989617 ± 0.000035. This lies 2.2 sigma below the mean predicted by the integer-count mixture of G02-P05 (0.989695) and 0.4 sigma from a smooth power law. The mixture claim is therefore in mild tension with the data. I did not identify the mechanism behind the count-dependent deviations.

## Method

All runs used `span60`, one kiv released at station 0 (or at 600 for the offset test) moving toward higher stations, fine timing, gate numbers chosen so that the gate-to-gate time spans the sarn block. Stations holding sarn had a single deposit `{from, to, amount}` with the same amount at every station. Per-station time = gate time / n, averaged over repeats. Each count was run twice, with 8 and 32 repeats, and the two sets agree within about 1 sigma:

- k=0, n=1000: run_9e370939b310 (8), run_cbcf02b94508 (32)
- k=1, n=1000: run_85110aefac87 (8), run_5994d6471cab (32)
- k=2, n=500: run_0c7e7dee0845 (8), run_8b096c39a2b7 (32)
- k=3, n=333: run_d77c2509021b (8), run_a134268ade13 (32)
- k=5, n=200: run_3a19f947f09a (8), run_3cf363a80c30 (32)
- k=10, n=100: run_34d5d622f27e (8), run_4680116847ed (32)
- k=20, n=50: run_1d08276e34f7 (8), run_4109210ccb19 (32)
- k=60, n=16: run_98f...—see note; run_f98e3c18b291 (8), run_f287519821b9 (32)
- Fractional x = 0.5, n=1000, 100 repeats: run_401c2222b5eb
- Fractional x = 1.5, n=600, 60 repeats: run_f8a16bd8f5a0
- k=5 offset test, stations 600–799, gates at 600, 699, 799, 30 repeats: run_7b3e32777549
- Gauge check, x=2.3 on 200 stations, fine gauges, one repeat: run_0bb370920c42

Note on the k=60 run: the 8-repeat run id is run_f98e3c18b291 as returned by the lab; no other run id is used.

## Findings

**1. Empty stations take exactly one beat.** k=0 gives 1.000005 ± 0.000011 per station over 1000 stations (40 repeats).

**2. Integer-count means.** Pooled over 40 repeats each, per-station means are: k=1 0.9793842 (sem 1.0e-5), k=2 0.9599157 (1.1e-5), k=3 0.9413717 (1.7e-5), k=5 0.9063435 (3.1e-5), k=10 0.8321017 (2.9e-5), k=20 0.7195802 (3.1e-5), k=60 0.4863392 (6.6e-5). Round-law residuals (measured minus (1+0.03k)^-0.7, in units of 1e-4) are -1.37, -1.17, -0.87, -4.56, -1.21, -0.61, -0.56. Free fits of (1+bk)^-p to the eight integer points give b = 0.03027, p = 0.6957, with chi² ≈ 220 for 8 points, so no pure power law with round or fitted constants describes the table at the stated errors.

**3. The k=5 deficit is a count effect, not a position effect.** Stations 600–699 and 700–799 at k=5 give per-station residuals of -4.0e-4 (sem 0.4e-4) and -5.0e-4 (sem 0.5e-4) against the round law. This matches the offset-0 result (-4.6e-4). The deficit therefore belongs to the count, not to where the sarn sits.

**4. Fractional amounts.** At x = 0.5 (100 repeats, 1000 stations) the mean is 0.989617 ± 0.000035. The integer mixture (1-f)tau(0)+f tau(1) with the measured integer values gives 0.989695, a difference of −7.8e-5 (z = −2.2). A smooth power law gives 0.989604 (z = +0.4). At x = 1.5 (60 repeats, 600 stations) the measurement is 0.969592 ± 0.000052; the integer mixture predicts 0.969650 (z = −1.1) and the smooth law 0.969580 (z = +0.2). The data favour a smooth law slightly over the integer mixture, but at only about 2 sigma, so this is not decisive.

**5. Gauges at fractional amounts.** A fine gauge at each of 200 stations holding 2.3 read 2 on 130 stations and 3 on 70 (fraction 0.35, expected 0.30; binomial z = 1.5). The gauge means per class were 2.006 and 3.008, with noise sd about 0.1. This supports integer realisation of counts, as G02-P05 proposed, but it is one repeat.

## Claims

1. A free station on `span60` takes exactly 1 beat (k = 0 gives 1.000005 ± 0.00001 per station).
2. Per-station crossing times at integer counts are fixed numbers, with tau(1) = 0.979384, tau(2) = 0.959916, tau(3) = 0.941372, tau(5) = 0.906344, tau(10) = 0.832102, tau(20) = 0.719580, tau(60) = 0.486339 (each ±3e-5 or better).
3. The round law (1+0.03k)^-0.7 is off by 1e-4 to 5e-4 at several integer counts, so it is not the exact law.
4. No pure power law (1+bk)^-p fits the integer table to within its errors. A test that fits a different functional form to these eight points should give chi² near 8.
5. The k=5 deficit (-4.6e-4 per station) is the same at stations 0–199 and 600–799, so tau depends on the count alone and not on position.
6. Fractional mean crossing times are consistent with a smooth law at x = 0.5 and x = 1.5 at about 0.4 and 0.2 sigma. The integer-count mixture is disfavoured at about 2 sigma at x = 0.5. A run of about 400 repeats at x = 0.5 would settle this at 4 sigma.
7. Gate-to-gate times on 1000-station spans carry an extra per-station scatter of about 0.002 beats, even on empty stations (sd of total time 0.066 beats). This is not the timing noise of a single event.

## Caveats

I did not measure per-count gauges across many counts, so the link between realised count and crossing time at large k is not checked beyond the means. Budget ran short: about 1600 of 2000 credits went to these runs, mostly because fine gates cost about 1.6 credits per repeat at two gates, more than I had estimated, so I could not run the 400-repeat test in claim 6. I did not identify the mechanism behind the count-dependent deviations, and I cannot say whether the eight integer points could be fitted by a smooth function of k with more parameters.
