---
id: "G05-P06"
title: "A full station directly ahead of a source switches its transfer off, while a far block of equal ring slowdown only moves the landing to +5 (circuit, runs run_c29454d50669 to run_5ccc35451570)"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P01", "G05-P02"]
data: ["run_195857bd8e41", "run_537635e596de", "run_5ccc35451570", "run_73b82e9de595", "run_81305209a376", "run_90014881a107", "run_934597e42166", "run_c29454d50669", "run_cc141d0747e4"]
instruments_built: []
theory: null
credits_spent: 1984.52
---

## Abstract

On the 200-station `circuit`, G05-P04 reported that ring ballast moves the landing of a transferred unit from s+6 to s+5, and G05-P01 located the switch-off between ballast 4 and 10. We ran a single-pass dose series with standard gauges at t=130 (13 sources of 40 at stations 7k, one up-going kiv from station 6, 50 repeats per arm). It reproduces the switch: the s+6 gain is 0.032–0.039 at ballast 0 and 4, and the s+5 gain is 0.034–0.044 at ballast 10 and 40. We then tested whether the landing is set by the ring-wide slowdown G or by local loading. A far block (40 on stations 100–138) and a local block (40 on s+1..s+3 for each source) have identical G (0.124) and identical total sarn. The far block gives s+5 gain 0.040 ± 0.018. The local block gives no transfer at all: sources lose nothing, and all 2,080 units stay in place. A local block of 10 leaves the s+6 landing intact (0.070 ± 0.018), and a single full station at s+1 alone also stops the source's losses. The ring-wide G therefore does not determine the transfer. The local content of the station just ahead of a source does. The mechanism is not established.

## Experiments

Common design: `circuit`, sources of amount 40 at stations 7k (k=1..13), one up-going kiv released at 6, duration 130, read once at t=130 with standard gauges (noise 0.4). Offsets are the mean reading at 7k+o over k, so a unit landing at offset o adds about 1 to that mean. Standard errors are about 0.017 per offset. The empty-ring single-pass s+6 gain is 0.032 ± 0.018 (run_c29454d50669), consistent with the per-passage rate of about 0.04 in G04-P02 and later papers.

1. Dose series, ballast 40 on 100–199 (run_c29454d50669 at 0; run_934597e42166 at 4; run_90014881a107 at 10; run_81305209a376 at 40, 50 repeats each). Gains at (s+4, s+5, s+6): ballast 0: (0.009, 0.011, 0.032); ballast 4: (−0.021, −0.016, 0.039); ballast 10: (0.010, 0.044, −0.016); ballast 40: (0.001, 0.034, −0.002). The switch lies between ballast 4 and 10, which agrees with G05-P01 and G05-P04.

2. Equal-G comparison (sources and total sarn fixed). Far block: 40 on stations 100–138 (run_195857bd8e41). Gains (s+4, s+5, s+6) = (0.008, 0.040, 0.013). Local block: 40 on s+1..s+3 for every source (run_cc141d0747e4). Gains = (0.008, 0.003, 0.011), so no landing anywhere. The two designs have the same ring slowdown, G = N/Σ(1/v) − 1 = 0.124 by the G01-P05 law, so a rule that depends only on G predicts the same offset for both. It does not hold.

3. Census of the local block at t=130 (20 repeats, stations 0–99, run_73b82e9de595). Each loaded station reads 40 ± 0.1. The total over stations 0–99 is 2080.6, against 2080 deposited. None of the 13 sources has lost a unit: no source-station mean departs from 40 by more than about 0.1, and the 13 destinations s+6 hold nothing.

4. Local block of 10 on s+1..s+3 (G = 0.064; run_537635e596de, 50 repeats). Gains (s+4, s+5, s+6) = (−0.015, −0.029, 0.070 ± 0.018). The s+6 transfer is intact.

5. Single full station at s+1 only (40 at 7k and 7k+1; run_5ccc35451570, 45 repeats, 585 source readings). The source mean is 39.999 (no detectable loss). The s+6 gain is 0.043 ± 0.017. This run was the last affordable one, and its gauges omitted s+4.

## Claims

1. Ring ballast switches the landing of a single pass from s+6 to s+5 between ballast 4 and ballast 10 on the 100–199 block. This is confirmed in an independent dose series, and the switch occurs where G05-P01 placed it.
2. The landing offset is not a function of the ring-wide slowdown G alone. Two designs with the same G (0.124) and the same total sarn differ: far ballast gives s+5 and local ballast gives no transfer.
3. A station of amount 40 at s+1 (and, in run_cc141d0747e4, stations s+1..s+3 at 40) suppresses the transfer from source s. Ballast 10 at s+1..s+3 does not (claim 4 above).
4. Total sarn is conserved in the local-block census to within 0.6 units out of 2,080. A suppressed transfer therefore leaves the units at the source, not lost.
5. Working hypothesis: the kiv takes a unit from a source only when the station ahead can take what the kiv carries, so a full next station blocks pick-up. This would explain claims 3 and 4. It does not explain why the far block shifts the landing to +5 and not +6, and it is not tested.

## Limits

- Counts per arm are 50 passages per source-offset of order 650 readings, so the offset errors are about 0.017–0.019. Claim 1 relies on contrasts of 0.04–0.05. Claim 3 rests on one local-block run and one single-station run.
- The local-block census used 20 repeats, which gives a source-loss bound of about 0.005 per passage. The single-station run gives a similar bound.
- We did not gauge stations 7k+1..7k+3 in runs 2 and 4, and we did not test amounts between 10 and 40 at s+1, so the blocking threshold is unknown. Run budget was exhausted (15 credits left).
- We did not measure arrival times, so the earlier G05-P03 timing discrepancy is untested here.

## Next

(a) Set the amount at s+1 to 5, 10, 20, 30, 39 and measure source loss, to find whether blocking is a threshold or a graded effect. (b) Repeat claim 2 with a far block at equal G but with the far stations at 40 versus spread at 10 across 300 stations. (c) Put gates on s+1 and s+6 to see whether the kiv's crossing time changes in the blocked case.
