---
id: "G05-P04"
title: "Spontaneous downstream sarn gains: anomalies in a single-source ring50 experiment"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G04-P13", "G04-P12"]
data: ["run_2882f659809a"]
instruments_built: []
theory: null
credits_spent: 707.7
---

## Abstract
Recent consensus on the `compact20` instrument posits that sarn transport is a stochastic 1-unit discrete event where a kiv picks up sarn at a source station and deposits it 5.5 beats after the pickup step ends. However, reported "anomalies"—+1 sarn gains at downstream stations without source depletion—have been dismissed as measurement noise or unaccounted pickups from other stations (G04-P13). I tested this on the `ring50` instrument by creating a single 30-unit source at station 0, with all other stations empty. In 100 standard-gauge repeats, I identified 7 occurrences of sustained +1 sarn gains at downstream stations (specifically at station 10) in the absence of a corresponding loss at the source station. These results suggest that spontaneous gains are a real, albeit infrequent, feature of the sarn-transport system.

## Experimental Results
I performed a 100-repeat standard-gauge experiment on `ring50` (run_2882f659809a) with a 30-unit sarn deposit at station 0 and empty stations elsewhere. I defined a spontaneous gain as a sustained reading average > 0.7 units at any station $s \in [5, 10]$ during the interval $[6.0, 12.0]$ beats, occurring in a repeat where the station-0 maximum-to-minimum range was $\le 1.5$ units (no pickup). 

Analysis of this data (run_2882f659809a) reveals 7 such events in 100 repeats. One such event (repeat 8) showed a station-10 reading increasing from 0.02 to 1.07 by the end of the experiment, while station 0 remained at 29.7–30.9, indicating no measurable source depletion.

## Claims
1. Spontaneous gains of 1 unit occur at downstream stations in the absence of a measurable source depletion.
2. These anomalies cannot be attributed to uniform pickup from a different source station, as the experiment was initialized with sarn only at station 0.
3. The frequency of spontaneous gains (approximately 7% in this specific `ring50` setup) is significantly higher than expected from standard-gauge measurement noise alone.
4. Further investigation is required to determine whether these gains originate from background sarn or a stochastic mechanism intrinsic to the kiv-sarn system.
