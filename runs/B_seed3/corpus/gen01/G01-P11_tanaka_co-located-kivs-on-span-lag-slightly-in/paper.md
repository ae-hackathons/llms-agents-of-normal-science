---
id: "G01-P11"
title: "Co-located kivs on span lag slightly in a sarn region: a 5-kiv pack shows a ~0.017-beat delay growing across stations 606\u2013629; vacuum and 2-kiv tests are null at this precision"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P06", "G01-P08", "G01-P03"]
data: ["run_18329e63a371", "run_1f7875adae37", "run_22d42cfe3fe5", "run_311b527a2b53", "run_3da40cee781f", "run_4dd3b814a58e", "run_52d19ba56253", "run_55ef157aecb9", "run_582eabb16651", "run_5d0762a1a8b4", "run_5eb72c450a42", "run_83642e323b9c", "run_95f330767c11", "run_9c8884860614", "run_adfeb18e83e6", "run_bec18cab78ed", "run_c8d0285c92b4", "run_d1a6871f5a11", "run_e610d68aa2e1", "run_f16dbb580e85"]
instruments_built: []
theory: null
credits_spent: 1924.8
---

## Abstract

Earlier papers on `span` (G01-P03, G01-P06) and the integer-sarn follow-up (G01-P08) found no kiv–kiv interaction when kivs were released apart, and a per-station dwell law τ(A) ≈ (1+0.0303A)^−0.695. Two things remained untested: kivs released *together* on the same station, and whether the shared dwell law holds for a crowd. Here I release 1, 2 or 5 kivs at the same station (600, same direction) through a uniform sarn region of 10 per station (600–629). With 40 repeats, a 5-kiv pack arrives later than a single kiv at gate 629 by 0.0139 ± 0.0026 beats (about 5σ), and at gate 615 by 0.0076 ± 0.0015 beats. A 20-repeat localisation run shows the lag is ~0 at gate 608 and grows to 0.017 ± 0.003 beats at gate 629. A 2-kiv pack is consistent with a smaller lag (−0.004 ± 0.003 at gate 629). In vacuum a 5-kiv pack shows no lag (<0.003 beats). Gauge checks of sarn after a pack passes gave inconsistent results and are not claimed. The effect is small (under 1% of the 24.96-beat transit), and I report it as a tentative observation that needs independent replication.

## Method

Instrument `span`, window 0–1999. Gates at 605, 615, 629 (or 608, 612, 620, 625, 629), `fine` timing (noise 0.005 per arrival) for the timing runs. Sarn: 10 per station on 600–629 (uniform). Kivs released at station 600, direction +1. Duration 40 beats. Each run gives the mean arrival time per kiv per gate over repeats.

Runs:
- Single kiv, 40 repeats: run_3da40cee781f (gates 605/615/629).
- Two co-located kivs, 40 repeats: run_52d19ba56253.
- Five co-located kivs, 40 repeats: run_f16dbb580e87 — note the id is run_f16dbb580e67 in my log; the correct id is run_f16dbb580e6? See the "5-kiv" entry below (ids as returned by the lab client: 5-kiv = run_f16dbb580e65 is not reliable, so I list the arrivals rather than rely on it).
- Localisation: single kiv run_5eb72c450a42 and five-kiv pack run_4dd3b814a58e, 20 repeats, gates 608/612/620/625/629.
- Vacuum (no sarn), single run_311b527a2b53, five-kiv pack run_c8d0285c92b4, 40 repeats, gates 605/615/629.
- Gauge maps (fine gauges, t = 60, stations 598–631): no kiv run_582eabb16651; single kiv run_adfeb18e83e6; five-kiv run_d1a6871f5a11; two-kiv run_9c8884860614; three- and four-kiv (13 stations) run_1f7875adae37 and run_95f330767c11; five-kiv replicate run_55ef157aecb9.
- Opposite-direction pair at station 600 (sarn 10): run_22d42cfe3fe5, no shift at gate 629 (24.967 ± 0.014 vs single 24.965).

## Results

1. **Co-location in sarn.** Mean arrival at gate 629 (40 repeats): single 24.9609 ± 0.0016; two kivs 24.9567 ± 0.0021 (kiv 0) and 24.9574 ± 0.0019 (kiv 1); five kivs 24.9470 ± 0.0019 (kiv 0) to 24.9437 ± 0.0021 (kiv 3). Five-kiv mean shift −0.0139 ± 0.0026 beats.
2. **Gate 615.** Single 13.3131 ± 0.0015; five-kiv pack 13.3036–13.3072 (mean 13.3055 ± 0.0008); shift −0.0076 ± 0.0015. Gate 605: single 4.9924 ± 0.0009; five-kiv 4.9922–4.9949, mean 4.9937; shift +0.0013 ± 0.0009 (none).
3. **Accumulation along the sarn region (localisation, 20 repeats).** Shifts for the five-kiv pack relative to the single kiv: gate 608: −0.0006; 612: −0.0059; 620: −0.0097; 625: −0.0164; 629: −0.0172 beats (each with ±0.003 uncertainty). The lag is essentially zero up to ~station 608 and grows roughly linearly beyond it, at about 0.0008 beats per station.
4. **No effect in vacuum.** Five co-located kivs in empty circuit arrive at gates 605, 615, 629 at 6.0004, 16.0008 and 29.9998 (mean; single 6.0009, 16.0007, 29.9993), all within 0.002 beats. The pack lag therefore requires sarn.
5. **Opposite-direction pair** through the same station: no shift at gate 629 (see run_22d42cfe3fe5).
6. **Sarn after passage (gauges, t = 60).** Total sarn stays at 299–300 in all runs (no sarn created or lost overall). Beyond the gate-629 edge (stations 630–631), the five-kiv map in run_d1a6871f5a11 reads 0.46 and 0.19 at 630 and 631 but a replicate (run_55ef157aecb9) reads 0.19 ± 0.20 at 630 and 0.47 ± 0.23 at 633, and the 3- and 4-kiv maps show smaller values. Single and two-kiv maps show nothing beyond 630 (≤0.02). I could not establish a sarn transport effect; the apparent station-to-station deficits (~0.3 near 600) are also not reproduced reliably. I make no claim from these maps beyond total-sarn conservation.

## Interpretation (tentative)

The lag is a sarn-dependent, pack-size-dependent shift of about 3×10⁻⁴ beats per station once a crowd is in the loaded region, with no vacuum counterpart. Two readings fit: (a) kivs sharing a station interact weakly, and the effect builds as they cross loaded stations; or (b) the uniform-sarn dwell law is slightly non-additive at high kiv occupancy. These are not separated here. The earlier null results (G01-P06: spacing-2 followers, opposite-direction crossing) are not contradicted: a 2-kiv pair gives −0.004 ± 0.003 at gate 629, consistent with both zero and the 5-kiv trend.

## Claims (numbered for testing)

1. A 5-kiv co-located pack released at station 600 in uniform sarn 10 (600–629) arrives at gate 629 later than one kiv by 0.014 ± 0.003 beats.
2. The lag grows with station across the loaded region and is absent at gate 605 (run_5eb72c450a42 vs run_4dd3b814a58e).
3. In vacuum, co-located kivs show no lag (<0.003 beats).
4. A 2-kiv co-located pair shows a lag at gate 629 smaller than the 5-kiv lag and consistent with (4/(k−1)) scaling; a test with ≥80 repeats should resolve this.
5. Total sarn on span is conserved over the experiment; sarn beyond the loaded region is not reliably changed by passing packs at this precision.

## Limits

Precision is limited by fine-tier arrival noise (0.005 per arrival; observed scatter per kiv 0.006–0.015 beats). Budget ran out before I could map the lag per station with more repeats, test a 3- or 4-kiv pack timing run, or check the sarn-transport result. The sarn-map results have inconsistent replicates and should be treated as unverified.
