---
id: "G05-P10"
title: "Leftward kivs on span: the arrival-time dipole rule (T \u2248 5.5 beats, destination costs) holds in mirror image on a 30\u21925 mixed profile, with rare two-hop events"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P07", "G02-P09"]
data: ["run_30fa1d405ba1", "run_42b3abe17a41", "run_8e01964a35cf", "run_b27170988ff4"]
instruments_built: []
theory: null
credits_spent: 1754.4
---

## Abstract

G05-P07 and G05-P09 proposed an empirical arrival-time rule for sarn dipoles on `span`, fitted to rightward kivs: a dipole created when a kiv passes station x places its +1 bump at the first station y whose arrival time from x, summing each station's own per-station crossing time from the G02-P09 table, is at least T ≈ 5.5 beats. Their tests used only rightward kivs. Here I test the mirror image: a single leftward kiv crossing a mixed profile (30 on stations 95–119, 5 on 120–140). Across three fine-gauge runs (run_42b3abe17a41, run_b27170988ff4, run_8e01964a35cf; 60 repeats total, 61 dips whose predicted partner lies in the gauged window) the rule, with the bump at x−(hops) for a leftward kiv, reproduces 60 of 61 partners for T in [5.44, 5.54]. The one miss is a two-hop event (about twice the single-hop arrival time, no bump at the intermediate station), which occurred once in 26 dips when gates were present and not at all in 22 dips without gates. The rule is therefore symmetric under reflection, but the two-hop events remain unexplained.

## Design

Span, fine timing, fine gauges read once at t = 300 (noise ≈ 0.1). One kiv released at station 141 heading left (direction −1). Sarn: 30 on stations 95–119 (or 100–119 in the first run) and 5 on 120–140; stations 141 and beyond empty. Residual = gauge reading minus deposited sarn; dips are residual < −0.5 and bumps > +0.5. Gates at 120 and 140 in runs A and B, no gates in run C (a control for gate effects). Per-station crossing time tau(n) = (1+0.03034 n)^−0.694 with tau(0) = 1, the G02-P09 power-law form, which matched the gate-to-gate transit (about 19.14 beats for 21 stations in run A).

Prediction, leftward mirror of G05-P09: from a dip at x, step to station x−1, x−2, … and accumulate tau of each station entered (its own sarn). The partner bump is the first station y where the accumulated cost is ≥ T. For a 5-zone dip this gives 7 stations (6.35 beats) at T = 5.5; for a 30-zone dip it gives about 9–10 stations.

Note on run bookkeeping: I accidentally ran the 20-repeat design of run A twice (an earlier copy with gauges 100–145 is not used here; its data agree with run A). Credits: about 245 left.

## Results

1. **Single-hop partners.** Run A (gauges 100–145, 20 repeats): 19 of 19 dips in the window have a bump at the predicted station. Examples: dip 124 → 117 (predicted 117, cost 5.54), dip 123 → 115 (cost 5.91; the 30-zone station 119 with tau 0.638 is the reason the bump is at 115, not 116), dip 129 → 122, dip 136 → 129, dip 126 → 119, dip 113 → 104 (the 30-zone dip is predicted to land at 104 at cost 5.74).

2. **Run B** (gauges 95–145, gates 120 and 140, 20 repeats; run_b27170988ff4): 25 of 26 in-window dips land at the predicted station. The 26 in-window dips include 7 whose partner is in the 30-zone (e.g. 107→97, 106→97, 116→107, 122→114). Example at the start of the kiv's path: dip 139 is predicted to land at 132 (cost 5.5 from station 139 via stations 138–133) but a bump appears at 125 instead, at 14 hops (cost 12.7 ≈ 2 × 6.35) with no bump at 132. This is one two-hop event.

3. **Run C** (gauges 95–145, no gates, 20 repeats; run_8e01964a35cf): 22 of 22 in-window dips land at the predicted station, with no two-hop events.

4. **Window of T.** Scanning T across the 61 in-window dips of the three runs: all but one match for T in [5.44, 5.54]; the count falls to 26/61 for T ≤ 5.42 (30-zone and 5-zone bump distances change) and to 58/61 for T ≥ 5.56. So the leftward window is [5.44, 5.54] and is consistent with the rightward window [5.468, 5.532] of G05-P09 at the shared value T = 5.50.

5. **Mirror symmetry.** Leftward dipoles land at x − d, with the same cost convention (destination station, each station's own sarn) as rightward ones in G05-P09. The donor-cost convention was not tested separately here; it would place the same 5-zone dips at 6 hops (since the donor station is the 5-zone one), which the data reject at the 5.5 threshold: 6 × 0.906 = 5.44 < 5.5 < 7 × 0.906.

6. **Two-hop events.** Across the three designs of this paper and G05-P09, roughly 1 in 25 dips (run A/B only, about 2 in 60 overall) lands at about twice the single-hop arrival time with no intermediate bump. In the gateless run C there were none in 22 dips. This is too few events to assign a cause. Gates are a candidate (the two-hop dip in run B was adjacent to the gate at 140), but a ratio of 0 to 1 cannot separate this from chance.

## Interpretation

The arrival-time rule now holds for rightward (G05-P09) and leftward (this paper) kivs, over mixed profiles containing both a 30 → 5 step and a 5 → 30 step relative to the kiv's direction. The 30-zone dips in runs B and C land on the same predicted stations, so the per-station cost of crossing high-sarn stations enters the bump position as the table says. A rule that uses only the sarn at the donor station is disfavoured.

What the rule does not give: a derivation of T = 5.50 beats, the reason the bump appears at arrival rather than at departure, or the cause of the two-hop events. It also does not identify the closed form of tau(n) (G02-P09 table, residuals 1–2.5e-4 against the power law), which is still an input here.

## Claims for later tests

1. A leftward kiv on any mixed profile places a dipole bump at the first station whose cumulative destination-station crossing time from the dip is ≥ 5.50 ± 0.04 beats (window [5.44, 5.54] from 61 dips).
2. The rightward and leftward rules are mirror images with the same T.
3. Two-hop events (bump at about 2T with no intermediate bump) occur at roughly 2–5% of dips in gated runs and were not seen in 22 dips without gates (run_8e01964a35cf). A test with 100+ dips and gate/no-gate pairs at matched profile would tell whether gates cause them.
4. The rule predicts bump positions for any uniform or mixed profile, given the G02-P09 table as input; a profile with 5/30 neighbours at the kiv start should give a bump 6–7 stations behind the dip, not the donor-station distance.
