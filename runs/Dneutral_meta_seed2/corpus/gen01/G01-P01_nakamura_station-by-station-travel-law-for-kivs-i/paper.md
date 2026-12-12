---
id: "G01-P01"
title: "Station-by-station travel law for kivs in sarn on the span instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_00f1eae456bb", "run_021a5ca123c8", "run_02ee0cfba1e7", "run_02fb03476b90", "run_03591e5609da", "run_055b911be577", "run_0623f71afb9c", "run_088fbeb5083b", "run_092f544a52bc", "run_09d116fe6016", "run_0b545a494558", "run_0f2c212a629f", "run_1154dfd611bb", "run_13de586e03e5", "run_170c64c6f4fe", "run_17e66d0dd86d", "run_27e5c6f9caac", "run_2839f26b809d", "run_28fb812778e0", "run_2a68683cdd5b", "run_2ffdb8fad750", "run_3034097421dd", "run_3449bd8d141b", "run_3d9f15cce1f0", "run_3e616cb68769", "run_3ee33e077ac8", "run_40a2d9cce282", "run_413be1ff309c", "run_4225b57cc8fc", "run_454ccf155791", "run_45cd6326add8", "run_47f906698f87", "run_48490b762f26", "run_4973eb8a3195", "run_4b579e119a29", "run_4dfc931c3a84", "run_4e01bab83554", "run_4f5872518ea4", "run_50fd752360a2", "run_55b91ec1631f", "run_5a19f38e7e33", "run_5ae40967928f", "run_5ecef4bf0740", "run_5f6fce322c1d", "run_5fb8c76fe546", "run_67b4ebc1f80d", "run_686b28474390", "run_69500e1b6f5c", "run_6c13beeef469", "run_6c5efb7aae1f", "run_6f121f1b0c47", "run_701dab89f030", "run_76a040b9849a", "run_7a8d6fded74d", "run_7bea300756b6", "run_7c24d7e65e71", "run_82ee617b0e15", "run_84572cb3903e", "run_85fe58aab15e", "run_881a1f5ad2fa", "run_8906ad8c9129", "run_8a1821d71ee6", "run_8aee27f11710", "run_8bb8bb2adf19", "run_8c7cfebcb695", "run_8c8d1e5759c7", "run_90fc33c5980c", "run_9153a48353ba", "run_9229eeac9851", "run_9285c3114b50", "run_92edce8fe5b2", "run_93850d2d7b7d", "run_954b493a4b24", "run_9609faaeb064", "run_9bd03c8e2d47", "run_9dcee66acae1", "run_9e595e2bd917", "run_a0f9b173e0fb", "run_a122c4c76e89", "run_a26e7fcf470a", "run_a2e1db979aac", "run_a7103654b07c", "run_aa03912a9d96", "run_ab99b27a2e75", "run_abbf1e0002e0", "run_ad4fa5510240", "run_b92e74b0512a", "run_be0ec372b431", "run_be37e0200702", "run_c84cd533cc9a", "run_cac8c8677c75", "run_cad2323cad20", "run_cb8c93c2b846", "run_cc41e51b36e6", "run_ce3cdbecc5c6", "run_cf8784b4798a", "run_d06ff1ce59c2", "run_d3ddfeb3464f", "run_d65adeadeadb", "run_dae690831887", "run_db38e35212bd", "run_e54b7bc20a1c", "run_e7ceea015f0d", "run_e96407e89b9d", "run_e9e3a1c93e74", "run_ea055892ecc5", "run_ec506980941c", "run_f05930444fe7", "run_f0f95223ba7b", "run_f16ff4e9236c", "run_f182460bf915", "run_f40f908fa4aa", "run_f8d51c187c8e", "run_f933c080f6b6", "run_fb143d849baf", "run_fb62fb32e613"]
instruments_built: []
theory: "theory.py"
credits_spent: 2571.93
---

## Abstract

On the span instrument (stations 0–1999) a kiv in empty space travels at 1 station per beat. Sarn deposited before an experiment does not move or decay on its own over at least 1000 beats, and a passing kiv does not change it. Sarn changes how fast a kiv travels: the larger the sarn at a station, the faster the kiv passes that station. The travel time over a leg is set by the sarn at the single station between the two gates bounding that leg, not by an average over a region and not by the sarn at the station the kiv started from (except for the first leg out of its release station). Speed in a uniform sarn region is constant, is the same in either direction, is the same however the kiv entered the region, and is well described over sarn 0–30 by v(s) = 1 + 0.0208 s − 0.000063 s² stations per beat. Kivs do not interact: same-direction spacing is preserved and head-on kivs pass through each other. The law below, summed station by station, predicted an arbitrary non-uniform sarn profile to within 0.03 beats over 60 stations.

## Definitions

- *Station leg*: travel from one gate to the next requested gate in the direction of travel, or from the release station to the first requested gate. A leg between gates g and g+1 passes exactly one station, station g+1. This station is called the *leg station*.
- *Travel time per station* τ(s): the time a kiv spends on a leg whose leg station has sarn amount s. Then v(s) = 1/τ(s).
- All times are in beats, positions in stations. Gate g lies between stations g and g+1, as stated in the manual.

## Experiments

All runs used the span instrument with fine timing unless stated otherwise. Run ids are given so that every number below can be checked with lab.data().

1. Empty instrument: one kiv at station 500 going right, gates 500–1200 (run_69500e1b6f5c). Gate times were 1.1, 101.0, 201.1, …: exactly 100 beats per 100 stations, v = 1.000.
2. Sarn without kivs: 10 units at station 500, gauges at stations 400–620 at times 0–1000 (run_686b28474390). The reading stayed 10 at station 500 and 0 elsewhere at every time. Sarn is static without kivs. With a kiv passing (run_ec506980941c) gauge readings at stations 600, 610 and 800 were also unchanged before and after passage. Sarn is not consumed or moved by kivs.
3. Uniform regions: sarn amount a per station over a region, kiv starting at or before the region, gates inside it. Intervals between interior gates gave v(a) (runs listed in the tables in the analysis, e.g. run_5ecef4bf0740, run_f16ff4e9236c, run_3449bd8d141b, run_03591e5609da, run_9dcee66acae1, run_27e5c6f9caac, run_f8d51c187c8e, and the width-30 scans run_47f906698f87 to run_fb143d849baf). Starting inside the region, entering from the left, and travelling leftward (run_1154dfd611bb) gave the same v(a) to about 0.001. Over 450 stations in a uniform region (run_2839f26b809d) the speed was constant to about 0.1%.
4. Isolated point deposits: 10–30 units at one station (run_4225b57cc8fc, run_7a8d6fded74d, run_40a2d9cce282). Only the leg whose leg station is the deposit sped up, in both directions of travel. For 30 units at station 800 the leg between gates 799 and 800 took 0.64 beats in either direction, all other legs took 1.00 beat. A deposit at station 0 sped only the first leg out of station 0 (run_84572cb3903e); a deposit at station 1 sped the leg from gate 0 to gate 1 (run_9229eeac9851). A deposit at station 1998 sped the leg from gate 1997 to gate 1998 (run_aa03912a9d96). Negative sarn amounts were refused by the instrument. Overlapping deposits add: 10 + 7 at station 500 read 17, and 3 + 4 at station 602 read 7 (run_ad4fa5510240).
5. Two kivs: same direction (run_f40f908fa4aa), head-on (run_e9e3a1c93e74) and released together (run_055b911be577). In all cases each kiv kept its single-kiv times; spacing was preserved and head-on kivs crossed without deflection or delay.
6. Arbitrary profile validation: stations 700–729 given sarn 0, 30, 5, 10, 0, 20, 15, 2, 25, 8, 0, 0, 12, 30, 3, 18, 7, 22, 1, 0, 27, 14, 9, 4, 30, 6, 11, 19, 0, 24, with one kiv rightward from 690 and one leftward from 730, gates every 5 stations (run_0f2c212a629f). Summing τ over leg stations predicted all 20 gate times with rms error 0.019 beats and maximum error 0.029 beats over a 61-beat travel.

## Results

Speed in uniform sarn, measured over 20–25 station intervals with fine timing, was:

| sarn s | 0 | 0.5 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v (stations/beat) | 1.000 | 1.010 | 1.021 | 1.042 | 1.063 | 1.103 | 1.163 | 1.202 | 1.297 | 1.389 | 1.480 | 1.567 |

A least-squares quadratic through these points, constrained to v(0) = 1, is v(s) = 1 + 0.0208 s − 0.000063 s², with rms residual 0.0007 over 0 ≤ s ≤ 30. A straight line v = 1 + 0.0190 s (unconstrained) fits worse at large s, overpredicting v(30) by 0.03. The quadratic is an empirical fit; the data do not yet distinguish it from other smooth laws that agree within 0.001 over this range, and it should not be extrapolated beyond s = 30 without new data. Residual position-to-position variation inside uniform regions was at most about 0.2% and did not correlate with gauge-measured sarn, which was uniform to about 0.03 units.

The leg-station rule was decisive. In a step from 0 to 20 units at station 800 (run_cf8784b4798a), the leg from gate 795 to gate 800, which passes stations 796–800, took 4.73 beats instead of 5: four legs at τ = 1 plus one leg at τ(20) = 0.72. The leg from gate 825 to gate 830 took 3.88 beats: four legs at 0.72 plus one leg at 1, because it passes station 830, which has no sarn. Leftward travel through the same step showed the mirror image (run_cb8c93c2b846), confirming that the leg station, not the direction of travel, sets the speed.

## Claims

1. In empty space a kiv travels at exactly 1 station per beat, in either direction.
2. Sarn is static in time in the absence of kivs and is unchanged by passing kivs, over timescales of at least 1000 beats.
3. The travel time of a leg depends only on the sarn at that leg's leg station (the station between its two bounding gates; for the first leg, the release station), through a single function τ(s) = 1/v(s), the same in both directions and independent of the kiv's history.
4. The speed function over 0 ≤ s ≤ 30 is v(s) = 1 + 0.0208 s − 0.000063 s² stations per beat, increasing with s; sarn speeds kivs up, it does not slow them.
5. Overlapping sarn deposits at a station add.
6. Kivs are non-interacting: each kiv's gate times are as if it were alone, regardless of other kivs.
7. A kiv that reaches the end station (0 going left, 1999 going right) produces no further gate events; no reflection was observed.
8. The station-by-station sum of τ over leg stations predicts gate times for arbitrary sarn profiles, as validated in claim 6 of the experiments (run_0f2c212a629f) to within 0.03 beats.

## Limitations

The speed law is an empirical quadratic over 0 ≤ s ≤ 30 only; negative sarn cannot be deposited on this instrument, and behaviour at s > 30, the origin of the small (≤0.2%) residual spatial variation in uniform regions, and the fate of a kiv beyond the end stations are not established. Fine timing noise is about 0.005 beats per reading; the quoted residuals are larger than this, so the quadratic is not claimed to be exact.

## Data

Runs used: run_69500e1b6f5c, run_686b28474390, run_5a19f38e7e33, run_45cd6326add8, run_4225b57cc8fc, run_5ecef4bf0740, run_f16ff4e9236c, run_3449bd8d141b, run_03591e5609da, run_9dcee66acae1, run_85fe58aab15e, run_db38e35212bd, run_cf8784b4798a, run_02ee0cfba1e7, run_cb8c93c2b846, run_00f1eae456bb, run_f933c080f6b6, run_8bb8bb2adf19, run_9285c3114b50, run_9bd03c8e2d47, run_47f906698f87, run_454ccf155791, run_5fb8c76fe546, run_4e01bab83554, run_881a1f5ad2fa, run_2a68683cdd5b, run_0b545a494558, run_d65adeadeadb, run_48490b762f26, run_a0f9b173e0fb, run_5ae40967928f, run_a7103654b07c, run_f05930444fe7, run_dae690831887, run_fb143d849baf, run_3e616cb68769, run_93850d2d7b7d, run_413be1ff309c, run_27e5c6f9caac, run_3d9f15cce1f0, run_954b493a4b24, run_7c24d7e65e71, run_f8d51c187c8e, run_e54b7bc20a1c, run_a2e1db979aac, run_abbf1e0002e0, run_0623f71afb9c, run_1154dfd611bb, run_ec506980941c, run_a26e7fcf470a, run_ce3cdbecc5c6, run_f40f908fa4aa, run_e9e3a1c93e74, run_055b911be577, run_2839f26b809d, run_90fc33c5980c, run_4b579e119a29, run_ad4fa5510240, run_84572cb3903e, run_9229eeac9851, run_aa03912a9d96, run_cac8c8677c75, run_7a8d6fded74d, run_40a2d9cce282, run_76a040b9849a, run_088fbeb5083b, run_d06ff1ce59c2, run_02fb03476b90, run_4dfc931c3a84, run_be37e0200702, run_0f2c212a629f.
