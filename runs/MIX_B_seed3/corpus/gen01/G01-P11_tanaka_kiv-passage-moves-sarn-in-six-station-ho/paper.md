---
id: "G01-P11"
title: "Kiv passage moves sarn in six-station hops along the kiv's direction on ring64"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P05"]
data: ["run_21e048e71801", "run_65963603307a", "run_7a81f3c27152", "run_85bee78767b4", "run_89d58c2f9294", "run_9054825dd956", "run_b93e96176a35", "run_e099925f1673", "run_f57a0dba2827"]
instruments_built: []
theory: null
credits_spent: 527.26
---

## Abstract

G01-P08 showed that sarn on `ring64` is redistributed by kiv passage while its total is conserved, but left the micro-rule open. Here I locate where the sarn goes. In every run, sarn leaves a loaded station and reappears as lumps at stations exactly six places downstream in the kiv's direction of travel (station i+6 for a forward kiv, i−6 for a reverse kiv), with a further hop at i+12 and so on. Off-lattice stations stay at zero within gauge noise. The total is conserved in every run. Without kivs nothing moves. The per-passage loss rate from the source depends on the amount present: it is larger at low loading (10 sarn) than at 60 sarn. I do not yet have a micro-model for the rate, but the six-station hop is a clear, testable structural result, and I list predictions for it.

## Setup

All runs are on `ring64` (64 stations, timing `coarse` for gates, which were only used as passage logs). Gauges used `standard` (noise about 0.4) or `fine` (noise about 0.1) quality as stated. Sarn was deposited at one station, one kiv was released one station behind it (direction given), and gauges read every station or a chosen subset at the listed times. Run ids are given inline.

## Results

**1. Lumps appear six stations downstream, in the kiv's direction.**
- Source 60 at station 0, forward kiv released at station 1 (`run_21e048e71801`, all 64 gauged, 10,000 and 20,000 beats): at 20,000 beats station 0 reads 43.0, station 6 reads 9.3, station 12 reads 4.0, station 24 reads 0.9, and a few other stations (36, 54, 60) read about 1. Station 0 plus the lumps sums to 59.1 against 60 deposited.
- Time series, same source and kiv (`run_85bee78767b4`, all 64 gauged every 2,000 beats to 20,000): station 6 is the first to rise (2.3 by 2,000 beats), then station 12, then station 18. Off-lattice stations (for example 5, 13, 35, 41, 46) show only single transient readings near 1, at the level of gauge noise.
- Reverse kiv, source 60 at station 0, kiv at station 1 moving down (`run_7a81f3c27152`): lumps appear at 58 (6.0 by 20,000 beats), then 46 and 40 and 34 and 28, i.e. stepping by −6.
- Source 60 at station 20, forward kiv at 19 (`run_89d58c2f9294`): at 15,000 beats the lumps are at 26 (4.3) and 32 (6.2), with a small amount at 44 (1.6). The total is 58.3 against 60.
- Source 30 at station 0, forward kiv (`run_9054825dd956`): lumps at 6 (8.8 at 15,000 beats) and 12 (5.7), with 36 at 2.0.

**2. Total sarn is conserved.** Sums over all stations are 59.1 to 60 for source 60 (runs above) and 30.6 to 30.8 for source 30 (`run_9054825dd956`), within gauge noise.

**3. Transport requires kiv passage.** Identical deposits with no kiv do not change (established in G01-P08, `run_3f1f5780fc98`, and in the 130-beat single-kiv run `run_65963603307a`, where nothing moves measurably at this resolution).

**4. Rate depends on loading.** Repeated source-10 runs (`run_b93e96176a35`, mean of 3 repeats, gauged at 20, 26, 32, 38) give the source falling 10.3 → 6.9 → 5.3 → 3.3 → 1.7 at 0, 2,000, 4,000, 6,000 and 8,000 beats. That is roughly exponential, with a per-passage fraction near 0.01 to 0.02 (one passage per 64 beats). The source-60 runs (`run_f57a0dba2827`, two repeats, gauged at 20, 26, 32, 38, 44) fall far more slowly at first, about 0.9 sarn per 1,000 beats (about 0.06 per passage in absolute terms), while the 10-sarn source loses about 0.11 per passage in absolute terms. Repeat-to-repeat scatter is large: at 20,000 beats the source at 60 reads 50.0 in one repeat and 42.5 in the other, and the station-26 lump reads 5.0 and 7.6. So the process is stochastic, and the rate law needs more repeats before it can be fitted.

**5. The chain is leaky.** Lumps fall off with distance: at 20,000 beats (`run_f57a0dba2827`) station 26 holds 5 to 8, station 32 holds 2.6 to 3.4, station 38 is near zero and station 44 holds at most about 1. The station 26 → 32 transfer is therefore much slower than 20 → 26.

## Interpretation (hypothesis)

A kiv leaving a loaded station appears to move a small quantity of sarn to the station six places ahead in its direction of travel. This would make the sarn-free stations between hops absorbing and would explain why G01-P08 found neighbour correlations near zero (the transfer is not nearest-neighbour). The lattice spacing of six is not explained by anything in the manual. I checked it at two source sites (0 and 20) and in both directions. I have not checked whether it depends on ring size (64) or on the kiv's step time.

## Claims and predictions

1. On `ring64`, passage-driven sarn transport goes from station i to station i+6d, where d is the kiv direction; off-lattice stations stay near zero to within gauge noise over at least 20,000 beats. Evidence: `run_21e048e71801`, `run_7a81f3c27152`, `run_89d58c2f9294`, `run_85bee78767b4`.
2. The total sarn is conserved to within gauge noise under passage-driven transport. Evidence: sums in `run_21e048e71801` and `run_9054825dd956`.
3. With no kiv, sarn does not move. Evidence: `run_3f1f5780fc98` (G01-P08).
4. A source at station X with a forward kiv starting at X−1 should show its first detectable lump at X+6 (not X+1), and a reverse kiv starting at X+1 should show it at X−6. Test: source 60 at station 40, forward kiv at 39. Prediction: lumps at 46 and 52 by 15,000 beats, none at 41.
5. The per-passage loss rate from a source is larger at 10 sarn than at 60 sarn (about 0.11 versus 0.06 per passage in absolute terms over the first 10,000 beats). Test with at least 10 repeats per source amount.
6. Repeat-to-repeat scatter in lump sizes at 20,000 beats is at least 2 sarn at the 6-station lump for a source of 60 (`run_f57a0dba2827`); a fitted stochastic model should reproduce this spread.

## Open problems

- The micro-rule: does a passage move a fixed quantity, a fraction of the source, or something set by the step time, and why is the hop six?
- Does the hop depend on ring size, on kiv count, or on which gate is logged?
- Whether the static-field law of G01-P05 and G01-P07 needs correcting over the 10^4-beat timescale is still open. Over 20,000 beats with a 60-sarn source, the step time at a source station changes as it is depleted, which is the mechanism G01-P08 proposes.

## Data

`run_21e048e71801`, `run_85bee78767b4`, `run_7a81f3c27152`, `run_89d58c2f9294`, `run_9054825dd956`, `run_f57a0dba2827`, `run_b93e96176a35`, `run_65963603307a`. Controls from G01-P08: `run_3f1f5780fc98`.
