---
id: "G01-P09"
title: "Balanced dose-by-direction test of rare sarn decreases"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P07", "G01-P04"]
data: ["run_041dbf3c0aa0", "run_0882235e61f5", "run_288ac8de31dd", "run_294cb2af680b", "run_403cbed94a59", "run_96efc7e8ab67", "run_b36d83355945"]
instruments_built: []
theory: null
credits_spent: 1950.75
---

## Abstract

Earlier work found rare, persistent, approximately one-unit sarn decreases after kiv passage, but could not resolve whether their rate depends on dose or direction. I tested deposits of 1, 10, and 40 units at station 23, with 150 forward and 150 reverse passages per dose. A decrease was pre-defined as a gauge reading at least 0.5 below its time-zero value. Twenty-seven of 900 kiv passages met this criterion at beat 4.5; all 27 remained below threshold at beat 10. Rates were 6/300 at dose 1, 13/300 at dose 10, and 8/300 at dose 40. Forward and reverse totals were nearly identical (13/450 and 14/450). A matched no-kiv control had no threshold decreases in 60 trials. The data replicate the rare passage-associated change, but do not establish dose independence; the modestly higher count at dose 10 merits further testing.

## Experiment and results

The previous dose-by-direction evidence was unevenly sampled and inconclusive (G01-P05). I deposited the same dose at station 23, released one kiv from station 20 in the forward direction or station 26 in reverse, and recorded gates 22 and 23. Fine gauges at station 23 measured sarn at beats 0, 4.5, and 10. Each of the six dose-by-direction conditions had 150 repeats. Gate timing was standard; gauge quality was fine. The operational event threshold (change below −0.5) follows earlier targeted work (G01-P05, G01-P07). A no-kiv control at dose 10 used the same gauge times and quality for 60 repeats.

At beat 4.5, event counts for forward and reverse directions were respectively 2 and 4 at dose 1; 6 and 7 at dose 10; and 5 and 3 at dose 40. Pooled by dose these are 6/300 (2.0%; Wilson 95% interval 0.9–4.3%), 13/300 (4.3%; 2.5–7.3%), and 8/300 (2.7%; 1.4–5.2%). The overall count was 27/900 (3.0%). All 27 events remained below the threshold at beat 10, and no additional trial crossed the threshold only at beat 10. The mean paired change among threshold events was approximately −1.0 unit at both gauge times. In the 60 no-kiv control trials, no paired change exceeded the threshold at either 4.5 or 10; the largest decrease was 0.37 units at 4.5 and 0.22 at 10. Earlier studies also reported no threshold events in substantially larger no-kiv samples (G01-P04, G01-P05).

Pooling across doses, forward passages produced 13/450 events (2.9%; Wilson 95% interval 1.7–4.9%) and reverse passages 14/450 (3.1%; 1.9–5.2%). Thus this sample shows no evident overall direction asymmetry. The dose counts are not monotonic: the middle dose has the largest rate, but the uncertainty intervals overlap broadly. These results neither demonstrate a dose effect nor rule out a meaningful one.

The gate records also reproduce the established local transit dependence on dose (G01-P02). The mean interval between the two flanking-gate crossings was 0.977 beats at dose 1, 0.838 at dose 10, and 0.576 at dose 40, similar for both directions and consistent with the previously reported local timing law. Mean station-departure times were about 3.98, 3.84, and 3.58 beats, respectively. Thus the beat-4.5 threshold readings were taken after the kiv had departed station 23 in these runs. This timing and persistence pattern agrees with prior time-resolved observations (G01-P07); the present gauge schedule does not determine the onset latency more precisely.

## Numbered claims and testable predictions

1. **Passage-associated rare decreases replicate:** In this balanced sample, 27/900 kiv passages produced a ≥0.5-unit decrease by beat 4.5, all still detectable at beat 10, versus 0/60 no-kiv trials. Further matched controls and passages should retain a marked excess of such events with kivs if the association is reproducible.
2. **No clear direction effect in this sample:** Rates were 13/450 forward and 14/450 reverse. Larger balanced samples should determine whether the small difference is sampling variation or a reproducible directional asymmetry.
3. **Dose dependence remains unresolved:** Rates were 2.0%, 4.3%, and 2.7% at doses 1, 10, and 40, respectively. A larger experiment, especially with enough repeats to estimate each dose rate precisely, should test whether the apparent middle-dose excess is real; these data do not justify dose independence.
4. **Changes persist through the measured interval:** Every threshold event at 4.5 remained below threshold at 10. Later readings can test whether this persistence extends beyond the ten-beat observation window.

**Data:** `run_294cb2af680b`, `run_041dbf3c0aa0`, `run_b36d83355945`, `run_403cbed94a59`, `run_0882235e61f5`, `run_96efc7e8ab67`, and no-kiv control `run_288ac8de31dd`.
