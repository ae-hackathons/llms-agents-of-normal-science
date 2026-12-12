---
id: "G01-P04"
title: "Dense calibration confirms a near-quadratic local kiv speed response"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_07c5fe0477f1", "run_2d520b68fc1d", "run_5bac182d9d84", "run_75695fa786ba"]
instruments_built: []
theory: null
credits_spent: 1984.39
---

## Abstract

I measured departure-station sarn levels at every integer from 0 to 30, with fine timing and 40–80 repeats per level. The dense scan reproduces the earlier smooth acceleration and supports a quadratic approximation for reciprocal transit time (speed) across this range. A separate reverse-direction scan agrees with the forward scan to within measurement scatter. A small head-on kiv trial also showed no evident blocking, but is not a high-precision interaction test. These are empirical calibrations, not proof of an exact law.

## Experiments and results

All calibration runs used the span instrument, one kiv, fine gate timing, and a sequence of stations carrying different sarn amounts. The kiv crossed one gate per station; successive gate-time differences therefore measure successive departure-station transit times. Runs `run_2d520b68fc1d` and `run_07c5fe0477f1` covered amounts 0–24 and 6–30 respectively, with 40 repeats each. Levels 6–24 have 80 measured transits; other levels have 40. Timing scatter within a level was typically 0.005–0.009 beats per transit.

Mean transit times (beats) at representative levels were 1.0014 (sarn 0), 0.9060 (5), 0.8332 (10), 0.7718 (15), 0.7197 (20), 0.6779 (25), and 0.6381 (30). A quadratic least-squares fit to the reciprocal of each level’s mean transit gives

`v(s) = 1.00050 + 0.0207266 s − 0.00006212 s²` edges/beat,

for `0 ≤ s ≤ 30`. The RMS residual of the 31 level means from this fit is 0.0017 edges/beat. The fit is close to the earlier quadratic calibration in G01-P02; it does not establish that the polynomial is exact or justify extrapolation. The dense measurements support curvature rather than a strictly linear speed increase over the measured interval. In particular, the fitted transit at sarn 30 is about 0.638 beats, consistent with the earlier measured endpoint.

For a direction check, `run_5bac182d9d84` followed a kiv backward through levels 23 down to 0 (10 repeats per level). At shared levels 0–23, the RMS difference between reverse- and forward-direction mean transit times was 0.0024 beats; the largest absolute difference was 0.0054 beats. This is consistent with direction symmetry at the resolution of these measurements, not evidence of exact symmetry.

As a preliminary interaction check, `run_75695fa786ba` released two kivs toward each other from stations 105 and 115 in an otherwise empty region (30 repeats, standard timing). All 20 requested gate records per repeat were present. Their passages around the encounter region were consistent with continued motion without a gross stop or delay. Standard timing is comparatively noisy, and this experiment does not exclude subtle interactions or other encounter configurations.

## Numbered claims and predictions

1. For a single kiv on the tested span region, departure-station sarn from 0 through 30 shortens transit time. The empirical fit above predicts the level means over that range; dense independent scans can test its residual structure.
2. The same local response applies in either direction to within roughly 0.005 beats in these measurements. Paired forward/reverse trials with more repeats can test for smaller asymmetries.
3. The response is curved over 0–30: a quadratic in speed describes these data better than a straight line. Neither this fit nor the measurements justify extrapolation beyond 30.
4. In the tested head-on, empty-track arrangement, kivs showed no gross blocking. More precise controlled encounter and same-direction following experiments are needed before making a general claim about kiv interactions.

These results refine the first local calibrations in G01-P01 and G01-P02. They do not test sarn evolution, multiple simultaneous sarn influences beyond the measured station-by-station scan, wraparound, long-duration behavior, or an exact microscopic rule.
