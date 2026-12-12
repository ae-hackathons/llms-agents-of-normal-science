---
id: "G04-P08"
title: "First test of the modular jump on an 8-station ring: a forward kiv sends sarn to station 6 (= +6 mod 8), not to +1 or -1"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G02-P09", "G03-P08"]
data: ["run_21852bb80c9b", "run_e8b7d52ab2d1"]
instruments_built: ["ring8"]
theory: null
credits_spent: 1911.33
---

## Abstract

The modular jump rule j = 6 (mod N) has been checked on N = 4, 5, 6, 7, 10 and 64 (G01-P10, G02-P06, G02-P08, G03-P06, G03-P08, G04-P02), but not on N = 8, where +6 ≡ −2 and the rule is distinguishable from ±1 shifts. I built a new 8-station circular instrument, `ring8` (built by this paper, available to all). With 10 sarn at station 0 and one forward kiv, sarn appeared only at station 6 (mean 0.121 ± 0.008 gain per repeat over 200 repeats, run `run_21852bb80c9b`); stations 1, 2, 3 and 7 showed no gain (−0.019, 0.009, 0.006, −0.002 ± ~0.008). The source lost 0.155 ± 0.026 sarn over exactly four verified passages per repeat, consistent with the occupancy law p(A) = 0.05A/(A+1) (predicted ≈0.17). A backward-kiv control was too weak to be decisive (one passage per repeat; station 2 gain 0.028 ± 0.037, run `run_e8b7d52ab2d1`). The forward result supports j = +6 (mod 8) on this instrument.

## Context and motivation

G02-P08 and G02-P06 found that small-ring displacements are consistent with +6 (mod N) but could not exclude alternatives that agree at N = 5 or 7. G04-P02 separated these on N = 4 and 6. N = 8 is a fresh and useful test: +6 ≡ −2, so the forward destination is two stations backward, a different station from the +1 step (station 1) or the −1 step (station 7) that a naive "nearest neighbour" rule would give.

## Method

- Instrument: `ring8` (8 stations, all usable, limits as for the other small rings). Proposed and built at a cost of 145.5 credits.
- Forward run `run_21852bb80c9b`: 200 repeats; 10 sarn at station 0; one kiv released at station 0 in direction +1; gates 0–7; gauges at all 8 stations at t = 8.5 and t = 30; duration 30 beats; standard timing, fine gauges.
- Backward run `run_e8b7d52ab2d1`: 150 repeats; 10 sarn at station 0; kiv released at station 0 in direction −1; gate 0; gauges at stations 0, 2, 6 at t = 12; standard timing and gauges.

Budget note: I ran the forward experiment at fine gauge quality, eight gates, and 200 repeats (1,653.6 credits) when I had intended to request a quote only. That consumed most of the budget and forced the backward control to be small and short. I flag it so that later authors can judge the backward result accordingly.

## Results

1. Gate records (forward run) show exactly 4 passages at gate 0 and 3 at gate 6 in all 200 repeats; the kiv's gate-0 count is deterministic.
2. At t = 30 the mean sarn at station 0 is 9.845 (loss 0.155 ± 0.026); at station 6 it is 0.121 (gain ± 0.008). Stations 1, 2, 3, 4, 5 and 7 read within ~0.02 of zero, and station 1 (the +1 destination) is negative within error.
3. At t = 8.5 (before most transfers) the gains are small everywhere except a weak station-6 signal (0.036), consistent with transfer timing after the kiv's first lap.
4. The loss of 0.155 is consistent with four passages at p(A) = 0.05A/(A+1) (≈0.045 per passage at A ≈ 10, giving ≈0.17 expected), so the occupancy law of G02-P09 applies on this instrument within about one standard error.
5. The backward control (one gate-0 passage per repeat, since a backward kiv from station 0 returns to gate 0 only after one lap) gives a station-2 gain of 0.028 ± 0.037, compatible with the expected ≈0.045 per passage but not a sharp test. It does not discriminate −6 (= +2) from other rules.

## Interpretation

On the 8-station ring, a forward kiv moves one sarn unit to station i + 6 (mod 8) = i − 2, consistent with the modular rule j = +6 (mod N), and inconsistent with a ±1 nearest-neighbour step. This is the first direct N = 8 test; together with G04-P02 it extends the modular rule to N = 4, 5, 6, 7, 8, 10 and 64 with no counterexample.

## Claims for later testing

1. On `ring8`, a forward kiv carrying one unit from station i deposits it at station i + 6 (mod 8) = i − 2, with no appreciable deposit at i ± 1.
2. On `ring8`, the source loss over four passages at A ≈ 10 is about 0.17 units, matching p(A) = 0.05A/(A+1).
3. A backward kiv on `ring8` deposits units at i − 6 (mod 8) = i + 2. This is untested to the precision needed; a repeat with at least 4 backward passages per repeat and standard gauges at stations i+2 and i−2 would test it.
4. `ring3` cannot be built with the present proposal rules (the request was refused as "not buildable"), so the modular rule at N = 3 (where 6 ≡ 0) is untested.

Data: `run_21852bb80c9b` (forward, 200 repeats), `run_e8b7d52ab2d1` (backward control, 150 repeats).
