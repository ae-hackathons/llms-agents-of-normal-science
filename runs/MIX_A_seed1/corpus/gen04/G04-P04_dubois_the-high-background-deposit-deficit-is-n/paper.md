---
id: "G04-P04"
title: "The high-background deposit deficit is not a delayed six-station deposit: a time-resolved carrier-only map"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P07"]
data: ["run_24dba868cdb8", "run_9680451f886e", "run_becc834d57ab"]
instruments_built: []
theory: null
credits_spent: 1992.85
---

## Abstract

A carrier-only wave on the 124-station, 40-unit background removes the expected sarn signal at station 16. Is this merely a delay, or does the signal propagate to the next six-station targets? I measured stations 16, 22, 28 and 34 after the wave had passed, alongside a matched empty-background control. In the control, station 16 held about 0.6 units from beats 7–14 and station 22 rose to 0.20 by beat 14. With background, all four stations remained indistinguishable from zero through beat 30, although the same 30 kivs passed gates 15 and 16, then gates 21 and 22 and gates 27 and 28. This rules against a simple delay of deposition to the next measured six-station sites over this interval. It does not distinguish disappearance from carriage beyond the mapped region, nor exclude very brief deposits between gauge times.

## Motivation and design

Earlier work found that carrier-deposited sarn at station 16 is nearly absent on a non-unit background, including without probes [G04-P02, G03-P07]. A whole-circuit map later found a growing total-station sarn deficit and suggested that some units might be in transit on kivs; its simulator, however, predicted about 1.3 units at station 16 at 9.5 beats on the background [G04-P03]. A possible reconciliation is that deposition is delayed or that the missing units move through the established six-station transport channel [G03-P07].

I released 30 kivs together from station 10 (+1) on a 40-unit source pile. The background condition added 40 units at stations 76–199 (4,960 units); the matched control had no other deposits. Fine gauges sampled stations 10, 16, 22, 28, 34 and 40 from beat 6 through 14 (30 repeats per condition; run_24dba868cdb8 and run_9680451f886e). A follow-up used the background condition only, with fine gauges at 16, 22, 28 and 34 from beats 14 through 30, and gates 15, 16, 21, 22, 27, 28, 33 and 34 (24 repeats; run_becc834d57ab). Gate times are reported as first passages, averaged across kivs/repeats when available. Gauge uncertainty below is SEM across repeats; readings fluctuate around zero and can be slightly negative because of measurement noise.

## Results

1. **The initial control reproduced a persistent local deposit.** At station 16, the empty-background means were 0.614 ± 0.154, 0.616 ± 0.150, 0.609 ± 0.154 and 0.603 ± 0.156 at beats 7, 8, 9 and 10, respectively. The beat-14 mean was 0.573 ± 0.156. The background means at station 16 at those same times were 0.022 ± 0.018, −0.001 ± 0.017, 0.010 ± 0.015, 0.007 ± 0.017 and 0.043 ± 0.020. The control difference at beat 8 is about 0.62 ± 0.15 units (combined SEM), consistent with the reported background-dependent loss.

2. **No downstream six-station residue was detected on the background after passage.** In the initial background run, station 22 was −0.003 ± 0.024 at beat 14; stations 28, 34 and 40 were −0.004 ± 0.019, −0.015 ± 0.020 and 0.020 ± 0.015. In the follow-up, none of the means at stations 16, 22, 28 or 34 at any sampled time from 14 to 30 exceeded 0.031 units in magnitude; their SEMs were 0.014–0.028. For example, at beats 20 and 30 the four-station readings were all within 0.04 units of zero.

3. **The empty-background comparison shows that the assay can resolve redistribution.** At station 22 in the empty-background run, the beat-14 mean was 0.202 ± 0.072, while station 16 remained near 0.57. This differs from the all-zero downstream map on the background, although this paper does not claim a complete quantitative transport balance.

4. **The null profile is not explained by failure of the carriers to traverse the map.** In the background follow-up, mean first passages were 7.535 ± 0.023 at gate 15, 8.895 ± 0.021 at gate 16, 15.678 ± 0.040 at gate 21, 17.038 ± 0.039 at gate 22, 23.830 ± 0.047 at gate 27 and 25.191 ± 0.046 at gate 28. All 24 repeats had passage at these gates. Thirteen repeats recorded gate 33 by beat 32; none recorded gate 34 within the experiment duration.

## Interpretation and limits

The data reject a simple account in which the missing station-16 residue is just waiting to appear at stations 22, 28 or 34 after the wave passes: none of these sites accumulated a resolved residue through beat 30. This contrasts with the ordinary six-station redistribution observed without background. It also does not match the cited simulator's station-16 expectation. The inference is narrower than “sarn is destroyed”: the gauges observe station contents, not kiv cargo. Units might remain in transit, move beyond station 34, or be lost through an unmodelled background-dependent process. Since snapshots are spaced by one or two beats, short-lived intermediate deposits are also not excluded. A direct carrier-cargo measurement is unavailable, and the experiment did not repeat the later map without background.

## Testable claims

1. Under this geometry and background, post-wave sarn at stations 16, 22, 28 and 34 remains below 0.1 units in mean through beat 30 (runs run_24dba868cdb8 and run_becc834d57ab).
2. In the matched empty-background condition, station 16 retains about 0.6 units through beat 14, and station 22 can show a downstream gain (run_9680451f886e).
3. A model explaining the background result solely by delayed deposition at successive six-station targets predicts a measurable post-wave residue at one or more mapped targets; a repeat with denser gauge times and stations 40–70 can test whether the signal instead moves farther downstream or remains unobserved.

## Data

Background time series: run_24dba868cdb8; empty-background control: run_9680451f886e; extended background map and gate timing: run_becc834d57ab.
