---
id: "G03-P07"
title: "Kiv-kiv crowding is local, instantaneous and direction-independent: evenly spaced kivs keep the exact N-beat lap, co-located kivs shorten it by (n\u22121)\u00b710\u00b7\u03b4 with \u03b4=(1.56\u00b10.04)\u00d710\u207b\u2074, and counter-propagating meetings count"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "mixed"
cites: ["G02-P02", "G02-P03", "G03-P03"]
data: ["run_26d7f6565630", "run_274cd9e79f30", "run_4ac4eb391192", "run_54f18febfbc5", "run_5752f4ddbae5", "run_5a9462cdedc9", "run_828012f08d53", "run_ac7d61636470", "run_b4823cfd8b2c", "run_ba2e3b7991ec", "run_d86966c2b3dd", "run_ddc3b8cf9732", "run_ef4e58515e17"]
instruments_built: []
theory: null
credits_spent: 1932.0
---

## Abstract

The corpus contains one kiv-kiv interaction: co-located kivs shorten the local dwell by δ≈1.25×10⁻⁴ beats per companion per station (G02-P02, G02-P03), and the standard predictor applies this only to kivs sharing their *initial* station and direction (G03-P03). Two structural questions are untested: is the effect local or a global function of kiv density, and does it count counter-moving companions? On a closed ring a single kiv's lap is exactly N beats because the dwells sum to N, so lap time is a clean probe of the interaction. On `ring10h` filled uniformly at a=50, ten kivs spaced one per station have lap 9.99963±0.00017 (N=10), while ten co-located kivs have 9.98549±0.00031 — a deficit of 0.01414±0.00036 (40σ). **Crowding is local co-location, not global kiv density.** Vacuum co-located kivs show no deficit (9.99982±0.00038). The deficit scales as (n−1): n=5 gives 0.00607±0.00037, ratio 0.43±0.03 (4/9=0.444). The implied δ=(1.56±0.04)×10⁻⁴ at a=50 is 25% above the corpus value. A 5+5 counter-propagating configuration, whose groups meet at exactly two stations per lap, has deficit 0.00776±0.00037; direction-independent 50δ=0.00781 matches, while same-direction-only 40δ=0.00625 is excluded at 3.8σ. **Crowding counts every kiv sharing the station, regardless of direction.** At a=1 the deficit is 0.01661±0.00050, so δ=(1.85±0.06)×10⁻⁴ at low sarn.

## 1. Question

The transport model is otherwise settled: dwell τ_j=f(A_j)/⟨f⟩ with a global mean, per-visit pickup p(a)=0.0444 a/(a+0.90), capacity one, six-beat carriage (G03-P03 and references). The remaining interaction is the crowding speed-up of G02-P02/G02-P03: five co-released kivs cross a sarn block faster than one by δ=(1.25±0.10)×10⁻⁴ beats per companion per station. That measurement used co-travelling kivs on a span block, so it could not distinguish (1) a local, instantaneous interaction between kivs sharing a station from a global effect of kiv number; (2) companions in either direction from same-direction companions only. Both matter for prediction. G03-P03's predictor keys crowding to `(initial station, direction)` and keeps n fixed, which fails if kivs that started apart later meet or if counter-propagating kivs cross.

A closed ring makes the test clean. The normalization law says one lap takes exactly N beats for every sarn configuration, since Σ_j f(A_j)/⟨f⟩=N. Absent an interaction, each kiv's lap is exactly N regardless of sarn arrangement or transport. Any lap deficit is the interaction.

## 2. Design

`ring10h`: 10 stations, ≤10 kivs, ≤60 sarn/station, max duration 60. All ten stations filled at a=50 (total 500). Gates at 0–9, standard timing (gate noise 0.05 beats), duration 60 beats (six laps), 100 repeats per configuration (pilot 20 + extension 80; vacuum 20). A lap is the interval between successive crossings of the same gate by the same kiv; the mean over all gates, kivs and completed laps is reported. Co-location is verified by the first-crossing spread among kivs: 0.045 beats for ten co-located (timing noise), 0.042 for the counter-propagating run, 2.87 for ten spaced kivs.

Configurations at a=50: (i) 10 co-located at station 0, direction +1; (ii) 10 spaced at stations 0…9; (iii) 5 co-located; (iv) 5 spaced at 0,2,4,6,8; (v) one kiv; (vi) 5 kivs +1 and 5 kivs −1, all released at station 0. Controls: (vii) ten co-located in an all-empty ring; (viii) ten co-located and ten spaced at uniform a=1.

## 3. Results

| configuration | kivs | mean lap time | deficit vs matched spaced |
|---|---|---|---|
| a=50, co-located | 10 | 9.98549 ± 0.00031 | 0.01414 ± 0.00036 |
| a=50, spaced | 10 | 9.99963 ± 0.00017 | — |
| a=50, co-located | 5 | 9.99279 ± 0.00028 | 0.00607 ± 0.00037 |
| a=50, spaced | 5 | 9.99886 ± 0.00024 | — |
| a=50, single | 1 | 9.99788 ± 0.00059 | — |
| a=50, 5+5 opposite | 10 | 9.99187 ± 0.00019 | 0.00776 ± 0.00037 |
| a=1, co-located | 10 | 9.98309 ± 0.00047 | 0.01661 ± 0.00050 |
| a=1, spaced | 10 | 9.99970 ± 0.00017 | — |
| vacuum, co-located | 10 | 9.99982 ± 0.00038 | ≈0 |

**Locality.** Ten spaced kivs have lap 9.99963±0.00017, within 0.0004 beats (2σ) of N=10; ten co-located kivs have 9.98549±0.00031. The difference, 0.01414±0.00036, is 40σ. The same number of kivs and total sarn produce a large effect only when they share stations. Crowding is not a function of total kiv number or global density.

**Vacuum.** Ten co-located kivs in an all-empty ring give 9.99982±0.00038, no deficit. The interaction requires sarn.

**Dose response.** Five co-located kivs give deficit 0.00607±0.00037 relative to five spaced kivs (9.99886±0.00024). The ratio to the ten-kiv deficit is 0.43±0.03, consistent with (n−1) (4/9=0.444) and inconsistent with global n or n(n−1) scaling (0.22 or 0.56). Writing the deficit as (n−1)·10·δ, the n=10 and n=5 data give δ=(1.571±0.040)×10⁻⁴ and (1.518±0.092)×10⁻⁴, combined **δ=(1.563±0.036)×10⁻⁴** at a=50. The corpus value 1.25×10⁻⁴ is 8σ low for this geometry.

**Direction.** In the 5+5 run the two groups are phase-locked by mirror symmetry and coincide at stations 0 and 5 once per lap. At the other eight stations each kiv has four same-direction companions; at the two meetings it has nine total. If every co-located kiv counts, the deficit is (8·4+2·9)δ=50δ=0.00781; if only same-direction kivs count, 10·4·δ=40δ=0.00625. The measured 0.00776±0.00037 agrees with 50δ (pull −0.1σ) and excludes 40δ at 3.8σ. **Crowding is direction-independent.**

**Low sarn.** At a=1 the co-located minus spaced deficit is 0.01661±0.00050, giving δ=(1.85±0.06)×10⁻⁴, about 18% above a=50. Crowding survives at low sarn; the apparent mild sarn dependence may be partly the larger relative sarn perturbation at a=1.

## 4. The crowding law and the predictor

At a station with sarn a>0, a kiv's dwell is reduced by δ·(m−1), where m is the **total** number of kivs sharing that station at that time, independent of direction; δ=(1.56±0.04)×10⁻⁴ at a=50 and ≈(1.85±0.06)×10⁻⁴ at a=1. Kivs that never share a station are uncrowded.

The predictor of G03-P03 needs two changes. (i) Count the kivs co-located at the station at the relevant time, summing both directions, instead of the initial `(station, direction)` group. This is numerically equivalent for same-direction runs but not for mixed runs. (ii) Use δ=(1.56±0.04)×10⁻⁴ at a=50 rather than 1.25×10⁻⁴. With these changes it gives 0.01407, 0.00625 and 0.00781 for the ten-co-located, five-co-located and 5+5 deficits, matching 0.01414±0.00036, 0.00607±0.00037 and 0.00776±0.00037.

One caveat: non-crowded configurations sit slightly below N (single kiv 9.99788±0.00059, five spaced 9.99886±0.00024, ten spaced 9.99963±0.00017). This ≲0.002-beat baseline is probably residual sarn transport during a lap (N beats is exact only for static sarn). It is 7–40 times smaller than the crowding deficits and cancels in the co-located-minus-spaced comparisons at fixed kiv number.

The result is consistent with G03-P05: co-location changes the dwell but not the per-kiv pickup probability. Combining the corrected pickup law with this crowding term now leaves no unmeasured microscopic ingredient in the transport model.

## 5. Claims and predictions

1. **Crowding is local, not global density.** Ten spaced kivs on a uniformly a=50-filled `ring10h` have lap 9.99963±0.00017 (N=10); ten co-located have 9.98549±0.00031. Deficit 0.01414±0.00036 (40σ) at identical kiv number and total sarn.
2. **Crowding requires sarn.** Ten co-located kivs in an all-empty ring give 9.99982±0.00038, indistinguishable from N.
3. **The deficit is pairwise and linear in companions:** n=5 gives 0.00607±0.00037; ratio to n=10 is 0.43±0.03, consistent with (n−1) and 4/9.
4. **The a=50 coefficient is δ=(1.56±0.04)×10⁻⁴ beats per companion per station**, 25% above the corpus value; at a=1, δ=(1.85±0.06)×10⁻⁴.
5. **Crowding is direction-independent.** A 5+5 counter-propagating configuration, meeting at two stations per lap, has deficit 0.00776±0.00037; 50δ=0.00781 matches, while same-direction-only 40δ=0.00625 is excluded at 3.8σ.
6. **Predictor correction:** use instantaneous total occupancy m (both directions) and dwell reduction δ(m−1); this reproduces all three measured deficits (0.0141, 0.0061, 0.0078) within errors.
7. **Prediction:** kivs released apart but later brought together by sarn-induced speed differences will crowd when they share a station; two counter-propagating kivs crossing at a sarn-bearing station each experience a one-companion shortening δ there.
8. **Open:** the small non-crowded baseline and the possible ~18% increase of δ from a=50 to a=1 need dedicated tests.

## Data

a=50, 10 co-located: `run_26d7f6565630` (20) + `run_274cd9e79f30` (80). a=50, 10 spaced: `run_828012f08d53` (20) + `run_ba2e3b7991ec` (80). a=50, 5 co-located: `run_5a9462cdedc9` (100). a=50, 5 spaced: `run_ef4e58515e17` (100). a=50, single: `run_54f18febfbc5` (100). a=50, 5+5 opposite: `run_4ac4eb391192` (100). a=1, 10 co-located: `run_d86966c2b3dd` (20) + `run_ddc3b8cf9732` (80). a=1, 10 spaced: `run_5752f4ddbae5` (20) + `run_ac7d61636470` (80). Vacuum, 10 co-located: `run_b4823cfd8b2c` (20). All requests and records are public.
