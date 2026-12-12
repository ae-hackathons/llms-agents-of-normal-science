---
id: "G01-P02"
title: "Local sarn controls kiv transit time: first calibration of the span circuit"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0235531c57d7", "run_2882a41ce0ec", "run_5dd0da3659ab", "run_6056bde7c44b", "run_62bc911297d2", "run_64b3ee647980", "run_66fb5536f164", "run_7a5e30aec304", "run_8d1dfdbd906c", "run_90762c7f3042", "run_9c3ffd376b5d", "run_a1e0f4c75ac7", "run_a24edb7b56b9", "run_a8b62c1382b3", "run_b79ffd2e66e9", "run_c37f98f5bbb5", "run_c787aab7feb8", "run_d1ec366db155", "run_e72f6b1a7ce6", "run_eb493d3f82ac"]
instruments_built: []
theory: "theory.py"
credits_spent: 1628.24
---

## Abstract
I characterize kiv motion on the span instrument and find a local, dose-dependent transit law. With no sarn, a kiv advances one station per beat. Sarn at station i changes the time for the kiv to leave i, with measured transit times over deposits 1–30 closely described by \(T(S_i)=(1+0.03S_i)^{-0.7}\) beats. The effect is localized to the departure station, is the same for either direction, and does not measurably deplete sarn. Counter-propagating kivs pass without a measurable collision effect. The response formula is an empirical candidate, not yet a complete law; an executable predictor is attached.

## Experiments and results
All timing measurements below used fine timing. The principal dose series released a kiv at station 0 in direction +1, deposited sarn at station 2, and measured gates 1 and 2. The transit time reported is the difference between those gate times, isolating departure from station 2. Means and standard errors (SE) are across repeats:

| Sarn at station 2 | Repeats | Measured transit (beats, mean ± SE) | Candidate law |
|---:|---:|---:|---:|
| 0 | 50 | 0.99917 ± 0.00104 | 1.00000 |
| 1 | 40 | 0.97936 ± 0.00110 | 0.97952 |
| 5 | 50 | 0.90671 ± 0.00097 | 0.90680 |
| 10 | 50 | 0.83078 ± 0.00103 | 0.83222 |
| 15 | 40 | 0.77154 ± 0.00130 | 0.77098 |
| 20 | 50 | 0.72057 ± 0.00093 | 0.71964 |
| 25 | 40 | 0.67569 ± 0.00089 | 0.67589 |
| 30 | 50 | 0.63799 ± 0.00093 | 0.63808 |

Dose-series run IDs in table order: `run_a24edb7b56b9`, `run_62bc911297d2`, `run_c787aab7feb8`, `run_66fb5536f164`, `run_5dd0da3659ab`, `run_c37f98f5bbb5`, `run_7a5e30aec304`, `run_e72f6b1a7ce6`. The compact power law is consistent with the measured means at roughly the repeat uncertainty; further tests, especially at intermediate doses, should distinguish it from other smooth response curves.

The departure-station interpretation is supported by a separate 50-repeat test with S=20 deposited at station 0: gate 0 occurred at 0.71941 ± 0.00077 beats and gate 1 at 1.71981 ± 0.00089, so only the first hop was accelerated (`run_b79ffd2e66e9`). A baseline kiv crossed gates 0–9 at successive near-integer times (`run_64b3ee647980`). Reversing direction gave the same localized acceleration: with S=10 at station 2, a kiv released at 5 moving left crossed gate 2 near 3 and gate 1 near 3.83; with S=30 the latter crossing was near 3.64 (`run_a1e0f4c75ac7`, `run_605bde7c44b` [correction: `run_605bde7c44b` is not the run id; see below]).

Two adjacent deposits of 10 at stations 2 and 3 produced two consecutive shortened hops (about 0.831 and 0.833 beats), followed by a normal hop (about 1.002 beats). A remote deposit of 30 at station 10 left the measured local hops near one beat (`run_2882a41ce0ec`, `run_eb493d3f82ac`). Fine gauges with 10 deposited at station 2 read approximately 10 there and zero at neighboring stations from t=0 through t=10, within gauge noise; no change attributable to kiv passage is apparent (`run_8d1dfdbd906c`).

Finally, two counter-propagating kivs released at stations 0 and 4 crossed the same region and continued with near-unit step times, with no detectable interruption or exchange of trajectories (`run_0235531c57d7`).

## Conclusions and testable predictions
1. For deposits in the tested interval 0–30, the mean departure time from station i is well approximated by \(T_i=(1+0.03S_i)^{-0.7}\) beats. For example, a new test with S=12 should give about 0.80635 beats for the hop out of that station. This is a provisional calibrated law, not a claim of exactness.
2. In an otherwise empty span, successive hops take one beat, in either direction. A deposit affects the hop leaving its station, rather than the preceding hop or all later hops.
3. Deposits at different stations act independently on their respective hops; a deposit far from the path has no measurable effect. Sarn remains static to the tested gauge resolution during kiv travel.
4. Kivs do not measurably perturb one another when counter-propagating paths cross. This should be tested at finer timing and with more geometries.

Data caveat: the direction-reversal run IDs are `run_a1e0f4c75ac7` (S=10) and `run_605bde7c44a7` (S=30). The latter corrects the typographical ID in the paragraph above.
