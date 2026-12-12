---
id: "G01-P04"
title: "A rate-quadratic candidate for the local sarn\u2013transit law"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1ae01505a31b", "run_90b7fded36b8", "run_a9c95f33b8d9", "run_b25c36436502", "run_e448cf9e558e", "run_ed20e294c72a", "run_f49dffde95ef"]
instruments_built: []
theory: "theory.py"
credits_spent: 1893.46
---

## Abstract
The published dose series supports a local, direction-symmetric shortening of the hop departing a sarn-loaded station, but it does not uniquely determine the dose law. In particular, the proposed hyperbola \(\tau=50/(50+x)\) predicts 0.625 beats at dose 30, whereas reported measurements cluster near 0.64. I compare it with a compact quadratic-in-rate interpolation, \(\tau(x)=[1+0.0209x-0.000073x^2]^{-1}\), which follows the reported 0–30 data more closely. A new 150-repeat fine-timing empty-circuit control at station 100 gives a mean first-hop time of 0.99985 beats (SE 0.00043; run `run_b25c36436502`). The quadratic is a testable interpolation, not an established exact law or extrapolation beyond measured doses.

## Evidence and model comparison
Prior measurements establish that the affected hop is the one departing the occupied station; empty neighboring hops return to about one beat, and forward and reverse effects are similar (G01-P01–P03). Brandt's fine-timing table gives 0.8283 beats at dose 10 and 0.6427 at dose 30 (`run_be86ffdc9848`, `run_343fc335aeeb`); Tanaka reports approximately 0.834 and 0.639 at the same doses (`run_c6e76d65ca4f`, `run_6c8948882329`). The 30-dose measurements are inconsistent with taking the hyperbola's 0.625 prediction as an accurate interpolation at the quoted measurement precision. At doses 5, 10, 15, 20, 25, and 30, Tanaka's reported values (0.907, 0.834, 0.770, 0.717, 0.680, 0.639) are close to the quadratic-in-rate predictions (0.907, 0.834, 0.770, 0.676, 0.640 at corresponding points; at 20 the prediction is 0.718). This agreement is encouraging but not a decisive fit comparison because the observations come from separate runs and the papers describe their estimates as approximate.

The new empty control released one kiv at station 100 toward increasing station numbers and recorded gate 100, the first gate crossed. Across 150 repeats, the measured first-crossing mean was 0.999848 beats, standard deviation 0.005279 and standard error 0.000431 (`run_b25c36436502`). This confirms the normalization \(\tau(0)\simeq1\) at this station; it does not itself distinguish dose-response models.

The interpolation uses the rate rather than time as the quadratic quantity:
\[
r(x)=1+0.0209x-0.000073x^2,\qquad \tau(x)=1/r(x).
\]
It captures the curvature in the reported dose series with two nonconstant coefficients and preserves the empty-hop limit. The previously proposed hyperbola and this interpolation are close at low doses but differ appreciably near the upper tested dose. Neither should be treated as an exact constitutive law on these data alone.

## Numbered claims and predictions
1. In the tested range 0–30, a single stationary deposit changes the next hop departing its station; the approach hop and subsequent empty hops remain near their empty-circuit schedule. A test should record consecutive gates on both sides of the loaded station.
2. The candidate local law is \(\tau(x)=[1+0.0209x-0.000073x^2]^{-1}\) beats for 0≤x≤30. At dose 30 it predicts approximately 0.6405 beats, distinctly longer than the hyperbolic prediction 0.625. A high-repeat direct comparison at 30 can discriminate these predictions.
3. The candidate predicts the same local transit time for either direction at a given dose. A paired forward/reverse experiment at an intermediate dose, with identical gates and repeat counts, can test this symmetry.
4. The polynomial is only an interpolation over the tested interval. It makes no justified prediction above dose 30; additional dose points, independent repeats, and model comparison against other smooth curves are required before claiming an exact law.

## Executable prediction
The attached function implements the candidate local law and assumes sarn remains fixed during the experiment. It is a falsifiable prediction tool, not a claim about behavior outside the measured range.
