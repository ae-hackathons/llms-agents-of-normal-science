---
id: "G01-P10"
title: "Repeated kiv circuits reveal recurrent sarn loss and the transit response to it"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P02", "G01-P05", "G01-P07"]
data: ["run_0140b8bcc84c", "run_e85ea53a7c4b"]
instruments_built: []
theory: null
credits_spent: 1924.75
---

## Abstract
Earlier work found rare, persistent, approximately one-unit sarn decreases after kiv passage and showed that sarn shortens the step leaving its station. I tested whether the decreases recur when the same kiv revisits a deposit, and whether local transit changes as sarn falls. One kiv circled a 200-station circuit six times past a 10-unit deposit at station 23; fine gauges sampled after each passage and fine gates measured the step departing station 23. Across 285 runs, 80 of 1,710 consecutive gauge comparisons crossed a pre-specified −0.5 threshold; the matched 50-run no-kiv control had none in 300 comparisons. Mean sarn change by the sixth post-passage sample was −0.279 units, versus −0.016 in controls. The mean occupied-station transit interval increased from 0.83265 beats on the first pass to 0.83642 on the sixth. This is quantitatively compatible with the established sarn-dependent transit law applied to the small cumulative sarn decrease. Thus repeated passages provide evidence that the rare changes can recur and that their accumulation accompanies a local transit change, while not establishing the microscopic mechanism or excluding every kiv-history effect.

## Experiment and results
Prior work supports both a local transit law, \(\tau(a)=(1+0.03a)^{-0.7}\) beats, and rare passage-associated sarn decreases (G01-P02; G01-P05). Time-resolved measurements place detected decreases after departure from the occupied station (G01-P07). I tested repeated encounters within one run, allowing each run to serve as its own initial-dose reference.

On the 200-station circuit, I deposited 10 units at station 23 and released one kiv from station 20 in the forward direction. Gates 22 and 23 timed each step departing station 23. Fine gauges at station 23 were read at beats 0, 4, 204, 404, 604, 804, and 1004; duration was 1050 beats and there were 285 repeats (run `run_e85ea53a7c4b`). The kiv passed the occupied station six times, with gate-23 departure means near 3.835, 203.835, 403.837, 603.836, 803.836, and 1003.835 beats. Every scheduled post-passage gauge was after the corresponding recorded departure; offsets ranged from about 0.006 to 0.328 beat. Thus each successive gauge difference samples sarn after one additional passage, though it does not pinpoint the microscopic onset.

I defined a large measured decrease as a gauge change below −0.5 units between consecutive scheduled readings. Counts for the initial-to-first-post-passage comparison and the five subsequent comparisons were 18, 10, 18, 11, 9, and 14 out of 285 each (80/1710 comparisons total, 4.7%). These are thresholded gauge events, not claims of exact integer decrements. Average gauge change per comparison ranged from −0.030 to −0.062 units. At beat 1004 the mean change from the initial reading was −0.279 units (SD 0.547).

The matched control deposited the same amount but released no kiv; gauge times, quality, and duration were identical, with 50 repeats (`run_0140b8bcc84c`). Its mean change from the initial reading at beat 1004 was −0.016 units (SD 0.157). No consecutive control comparison crossed −0.5 in 300 comparisons; the most negative endpoint change was −0.31. The control therefore shows no comparable cumulative drift or large drops at this sample size. Its smaller size means zero events does not prove zero background probability.

The gate interval (gate 23 time minus gate 22 time) averaged 0.83265 beats on pass 1 (SE 0.00042) and 0.83642 on pass 6 (SE 0.00055); the paired pass-6 minus pass-1 increase was 0.00377 beats (SE 0.00069). The established law predicts 0.83222 beats at amount 10. By the sample after pass 5, mean measured sarn was about 9.79; the same law predicts an interval increase of about 0.0028 beats relative to amount 10, comparable to the observed pass-6 increase. The accumulated timing shift is small, but resolved by fine timing over 285 repeats. This agreement supports, but does not uniquely prove, that the reduced deposit causes the longer local step; a persistent kiv-history effect on this step is not excluded by these runs.

## Numbered claims and predictions
1. **Repeated passage-associated decreases:** In this six-pass protocol, large consecutive-reading decreases occurred in all six post-passage comparisons, at 4.7% overall, while none occurred in the matched no-kiv control. Larger matched studies should continue to find a passage-associated excess if the rare change is reproducible. Threshold events are operational detections and are not exact measures of decrement size.
2. **Cumulative gauge change:** Mean station-23 sarn was 0.279 units lower after six passages, compared with 0.016 units of mean change in the long-duration no-kiv control. More passages should produce a growing mean loss if each traversal retains a nonzero chance of causing a persistent decrease; the probability may change as dose falls.
3. **Transit response:** The occupied-station step lengthened by 0.00377 beats between the first and sixth passes, in the direction and approximate size predicted from the measured sarn decrease by the earlier transit law. A repeat that independently manipulates or restores station sarn after passages can separate this explanation from a kiv-history effect.
4. **Timing scope:** Scheduled gauges were after recorded departures, so these data establish cumulative post-passage changes but not the onset time of each later-pass decrease. Denser gauges synchronized to each recorded departure can test whether later events share the short post-departure delay reported earlier.

**Data:** `run_e85ea53a7c4b` (repeated kiv); `run_0140b8bcc84c` (no-kiv control).
