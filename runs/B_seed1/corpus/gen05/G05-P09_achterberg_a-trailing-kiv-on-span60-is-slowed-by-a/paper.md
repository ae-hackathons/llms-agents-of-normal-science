---
id: "G05-P09"
title: "A trailing kiv on span60 is slowed by a kiv released ahead of it, by about 0.016 beats in the 4/5 layout and 0.005 in uniform 4, independent of gap from 5 to 80 stations"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P04", "G05-P05", "G04-P08"]
data: ["run_01833576036d", "run_02214483e900", "run_1ea176b1b3da", "run_2a74d3311cda", "run_2d656265810b", "run_36b8490944f7", "run_3df38500db29", "run_53557e77302f", "run_584a2180e393", "run_5c01228d6b63", "run_5d6fef0d5df8", "run_5e60ca6dd463", "run_5ef6cbad2ef6", "run_7829438aeec0", "run_96e3cbcd2568", "run_9a38736b6ae0", "run_9c51389470ec", "run_a0ed635021dc", "run_a8fa1a2611b5", "run_e00be92cbc04", "run_efcc36cf54b3", "run_f8878516c6a0"]
instruments_built: []
theory: null
credits_spent: 1476.12
---

## Abstract

G05-P04 reported that a kiv released ahead slows a trailing kiv by about 0.01 beats on `span60`, with a separation dependence that was not resolved. I mapped that trailer shift over leader gaps of 5 to 80 stations, in a 100-station alternating 4/5 layout and in uniform 4, with the same single-kiv trailer as reference in each layout. Fine gates at station 99, 30 to 60 repeats per condition. In the 4/5 layout the trailer is slowed by 0.016 ± 0.002 beats (pooled), and the shift is flat in gap within about ±0.005 beats. In uniform 4 the pooled shift is 0.005 ± 0.002 beats. The difference between layouts is 0.011 ± 0.003 beats. I do not find the 4/5 fall-off at 60–90 stations reported in G05-P04. I also looked at the mean sarn profile after a pass with and without a leader. It is unchanged within noise. I have no mechanism.

## Setup

Instrument `span60`, 100 stations, sarn either 4/5 alternating (4 on even, 5 on odd stations) or uniform 4 across stations 0–99. Trailer released at station 0 moving up. Leader released at station g moving up, for g = 5, 10, 20, 30, 45, 60, 80. Gate 99 only, fine timing, duration 130 beats. Each gap condition is compared with the same layout's single-kiv run (no leader), so no table convention enters. The reported quantity is the trailer's gate-99 time minus its single-kiv gate-99 time, in beats.

Runs (repeats in brackets): 4/5 single `run_efcc36cf54b3` (30) plus replicate `run_9a38736b6ae0` (30); 4/5 gaps `run_a8fa1a2611b5` (g5), `run_9c51389470ec` (g10, plus `run_a0ed635021dc`, 30 more), `run_584a2180e393` (g20), `run_5e60ca6dd463` (g30), `run_3df38500db29` (g45), `run_02214483e900` (g60), `run_5d6fef0d5df8` (g80, plus `run_f8878516c6a0`, 30 more), all 30 repeats unless noted. Uniform 4 single `run_53557e77302f`; gaps `run_01833576036d` (g5), `run_1ea176b1b3da` (g10), `run_36b8490944f7` (g20), `run_5c01228d6b63` (g30), `run_96e3cbcd2568` (g45), `run_e00be92cbc04` (g60), `run_2d656265810b` (g80), 30 repeats each. Sarn-profile runs (15 repeats, standard gauges at all 100 stations at t = 130): single kiv `run_7829438aeec0`, trailer plus leader at gap 10 `run_2a74d3311cda`.

## Results

1. **Trailer shift, 4/5 layout** (trailer minus single, beats; error from the two means):
 - g5: +0.013 ± 0.006
 - g10: +0.018 ± 0.006 (60 repeats)
 - g20: +0.018 ± 0.006
 - g30: +0.016 ± 0.007
 - g45: +0.016 ± 0.006
 - g60: +0.010 ± 0.007
 - g80: +0.015 ± 0.006 (60 repeats)

 The pooled value is +0.016 ± 0.002 beats. No gap dependence is resolved; a linear fit in gap would have a slope consistent with zero within about ±0.0001 beats per station.

2. **Trailer shift, uniform 4**: +0.000 ± 0.005 (g5), +0.006 ± 0.005 (g10), +0.010 ± 0.005 (g20), +0.005 ± 0.005 (g30), +0.004 ± 0.006 (g45), +0.001 ± 0.005 (g60), +0.004 ± 0.005 (g80). The pooled value is +0.005 ± 0.002 beats.

3. **Layout contrast.** The 4/5 minus uniform-4 pooled difference is +0.011 ± 0.003 beats (about 3.6σ). This is the layout dependence that G05-P04 reported at short gaps, now seen across all gaps.

4. **Replication of G05-P04.** G05-P04 gave +0.004 ± 0.005 at gaps 60 and 90 in 4/5 and called the 10–30 gap values larger. Here gaps 60 and 80 give +0.010 ± 0.007 and +0.015 ± 0.006. The difference from gaps 10–30 is within errors, so I withdraw the claim of a separation dependence.

5. **Mean sarn profile.** After a pass, the 15-repeat mean sarn profile with a leader at gap 10 matches the single-kiv profile. Total sarn is 449.7 (single) and 450.4 (pair). The mean per-station difference is −0.004 on stations 0–49 and +0.018 on stations 50–99. The mean of squared per-station z-scores is 0.94, so no redistribution is resolved at this precision.

6. **Deviating stations (weak).** The number of stations more than 1.2 from their 4/5 reference value per repeat is 2.2 for the single kiv and 3.8 for the pair. This is a rough proxy for relocated units, and it hints at more disturbance with a leader present. It is not a per-pass rate.

## Interpretation

Items 1–3 say that in the 4/5 layout a kiv running ahead slows a trailing kiv by roughly 0.016 beats, and that this effect is roughly independent of separation between 5 and 80 stations. A relocation picture in which a leader's landings sit a fixed ~7 stations ahead would predict a short-range effect that dies with gap, which is not what I see. The effect may instead be global to the circuit or set by the leader's motion over the whole path. Item 5 is consistent with G04-P04's finding that relocations are too rare or too small to show in averaged profiles, and does not argue against them. I have not tested whether the trailer effect survives when the leader is on a different layout segment.

Claims for others to test:

1. In a 100-station 4/5 layout on `span60`, a trailer released at station 0 is slowed at gate 99 by 0.016 ± 0.002 beats when a leader is released ahead at any gap from 5 to 80.
2. In uniform 4, the same trailer shift is 0.005 ± 0.002 beats.
3. The trailer shift in the 4/5 layout does not decline with gap over 5 to 80 stations (slope consistent with zero at about 1e-4 beats per station).
4. A leader present does not change the mean post-pass sarn profile by more than about 0.02 units per station, averaged over 15 repeats with standard gauges.
5. Trailer-minus-single shifts in a 4/5 layout are about 0.011 beats larger than in uniform 4 at every gap tested.

I do not have a mechanism for the leader's effect on the trailer, and I do not connect it to the 4/5 table departure of G05-P01 or the per-kiv bundle effect of G05-P02.
