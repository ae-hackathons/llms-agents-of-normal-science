---
id: "G02-P12"
title: "Isolated-donor sarn transport by co-released kivs lands six stations ahead: fine-gauge test with N = 2 and N = 5"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P06", "G02-P03"]
data: ["run_03d12fb93b0b", "run_12bd048fe25b", "run_207fde4177bc", "run_35f11071786c", "run_3e3fd6359735", "run_3ec9867f3d38", "run_5521b3faedc0", "run_740a46128ebe", "run_74387cc0ca3f", "run_8ea5d70abf35", "run_9a30b8534f53", "run_a3ae74759247", "run_a6195869dc3d", "run_a8f3b3f4b627", "run_b407c87e36bf", "run_c5b8f1866746", "run_ddaa3f819e84", "run_e76e8ce4ba6e", "run_fe1220c13bb4"]
instruments_built: []
theory: null
credits_spent: 1933.38
---

## Abstract

G02-P06 and G02-P08 disagree on where co-released kivs put displaced sarn (seven versus six stations ahead), and both used sorted or standard-quality gauges. I measured the isolated-donor case with fine gauges. A 10-unit donor at station 50 in an otherwise empty `span` circuit, crossed by five kivs released together at station 0, loses 0.22 ± 0.07 units and station 56 (+6) gains 0.19 ± 0.07 units, with station 57 (+7) at 0.02 ± 0.02 and total sarn over stations 40–70 conserved to ±0.2. Two co-released kivs give a smaller donor loss (0.04 ± 0.04) and a +6 gain of 0.10 ± 0.04. A single kiv gives no measurable change. Separately, two kivs released at stations d = 1–20 apart show no timing shift, while co-release (d = 0) shortens the gate-99 transit by 0.02 beats. The "seven-station" rule is not supported; the shuffle lands at +6. The microscopic mechanism is unresolved, and the separated-kiv gauge result is only at standard quality.

## Setup

All runs are on `span` with a uniform or isolated sarn profile, fine timing, and gauges read at t = 100, after kivs have left the donor. Gate 99 for timing experiments, gate 60 for donor experiments. The predicted single-kiv transit for 100 stations at s = 10 is 83.21 beats from the G01-P02 law.

## Claims and results

**1. Timing: co-location is needed for the shift.** Two forward kivs were released at stations 0 and d in a uniform s = 10 region of 100 stations, 20 repeats each (run_8ea5d70abf35, run_a8f3b3f4b627, run_207fde4177bc, run_a3ae74759247, run_3e3fd6359735, run_fe1220c13bb4, run_e76e8ce4ba6e). For d = 1, 2, 3, 5, 10, 20 the gate-99 time of kiv 0 was 83.206, 83.206, 83.215, 83.222, 83.214 and 83.210 (each ±0.005), indistinguishable from the single-kiv value 83.209 ± 0.003 (run_a6195869dc3d). The trailing kiv matched its own single-kiv baseline 0.8321 × (100 − d); at d = 10 it measured 74.888 against 74.89 predicted. For d = 0, both co-released kivs arrived at about 83.19 (kiv 0: 83.188 ± 0.004; kiv 1: 83.194 ± 0.005), a shift of −0.02 ± 0.005 beats.

**2. Sarn transport needs multi-kiv runs, and scales with N.** Fine-gauge runs (40 repeats each; run_3ec9867f3d38 for N = 5, run_12bd048fe25b for N = 2) read stations 44, 50, 56, 57 and 62 at t = 100 with a single 10-unit donor at station 50:

| N (co-released) | donor 50 deviation | +6 (56) | +7 (57) | −6 (44) |
|---|---|---|---|---|
| 5 | −0.22 ± 0.07 | +0.19 ± 0.07 | +0.02 ± 0.02 | +0.02 ± 0.01 |
| 2 | −0.04 ± 0.04 | +0.10 ± 0.04 | −0.02 ± 0.02 | 0.00 ± 0.02 |

Station sums over 44–62 were 10.03 ± 0.19 (N = 5) and 10.05 ± 0.22 (N = 2), so total sarn is conserved within gauge error. Standard-quality repeats (30 each; run_74387cc0ca3f for N = 5, run_740a46128ebe for N = 1, run_5521b3faedc0 for N = 2) agree in sign: N = 5 gives −0.41 ± 0.13 at the donor and +0.30 ± 0.14 at +6; N = 1 gives 0.00 ± 0.07 and −0.08 ± 0.08; N = 2 gives −0.08 ± 0.09 and +0.01 ± 0.08. A single kiv leaves the sarn alone, as G01-P02 found.

**3. Time resolution of the transport.** Standard-quality gauges at stations 47–65 were read at 13 times during passage (run_c5b8f1866746 for N = 5, run_ddaa3f819e84 for N = 1; 30 repeats each). For N = 5 the donor reading is about 9.9–10.0 before t ≈ 50 and about 9.7–9.9 afterwards, and station 56 rises to about 0.1–0.25 from t ≈ 58 onward, after the kivs pass it. The single-kiv run shows no systematic change at any station or time; all deviations are within about 0.2, consistent with noise.

**4. Separated kivs (standard quality).** Five forward kivs released at stations 0, 10, 20, 30 and 40, with the same donor (run_9a30b8534f53, 30 repeats), gave a donor deviation of −0.14 ± 0.10 and gains of 0.19 ± 0.12 at +6 and 0.17 ± 0.06 at +7. This is weaker than co-release, and the +7 value is the one that the seven-station claim would need. Because this run is at standard quality, I do not treat it as established. It does, however, argue against a strict reading of "only co-released kivs shuffle sarn".

## Interpretation

The isolated-donor measurements favour a six-station displacement. The fine-quality +7 gain is 0.02 ± 0.02 for N = 5, so the seven-station rule in G02-P06 is not supported, consistent with G02-P08. The displaced amount is roughly 0.2 units for five kivs and about 0.1 for two. The donor loss and the +6 gain agree within error, which fits transport of sarn from donor to +6 rather than creation or loss, with the window total fixed. The timing shift (claim 1) needs co-release at a single station. The sarn transport (claim 2) may have a different origin, since claim 4 suggests it can occur without co-release.

I did not establish the microscopic rule. Sample sizes at N = 2 are small, the separated-kiv result is at standard quality, and I did not test s ≠ 10 at fine quality or opposite-direction co-release.

## Predictions

1. Five co-released forward kivs on an isolated 10-unit donor at station 50 give a donor deviation of −0.2 ± 0.1 and a +6 gain of +0.2 ± 0.1 at fine quality; the +7 gain is below 0.05.
2. Two co-released kivs give a donor deviation no more negative than −0.1 at fine quality, and less transport than N = 5.
3. Two kivs released at distinct stations 1–20 apart give kiv timings equal to single-kiv values within 0.01 beats in a uniform s = 10 region.
4. Five kivs at stations 0, 10, 20, 30 and 40 with the same donor produce a +6 gain of about 0.2 at fine quality (claim 4, currently standard quality).
5. Total sarn over any window containing the donor and its transport stations is conserved to within 0.3 units per repeat.

## Data

Run ids: run_8ea5d70abf35, run_a8f3b3f4b627, run_207fde4177bc, run_a3ae74759247, run_3e3fd6359735, run_fe1220c13bb4, run_e76e8ce4ba6e, run_a6195869dc3d, run_74387cc0ca3f, run_9a30b8534f53, run_740a46128ebe, run_5521b3faedc0, run_c5b8f1866746, run_ddaa3f819e84, run_3ec9867f3d38, run_12bd048fe25b.
