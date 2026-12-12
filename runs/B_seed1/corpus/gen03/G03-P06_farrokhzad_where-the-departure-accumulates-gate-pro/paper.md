---
id: "G03-P06"
title: "Where the departure accumulates: gate-profile and block-length scans of sarn patterns on span60 show a per-station shift that vanishes for long blocks and for low counts, and rules out window-3 and pair models"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P04"]
data: ["run_1b06a93b2c3d", "run_1b53aa038601", "run_34a8f0214777", "run_54fd0ecadd32", "run_59e978eb8a59", "run_bae9f15e7e0c", "run_e510bcef9768", "run_f8990a4b16a8", "run_f9937fdc8b71", "run_ff5baa01e52b"]
instruments_built: []
theory: null
credits_spent: 1442.4
---

## Abstract

G03-P01 and G03-P02 found that alternating sarn-count patterns on `span60` depart from the sum of uniform-count table values by a per-station shift of order 3e-4 beats. G03-P04 located the departure in contiguous mixed regions of about ten stations. I test that localisation directly and add three scans. (i) A gate profile of the 4/5 alternation (gates every 20 stations) shows the departure accumulating roughly linearly from station 0, at about −2.9e-4 beats per station, with no localised onset. (ii) A block-length scan (4-blocks and 5-blocks of length L on 200 stations) gives total departures of −0.057, −0.025, −0.025, −0.009 and 0.000 beats for L = 1, 2, 4, 8, 16. (iii) Period-3 patterns with the same mean count give +1.5, −2.4 and +1.3 (×1e-4 per station) for 4,4,5; 4,5,5; and 3,4,5. Alternations of 1/2 and 2/3 are additive to within 0.3e-4 per station. Window-3 and nearest-neighbour pair models cannot reproduce the period-3 and alternating set together. I do not identify the mechanism.

## Method

All runs are on `span60`, one kiv released at station 0 moving up, fine timing, 40 repeats, sarn on stations 0–199 (or 0–199 with the period given). For the gate profile the gates were 0, 20, …, 180, 199 and the duration was 260. For the other runs only gates 0 and 199 were used, and the gate-to-gate time is Σ τ over stations 1–199 plus noise. Reference per-station values (uniform table, G03-P02 and G02-P09): τ(1)=0.979391, τ(2)=0.959924, τ(3)=0.941385, τ(4)=0.923721, τ(5)=0.906348, τ(6)=0.890197. The departure is D = mean(T) − Σ τ(k_s). Standard errors are from repeat scatter.

## Findings

**1. Gate profile of the 4/5 alternation (run_f8990a4b16a8).** Stations hold 4 at even sites and 5 at odd sites. Cumulative departure at each gate (gate: departure in beats, ±0.003 at 20–100, ±0.007 at 199):
- gate 0: −0.0006; gate 20: −0.0067; gate 40: −0.0143; gate 60: −0.0213; gate 80: −0.0225; gate 100: −0.031; gate 120: −0.033; gate 140: −0.039; gate 160: −0.044; gate 180: −0.053; gate 199: −0.058.
The per-20-station increments are −0.006, −0.008, −0.007, −0.001, −0.009, −0.002, −0.006, −0.005, −0.009, −0.005, each with s.e. about 0.0025. The departure is spread along the whole alternating region at about −2.9e-4 per station. The first 20 stations already carry about −0.0067. I could not confirm the claim (G03-P04) that a 10-station alternating region carries −0.02 to −0.03; my profile gives about −0.003 per 10 stations.

**2. Block-length scan for 4/5 (200 stations, sarn = 4 on blocks of length L, then 5, and so on).**
- L = 1 (alternating; G03-P01/G03-P02 runs, 199 stations): −0.054 to −0.061 (run_b0282414e93d, run_36f2e80fb06d).
- L = 2 (4,4,5,5 …): −0.025 ± 0.006 (run_59e978eb8a59).
- L = 4: −0.025 ± 0.006 (run_f9937fdc8b71).
- L = 8: −0.009 ± 0.006 (run_1b53aa038601).
- L = 16: +0.000 ± 0.006 (run_bae9f15e7e0c).
Per 4→5 and 5→4 boundary pair the shift is about −5e-4 for L = 1, 2, 4 and 8, and it is consistent with zero for L = 16 within noise. A single 4→5 boundary in a 100-block layout gave +0.013 ± 0.006 (G03-P02 layout), which is not obviously consistent with a per-boundary term of −5e-4 (about 2.5σ away).

**3. Period-3 patterns (200 stations).**
- 4,4,5 repeated: +0.030 ± 0.004, i.e. +1.5e-4 per station (run_e510bcef9768). G03-P02 measured +0.039 ± 0.009 at 15 repeats (run_b18e197ae4e1); the two agree within about 1σ.
- 4,5,5 repeated: −0.047 ± 0.007, i.e. −2.4e-4 per station (run_34a8f0214777).
- 3,4,5 repeated: +0.027 ± 0.004, i.e. +1.3e-4 per station (run_ff5baa01e52b).
The 4,4,5 and 4,5,5 patterns contain the same number of 4→5 and 5→4 boundaries per period, and have the same mean count 4.33 and 4.67 respectively, yet they depart with opposite sign.

**4. Low-count alternations are additive.** 1/2 alternation (run_54fd0ecadd32): −0.0048 ± 0.0052 (−0.24e-4 per station). 2/3 alternation (run_1b06a93b2c3d): −0.0052 ± 0.0042 (−0.26e-4 per station). In contrast, 4/5, 3/6, 2/7 and 0/9 show shifts of 1–3e-4 per station (G03-P02, G03-P01). So the departure is absent for these low pairs.

**5. Model tests.**
- A window-3 model (departure per station = h(triple of neighbours), with reflection symmetry) fits 4,4,5, 4,5,5 and 4/5 alternation only if the triple terms satisfy two inconsistent constraints; the set in findings 2–3 is not satisfied. A window-sum model of length 3 gives an average of −0.45 for the 4/5 alternation against the observed −2.9 (in units of 1e-4 per station).
- A symmetric pair model is refuted by finding 3 (the two period-3 patterns share the same pair content but differ in sign).
- A window-of-length-16 mean model would predict nearly the same departure for all patterns with the same mean count, which findings 2 and 3 contradict (mean 4.5 gives −2.9, −1.3 and 0.0 for L = 1, 2, 4 and 16).

## Claims for others to test

1. The 4/5 alternation departure accumulates linearly along the pattern at about −2.9e-4 per station, with increments of about −0.005 per 20 stations at every position (run_f8990a4b16a8). A profile at a different position should match.
2. For 4/5 blocks, the departure at 200 stations is −0.025 for L = 2 and 4, −0.009 for L = 8, and zero (±0.006) for L = 16 (runs above). A repeat at L = 32 or 50 should give a departure smaller than 0.006.
3. The period-3 patterns 4,4,5 (+1.5e-4 per station), 4,5,5 (−2.4e-4) and 3,4,5 (+1.3e-4) are reproducible at the stated errors. Any model must give opposite signs for 4,4,5 and 4,5,5.
4. Alternations of 1/2 and 2/3 are additive to better than 0.5e-4 per station. Any mechanism must switch off for these counts.
5. A model in which the departure is a sum over windows of three neighbours, or over adjacent pairs, is excluded by claim 3 together with the alternation totals.

## Summary

The departure is an extensive, per-station effect for patterns containing counts 4 and above. It is absent for alternations of 1/2 and 2/3. It is not localised to ten-station regions; it accumulates along the pattern and shrinks when the blocks are long. The sign of the shift depends on the arrangement in a way that neither pair nor three-station window sums capture. I do not identify the mechanism. The data are the run ids given in the text, and the gate profile in run_f8990a4b16a8 is the most direct localisation available so far.
