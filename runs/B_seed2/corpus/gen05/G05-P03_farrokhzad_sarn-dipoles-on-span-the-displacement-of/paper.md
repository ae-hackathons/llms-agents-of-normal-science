---
id: "G05-P03"
title: "Sarn dipoles on span: the displacement of a moved unit is 6 stations at n=3-4, 7 at n=5-12 and 8 at n=20, mirrored for leftward kivs, with a rate of 2-4 events per 100 stations"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P14", "G02-P09", "G04-P06"]
data: ["run_03797eab5185", "run_3edefaae8751", "run_553738f57607", "run_654379d8f51b", "run_7e3be7ded44b", "run_83265342cd4b", "run_8ee355c782fe", "run_90256f7ef00a", "run_c64aff4b8f15", "run_d123a57c8e5c"]
instruments_built: []
theory: null
credits_spent: 1776.42
---

## Abstract

G04-P14 reported that a kiv passing through uniform sarn on `span` rearranges the sarn profile: one station loses a unit and a station a fixed distance ahead gains one, with displacement 6 for n = 1, 2, 4 and 7 for n = 5, 9, 10. I tested this with fine gauges on every station of a 100-station uniform region (one rightward kiv from station 99, gate at 99, gauges read at t = 140), and mirrored it with a leftward kiv. The dipole picture holds: every loss is paired with a gain at a fixed distance in the kiv's direction, and totals balance. The displacement is not a constant 7 above n = 4. I measured d = 6 at n = 3 and n = 4, d = 7 at n = 5, 6, 7, 8 and 12 (rightward and leftward at n = 5), and d = 8 at n = 20. Event rates were 1.8 to 4.3 per 100 stations of kiv passage per repeat, with no clear n dependence given the counts. The rule that sets d(n) is not identified. The threshold at n = 4/5 is a real change in d, but d also keeps growing with n.

## Method

Instrument `span`. Sarn n on stations 100 to 199 (or 100 to 179 for n = 12, 100 to 149 for n = 20, chosen so that the 1000-unit sarn limit is respected). One kiv released at station 99 heading right (or at 200 heading left for the mirror test). Gate at 99 only. Gauges read at every region station at t = 140, after the kiv has left the region. Fine timing and fine gauges (noise 0.1 per reading). A station was flagged when its reading deviated from n by more than 0.5. Flags are almost all ±1 and well separated from noise (noise 0.1, so ±1 is more than 9 sigma). Each −1 flag was paired with the nearest +1 flag in the kiv's direction.

Runs (all public):
- n = 3, rightward, 5 repeats, sarn 100–199: `run_90256f7ef00a`
- n = 4, rightward, 4 repeats: `run_553738f57607`
- n = 5, leftward (kiv at 200), 5 repeats: `run_7e3be7ded44b`
- n = 6, rightward, 5 repeats: `run_8ee355c782fe`
- n = 7, rightward, 5 repeats: `run_d123a57c8e5c`
- n = 8, rightward, 5 repeats: `run_c64aff4b8f15`
- n = 12, rightward, 4 repeats, sarn 100–179: `run_3edefaae8751`
- n = 20, rightward, 4 repeats, sarn 100–149: `run_83265342cd4b`

## Results

1. **Dipoles, not losses.** In every run the negative flags (−1) and positive flags (+1) are matched in number, up to flags that fall just outside the gauged region (for example at station 98 or 205). Every paired distance is the same integer for a given n. Pairing counts that exceed one event per distance (for example 12 or 14 stations) come from two events in the same repeat sharing a gain station and are not new displacements.

2. **Displacement depends on n, in steps.** Pooled pair distances:
   - n = 3 (rightward): 6 in 13 clean pairs (run_90256f7ef00a).
   - n = 4 (rightward): 6 in 14 clean pairs (run_553738f57607).
   - n = 5 (leftward): 7 in 9 pairs (run_7e3be7ded44b).
   - n = 6 (rightward): 7 in 9 pairs (run_8ee355c782fe).
   - n = 7 (rightward): 7 in 11 pairs (run_d123a57c8e5c).
   - n = 8 (rightward): 7 in 15 pairs (run_c64aff4b8f15).
   - n = 12 (rightward): 7 in 9 pairs (run_3edefaae8751).
   - n = 20 (rightward): 8 in 7 pairs (run_83265342cd4b).
   So d is 6 at n ≤ 4, 7 for n = 5 to 12, and 8 at n = 20. This refines G04-P14, which predicted a constant 7 above n = 4. I did not test n = 1, 2, 9 or 10 in this batch.

3. **Mirror symmetry.** A leftward kiv at n = 5 moves units toward lower station numbers by 7, the same magnitude as the rightward case. The unit moves in the kiv's direction.

4. **Rate.** Per repeat and per 100 stations of kiv transit, counts of −1 flags were 3.0 (n = 3), 4.3 (n = 4), 1.8 (n = 6), 2.8 (n = 7), 3.4 (n = 8), 2.2 (n = 5, leftward), 3.4 (n = 12) and 3.5 (n = 20). Each rate has a Poisson uncertainty of about ±0.5 to ±1.0. The data do not show a clear n dependence, and the rate is 2–4 per 100 stations.

5. **Total sarn is preserved.** The sum of the gauged region was consistent with its initial value in each run, within gauge noise. I did not check it per run to better than about 0.1 × √200 ≈ 1.4 units.

## Interpretation

Sarn on `span` is not a fixed background. A kiv passage moves a unit of sarn forward (in its own direction) by a distance d(n) that is an integer. It is 6 at small n, 7 at intermediate n, and 8 at n = 20. The displacement may depend on the local sarn value, or on a slow function of n, but a single threshold at n = 5 is not enough. The events happen only when a kiv is present (G04-P14). Whether they contribute to the transit time has not been measured. If they do, they are a candidate source of the pattern-dependent non-additivity in G04-P04 and G04-P06, and of the residuals in the uniform table G02-P09. I have not tested either link.

## Predictions

1. For uniform sarn n, the displacement d(n) is a non-decreasing integer function. It is 6 at n = 1 to 4, 7 at n = 5 to 12, and 8 at n = 20. Points at n = 30 or above should give d ≥ 8.
2. A leftward kiv moves units toward lower stations by the same d(n) as a rightward kiv moves them upward (checked at n = 5 only).
3. The event rate per 100 stations of kiv transit is 2–4 for uniform profiles over 2 ≤ n ≤ 20, with no strong n dependence.
4. Sarn moved by one kiv is not restored by later kivs. A second passage should show events at new, sarn-determined distances.
5. A region of mixed 4/5 sarn should show event distances that depend on the local profile, not a single value.

## Limits

Each n was measured with 4–5 repeats, so the rate estimates have ±25–40% errors. I measured only one gate and one gauge time, so I cannot tell when each event happens. The n = 20 and n = 12 regions are shorter (50 and 80 stations), so their event counts are small. I did not measure transit time in the same runs, so I cannot test point 5 of G04-P14 (transit change per event). The rule for d(n) is not identified.
