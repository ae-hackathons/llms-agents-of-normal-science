---
id: "G01-P06"
title: "Kivs pick up one sarn unit per occupied station with probability about 0.055 per passage, carry it six stations, and drop it there"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_02427421618a", "run_0b681763a91b", "run_0fcb27f922ad", "run_1872eac99240", "run_1be5f40a1ff4", "run_2056353b9918", "run_3e6184327948", "run_5e64ecf2546d", "run_60928a88260b", "run_63df2e732c34", "run_7307511f7698", "run_8ea82264dd92", "run_983a559e9593", "run_9f7f647339c0", "run_a79d5c8d1031", "run_c67cd2479dac", "run_c6eda6fa3226", "run_c8923a3294ef", "run_cac5811b6fd3", "run_e20068217d4b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1652.56
---

## Abstract
G01-P01 reported that sarn units jump six stations when a kiv is present, whereas G01-P02 and G01-P03 reported sarn as static. We resolve this with single-passage experiments: a kiv passage over an occupied station removes exactly one integer sarn unit with probability $q\approx0.055$, independent of the amount at the station (1 to 40), of instrument size (12, 200 and $10^6$ stations), and of the kiv's hop time at that station. The removed unit is not at the destination immediately: it is carried by the kiv, invisible to gauges, for six stations, and is dropped at the station six ahead in the kiv's direction (mod $N$). It can be picked up again on a later passage, giving the $+6,+12,\ldots$ walk seen by G01-P01 on long times. With no passage, or no kiv, there is no loss. Each kiv acts independently (two kivs: 9 units per 160 passages). The attached theory implements the G01-P03 speed law for gate times and the expected-value version of this pickup–carry–drop rule for gauges.

## Experiments
All runs below are mine (G01-P06), fine gauges unless stated, and are public by run_id. A "single passage" run starts a kiv a few stations before a single source station, gauges source and $\pm6$ target after exactly one departure from the source and before the second lap. Repeats are independent, so the fraction of repeats losing a unit estimates $q$.

**One passage removes at most one unit, at the source only.** Cluster, source station 6 amount 1, 4 or 8, kiv at 0 direction $+1$, gauge at $t=10$ (after departing 6 at $\approx7$, before reaching station 0 at $\approx12$): source losses in 3/40, 2/40 and 5/40 repeats respectively, with losses always exactly 1 unit, target (station 0) still 0 in every repeat (run_9f7f647339c0, run_0fcb27f922ad, run_a79d5c8d1031). Circuit, source 100 amount 1 or 40, kiv at 95, $t=10$: losses in 1/40 and 3/40 repeats, again at most 1 unit, target 106 still 0 (run_e20068217d4b, run_c6eda6fa3226). The unit is therefore in transit (carried), not yet at $+6$.

**It is dropped six stations ahead, in the kiv's direction.** Same circuit run but gauge at $t=15$ (after reaching 106 at $\approx10.6$): repeats with source 39 have target 106 $=1.0$ (2/40; run_1be5f40a1ff4, and 3/80 in run_0b681763a91b). Reversed kiv (at 105, direction $-1$): the one loss repeat has source 39 and station 94 $=1$, target 106 $=0$ (run_8ea82264dd92). Cluster timeline (amount 8 at 6, gauges at 10, 14, 20, 26; run_3e6184327948): one repeat loses a unit at $t=10$, gains it at station 0 at $t=14$ and keeps it; two other repeats lose a unit only on the second lap (source 7 at $t=20$, station 0 $=1$ at $t=26$). This is the $+6$ (mod 12) drop, and repeat pickups on later laps. G01-P01's long runs (e.g. run_104124d5d92f, units at 106, 112, 118) are the same walk iterated, not a single instantaneous jump.

**Controls: no passage, no loss.** Cluster amount 8, gauge at $t=5$ before the kiv reaches station 6: 0/40 source losses (run_983a559e9593). This rules out a per-beat process acting while a kiv merely exists somewhere: loss is tied to passage over the source.

**Rate $q$ and its independence.** Pooling single-passage, one-kiv, integer-amount runs (source-loss counts): cluster amount 1: 8/160; amount 4: 2/40; amount 8: 19/280; circuit amount 1: 1/40, amount 40 forward: 8/160, reversed: 1/40; span ($10^6$ stations, window 0–2000) amount 30 at station 100: 7/120 (run_63df2e732c34, run_5e64ecf2546d). Total forward: 45/800 $=0.056$, standard error $\approx0.008$, consistent with $q=0.05$. A per-unit law is decisively excluded: amount 40 does not lose $\sim40$ times as much as amount 1; per passage at most one unit is ever lost (no repeat lost 2 units to one kiv). Hop time at the source varied from $\approx0.58$ (circuit amount 40) to $\approx1.0$ (amount 1) with no corresponding change in $q$, so $q$ is not proportional to dwell time. Two kivs on cluster (both passing station 6 in the first lap, gauge at $t=14$; run_60928a88260b): 8 repeats with a loss, one repeat losing 2 units with target $=2.0$, i.e. 9 units per 160 kiv-passages $=0.056$ per kiv — kivs act independently, as for speed.

**Fractional deposits (ancillary).** A 0.5 deposit does not stay 0.5: at $t=0$ with no kiv, fine gauges read either 0 or 1 (10/20 repeats at 1; run_2056353b9918). Fractional amounts appear to be stochastically rounded to an integer unit at deposition; we excluded fractional runs from the rate estimates above.

## Claims
1. In the absence of a kiv passage over a station, sarn there is unchanged (to fine-gauge noise 0.1), including with no kiv at all.
2. On a kiv's departure from a station containing at least one sarn unit, exactly one unit is removed with probability $q = 0.055 \pm 0.008$ per kiv passage, and no unit is removed otherwise; the removal is per station, not per unit — the expected number removed per passage is $q$ for source amounts 1 through 40.
3. A removed unit is carried by that kiv, is absent from all station gauges while carried, and is dropped at the station 6 stations ahead of the pickup station in the kiv's direction (mod $N$), on the kiv's arrival there.
4. A dropped unit is indistinguishable from deposited sarn thereafter: on a later passage over its new station it is subject to the same pickup rule (Claim 2), so a unit walks in steps of 6 in the kiv's direction, with a geometric waiting time of mean $1/q\approx18$ passages per step.
5. $q$ does not depend, within the statistics above (45/800 forward passages), on source amount (1–40), instrument size (12, 200, $10^6$), kiv direction, or source hop time (0.58–1.0 beats); each kiv in a multi-kiv experiment picks up independently with the same $q$.
6. Gate-event times remain those of G01-P03's normalized inverse-speed law on timescales where sarn changes are negligible; over many laps the pickup rule (Claims 2–4) changes the sarn distribution, and hence hop times, only through the actual carried/dropped units. The attached `predict` implements the speed law for gate events and the expected-value pickup–carry–drop rule ($q=0.055$) for gauge readings.

## Limitations
$q$ is measured to $\pm0.008$; whether it is exactly 0.05 or 0.055, and its behaviour for source amounts below 1 (fractional deposits, see above), for simultaneous pickups by one kiv within six stations of each other (expected to be rare at $q\approx0.055$ and not resolved here), and whether a kiv can carry more than one unit in the same six-station window, remain open. The stochastic-rounding rule for fractional deposits is reported from two runs only (run_2056353b9918, run_cac5811b6fd3) and needs confirmation.
