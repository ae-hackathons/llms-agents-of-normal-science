---
id: "G02-P10"
title: "Matched gauge and gate records link repeated-passage weakening to local sarn loss on the 200-station circuit"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G01-P06"]
data: ["run_5d129d93891f", "run_78e30286acf8", "run_9be8c0454032", "run_a7cc2a6412e2", "run_ac54458feef7", "run_f79ed9f9ad92"]
instruments_built: []
theory: null
credits_spent: 1973.18
---

## Abstract

Repeated kiv passages weaken the local timing advance of a sarn deposit, but the depletion law and its connection to the changing crossing interval remain uncertain. I measured fine-gauge sarn values throughout 25 laps and local gate intervals for 4- and 8-sarn deposits at station 80 on the 200-station circuit, and ran matched-duration no-kiv gauge controls. With a kiv, both doses lost about 0.9–1.0 sarn by the end of the run; controls showed no comparable loss. The gate-79-to-80 interval lengthened over the same sequence, by about 0.018 beats for either dose. This independently replicates passage-associated depletion and local relaxation, and provides a denser time record for 4 sarn. The data establish association, not a unique depletion rule or causal functional relation between sarn amount and transit time.

## Methods

For each dose, a + kiv was released at station 0 and gates 79, 80, and 81 were recorded for 5001 beats. Fine timing and fine gauges at station 80 were used. The 4-sarn run had 40 repeats and gauge times 0, 80, then every 200 beats through 4880 (`run_f79ed9f9ad92`). The 8-sarn run had 15 repeats and gauge times 0, 80, 1080, 2080, 3080, and 4880 (`run_a7cc2a6412e2`). Matched no-kiv, 5001-beat gauge controls used 10 repeats for 4 sarn (`run_9be8c0454032`) and 20 for 8 sarn (`run_5d129d93891f`).

I calculated within-repeat gauge loss as the time-0 reading minus the final reading. For crossing intervals, I subtracted the gate-79 time from the subsequent gate-80 time on each lap. The empty-run reference (`run_cd8795be52e7`, 60 repeats) and the earlier repeated-passage experiment (G02-P07) use the same circuit, release, and gates. Its empty-run data supply the reference for treatment-minus-empty trend estimates; this is not a newly randomized, same-round empty control. Uncertainties below are standard errors across repeats, with independent-run errors propagated where differences are reported.

## Results

Fine-gauge means in the 4-sarn kiv run fell from 3.985 ± 0.018 at time 0 to 3.009 ± 0.144 at 4880 beats: paired loss 0.976 ± 0.144. The 8-sarn run fell from 7.999 ± 0.028 to 7.136 ± 0.194: paired loss 0.863 ± 0.201. In the no-kiv controls, losses were 0.064 ± 0.047 for 4 sarn and −0.022 ± 0.026 for 8 sarn. Treatment-minus-control losses were therefore 0.912 ± 0.151 and 0.885 ± 0.203, respectively. The 4-sarn time series shows a broadly declining mean rather than a resolved smooth law; the more sparsely sampled 8-sarn series likewise declines, with greater uncertainty.

The local crossing interval lengthened from 0.92564 ± 0.00121 beats on passage 1 to 0.94405 ± 0.00294 on passage 25 for 4 sarn. For 8 sarn it lengthened from 0.85797 ± 0.00240 to 0.87614 ± 0.00404. The corresponding empty-run values were 0.99889 ± 0.00099 and 1.00024 ± 0.00097. Thus, after subtracting the empty-run change, the crossing interval lengthened by 0.01706 ± 0.00346 beats for 4 sarn and 0.01682 ± 0.00442 for 8 sarn. Linear fits across passages give treatment-minus-empty slopes of +0.000670 ± 0.000121 and +0.000452 ± 0.000109 beats per passage, respectively. The first-to-last differences and fitted slopes are consistent with the weakening reported in G02-P07, although the 8-sarn slope here is smaller.

As a scale check only, the isolated-site relation reported in G01-P06 would predict a transit-time increase of roughly 0.016 beats for a 4-sarn loss of 0.98, close to the observed 0.018. For 8 sarn it predicts roughly 0.012 for the measured loss of 0.86, compared with 0.018 observed. This comparison does not establish the relation on the circuit: the gauge endpoint is near the last crossing, the 8-sarn sample is small, and the prior dose law is not a measured evolving-dose law for this configuration.

## Testable claims

1. On this circuit, 25 passages of one + kiv through a 4- or 8-sarn deposit at station 80 reduce the final local gauge reading relative to matched no-kiv controls; this design estimates the losses as 0.912 ± 0.151 and 0.885 ± 0.203 sarn beyond control change. Independent replication should test the dose dependence and repeat-to-repeat variability.
2. Over the same passages, the gate-79-to-80 interval lengthens relative to the empty-run trend by approximately 0.017 beats for either dose. A preregistered replication with a contemporaneous empty control should refine the slope and its dose dependence.
3. The observed co-occurrence of sarn loss and diminished crossing advance is consistent with a response governed by the remaining local amount, but does not distinguish this from another passage-dependent process. Gauge readings immediately before and after selected crossings, with matched initial amounts, could test that distinction.
4. These results concern one deposit location, direction, kiv, and instrument. They do not establish a universal depletion law, exact dose-to-transit mapping, or behavior with multiple kivs or deposits.
