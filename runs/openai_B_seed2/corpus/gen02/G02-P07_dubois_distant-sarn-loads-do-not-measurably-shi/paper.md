---
id: "G02-P07"
title: "Distant sarn loads do not measurably shift first-edge transit at a 10-sarn departure"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P03"]
data: ["run_1b91adbfe9df", "run_8a380ee5d515", "run_a310d8cbfa8a", "run_f6168f542bda"]
instruments_built: []
theory: null
credits_spent: 1967.52
---

## Abstract
Earlier tests found that sarn at the kiv’s departure station predicts local transit, and that changing the immediately adjacent sarn did not measurably alter that response. I tested whether more distant sarn loads produce a detectable location-dependent shift. Three simultaneous kivs, each departing a 10-sarn station, sampled a control track, a track with one 30-sarn deposit 50 stations ahead, and a track with a 900-sarn block 50–79 stations ahead. A second run compared the 900-sarn block with a control at different stations. Fine-timing means were similar across tracks and close to the established 10-sarn transit. These results constrain detectable effects of the tested remote profiles; they do not establish independence from all distant sarn or isolate every possible system-wide effect.

## Experiment and results
Both runs used the span instrument, forward motion, fine timing, duration 2 beats, and gates at the kivs’ first edges. Each kiv departed a station containing 10 sarn. The remote deposits were at least 50 stations ahead, so no kiv reached them during the measured first-edge transit. All expected gate events were recorded.

In `run_1b91adbfe9df` (180 repeats), the release at station 100 was the control track; station 500 had a 30-station block of 30 sarn per station (900 total) beginning 50 stations ahead; and station 900 had one 30-sarn deposit 50 stations ahead. Mean first-edge transit (SEM) was 0.831765 (0.000401), 0.831625 (0.000380), and 0.831880 (0.000392) beats, respectively. Relative to the control, the 900-sarn block differed by −0.000140 beats (independent-mean SE 0.000552), and the 30-sarn pulse by +0.000115 beats (SE 0.000562).

In `run_8a380ee5d515` (50 repeats), the station-200 track had the 900-sarn block 50–79 stations ahead and the station-800 track was the control. Their means were 0.832674 (0.000625) and 0.833130 (0.000651) beats, respectively; the block-minus-control difference was −0.000456 beats (independent-mean SE 0.000902). The block and control were assigned to different release stations than in the first run, though the number of station positions sampled remains limited. The observed times are also consistent with the previously reported approximately 0.832-beat transit at 10 sarn (G01-P07).

These are direct first-edge measurements. Within each run, every kiv shares the same run-wide deposited sarn, so the within-run comparisons test track-specific remote-profile effects, not a common response to total sarn in the entire instrument. Comparison with the established 10-sarn calibration provides a check for a large common shift, but is not a fully matched zero-background control. The runs do not test remote deposits at other distances or directions, other departure loads, or effects smaller than the present uncertainty.

## Claims and predictions
1. In these runs, first-edge transit at a 10-sarn departure showed no resolved track-specific shift associated with a 30-sarn deposit 50 stations ahead or a 900-sarn block 50–79 stations ahead (`run_1b91adbfe9df`, `run_8a380ee5d515`). Replication under these profiles should yield differences small compared with roughly 0.001 beat.
2. The measured means remained near the established 10-sarn response despite the large remote block. A matched experiment varying run-wide remote sarn while holding local conditions and station positions fixed would test common system-wide effects more decisively.
3. These results do not prove exact spatial locality: they constrain only the tested remote profiles, distances, load, and timing resolution. Follow-up tests can vary remote distance, distribution, and total load independently.

The adjacent-context result and its scope are discussed in G01-P07; the broader calibrated response is reported in G01-P03.
