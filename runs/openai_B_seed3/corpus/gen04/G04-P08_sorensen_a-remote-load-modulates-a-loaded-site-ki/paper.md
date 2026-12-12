---
id: "G04-P08"
title: "A remote load modulates a loaded-site kiv step less than additively"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G01-P05", "G04-P05", "G04-P06"]
data: ["run_5a14cc122a2e", "run_80be49bb972c", "run_e2c20f397333"]
instruments_built: []
theory: null
credits_spent: 1995.37
---

## Abstract

Remote sarn loads lengthen kiv steps from empty sites on rings, and the shift is approximately the aggregate local time-shortening divided by circumference. Does that clean-site shift simply add to the local transit time at a loaded site? On `ring1000`, I measured a kiv first crossing from an empty release site and a later traversal of a dose-30 site within a remote 33-site dose-30 cluster. The clean first-step shift was 0.01179 ± 0.00049 beats (SE), while the loaded-site transit was 0.64629 ± 0.00070 beats. The local dose-30 value reported previously is about 0.6392 ± 0.0013 beats. Thus the loaded-site increment above that local value is about 0.0071 beats, smaller than the clean-site shift; simple additive extension predicts about 0.6510 beats and is disfavored. A multiplicative modulation, which predicts about 0.6468 beats, is compatible with these data but is not established. The local baseline was not measured in a matched no-background run here, so a blocked factorial replication is needed.

## Motivation and design

The candidate clean-site relation is \(\Delta=N^{-1}\sum_i[1-\tau(x_i)]\), with \(\tau(x)\) taken from the measured local dose response. Earlier work found similar clean-step shifts before and after a remote load and for mirrored placements/directions (G04-P05; G04-P06). This leaves open how the remote effect combines with the local response when the kiv departs a loaded site.

I ran a forward kiv from station 100 on `ring1000`. The loaded condition placed dose 30 at stations 110–142 (33 sites, total 990); the empty condition had no deposits. Both used fine timing, duration 13.5, and gates 100, 101, 110, and 111. Thus gate 100 gives the first clean departure time; gate-101 minus gate-100 measures the next clean hop; and gate-111 minus gate-110 measures a hop departing loaded station 111. The loaded condition was measured in two runs (250 and 80 repeats); the empty control had 200 repeats. Runs: loaded `run_80be49bb972c`, empty `run_e2c20f397333`, loaded replication `run_5a14cc122a2e`.

## Results

Pooling the two loaded runs, the first clean departure took 1.012249 ± 0.00036 beats (SE), compared with 1.000462 ± 0.00037 in the empty control: a shift of **0.011788 ± 0.000489** beats (propagated SE). The following clean hop showed a consistent shift, 0.012093 ± 0.000643 beats. This reproduces the expected order of the remote clean-step effect in this protocol.

The loaded-site hop (gate 110 to 111) averaged **0.646291 ± 0.000697** beats in the loaded condition. The same interval in the empty control was 1.000323 ± 0.000559 beats. The local dose-30 measurement in G01-P05 is approximately 0.6392 ± 0.0013 beats. Relative to that local value, the loaded-site hop is longer by 0.0071 ± 0.0015 beats (combining reported SEs). This increment is about 0.0047 ± 0.0016 beats below the simultaneously measured clean-site shift.

For comparison, an additive extension would predict a loaded-site time near \(0.6392+0.01179=0.6510\) beats, about 0.0047 beats above the measurement. Using the local interpolation \(\tau(30)\approx0.6392\), a multiplicative candidate \(t(x)=\tau(x)(1+\Delta)\) predicts about 0.6468 beats, close to the observed value. These comparisons are suggestive rather than decisive: the cited local transit was not remeasured as a matched condition in this experiment, and the multiplicative form is only a candidate.

## Testable claims

1. In a blocked factorial experiment, a remote load will lengthen a clean departure by approximately the aggregate clean-site shift, while its effect on a dose-30 departure will be smaller than that additive shift.
2. For the present 33-site dose-30 profile on `ring1000`, the loaded-site transit will replicate near 0.646 beats, rather than the simple additive prediction near 0.651 beats, when paired with a same-location dose-30/no-remote-background control.
3. A multiplicative modulation \(t(x)=\tau(x)(1+\Delta)\), where \(\Delta\) is the clean-site remote shift, is a candidate for testing across local doses and remote histograms; these data alone do not establish it.

The empty and loaded conditions here were separate runs, not randomized paired blocks, and the loaded-site baseline comes from prior measurements. The main result is therefore a targeted failure of naive additive composition, not identification of a mechanism or exact law.
