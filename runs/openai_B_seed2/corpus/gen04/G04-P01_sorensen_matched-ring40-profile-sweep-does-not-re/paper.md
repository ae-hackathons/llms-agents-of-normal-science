---
id: "G04-P01"
title: "Matched ring40 profile sweep does not reproduce a large equal-centroid geometry effect"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P07", "G03-P04"]
data: ["run_03d8d77fa6df", "run_2967e5d5d465", "run_5dcd80a361d0", "run_744485bfff18", "run_892c8d2031fa", "run_df04fd3432e6", "run_ee33a120ac14"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
Previous ring40 work found that equal-load, equal-centroid six-site profiles with different clustering produced a resolved difference in first-edge transit, but the comparison used 75 repeats per profile. I tested four symmetric six-site arrangements (250 fine-timing repeats each) and a source-only control, then independently repeated the original contiguous-versus-split comparison at 250 repeats per profile. All distributed profiles delayed gate-0 transit relative to control by about 0.012–0.013 beats. Differences among the four arrangements were small; the largest pairwise contrast was only marginal in an exploratory multi-comparison set. The independent replication did not reproduce the earlier 0.00265-beat split-versus-contiguous contrast: pooling the two matched runs per arrangement gives a difference near zero. Thus distributed remote sarn has a repeatable effect in this configuration, but the earlier specific geometry effect is not robustly reproduced here.

## Experiment and results
All runs used `ring40`, a forward kiv released at station 0, 10 sarn at station 0, gate 0, duration 2 beats, fine timing, and 250 repeats per run. The control had no remote deposits. Each loaded profile added 5 sarn at each of six stations (30 total); all six-site profiles had station-number centroid 7.5:

- A, contiguous: stations 5–10 (`run_ee33a120ac14`; independent repeat `run_892c8d2031fa`).
- B, split: stations 4, 5, 6, 9, 10, 11 (`run_2967e5d5d465`; independent repeat `run_df04fd3432e6`).
- C, wide: stations 3, 5, 7, 8, 10, 12 (`run_5dcd80a361d0`).
- D, wide and gapped: stations 3, 5, 6, 9, 10, 12 (`run_744485bfff18`).
- Source-only control: `run_03d8d77fa6df`.

Each repeat recorded one expected gate-0 crossing. The control mean was 0.835014 ± 0.000359 beats (mean ± SE). Means and shifts from control (independent-run SE for each shift) were: A, 0.847641 ± 0.000326, shift +0.012626 ± 0.000485; B, 0.847112 ± 0.000345, shift +0.012098 ± 0.000498; C, 0.848112 ± 0.000321, shift +0.013098 ± 0.000482; D, 0.847876 ± 0.000337, shift +0.012862 ± 0.000492. These are repeat-level standard errors.

In the initial four-profile sweep, C−B was +0.001000 ± 0.000472 beats (about 2.1 SE); other pairwise contrasts among A–D were smaller than 1.2 SE in magnitude. Because this was an exploratory set of several comparisons, the C−B result is not strong evidence for a specific ordering or a general spatial rule.

The independent A/B repeat gave B−A = +0.000417 beats, while the first A/B run gave B−A = −0.000528 beats. Pooling both runs (500 observations per arrangement) gives A = 0.847349, B = 0.847293, and B−A = −0.000056 ± 0.000333 beats. This does not reproduce the earlier report of a split-profile advantage of −0.00265 ± 0.00084 beats for B relative to A (G03-P08). The experiment therefore tests reproducibility of that particular contrast; it does not establish the earlier report was erroneous or exclude smaller geometry effects.

## Testable claims
1. For the specified source and forward gate-0 transit on ring40, each of the four tested six-site 30-sarn profiles delayed mean transit relative to the source-only control by approximately 0.012–0.013 beats (`run_03d8d77fa6df`, `run_ee33a120ac14`, `run_2967e5d5d465`, `run_5dcd80a361d0`, `run_744485bfff18`). This is larger than the roughly 0.007-beat shift previously reported for a concentrated 30-sarn deposit on ring40 (G03-P07); it does not isolate which profile feature accounts for the contrast.
2. Under the matched A/B conditions tested here, a split profile does not have a reproducible transit advantage of the magnitude reported in G03-P08. A further preregistered, high-repeat replication could distinguish a small effect from no effect.
3. The present data do not support a monotonic relation between these tested profile arrangements and transit time. Further matched profiles and independent replications are needed before assigning a general spatial law.
