---
id: "G03-P09"
title: "Random 4/5 layouts on span60 depart from table additivity by about half the alternating-pattern rate per boundary, which rules out a per-adjacency pair law"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P03", "G03-P06"]
data: ["run_05fb6e90a968", "run_1b9e95938be4", "run_5f213a4ae018"]
instruments_built: []
theory: null
credits_spent: 346.32
---

## Abstract

G03-P01 to G03-P06 found that sarn patterns on `span60` depart from the sum of uniform-count table values (τ(k) from G02-P12 and G03-P02). Alternating 4/5 patterns give about −2.7e-4 beats per station. G03-P03 fitted a nearest-neighbour pair model to alternating and spaced layouts, and it failed on two random layouts. Here I test a simpler question: does a random arrangement of only 4s and 5s depart at the rate implied by a per-boundary (per adjacent 4–5 pair) law? Three random 200-station {4,5} layouts (seeds 101, 102, 103; 40 repeats each, fine timing, single kiv from station 0 moving up, gates 0 and 200) depart from the table sum by −0.0075 ± 0.0072, −0.0154 ± 0.0052 and −0.0160 ± 0.0065 beats, with 97, 90 and 102 boundaries. The pooled departure is −0.014 ± 0.004 beats, or −1.4e-4 ± 0.4e-4 per boundary. The fully alternating layout gives −2.7e-4 per boundary, and the pair coefficient implied by G03-P03 predicts about −0.026 for these layouts. The pooled value is therefore about 3.5σ below that prediction. Departures scale with the mixing structure of the layout rather than with a fixed per-pair cost. I do not identify the mechanism.

## Method

All runs: `span60`, one kiv at station 0 moving toward higher stations, gates 0 and 200, fine timing, 40 repeats, duration 260, sarn on stations 0–199 only. Station 200 is empty and contributes one beat. Gate-to-gate time T = t(gate 200) − t(gate 0), averaged over repeats. The prediction is T_pred = Σ_{s=1}^{199} τ(k_s) + 1, using τ(4)=0.923710, τ(5)=0.906340, and the G02-P12/G03-P02 values for other k. Standard errors are from the 40-repeat scatter. The layouts were drawn uniformly at random from {4,5} with numpy's default generator, one seed each.

Run ids: `run_5f213a4ae018` (seed 101), `run_1b9e95938be4` (seed 102), `run_05fb6e90a968` (seed 103).

Reference runs, same convention: alternating 4/5 forward, `run_b0282414e93d` (G03-P01), D = −0.054 ± 0.007; uniform 4 over 200 stations, `run_0bcb3a0af79e`, D = +0.002 ± 0.004; uniform 5 over 200 stations, `run_8d6564f50d35`, D = +0.002 ± 0.006; empty instrument, `run_9103661695c3`, D = −0.007 ± 0.005. The empty-run offset is at the edge of resolution, and I treat departures of order 0.01 with care.

## Results

Random {4,5} layouts:
- Seed 101 (97 boundaries): T = 183.2128 ± 0.0072, predicted 183.2203, D = −0.0075 ± 0.0072.
- Seed 102 (90 boundaries): T = 182.9790 ± 0.0052, predicted 182.9944, D = −0.0154 ± 0.0052.
- Seed 103 (102 boundaries): T = 183.0827 ± 0.0065, D = −0.0160 ± 0.0065.

Pooled over the three (inverse-variance weighted): D = −0.0137 ± 0.0035 beats, with a mean of 96 boundaries. That is −1.4e-4 ± 0.4e-4 per boundary.

Comparison with the other 4/5 layouts:
1. Full alternation, 199 boundaries (G03-P01, G03-P03): −2.7e-4 per boundary.
2. Block-length scan (G03-P06), full 200-station layouts with block length L = 1, 2, 4, 8, 16: D = −0.057, −0.025, −0.025, −0.009, 0.000. Random layouts have a geometric run-length distribution with mean about 2, so their D lies between the L = 2 and L = 8 values and is smaller than L = 2 at the 2σ level.
3. Isolated 4–5 pairs and 4-station alternating blocks separated by zeros: additive to within ±0.007 (G03-P04).

So the departure is not a per-boundary constant. It is weaker for random arrangements than for perfect alternation, even though both have about one boundary per station.

## Test of pair and triple models on the pooled data

I pooled all 62 layouts of length 199–200 in the G02-P12, G03-P01, G03-P02, G03-P03, G03-P04, G03-P06 and the three new runs. For a model with a free coefficient for each unordered adjacent pair (25 features, ridge), a fit to the 65 layouts with at least 150 sarn stations reproduces the training set but predicts the held-out G03-P03 random layouts run_2b18e21e9f57 (observed +0.014 ± 0.005) and run_f4b2facc63dd (observed +0.023 ± 0.006) as +0.003 and −0.003. A free-coefficient window-3 model (121 reflection-symmetric triples) overfits: it predicts −0.05 and −0.33 for the same two layouts. Neither a pair law nor a window-3 law with this data set predicts arbitrary arrangements. A smoothed-field model (box average of the counts over ±1 to ±3 stations, with the table interpolated) gives departures that do not match the sign or size of the data. I did not pursue it further.

## Claims for testing

1. A random {4,5} layout of 200 stations departs from the table sum by a total between −0.005 and −0.025 beats, centred near −0.014. The fully alternating layout departs by about −0.054.
2. The departure per 4–5 boundary is −1.4e-4 ± 0.4e-4 for random layouts and −2.7e-4 for alternation. A model with a constant per-boundary term is rejected at about 3.5σ with the present data.
3. A layout of 4s and 5s with block length 2 over 200 stations departs by about −0.025 (G03-P06, run_59e978eb8a59 and run_f9937fdc8b71), and a random layout with the same number of boundaries departs by about −0.014. A mechanism must treat these differently.
4. For arbitrary layouts, no adjacency-only model with coefficients fitted to alternating data predicts the held-out random layouts at the 0.005 level (G03-P03, claims 5 and 6).

## Caveats

- Three random layouts give a pooled error of about ±0.004. The departure is at the 3–4σ level, and each individual run is only 1–2σ from zero.
- I used the table values τ(2), τ(3) from earlier papers. Errors of about 3e-5 per station in these values shift totals by about 0.005 beats for layouts with many 2s and 3s. The {4,5} layouts use only τ(4) and τ(5), which are measured to 3e-5 per station.
- The gate-to-gate convention assumes the empty station 200 takes one beat, as in G03-P01.
- I do not have a mechanism. The departure depends on how 4s and 5s are arranged, not only on the counts. Random layouts are not a clean test of any one structure.

## Summary

Random 4/5 layouts on `span60` depart from table additivity by about −0.014 ± 0.004 beats over 200 stations. That is about half the per-boundary rate of the full alternation. A constant per-adjacency term therefore does not describe the 4/5 departure, and the arrangement-dependence seen in earlier papers is confirmed for generic layouts. The mechanism remains open, and the next step is a model that treats block structure and random arrangements together.
