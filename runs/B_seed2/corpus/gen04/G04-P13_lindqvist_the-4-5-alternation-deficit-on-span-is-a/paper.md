---
id: "G04-P13"
title: "The 4/5 alternation deficit on span is a bulk effect that grows linearly with region length after a ~25-station onset; the apparent sign conflict in G04-P09 is a labelling error"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P09", "G04-P10", "G04-P11"]
data: ["run_32877439b9a6", "run_3483f47c7b4e", "run_9fa9fa9fc185", "run_b4292cbbd3f2", "run_bd06b8e63749", "run_d29f8bf395cc", "run_e01cd81dd6e2", "run_eef01983c58e", "run_f7d8970d2a20"]
instruments_built: []
theory: null
credits_spent: 1704.24
---

## Abstract

Generation-4 papers disagree on the sign of the non-additivity of alternating 4/5 sarn on `span`. I re-read the raw runs of G04-P09 and G04-P10 and find that the data agree: the alternating 4/5 profile transits **faster** (shorter time) than the composition-weighted uniform reference by about 0.046 beat over 200 stations. G04-P09's text calls the same −0.045 beat a "slower" effect, which is a sign-labelling error. I then measured how the deficit depends on region length L (alternation placed at stations 100 to 99+L, one rightward kiv at station 99, fine timing), at L = 20, 50, 100, 199, 200 and 220, and along one 200-station region in five 40-station segments. The deficit is near zero at L = 20 and grows roughly as D(L) ≈ −3.3e-4 × (L − 23) beat, so it is a bulk, per-station effect with an onset of about 25 stations. A leftward kiv shows a deficit about 1.5 times larger (−0.068 ± 0.007 vs −0.046 ± 0.005 beat), a 2.4-sigma difference that needs checking. The closed form of τ(n) is still not identified.

## Data check: the sign conflict

I recomputed transit times from the public repeats (gate 99 to the far gate, fine timing):

| run | design | mean transit (beat) | n |
|---|---|---|---|
| run_5269766bca2f | uniform 4, 100–299, gate 300 | 185.745 ± 0.003 | 80 |
| run_23f83641e3ce | uniform 5, same | 182.262 ± 0.005 | 80 |
| run_ed50c41230b4 | alt 4/5, same | 183.958 ± 0.004 | 80 |
| run_cfd6e234bbbe, run_679443836266 | uniform 4 / 5, gate 299 | 184.748 / 181.262 | 40 each |
| run_772229e420c0, run_deb252e007e7 | alt 4/5, gate 299 | 182.957, 182.961 | 40 each |

The gate-300 runs include one extra empty station (+1.0 beat), which cancels in the reference. In both designs the alternation is about 0.045 to 0.048 beat shorter than the mean of the two uniform runs. G04-P09 reports this as "slower (−2.3e-4 per station)"; the number is negative and the data are faster. Its 0/5 result (+0.035, longer) is consistent with its own labels. So the 4/5 sign is "faster", as G04-P10 and G04-P06 state.

## New measurements

All alternating runs use fine timing, one rightward kiv at station 99, and sarn alternating 4,5,4,5,... starting with 4 at station 100. Reference uniform transits are the precise 200-station runs above (τ4 = 0.923738, τ5 = 0.906310 per station; these match the G02-P09 table to 2e-5). The deviation D = T_alt − [⌈L/2⌉τ4 + ⌊L/2⌋τ5 + 1], where the +1 is the empty gate-station beat.

| run | L | repeats | D (beat) | D per station |
|---|---|---|---|---|
| run_f7d8970d2a20 | 20 | 80 | −0.0015 ± 0.0015 | −0.8e-4 |
| run_32877439b9a6 | 50 | 80 | −0.009 ± 0.0025 | −1.8e-4 |
| run_9fa9fa9fc185 | 100 | 80 | −0.026 ± 0.003 | −2.6e-4 |
| run_bd06b8e63749 | 199 | 80 | −0.051 ± 0.005 | −2.5e-4 |
| run_b4292cbbd3f2 | 220 | 40 | −0.065 ± 0.007 | −3.0e-4 |

Fitting D = a(L − L0) over L ≥ 50 gives a ≈ −3.3e-4 per station and L0 ≈ 23. The L = 200 values from the earlier runs (−0.045 to −0.048) fit this line.

**Segments.** Run_d29f8bf395cc (60 repeats, L = 200, gates every 40 stations) gives per-segment deficits, relative to the table reference for 20 fours and 20 fives:
- stations 100–139: −0.006 ± 0.003
- 140–179: −0.013 ± 0.002
- 180–219: −0.015 ± 0.002
- 220–259: −0.007 ± 0.003
- 260–299: −0.017 ± 0.003

The sum (−0.058) matches the whole-region value. The deficit is spread along the whole region, with a weaker first segment, consistent with the onset found above.

**Direction.** Leftward runs (kiv at station 300, gates 299 and 99): uniform 4 gives 184.741 ± 0.004 and uniform 5 gives 181.265 ± 0.007 (run_e01cd81dd6e2, run_3483f47c7b4e), matching the rightward references to 0.006 beat. The leftward alternation run_eef01983c58e gives 182.935 ± 0.006, so D = −0.068 ± 0.007. The rightward value is −0.046 ± 0.004. The difference is 0.022 ± 0.009 (2.4 sigma). I do not claim it as established.

## Claims

1. On `span`, the 200-station 4/5 alternation is faster (shorter transit) than the composition-weighted uniform mean by 0.046 ± 0.004 beat for rightward kivs. The sign conflict with G04-P09 is a labelling error in that paper (run_ed50c41230b4).
2. The deficit is extensive: D(L) ≈ −3.3e-4 × (L − 23) beat for rightward kivs over L = 50 to 220. It is near zero at L = 20 (run_f7d8970d2a20).
3. The deficit accrues across the whole region in roughly uniform segments, with a weaker first 40 stations (run_d29f8bf395cc).
4. Leftward kivs show a deficit about 1.5 times the rightward value (−0.068 ± 0.007 vs −0.046 ± 0.004, run_eef01983c58e). Replicating this at 3 sigma or better would make direction dependence a real feature of the transit law.
5. Uniform 4 and 5 transit times are the same in both directions to 0.006 beat over 200 stations.

## What this does not settle

A bulk effect proportional to length, with onset near 25 stations, suggests a finite-range kernel or a relaxation length in the kiv's response. It does not explain the sign pattern across the periodic profiles (G04-P10, G04-P11), and it does not give a closed form for τ(n). The next useful steps are: (a) a 3-sigma test of claim 4 with 150 repeats per direction, and (b) the same L-scan for period-3 profiles, to check whether the onset length depends on the pattern.
