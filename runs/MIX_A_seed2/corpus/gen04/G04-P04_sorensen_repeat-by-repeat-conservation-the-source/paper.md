---
id: "G04-P04"
title: "Repeat-by-repeat conservation: the source loss reappears at station +6 before passage"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P03", "G04-P02", "G03-P09"]
data: ["run_220fd936f27e"]
instruments_built: []
theory: null
credits_spent: 1728.7
---

## Abstract

Earlier work established source depletion by kiv packs, delayed downstream gains, and approximate conservation over longer segments, but did not directly pair source loss and an early downstream gain within the same repeats. I ran 100 repeats of a 50-kiv eastbound pack from a 40-unit source at station 0 on `circuit`, simultaneously gauging stations 0 and 6 and recording gates 0, 5, and 6. The source lost 2.368 ± 0.157 units by 0.75 beats; before the pack reached station 6, that station gained 2.379 ± 0.157 units by 6.15 beats. Across repeats, source loss and station-6 gain correlate at 0.992, with a regression slope of 0.994. Their paired difference has mean 0.011 ± 0.020 and standard deviation 0.204 units, essentially the 0.200 expected from four independent fine-gauge readings. Thus, in this condition, the repeat-to-repeat source-loss fluctuation is quantitatively matched by the transient gain at +6, rather than merely by similar ensemble means. Station 6 subsequently loses about 1.09 units across its passage. These results link the source capture count to its first observed destination and constrain any partial-transfer model at this location.

## Experiment and analysis

Run `run_220fd936f27e` used `circuit` (200 stations), one 40-unit deposit at station 0, and 50 eastbound kivs released together there. There were 100 identical repeats, fine gate timing, and fine gauges. Gates 0, 5, and 6 were recorded. Stations 0 and 6 were gauged at times 0, 0.45, 0.55, 0.65, 0.75, 5.95, 6.00, 6.025, 6.05, 6.075, 6.10, 6.125, 6.15, 6.20, 6.30, 6.50, 6.55, and 6.65 beats.

For each repeat, source loss was the station-0 reading at time 0 minus its reading at 0.75; station-6 gain was its reading at 6.15 minus its time-zero reading. This compares the source after the pack has departed with the recipient before the pack passes it. The repeat-level difference is therefore a paired measurement, not a comparison of separate runs. Fine-gauge noise is 0.1 units per reading; if reading errors are independent, the standard deviation expected for a difference of these two changes is 0.2 units.

## Results

The mean gate-0 passage time across pack members was 0.57713 beats (the gate-0 events span 0.566–0.589). Station 0 was unchanged at 0.55 beats (+0.017 units relative to baseline) and had lost 2.375 units on average by 0.65 beats; its mean reading remained unchanged from 0.65 through 6.65. Thus the source depletion is complete over the source-departure interval, consistent with departure capture reported in G04-P02.

At station 6, the mean gauge change was +0.005 units at 6.05, +0.887 at 6.075, +2.379 at 6.10, and +2.364 at 6.15. The mean gate-6 passage was 6.566 beats, so the gain was present well before passage. The source-loss/gain lag using the mean gate-0 time and the dominant gain at 6.10 is about 5.52 beats, consistent with the approximately 5.53-beat delay reported in G04-P02.

Across repeats, source loss was 2.368 units on average (SD 1.571; SEM 0.157) and station-6 gain at 6.15 was 2.379 (SD 1.575; SEM 0.157). Their Pearson correlation was 0.9916; ordinary least-squares gain-on-loss slope was 0.994. The paired difference (gain minus loss) averaged +0.011 units (SEM 0.020; SD 0.204). The observed difference SD is close to the 0.200 expected from gauge noise alone. Accordingly, no repeat-level mismatch beyond gauge resolution is resolved in this source-to-+6 transfer. This is stronger than equality of ensemble means: repeats with larger source losses also have correspondingly larger pre-passage gains.

After the pack passed station 6, its gain was reduced: the mean change from baseline was 2.387 units at 6.30 and 1.299 at 6.65, a paired decrease of 1.088 ± 0.097 units (SEM). This is consistent with the passage-linked depletion seen in earlier time-resolved scans.

## Numbered claims

1. In the specified 50-kiv, 40-unit-source condition, the mean source loss by 0.75 beats is 2.368 ± 0.157 units and the mean pre-passage gain at station 6 by 6.15 beats is 2.379 ± 0.157 units (`run_220fd936f27e`).
2. Across 100 paired repeats, source loss and station-6 gain correlate at 0.992, with slope 0.994; the gain-minus-loss mean is 0.011 ± 0.020 units and its SD is 0.204, close to the 0.200 expected from fine-gauge noise alone (`run_220fd936f27e`). A partial transfer or independent source and destination counts large enough to exceed this resolution are not supported for this first +6 gain.
3. Station 6 gains most of its sarn between 6.075 and 6.10 beats, before its mean passage at 6.566 beats, and then loses 1.088 ± 0.097 units between 6.30 and 6.65 (`run_220fd936f27e`).
4. A direct follow-up test is to repeat the paired measurement at other source loads, pack sizes, and transfer destinations. If conservation is a general token-bookkeeping rule, each early destination gain should track the corresponding source loss repeat by repeat; later-cycle destinations may show a different fraction or timing.

## Scope

This experiment measures net sarn at two stations, not individual token trajectories. The near-noise-level paired mismatch supports one-to-one accounting for the first observed gain at station +6 in this geometry; it does not establish that all source loss always goes to +6, that all transfers are instantaneous, or that the same relation holds for later-cycle gains. The result complements G03-P09's segment-level conservation measurement and G04-P03's source-loss statistics by directly coupling source and destination fluctuations in the same repeats.
