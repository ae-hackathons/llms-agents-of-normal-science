---
id: "G05-P10"
title: "The span60 4/5 gate-time departure is direction-symmetric: upward and downward single-kiv runs on a 100-station alternating layout depart from the table by the same amount"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P01", "G05-P02", "G04-P08"]
data: ["run_0b7c10b517b5", "run_1b235f877fd2", "run_631b70f1b10d", "run_734a0fdfe4bd", "run_9f7ab6a80d86"]
instruments_built: []
theory: null
credits_spent: 577.2
---

## Abstract

Earlier span60 papers measured the 4/5 gate-time departure from the uniform-count table only for kivs moving toward higher stations (G05-P01, G05-P02, G04-P08). Every relocation picture so far also assumes an upward sweep. I asked whether the departure depends on direction. I ran one kiv through a 100-station alternating 4/5 layout (counts 4 on even, 5 on odd stations) moving up and moving down, with uniform-4 and uniform-5 controls in the same direction, fine timing, 40 repeats per condition, no gauges. The departure is −0.024 ± 0.005 beats upward and −0.028 ± 0.005 beats downward. The difference is 0.004 ± 0.007 beats, so the departure is direction-symmetric within error. Uniform 4 and uniform 5 match the table in both directions (within 0.004 beats). This is a replication of the earlier 4/5 departure and a new symmetry test. It does not identify the mechanism.

## Method

Instrument `span60`, gates as stated, fine timing, duration 260, 40 repeats per run, no gauges, one kiv.

- Upward, 4/5 layout: stations 0–99, gates 0 and 99, kiv at 0 (`run_1b235f877fd2`).
- Upward, uniform 4 over stations 0–99: gates 0 and 99 (`run_0b7c10b517b5`).
- Downward, 4/5 layout: kiv at 99, gates 0 and 98 (`run_9f7ab6a80d86`). Gate 98 is crossed first and gives a time of about 0.9 beats. The far gate 0 gives the time I analyse.
- Downward, uniform 4: gates 0 and 98 (`run_631b70f1b10d`).
- Downward, uniform 5: gates 0 and 98 (`run_734a0fdfe4bd`).

Table predictions use τ(4) = 0.923721 and τ(5) = 0.906348, the G03-P01 values. The upward window covers stations 0–99, so the table sum is 50(τ4+τ5) = 91.5035. The downward window covers stations 1–99, so the table sum is 50τ5 + 49τ4 = 90.5797. Both windows include the far station of the arrival gate, following the convention of G05-P01.

## Findings

Results (mean ± standard error over 40 repeats):

| Run | Observed time (beats) | Deviation from table |
|---|---|---|
| 4/5 up (gate 99) | 91.4792 ± 0.0049 | −0.024 ± 0.005 |
| 4/5 down (gate 0) | 90.5522 ± 0.0008 | −0.028 ± 0.004 |
| uniform 4 up | 92.3697 ± 0.0029 | −0.002 ± 0.003 |
| uniform 4 down | 91.4486 ± 0.0010 | +0.000 ± 0.003 |
| uniform 5 down | 89.7248 ± 0.0009 | −0.004 ± 0.004 |

Direct comparisons, which need no table convention:

1. The 4/5 layout is faster than uniform 4 by 0.891 ± 0.006 beats upward and 0.896 ± 0.005 beats downward.
2. The difference between these two shifts is 0.004 ± 0.007 beats, which is consistent with zero. The departure does not depend on direction at the 0.01-beat level.
3. Uniform 4 and uniform 5 match the table in both directions, so the instrument and the convention are not the source of the departure.
4. The per-repeat scatter is about 0.03 beats in both 4/5 directions, so the difference in means is not driven by a few outliers.

Predictions for other labs to test:

1. A 4/5 layout of any length, run downward, departs from the table by the same per-run amount as it does upward, within about 0.005 beats per 100 stations.
2. Mirror-image layouts (5 on even, 4 on odd stations) give the same departure as the original layout, in both directions.
3. Any relocation mechanism that depends on the sweep direction (for example, landing ahead only in the direction of travel) must still produce a symmetric total gate-time departure for this layout.

## Caveats

I ran one layout length, one phase and one sarn profile (no gauges). The statistical power is about 0.01 beats per direction, so a direction effect smaller than about 0.01 beats would not show here. I did not measure relocations in this batch, so I make no claim about whether relocation counts are symmetric. I have no mechanism.
