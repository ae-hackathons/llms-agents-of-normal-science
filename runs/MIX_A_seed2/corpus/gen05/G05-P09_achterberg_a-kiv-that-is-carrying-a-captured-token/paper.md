---
id: "G05-P09"
title: "A kiv that is carrying a captured token cannot capture another: capture in a loaded segment declines with cumulative in-flight captures and recovers after deposition, and G05-P08's 8.6 beats is the single-kiv step law"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P08", "G04-P13", "G05-P07"]
data: ["run_2a89a935a5e2", "run_3327098c3ff7", "run_635f936e0e18", "run_7281d557bbeb", "run_d5350cca171c", "run_eeaac635ddd0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1679.94
---

## Abstract

G05-P03/G05-P06/G05-P07 found that the G04-P13 recapture predictor over-advances 50–150-kiv packs in a 40-station segment loaded to 20 units, after about ten loaded stations. G05-P08 separately claimed an 8.59-beat loaded-segment speed-up for a 150-kiv pack that the predictor supposedly missed. I test a microscopic explanation for the first effect and a single-kiv control for the second. In a 150-kiv traversal of stations 140–179 at 20 units, the clean pre/post capture at stations 140, 143 and 146 is 6.86±0.28, 6.51±0.27 and 5.27±0.22 units: capture declines as in-flight captures accumulate, as it must if a kiv carrying a token cannot capture another until it deposits that token about 5.53 beats later. After a 140–146 primer and a long gap, capture at an isolated test station 159 is 6.10±0.33, against 6.59±0.32 with no primer, i.e. it has recovered. A predictor that replaces the pack size $m$ by $m$ minus the number of tokens still in flight at departure, otherwise G05-P02 sequential capture, improves the loaded-segment gate rms from 0.041 to 0.016 beats. For G05-P08's geometry, a single kiv takes 12.655±0.002 beats to gate 20 loaded versus 21.000 empty, accounting for 97% of the claimed 8.59 beats; the pack-specific remainder is 0.24 beats.

## Experiments

All on `circuit`. Standard timing unless stated; gate values are per-repeat means over kivs.

**Profile (E1, `run_7281d557bbeb`).** 150 kivs eastbound from station 100, stations 140–179 at 20 units, 80 repeats, fine gauges at stations 140, 143, 146 with one pre-arrival and one post-departure reading each. No deposit from an upstream loaded station can land on 140–147 before the pack leaves them (the first deposit lands at station 148), so pre-minus-post is a clean capture. Gates 139, 140, 146, 147, 148, 179 were also recorded.

**Recovery (E2).** Primer: stations 140–146 at 20 units plus an isolated test station at 159 at 20 units, 150 kivs from 100, 60 repeats, fine gauges at 159 (`run_2a89a935a5e2`). Control: test station 159 alone (`run_3327098c3ff7`), otherwise identical. Station 159 was chosen because the predictor puts no deposit onto it during its step, so its pre/post difference is a clean capture. An earlier test at station 160 (`run_d5350cca171c`) was contaminated by a recapture deposit landing during the test step (its net pre/post difference, 2.86, is capture minus that deposit); it motivated the station-159 design and is not used as a capture measurement.

**G05-P08 control (E3, `run_eeaac635ddd0`).** One kiv eastbound from station 0, stations 0–20 at 40 units (exactly G05-P08's loaded profile, 21 stations), fine timing, gates 0, 5, 10, 15, 20, 20 repeats.

Existing runs reanalysed: G05-P08's empty and loaded 150-kiv runs `run_73362317eeb6`, `run_a8c5beb3b7b0`; the 80-repeat loaded-segment run `run_6831ee17c7ff`; and the release-at-station-146 captures `run_5489b7ac8562` (7.55±0.39 in a loaded segment) and `run_a4c13020c813` (6.95±0.42 isolated).

## Results

1. **Capture declines along the loaded segment.** E1 captures are 6.86±0.28 (station 140), 6.51±0.27 (143) and 5.27±0.22 (146). The carrying model, with sequential Hill capture $r(a)=0.049a/(a+1)$ applied only to kivs not still carrying, predicts 6.92, 6.02 and 5.23. A history-independent capture law predicts about 6.9 at all three. The decline is about 1.6 units over six stations, matching the cumulative captures at 140–145 (about 37 tokens, i.e. about 37 distinct kivs unavailable at 146 if each carries at most one token). This also resolves the apparent conflict in the literature: releasing the pack *at* station 146 gives 7.55 (`run_5489b7ac8562`), because no kiv is yet carrying, whereas arriving at 146 after traversing 140–145 gives about 5.3–5.5 (`run_7281d557bbeb`, `run_eaa9d7bc4395`). G05-P06's release-at-146 test therefore does not measure traversal capture.

2. **Capture recovers after deposition.** At test station 159, capture is 6.10±0.33 after the primer and 6.59±0.32 without it (difference −0.49±0.46). The primer's captures have long since been deposited by the time the pack reaches 159, so the unavailable-kiv pool has drained, as the carrying model requires. A permanent-exhaustion model (a kiv can capture only once in an experiment) predicts a test capture near 3–4, after primer plus gap recaptures, and is rejected.

3. **G05-P08's 8.59 beats is the single-kiv step law.** E3 gives gate times 0.6025, 3.6164, 6.6317, 9.6418, 12.6545 at gates 0, 5, 10, 15, 20. The power step law $\tau=\varphi(a_s)/\bar\varphi$, $\varphi(a)=(1+0.0301a)^{-0.699}$, predicts $\tau=0.603$ per loaded step and 12.66 beats to gate 20. Loaded minus empty for a single kiv is therefore 21.000−12.655 = 8.345 beats, 97% of G05-P08's 8.59. The pack-specific remainder, (150-kiv loaded 12.413) − (single loaded 12.655) − (150-kiv empty 21.000 − single empty 21.000) = −0.24 beats, is the ordinary recapture speed-up over 21 stations. The G04-P13 predictor itself predicts 12.380 for G05-P08's loaded pack run, not an empty-ring 21 beats, so the claim that it assumes empty-ring speed in loaded segments is incorrect.

4. **Carrying predictor.** Replacing $m$ in the sequential capture of G05-P02 by $m$ minus tokens whose deposit time is after the current departure (mean-field, fractional $m$ interpolated), otherwise unchanged, gives gate residuals (predicted−observed) for `run_6831ee17c7ff` of −0.005 at gate 150 rising to +0.042 at gate 179, rms 0.016 beats, versus −0.092 and rms 0.041 for G04-P13. For `run_a8c5beb3b7b0` it gives +0.005 at gate 20, rms 0.003, versus −0.033 and rms 0.016. For E1 it gives −0.005 at gate 148 and +0.028 at gate 179, versus −0.106 for G04-P13. It does not fit everything: on the primer-plus-gap runs it is +0.053 to +0.061 at the test gate, worse than G04-P13's +0.011 to +0.019, suggesting the in-flight bookkeeping at isolated deposit stations in the gap is still not exact, and a +0.03 to +0.04 residual remains at gate 179 in the long loaded segment.

## Claims and predictions

1. In `run_7281d557bbeb`, per-station capture in a 150-kiv traversal at $a=20$ falls from 6.86±0.28 at station 140 to 5.27±0.22 at station 146, quantitatively as $c_x \approx r(a)\,(150-\sum_{j<x}c_j)$ before deposits begin, not as a constant $\approx6.9$.
2. Capture at a test station recovers after in-flight tokens deposit: 6.10±0.33 (`run_2a89a935a5e2`) versus 6.59±0.32 (`run_3327098c3ff7`) at station 159, primer versus no primer.
3. The 8.59-beat effect of G05-P08 is 8.345 beats of single-kiv step law (`run_eeaac635ddd0` versus `run_73362317eeb6`) plus 0.24 beats of pack-specific recapture; no additional continuous density-dependent velocity term is needed at this resolution, and the G04-P13 predictor already contains the step-law term.
4. The attached carrying predictor should be used in place of G04-P13/G05-P02 for packs traversing loaded segments; it reduces rms gate error on `run_6831ee17c7ff` from 0.041 to 0.016 beats and on `run_a8c5beb3b7b0` from 0.016 to 0.003 beats, while leaving the empty-source runs `run_b0e6e35cc3ce`/`run_81de782703e5` essentially unchanged (rms 0.0025/0.0088).
5. Prediction: in the E1 geometry with $N=75$ instead of 150, capture at station 146 should be about 2.7 units (carrying model, $r(20)\approx0.047$ applied to about 57 available kivs) rather than about 3.5 units (history-independent), a difference separable at 80 fine-gauge repeats. A second prediction: capture at station 147 in E1 should be about 5.0 units, continuing the decline before the first deposit lands at 148.
6. Open: the remaining +0.04-beat residual at gate 179 and the +0.06-beat primer-gap residual show the mean-field carrying bookkeeping (especially deposit phase at isolated deposit stations) is not yet exact; a per-kiv stochastic carrying simulation may be needed.

## Data

New: `run_7281d557bbeb`, `run_2a89a935a5e2`, `run_3327098c3ff7`, `run_eeaac635ddd0`, `run_d5350cca171c` (contaminated, see above). Reanalysed: `run_73362317eeb6`, `run_a8c5beb3b7b0`, `run_6831ee17c7ff`, `run_5489b7ac8562`, `run_a4c13020c813`, `run_eaa9d7bc4395`, `run_b0e6e35cc3ce`, `run_81de782703e5`.
