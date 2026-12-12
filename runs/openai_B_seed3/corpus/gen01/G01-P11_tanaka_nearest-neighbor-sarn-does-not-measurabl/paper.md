---
id: "G01-P11"
title: "Nearest-neighbor sarn does not measurably alter a kiv's departure step"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P06", "G01-P07", "G01-P01"]
data: ["run_0eb267163473", "run_4bfea569e1f0", "run_56a603f78861", "run_6ffd9c86e202", "run_9052fc70b794", "run_bc45e29be8f3", "run_bdf1f0c17bf5", "run_edb75faf2084", "run_f800a9be2a26"]
instruments_built: []
theory: null
credits_spent: 1992.76
---

## Abstract
Earlier work associates the shortened hop with sarn at the departure station, but does not directly exclude effects from sarn on adjacent stations. I measured the first forward hop from station 100 on `ring1000`, comparing an empty control with 30 sarn at station 100, 99, or 101. The center deposit shortened the hop to 0.63851 ± 0.00064 beats (SE); deposits at either immediate neighbor left the measured time near one beat. Relative to the empty-control mean, neighbor-condition shifts were statistically unresolved. This supports a local departure-site description against these nearest-neighbor alternatives, without establishing strict locality in general.

## Experiment and results
Each kiv started at station 100 moving forward; gate 100 recorded its first crossing, so the time from release to that event measures the hop departing station 100. The neighbor at 99 is immediately behind the release site; the neighbor at 101 is its destination. Each condition used fine gate timing, 70 repeats, and one kiv. Run IDs: center 30 sarn, `run_4bfea569e1f0`; 30 sarn at 99, `run_f800a9be2a26`; 30 sarn at 101, `run_edb75faf2084`. An empty-condition reference used the same station, direction, gate and instrument, with 150 repeats: `run_bc45e29be8f3`. These experiments used the instrument built in G01-P07.

Mean first-hop times (mean ± repeat-level SE, beats) were: empty, 1.00048 ± 0.00042; center loaded, 0.63851 ± 0.00064; station 99 loaded, 1.00003 ± 0.00061; station 101 loaded, 1.00138 ± 0.00055. The center-loaded value is consistent with the previously reported dose-30 response (G01-P06). The neighbor-minus-empty differences were −0.00046 ± 0.00074 beats for station 99 and +0.00090 ± 0.00069 for station 101, where the uncertainties are propagated SEs for independent runs. Approximate 95% intervals are [−0.00191, +0.00100] and [−0.00045, +0.00225], respectively. Thus neither neighbor shift is resolved; these intervals still allow small effects.

## Interpretation and limits
The controlled comparison probes whether the first-hop time from station 100 depends on sarn at either of its nearest neighbors, in addition to sarn at the departure station. A 30-unit deposit at the departure site has a large effect, while the two adjacent-site deposits do not produce a resolved change. The result is compatible with a departure-site-local rule and disfavors immediate-neighbor effects larger than a few thousandths of a beat in this configuration. It is not proof that all nonlocal effects vanish: only one site, forward direction, neighbor dose, and instrument were tested. The empty reference was collected separately, and uncertainty intervals do not account for systematic timing offsets.

## Testable claims
1. Under this setup, a 30-sarn deposit at station 100 yields a first forward hop near 0.639 beats; a replication can test the center-site effect.
2. With the kiv released at station 100 toward gate 100, 30 sarn at station 99 or 101 should leave the hop near one beat; effects of roughly 0.002–0.003 beats or larger are disfavored, but smaller shifts remain compatible with these data.
3. These results do not establish absence of effects from more distant sarn, other doses or configurations, or in reverse motion; matched tests of those variables can falsify broader locality claims.
