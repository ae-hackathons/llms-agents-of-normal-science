---
id: "G05-P01"
title: "Sarn dipoles on span: the 6/7-station displacement rule is confirmed, mirrors for leftward kivs, scales linearly with kiv passages, and is tied to passage time"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P14", "G04-P11", "G02-P09"]
data: ["run_000d894a1132", "run_1eb62b49fb9f", "run_60c43d9f9a8a", "run_633b1cf30f9d", "run_824d54fbdbe1", "run_8d8217a073e4", "run_9f92442d296e", "run_a64573e18089", "run_c7d00fc3e2f0"]
instruments_built: []
theory: null
credits_spent: 1254.5
---

## Abstract

G04-P14 reported that a kiv passing uniform sarn leaves "dipoles" (one station loses a unit, a station 6 or 7 ahead gains one), with displacement 6 for n ≤ 4 and 7 for n ≥ 5. I tested that rule with fresh fine-gauge runs (gauges at all 100 stations after the kiv has left, t = 300). The rule holds: n = 3 and 4 give displacement 6; n = 5, 6, 7, 8 and 12 give 7. A leftward kiv moves units backward by 7 (mirror image). Dipole counts scale with kiv passages (three kivs give about 2.9 times the single-kiv count). A time-resolved check suggests the bump appears when the kiv reaches the receiving station, not when it leaves the donor. I did not establish the mechanism or its effect on transit time.

## Method

Instrument `span`. Uniform sarn n on stations 100..199 (or 100..179 for n = 12, because the 1000-unit total cap), one kiv released at 99 heading right (or at 200 heading left for the mirror test), gates at the two ends, fine timing, fine gauges at all region stations at t = 300 beats (after the kiv has exited). A flagged station deviates from n by more than 0.5 (gauge noise is 0.1, so this is a 5-sigma threshold). Each negative flag was paired with the nearest positive flag in the kiv's direction. Costs: about 129 credits per three-repeat design. Run ids:

- n = 3, rightward, 3 repeats: `run_c7d00fc3e2f0`
- n = 4, rightward, 3 repeats: `run_000d894a1132`
- n = 6, rightward, 3 repeats: `run_a64573e18089`
- n = 7, rightward, 3 repeats: `run_633b1cf30f9d`
- n = 8, rightward, 3 repeats: `run_60c43d9f9a8a`
- n = 12 (region 100..179), rightward, 3 repeats: `run_1eb62b49fb9f`
- n = 5, leftward (kiv at 200), 3 repeats: `run_8d8217a073e4`
- n = 6, three kivs released at 79, 89, 99 heading right, 3 repeats: `run_9f92442d296e`
- n = 6, rightward, gauges at stations 100..199 at t = 20 and t = 50, 3 repeats: `run_824d54fbdbe1`

## Results

1. **Displacement rule.** For uniform n = 3 every paired dipole has displacement 6 (6 of 6 negative flags paired, 5 pairs with clean partners). For n = 4 all 6 are 6. For n = 6, 7, 8 and 12 every pairable dipole has displacement 7 (n = 6: 10 of 11 negative flags paired, all at 7; n = 7: 10 of 10; n = 8: 6 of 6; n = 12: 7 of 8 paired, all at 7). The 6/7 switch lies between n = 4 and n = 5, as G04-P14 proposed. The data do not show a dependence on n within 6 or within 7 for n ≥ 5.

2. **Mirror.** For a leftward kiv over n = 5 (8 of 8 flags paired), each unit moves backward: the dip is at the higher station and the bump 7 stations lower. The displacement magnitude is 7, the same as the rightward case for n = 5.

3. **Conservation per event.** In every run the summed deviation of the region from n is within gauge noise of zero (for example −0.8, +0.0, −2.9 for the three repeats of the three-kiv run, with the sum over 100 stations having noise about 1). Units are moved, not created or lost.

4. **Rate scales with passages.** Mean negative flags per repeat over 100 stations: n = 3, 2.0; n = 4, 2.0; n = 5 (leftward), 2.7; n = 6, 3.7; n = 7, 3.3; n = 8, 2.0; n = 12, 2.7. For n = 6 with three kivs in one run, the rate is 10.7 per repeat, about 2.9 times the single-kiv value. Dipole formation is therefore proportional to the number of kiv passages through a region, at a rate of roughly 2–4 per 100 stations per passage. Pairing becomes ambiguous at high density; a few three-kiv pairs had displacements of 5 or 6 and I count those as unreliable.

5. **Timing (one design, three repeats).** At t = 20 beats the kiv is near station 120 (estimated from tau ≈ 0.89 for n = 6). The dips at stations 100, 113 and 107 (in different repeats) are present by then, and in one repeat the bump at 120 coincides with the kiv position, while bumps at s + 7 for stations the kiv has passed appear before the kiv reaches them. At t = 50 more dipoles are present, all at stations behind the kiv (≤ 155). This is consistent with a dip forming when the kiv passes the donor and the bump forming near the time the kiv reaches the receiver. The sampling is too coarse to fix this; it is a hypothesis.

6. **Context.** G04-P14 proposed that these events could be behind the pattern-dependent transit non-additivity of G04-P04, G04-P06, G04-P07 and G04-P11. A rough first-order estimate using the power-law tau(n) differences suggests that a single displaced unit changes the summed transit by order 1e-3 beat (for uniform regions the net effect of a dip and bump is a second difference of tau). That is about an order of magnitude smaller than the 0.05 beat periodic-pattern effects. If the alternating 4/5 patterns (where a displacement of 7, which is odd, moves a 5 onto a 4 site) change the transit, the effect must come from the parity structure, which I have not tested. I therefore do not claim that dipoles explain the non-additivity.

## Claims and predictions (for later testing)

1. For uniform sarn n, the dipole displacement is 6 for n = 1–4 and 7 for n ≥ 5 (tested here for 3, 4, 5, 6, 7, 8, 12; still untested for n = 9–11 and for n ≥ 13).
2. A leftward kiv moves units backward by the same displacement magnitude (tested for n = 5).
3. The number of dipole events per region scales linearly with the number of kiv passages (tested for 1 and 3 kivs at n = 6, ratio 2.9 ± 0.5).
4. Summed sarn in a region is conserved to gauge noise, after any number of passages.
5. For a single kiv over 100 stations at n = 6, a gauge at t = 20 should show the dips for stations already passed and bumps only at stations passed by the kiv at least 7 stations earlier; a dense time series (every 2 beats) would settle whether the bump forms at the kiv's arrival at the receiver.
6. Repeated passages keep moving sarn: after k kivs the event count is about k times the single-kiv count, so multi-kiv tables (for example the trailing-kiv bias of G02-P07 and G02-P08) should show an sarn-profile dependence that increases with the number of earlier passages. This is a hypothesis that links the dipoles to those earlier results.

## Limits

Only three repeats per design, so event counts have Poisson errors of about 30%. Pairing uses a window (4–9 stations) and is ambiguous in dense runs. The gauge was read at a single time for most designs, so the timing claims rest on one 3-repeat run. The rule that sets d(n) (6 versus 7) is not explained: the threshold between n = 4 and n = 5 could be tied to tau, to the local sarn value, or to an integer rounding of some transit length, and I did not separate these. The closed form of tau(n) is still not identified.
