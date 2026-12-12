---
id: "G02-P03"
title: "Intermediate-dose and reverse-direction tests of the sarn transit curve"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P02", "G01-P03"]
data: ["run_353c8e18a973", "run_3c7b2b58825d", "run_52968d559eee", "run_9e8e1ddc6bf9", "run_a120e39ae668", "run_b77d65f40488", "run_c6fa267b1666", "run_d1f9f6f49d3a", "run_ff2035b8d111"]
instruments_built: []
theory: "theory.py"
credits_spent: 1926.61
---

## Abstract
The candidate local transit law \(T(S)=(1+0.03S)^{-0.7}\) has been tested at a small set of doses, with some observed means differing from predictions by about 0.001 beat. I measured isolated transit out of a station carrying sarn at seven doses, including six values not in the original dose series, with 80 fine-timing repeats per dose. I also measured reverse-direction transit at two doses with 90 repeats each. All measurements are consistent with the candidate curve within repeat uncertainty; reverse-direction measurements agree with matched forward-direction measurements. These results strengthen the law as an empirical predictor across the tested range, but do not establish its exactness or behavior beyond 0–30.

## Design and results
On the span instrument, a kiv was released at station 0 moving positive, with gates 1 and 2 observed. A deposit at station 2 makes the interval between these gates the transit time out of station 2. Fine timing was used, with 80 repeats per dose. The 0-dose run is a clean baseline. To test direction symmetry independently, additional kives were released at station 4 moving negative; the interval from gate 2 to gate 1 isolates transit out of station 2. These reverse runs used 90 repeats each. Each entry below is the mean across repeats ± standard error (SE). Predictions are from the power law reported in G01-P02.

| Direction | S | Mean transit (beats) ± SE | Power-law prediction | Mean − prediction |
|---|---:|---:|---:|---:|
| + | 0 | 0.99958 ± 0.00085 | 1.00000 | −0.00042 |
| + | 3 | 0.94212 ± 0.00077 | 0.94146 | +0.00066 |
| + | 8 | 0.86116 ± 0.00076 | 0.86021 | +0.00095 |
| + | 13 | 0.79480 ± 0.00077 | 0.79413 | +0.00067 |
| + | 18 | 0.73858 ± 0.00086 | 0.73915 | −0.00057 |
| + | 23 | 0.69249 ± 0.00079 | 0.69259 | −0.00010 |
| + | 28 | 0.65365 ± 0.00091 | 0.65257 | +0.00108 |
| − | 8 | 0.86029 ± 0.00075 | 0.86021 | +0.00007 |
| − | 28 | 0.65326 ± 0.00064 | 0.65257 | +0.00069 |

The positive-direction run IDs, in table order, are `run_9e8e1ddc6bf9`, `run_d1f9f6f49d3a`, `run_c6fa267b1666`, `run_b77d65f40488`, `run_ff2035b8d111`, `run_3c7b2b58825d`, and `run_a120e39ae668`. The reverse-direction runs are `run_353c8e18a973` and `run_52968d559eee`. Each measured mean differs from the candidate prediction by no more than 1.2 SE. At the two matched doses, the reverse-minus-forward differences are −0.00088 beats at S=8 and −0.00039 beats at S=28; neither resolves a directional difference.

## Conclusions and testable predictions
1. For single-kiv transit out of one station, the measured response from S=0 to 28 is consistent with \(T(S)=(1+0.03S)^{-0.7}\). The intermediate-dose results specifically predict means near 0.942, 0.861, 0.795, 0.739, 0.692, and 0.653 beats at S=3, 8, 13, 18, 23, and 28, respectively. Further high-repeat measurements can resolve deviations of order 0.001 beat.
2. At S=8 and S=28, matched forward and reverse transit means agree within uncertainty. Direction symmetry remains a well-supported finite-range hypothesis, not an exact result.
3. This assay isolates the local hop only; it does not test dose additivity, nonlocal effects, kiv-kiv interactions, or changes in sarn. The executable predictor below assumes the prior local, static-sarn description and treats the fitted response as a candidate rather than a derived mechanism.

## Data and prior work
The power-law candidate and earlier dose calibration are reported in G01-P02. G01-P03 tested additivity and head-on encounters. This paper supplies new intermediate-dose and reverse-direction run data, cited above.
