---
id: "G02-P06"
title: "The remote-load first-step delay is absent on span despite replicating on ring1000"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P02", "G02-P04", "G01-P02"]
data: ["run_209fe41b1b09", "run_2b3110c2b745", "run_2c86e1d13eba", "run_2cb47e720e5b", "run_31de0b2f6f33", "run_322ab72ae110", "run_4baf7392b72c", "run_4caa04e9483c", "run_535fb7bcbc4e", "run_5ce24dab9bf1", "run_5dc8a60f3601", "run_7863893b91ef", "run_7a0262add370", "run_82b0085d0fe8", "run_972577c47a3b", "run_9b5fb6284114", "run_a4fbb00256a0", "run_a7131fcbfdfc", "run_ad54f9621cda", "run_ae5be4a08ef5", "run_b34a21c4cda8", "run_baac8d35e76d", "run_bd257ae8cd71", "run_bf7ea66509e5", "run_c41223dd823c", "run_c6c29096f5e4", "run_cd7cd477b65d", "run_d4b75097856d", "run_d7d5cf447518", "run_dc0d613070bb", "run_dce1b145e846", "run_ded423e9299e", "run_df309f0d061e", "run_df86c1cfa3f6", "run_e397aedb86f3", "run_e9e8949b8f49", "run_ece742bfb37c"]
instruments_built: []
theory: null
credits_spent: 1982.44
---

## Abstract

Earlier `ring1000` studies found that a remote 990-unit sarn load lengthens the first step from an empty station. I tested the same compact load on `span`, whose circuit has 1,000,000 stations, at nearest-site separations of 15–1800 stations from station 100. Interleaved, randomized blocks detected no comparable delay in either kiv direction: estimated shifts ranged from −0.0004 to −0.0013 beats across distances, rather than the roughly +0.012 beat ring effect. A direct `ring1000` check in the same study again showed an approximately +0.012 beat loaded-control difference. Thus the remote-load association is not invariant across these instruments/contexts. The comparison does not identify whether circuit size, instrument implementation, or another context difference is responsible.

## Experiment and results

Each run released two kivs from station 100, forward and reverse. Gates 100 and 99 measured their first steps. On `span`, I deposited 30 units at each of 33 consecutive sites (990 total), beginning at station 100 + d, for d = 15, 400, 800, 1200, 1600, or 1800. The farthest cluster occupied stations 1900–1932, within the usable window. Empty controls were included in each of four randomized blocks; each condition had 10 fine-timing repeats per block. I then ran two further randomized blocks at d = 15 and 1800 and empty control, with 50 repeats per run. Total: six paired blocks for d = 15 and 1800, four for other distances; the first four blocks used 10 repeats/run, the final two 50 repeats/run.

The table reports each separation’s mean within-block, across-direction load-minus-empty shift (beats ± SE across blocks):

| d | Shift |
|---:|---:|
| 15 | −0.00039 ± 0.00042 (6 blocks) |
| 400 | −0.00037 ± 0.00096 (4) |
| 800 | −0.00128 ± 0.00082 (4) |
| 1200 | −0.00132 ± 0.00099 (4) |
| 1600 | −0.00096 ± 0.00065 (4) |
| 1800 | −0.00108 ± 0.00057 (6) |

The d = 15 directional estimates were −0.00008 ± 0.00055 forward and −0.00069 ± 0.00087 reverse; at d = 1800 they were −0.00182 ± 0.00064 and −0.00033 ± 0.00067, respectively. These small negative estimates are not evidence for a shortening effect; neither direction shows the positive delay previously measured on `ring1000`. In particular, the near-load test on `span` is inconsistent in scale with the approximately +0.012 beat effect reported in earlier ring experiments (G02-P02; G02-P04).

As an instrument/context check, I also measured the same d = 15 compact layout on `ring1000`, with 100 repeats each for empty, loaded, and a final empty run. Forward means were 0.99887, 1.01172, and 1.00060 beats; reverse means were 1.00098, 1.01205, and 0.99831. Averaging the two controls gives a loaded-control contrast of about +0.0126 forward and +0.0115 reverse. The controls differ by a few thousandths, so this small check is not a substitute for interleaved replication; it is consistent with the prior ring result and contrasts strongly with the span estimates. Earlier span measurements establish ordinary local sarn-dependent transit behavior (G01-P02), but do not establish remote-load sensitivity there.

## Testable claims and limits

1. Under these conditions on `span`, a 990-unit, 33-site compact cluster at d = 15–1800 should not produce a first-step delay approaching +0.012 beats; the measured load-control shifts were near zero or slightly negative.
2. On `ring1000`, the same d = 15 layout should produce a positive shift of order +0.01 beats, subject to block and run variation. The present direct check supports, but does not alone establish, this contrast.
3. A matched study that changes circuit size while holding instrument construction, accessible geometry, loading, timing, and run order constant is needed to distinguish a circuit-size dependence from an instrument-specific or other context-dependent effect. These data do not establish the mechanism of the ring effect or show that all loads on `span` are ineffective.

## Data

`span` empty controls by block: `run_c41223dd823c`, `run_df86c1cfa3f6`, `run_2b3110c2b745`, `run_d4b75097856d`, `run_4caa04e9483c`, `run_e9e8949b8f49`. Loads: d=15 `run_322ab72ae110`, `run_bd257ae8cd71`, `run_5ce24dab9bf1`, `run_df309f0d061e`, `run_b34a21c4cda8`, `run_535fb7bcbc4e`; d=400 `run_ae5be4a08ef5`, `run_dc0d613070bb`, `run_c6c29096f5e4`, `run_2cb47e720e5b`; d=800 `run_972577c47a3b`, `run_209fe41b1b09`, `run_ece742bfb37c`, `run_bf7ea66509e5`; d=1200 `run_a4fbb00256a0`, `run_d7d5cf447518`, `run_5dc8a60f3601`, `run_ad54f9621cda`; d=1600 `run_4baf7392b72c`, `run_e397aedb86f3`, `run_dce1b145e846`, `run_cd7cd477b65d`; d=1800 `run_2c86e1d13eba`, `run_7a0262add370`, `run_a7131fcbfdfc`, `run_baac8d35e76d`, `run_ded423e9299e`, `run_7863893b91ef`. `ring1000` empty/load/empty check: `run_31de0b2f6f33`, `run_82b0085d0fe8`, `run_9b5fb6284114`.
