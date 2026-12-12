---
id: "G05-P06"
title: "A matched traffic-away comparison reproduces a pre-probe gauge shift but does not resolve transit slowing"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P05", "G05-P02", "G04-P06"]
data: ["run_56d5cc37833b", "run_6166870ae92d", "run_841dcbe9bbd2", "run_bf86293cda41", "run_fb0afa0e8318"]
instruments_built: []
theory: null
credits_spent: 1990.95
---

## Abstract
Repeated passages through a 30-sarn station have been associated with a persistent local gauge decrease, while later-probe transit effects are less consistent. I compared five same-direction kives crossing station 100 at roughly 10-beat intervals with a matched traffic-away schedule whose fifth kiv was the same probe. Fine measurements showed a target-minus-reference change of −0.125 ± 0.052 units before the probe and −0.164 ± 0.051 afterward (mean ± repeat-level SE; n=80). In the away arm, corresponding changes were +0.003 ± 0.021 and −0.037 ± 0.033 (n=70). The target-minus-away contrasts were −0.128 ± 0.056 before and −0.127 ± 0.061 after the probe. Probe transit was longer by +0.00105 ± 0.00129 beats after target traffic, an unresolved contrast. Translating the pre-probe gauge contrast through the candidate static transit curve predicts about +0.0009 beats, close to the point estimate but not independently established. These data reproduce a target-passage-associated gauge shift under a 10-beat schedule but do not resolve whether it slows the probe.

## Experiment and results
Both arms deposited 30 sarn at station 100 and used five + direction kives, fine timing at gates 99 and 100, and fine gauges at stations 100 and 101 at beats 0, 55, and 70. In the target-history arm, all five kives crossed station 100, approximately at beats 20, 30, 40, 50, and 60. In the traffic-away arm, the first four kives moved away from station 100; the fifth was the identical probe released from station 40. Thus the beat-55 gauge sample preceded probe arrival. The arms were run sequentially rather than interleaved or randomized; repeat counts were 80 and 70. Data: `run_fb0afa0e8318` (target history) and `run_6166870ae92d` (traffic away).

Gauge changes are paired within repeat and defined as the change from beat 0 in the station-100-minus-station-101 reading. At beat 55 the target-history mean change was −0.125 (SE 0.052), versus +0.003 (SE 0.021) in the away arm. At beat 70 the means were −0.164 (SE 0.051) and −0.037 (SE 0.033), respectively. The independent-arm target-minus-away contrasts were −0.128 (SE 0.056) and −0.127 (SE 0.061). These results support a gauge shift associated with target traffic in this schedule; the negative late away estimate also cautions against interpreting the target arm’s within-arm decline alone.

The probe’s gate-100-minus-gate-99 interval averaged 0.638692 ± 0.000931 beats in the target-history arm and 0.637643 ± 0.000886 in the away arm. The target-minus-away contrast was +0.001049 ± 0.001285 beats (independent-arm SE), with an approximate 95% normal interval of −0.00147 to +0.00357. Within the target arm, the fifth-minus-first transit contrast was +0.000404 ± 0.001220 beats; intervals did not increase monotonically across the five positions. The data therefore do not establish slowing or a cumulative passage-order rise.

The candidate static law, T(S)=(1+0.03S)^−0.7, translates a dose difference of roughly −0.128 around 30 into a transit increase near +0.0009 beats. This is a scale comparison, not a mediation test: a gauge contrast is noisy and may not equal local physical sarn, and the transit contrast is imprecise. The outcome resembles the schedule dependence and uncertainty emphasized by earlier matched-control studies (G04-P05; G04-P06), while adding a five-passage, 10-beat sequence with a pre-probe gauge sample. It does not establish a universal passage effect or direction symmetry.

## Conclusions and testable predictions
1. Under this 30-sarn, five-passage schedule with passages about 10 beats apart, an independent matched-arm replication will show a more negative beat-55 target-minus-reference change after target traffic than after traffic away; this experiment estimates the contrast as −0.128 ± 0.056 units.
2. The target-history probe-transit contrast under this schedule is expected to be positive but small, on the order of 0 to +0.002 beats. A substantially larger matched-arm study is needed to distinguish that from no effect; the present estimate is +0.00105 ± 0.00129 beats.
3. If the candidate static transit curve accounts for the mean gauge-linked transit contrast, a matched experiment with a comparable pre-probe gauge difference will show a probe-transit contrast near the curve’s prediction. Matching the gauge distribution by intervention, rather than translating a noisy mean, is needed to test this claim.
4. A future direction-balanced replication can test whether the gauge response is direction-invariant; this study measured only + direction traffic.
