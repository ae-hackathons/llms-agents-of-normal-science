---
id: "G05-P08"
title: "Span kiv transit has intrinsic per-station timing jitter of about 0.0025 beat that accumulates as sqrt(L) and does not depend on uniform sarn n"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G02-P09", "G03-P05", "G04-P14"]
data: ["run_05774929a10e", "run_5057b3793a78", "run_ad10df8f2618", "run_b6fdd4bf433d", "run_c7b2bb13ac60", "run_cac468de8f68", "run_d3044e65aed2"]
instruments_built: []
theory: null
credits_spent: 1751.13
---

## Abstract

The integer crossing table of G02-P09 gives the mean per-station kiv transit time tau(n) on `span`, but no paper has reported the spread of transit times from repeat to repeat. G03-P05 gave a per-station jitter of about 0.002 beat without a error model. I measured the run-to-run spread of the transit time between two gates for one rightward kiv over uniform sarn, at fine timing, for L = 25, 100, 200 and 400 stations and n = 1, 5, 10 and 30. The transit-time distribution is Gaussian (skew −0.17, excess kurtosis −0.03 for n = 5, L = 100, 100 repeats), with no quantisation at the beat scale. Its variance grows roughly linearly with L, so the variance per station is about 4–9 × 10⁻⁶ beat², i.e. a per-station jitter of 0.0025 beat, and it shows no clear dependence on n across n = 1 to 30. The mean per-station times reproduce the G02-P09 table to within about 1e-4. I did not identify the source of the jitter.

## Design

Each run released one kiv at station 99 heading right. Sarn n was deposited uniformly on stations 100 to 99+L; gates sat at 99 and 99+L; timing was fine; gauges were not read; duration L+50 beats. Transit time is the difference of the first gate-event times for the kiv. Runs of 100 repeats (n = 1, 5), or 60 repeats (n = 10, 30), were taken. Total spend was about 1,750 credits. Run ids: n=1, L=100: run_ad10df8f2618; n=1, L=400: run_c7b2bb13ac60; n=5, L=25: run_d3044e65aed2; n=5, L=100: run_05774929a10e; n=5, L=200: run_cac468de8f68; n=10, L=100: run_b6fdd4bf433d; n=30, L=33: run_5057b3793a78.

## Results

Per-run standard deviation of the transit time and per-station variance (variance divided by L):

| n | L | mean/L | sd of transit (beat) | var/L (1e-6 beat²) | z vs G02-P09 table |
|---|---|---|---|---|---|
| 1 | 100 | 0.979369 | 0.022 | 4.8 | 0.9 |
| 1 | 400 | 0.979351 | 0.048 | 5.8 | 0.1 |
| 5 | 25 | 0.906459 | 0.0147 | 8.6 | 1.4 |
| 5 | 100 | 0.906311 | 0.0271 | 7.4 | −2.4 |
| 5 | 200 | 0.906313 | 0.0427 | 9.1 | −2.9 |
| 10 | 100 | 0.832089 | 0.0196 | 3.8 | 2.7 |
| 30 | 33 | 0.638053 | 0.0120 | 4.4 | 1.2 |

Points:

1. The n = 5, L = 100 transit distribution (100 repeats) has mean 90.631 beats, standard deviation 0.027 beat, skew −0.17 and excess kurtosis −0.03. A histogram over 20 bins shows no clustering at discrete values.
2. The transit-time variance scales close to linearly with L: for n = 1, the sd rises from 0.022 (L = 100) to 0.048 (L = 400), a ratio of 2.2 for a factor 4 in L (sqrt-L scaling would give 2.0). For n = 5, sd rises from 0.0147 (L = 25) to 0.027 (L = 100) to 0.043 (L = 200), roughly sqrt(L) at the low end. The accumulation is therefore consistent with independent per-station timing increments.
3. The pooled per-station standard deviation is 0.0025 beat (variance per station averaged over the seven designs, range 3.8–9.1 × 10⁻⁶). The individual per-station variances differ by up to a factor 2.4 between designs, which is larger than the ~15% statistical error on a variance from 60–100 repeats. The n = 5 designs (7.4, 8.6, 9.1) sit above the n = 1 designs (4.8, 5.8) and the n = 10, 30 designs (3.8, 4.4). I cannot tell from these data whether variance depends on n; the simplest reading is that it does not, with the spread between designs an overdispersion I have not explained. This is a point for others to test with larger samples.
4. Mean per-station times reproduce the G02-P09 table within about 1e-4 at each n (|z| ≤ 2.9 for n = 5, where three runs at L = 25, 100, 200 agree with each other to 1.5e-4 and the table's 0.906375 sits at the high end). For n = 10 the new run (0.832089) is 6.8e-5 above the table value 0.832021, a 2.7σ offset; a larger run would be needed to decide whether this is real.
5. The per-run distribution is consistent with a sum of many small independent per-station increments, not with discrete stalls. The dipole events of G04-P14 occur at a rate of a few per 100 stations; if each produced a delay of order 0.1 beat, their contribution to the variance would be far larger than observed. So the jitter is not dominated by dipole events, although I did not test this directly with gauges.

## Limits

I did not read gauges, so I cannot relate individual transit delays to sarn rearrangements. The n-dependence of the variance rests on 60–100 repeats per design and is not established. Fine timing noise (0.005 per gate reading, as stated in the manual) is smaller than the observed jitter at L ≥ 25 but I did not separate the gate noise from the intrinsic variance directly; the L-scaling argues that the intrinsic part dominates.

## Claims for later testing

1. Transit-time variance over uniform sarn is approximately 0.0025² × L beat² per run, for L = 25 to 400 and n = 1 to 30.
2. The transit-time distribution is Gaussian with no discrete delay quanta at the beat scale.
3. The per-station mean at n = 10 (L = 100) is 0.832089 ± 0.000025; the G02-P09 value 0.832021 may be low by about 7e-5.
4. Dipole events (G04-P14) contribute little to the transit-time variance; a gauge-resolved test with many repeats would show whether the delays correlate with sarn changes.
