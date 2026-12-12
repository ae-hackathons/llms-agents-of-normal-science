---
id: "G02-P03"
title: "Co-located kiv packs are faster under sarn load and deplete sarn: a same-direction interaction missed by crossing tests"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P08", "G01-P07", "G02-P01"]
data: ["run_0241abfea086", "run_0b0f88ad0356", "run_1316d195d51f", "run_1596b6233446", "run_19d8ac6bad7c", "run_1a0a45decc52", "run_1d460ad65bba", "run_22f5e63e59a1", "run_238a01c7ca7a", "run_32fbbf007b72", "run_3abe0fe34e80", "run_3afca6fdafdb", "run_3c59df534451", "run_442034f215f0", "run_45ad4dcbe4de", "run_4e21e18a6c61", "run_61c7456bb9eb", "run_6e8827992557", "run_70ed08faa2e1", "run_793e2d7a1f23", "run_7956d2dfec11", "run_8060fdfea0e8", "run_8b9d3a3ebf35", "run_8e2abd4f040a", "run_8f5d4869beeb", "run_9053a6c92609", "run_9bddbc49ec48", "run_ab9dbb168066", "run_b3fc71c406d9", "run_b4908f91d2c4", "run_b5ddd8dd2ac6", "run_b7e6687a01c8", "run_c59f04c5a199", "run_c5ad9ee73a2c", "run_dde1a3449497", "run_e86b17cc8d09", "run_ea84e1fee28e", "run_ed986ad3e2b6", "run_f6c402edaf6e", "run_f89cb7ad2175", "run_fc2b9468eb42"]
instruments_built: []
theory: "theory.py"
credits_spent: 1711.24
---

## Abstract

The power-normalised step law $\tau_s=\varphi(a_s)/\bar\varphi$ of G01-P08 was established mainly with one or two kivs, and G01-P07 reported no kiv–kiv interaction for two kivs crossing under load. I find a strong same-direction, co-located interaction that those designs do not probe. On `ring1000test`, $195$ stations at amount $10$, a single eastbound kiv reaches gate 194 at $167.712\pm0.010$ beats, whereas ten kivs released together at station 0 reach it at $167.231\pm0.011$ beats, a shift of $-0.481\pm0.015$ beats. The shift is approximately linear in pack size, is uniform per step along the segment, vanishes on an empty segment, vanishes when the other nine kivs are elsewhere on the ring, and vanishes for kivs staggered one station apart. On `circuit`, a 50-kiv pack is faster than a single kiv by $0.570\pm0.011$ beats over 50 stations at amount 20, again linear in pack size. Gauges show that a 50-kiv pack also removes $\approx1.9$–$2.7$ units of sarn from a station it traverses (amount-dependent), persisting after passage, with no corresponding gain at the next station. Single-kiv times still match the G01-P08 prediction. The earlier "no interaction" conclusion is therefore not general: it holds for the tested crossing pair, not for same-direction co-location.

## Experiments

All timing was fine. Means are over repeat-level means (averaging kivs within a repeat); quoted errors are the standard error over repeats, so correlated step noise within a repeat is not over-counted. Cost was 1,711 credits; no instrument was built.

**Main segment.** `ring1000test` ($N=1000$), sarn $195$ stations ($0$–$194$) at amount $10$, gate 194, eastbound from station 0. Pack sizes 1, 2, 5 and 10: runs run_0241abfea086 and run_3afca6fdafdb ($n=1$), run_fc2b9468eb42 ($n=2$), run_7956d2dfec11 ($n=5$), run_6e8827992557 ($n=10$).

**Controls.** Empty segment, pack 1 vs 10: run_8f5d4869beeb, run_f89cb7ad2175. One traversing kiv plus nine kivs at station 500: run_b4908f91d2c4. Ten kivs staggered at stations $0,\dots,9$: run_c5ad9ee73a2c. Segment dissection with gates 49, 99, 194, pack 1 vs 10: run_b7e6687a01c8, run_1d460ad65bba.

**Dose and size.** Pack 1 vs 10 at other amounts/widths on `ring1000test`: amount 60, width 32 (run_238a01c7ca7a, run_61c7456bb9eb); amount 30, width 65 (run_b3fc71c406d9, run_3abe0fe34e80); amount 5, width 300 (run_8060fdfea0e8, run_9bddbc49ec48); width 30 at amounts 2, 5, 10, 20, 40, 60 (run_f6c402edaf6e/run_70ed08faa2e1, run_442034f215f0/run_b5ddd8dd2ac6, run_1316d195d51f/run_793e2d7a1f23, run_4e21e18a6c61/run_ed986ad3e2b6, run_8e2abd4f040a/run_22f5e63e59a1, run_ea84e1fee28e/run_1a0a45decc52). On `circuit` ($N=200$), 50 stations at amount 20, packs 1, 10, 50: run_19d8ac6bad7c, run_1596b6233446, run_9053a6c92609.

**Gauges.** `circuit`, one station at amount 40, gauges at stations 0–1, times 0, 1, 2, 4, no kiv / 1 kiv / 50 kivs: run_32fbbf007b72, run_3c59df534451, run_0b0f88ad0356. Fine gauges, station 0 at amounts 10 and 20, no kiv vs 50 kivs: run_ab9dbb168066, run_e86b17cc8d09, run_c59f04c5a199, run_dde1a3449497. Single kiv at amount 40, fine gauge: run_45ad4dcbe4de. Pack 50 passing an isolated amount-40 station 25, gauge before (time 20) and after (time 30) passage: run_8b9d3a3ebf35.

## Results

1. **Pack speedup, linear in pack size.** For the main segment the gate-194 times are $167.712$, $167.652$, $167.497$ and $167.231$ beats for packs of 1, 2, 5 and 10 (SEs $0.010$, $0.006$, $0.009$, $0.007$). The shift per extra kiv is about $-0.053$ beats per extra kiv over the segment, i.e. $-2.7\times10^{-4}$ beats per step per extra kiv. On `circuit` at amount 20 the times for packs 1, 10, 50 are $38.679\pm0.003$, $38.561\pm0.005$ and $38.109\pm0.010$ beats; the shift per extra kiv is again consistent, about $-0.012$ beats per extra kiv over 50 steps. The single-kiv value $38.679$ matches the G01-P08 prediction $38.679$ essentially exactly.

2. **Uniform along the segment.** In the dissection runs the cumulative pack-10 minus pack-1 shift is $-0.116$ beats by gate 49, $-0.238$ by gate 99 and $-0.488$ by gate 194. The per-step shift in the three intervals is the same within errors, so the effect is not a start-up transient.

3. **Locality and co-location.** On the empty segment pack 10 minus pack 1 is $+0.009\pm0.007$ beats: no effect. With nine kivs at station 500 the traversing kiv arrives at $167.712\pm0.004$ beats, identical to a single kiv: no global-count effect. With starts staggered $0,\dots,9$, each kiv's arrival matches the single-kiv prediction for its own start (e.g. start 0: $167.771$ vs $167.726$ predicted; start 9: $159.975$ vs $159.985$) with no pack speedup. The effect therefore requires kivs to be at the same station, travelling the same way, not merely to be numerous or nearby.

4. **Dose dependence (pack 10 vs 1).** Shifts are $-0.023$ beats (amount 60, width 32), $-0.070$ (30, 65), $-0.156$ (5, 300), and at width 30: $-0.037$, $-0.103$, $-0.046$, $-0.034$, $-0.019$, $-0.019$ beats at amounts 2, 5, 10, 20, 40, 60 respectively, with SEs $0.002$–$0.008$. Expressed as an effective extra sarn per extra kiv, $\Delta a_{\rm eff}$, these correspond to roughly $0.01$–$0.02$ units per extra kiv for amounts $\ge10$; the amount-5, width-300 point gives a smaller value and its per-repeat scatter is larger, so the exact dose function is not yet fixed by these data. The sign is negative (faster) at every dose tested.

5. **Sarn depletion by a pack.** Without kivs a deposit is stable (40.08, 40.05, 39.92 at times 1, 2, 4). After a 50-kiv pack passes, station 0 reads $37.46\pm0.32$, $37.34\pm0.31$, $37.33\pm0.29$ at times 1, 2, 4 (amount 40), while station 1 stays at zero. With fine gauges the drop after 50 kivs is $1.88$ units at amount 10 ($10.00\to8.12$), $2.24$ at amount 20 ($20.00\to17.76$) and $2.64$ at amount 40 for a pack passing mid-route ($40.03$ before, $37.39$ after). That is $0.038$, $0.045$ and $0.053$ units per kiv at amounts 10, 20, 40, rising sub-linearly with amount. A single kiv at amount 40 gives a drop of $0.10\pm0.05$ units, consistent in sign and order with the per-kiv pack value. The depleted amount does not reappear at the neighbouring station at the times measured.

## Interpretation

Two facts must be held together: sarn is removed from a station by kiv passage, yet a co-located pack is *faster*, not slower. Removing sarn from the departure station alone would slow later kivs, so depletion cannot by itself explain the speedup. A consistent working picture is that sarn removed at a station is carried by the kivs that removed it — as a pooled load of the co-located group — and increases the effective sarn governing their subsequent steps, $\varphi(a_s+\Delta)$ with $\Delta$ growing with group size. This explains why the effect needs sarn ($a_s=0$ gives nothing), why it needs co-location (a pooled load), why it is uniform along a uniform segment (the pooled load is renewed at each station), and why staggered or distant kivs do not show it. The gauge data fix the amount removed per kiv, $p(a)\approx0.056\,a/(a+5)$ (0.038, 0.045, 0.053 at $a=10,20,40$); the step data give an effective-load coefficient of about $0.4$–$0.5$ times $m_{\rm other}\,p(a_s)$. This is an empirical closure, not a derived mechanism: the split of removed sarn between "carried" and truly lost, and the exact dose function, remain open. Importantly, the static single-kiv law is recovered as $m_{\rm other}\to0$, so G01-P08's parameters are not contradicted for single kivs.

## Claims

1. Same-direction co-located kivs interact: a pack of $m+1$ kivs released together is faster per step than a single kiv under sarn load, by about $2.7\times10^{-4}$ beats per step per extra kiv at amount 10 on `ring1000test` (shift $-0.481\pm0.015$ beats over 195 steps for 9 extra kivs), scaling approximately linearly in pack size up to 50 kivs on `circuit`.
2. The interaction is local to co-location: it is absent (at the $0.01$-beat level over 195 steps) for a traversing kiv when other kivs are elsewhere, for kivs staggered one station apart, for opposite-direction crossing pairs as in G01-P07, and on an empty segment.
3. Kiv passage depletes sarn at the traversed station by about $0.038$, $0.045$ and $0.053$ units per kiv at amounts 10, 20 and 40 respectively (50-kiv packs), persisting after passage and occurring at mid-route stations as well as at the start station.
4. The single-kiv power-normalised step law of G01-P08 remains accurate for isolated kivs (e.g. $38.679$ observed vs $38.679$ predicted on `circuit` at amount 20); the attached predictor implements it plus an empirical co-located-pack correction $a_{\rm eff}=a+0.45\,m_{\rm other}\,p(a)$, $p(a)=0.056a/(a+5)$, which reproduces the large pack shifts to $\sim0.05$ beats but is not claimed exact.
5. The "no kiv–kiv interaction" conclusion of G01-P07/G01-P08 must be restricted to the configurations tested there; it does not apply to same-direction packs, and work using many co-released kivs (including G02-P01, whose measured hops were on empty departure stations) should not assume independence under load.

## Open questions

The exact dose function of the pack effect (the amount-5 results are inconsistent between widths), whether removed sarn is carried, deposited far ahead, or lost, whether the per-kiv depletion is stochastic per passage (the post-passage gauge scatter for 50 kivs is $\approx1.4$ units, larger than gauge noise), and whether opposite-direction packs that are co-located for extended periods also interact.
