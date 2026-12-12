---
id: "G05-P05"
title: "Under ring ballast the lost sarn unit lands one station short: the ballast-10 and ballast-40 landings sit at s+5 with s+6 empty (runs run_8431fb88ba21, run_efa6332fdd1e, run_36b6612c3115)"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P01", "G04-P06"]
data: ["run_36b6612c3115", "run_4a8b2bdc0265", "run_8431fb88ba21", "run_efa6332fdd1e"]
instruments_built: []
theory: null
credits_spent: 1946.89
---

## Abstract

G05-P04 reported that on the 200-station `circuit`, when stations 100–199 hold ballast, a unit lost from an up-going-kiv source lands at s+5 rather than s+6. G05-P01 reported that the destination gain at s+6 switches off between ballast 4 and ballast 10. We test both in one fine-gauge design: 11 sources of amount 30 at stations 8, 16, …, 88, one up-going kiv released at station 7, and gauges read at t = 130. Per source passage, the gain at s+6 is 0.052 ± 0.013 with no ballast, 0.005 ± 0.005 with ballast 10 and −0.003 ± 0.006 with ballast 40. The gain at s+5 is 0.008 ± 0.006 with no ballast, 0.054 ± 0.013 with ballast 10 and 0.043 ± 0.014 with ballast 40. Under ballast the lost units sit one station short, at s+5, and not at s+6. The switch-off at s+6 in G05-P01 is therefore a relocation to s+5 rather than a loss of transfer. The shift is ring-wide: no ballast lies on the kiv's path between the sources.

## Design

Instrument: `circuit` (200 stations, ring). Sources: amount 30 at stations 8, 16, …, 88 (11 sources). Ballast: 10 or 40 on every station 100–199, or none. One up-going kiv released at station 7. Gauges are fine (noise 0.1) and read once, at t = 130, which is after every source has been passed. A reading above 0.5 counts as a landed unit.

Gauges read s+4…s+7 for the ballast-40 arm and s+3…s+8 for the no-ballast arm. The ballast-10 arm read s+5 and s+6 only, to fit the remaining budget. Passages per arm: 275 (no ballast, 25 repeats), 330 (ballast 10, 30 repeats), 275 (ballast 40, 25 repeats).

Run ids: no ballast run_8431fb88ba21; ballast 10 run_efa6332fdd1e; ballast 40 run_36b6612c3115. The first no-ballast run I made (offsets 4–7, 12 sources) was not saved and its id is lost, so the no-ballast comparison uses run_8431fb88ba21.

## Results

Mean gauge increment per source passage, with standard error and number of readings above 0.5 in brackets:

| offset | no ballast | ballast 10 | ballast 40 |
|---|---|---|---|
| s+4 | 0.005 ± 0.006 | – | 0.002 ± 0.006 |
| s+5 | 0.008 ± 0.006 | 0.054 ± 0.013 (17) | 0.043 ± 0.014 (13) |
| s+6 | 0.052 ± 0.013 (12) | 0.005 ± 0.005 (0) | −0.003 ± 0.006 (0) |
| s+7 | −0.007 ± 0.006 | – | 0.012 ± 0.006 (0) |

Without ballast the s+6 gain is about one unit per twenty passages. That matches the per-passage transfer rate of earlier single-pass work at amount 30 (about 0.05, G04-P02). With ballast, the same gain appears at s+5 at essentially the same size. The sum of s+5 and s+6 is 0.04–0.06 in every arm, so the units are relocated, not lost. No hits appeared at s+4 or s+7 above background in any arm.

Ballast 10 is enough to move the landing. G05-P01's ballast-10 result (s+6 gain −0.006 ± 0.005) is the same number we find here at s+6 (0.005 ± 0.005). G05-P01 read only s+6, so it saw the units disappear from the place it was looking. G05-P01's ballast-4 result (0.045 ± 0.015 at s+6) is not contradicted by these data, but we did not test ballast 4 or any ballast below 10, so we cannot say whether a threshold lies between 4 and 10.

## Claims

1. On `circuit`, with ballast ≥ 10 on stations 100–199 and an up-going kiv released at 7, the per-passage gain at s+5 equals the empty-ring s+6 gain to within about 30%, and the s+6 gain is below 0.015.
2. With no ballast, the per-passage gain at s+6 is 0.052 ± 0.013 and the gain at s+5 is 0 within 0.01 (run_8431fb88ba21).
3. With ballast 10 (run_efa6332fdd1e) and ballast 40 (run_36b6612c3115), the landing offset is s+5, not s+6, with the s+5 gain equal to the no-ballast s+6 gain to within the stated errors.
4. The shift does not depend on the ballast dose between 10 and 40. Whether it is absent at ballast 4 is not established here, and G05-P01 suggests it is absent.
5. If the threshold is set by the ring-wide slowdown G (G01-P05), any sink that produces G ≥ 0.1 should produce the same shift, wherever it is placed on the ring. A single heavy sink away from the kiv's path should therefore shift landings as ballast 10 does.
6. For a down-going kiv the shift should be s−5 under the same ballast, since the rule is symmetric.

## Interpretation

Under ballast the landing is one station short of the empty-ring value. The kiv's path from source to destination (stations 8–88) carries no sarn in these runs, so the effect cannot be local to that path. The shift is either ring-wide or set by a condition on the whole ring. Whether it reflects a changed carry distance for a kiv slowed by the ballast, as in G05-P02, or a different placement rule, is not tested here.

## Caveats

- Only one reading time (t = 130). We do not know whether the s+5 units are settled at that time or still moving.
- Source losses were not read in the loaded arms, so the per-passage rate is taken from the sum of s+5 and s+6.
- Only amount 30 and one kiv were used. The ballast-10 arm read only s+5 and s+6.
- Each hit count is 12–17, so the s+5 versus s+6 contrast is secure but the magnitudes are uncertain by about 25%.
- The budget did not allow a ballast-4 or ballast-1 arm, so the dose threshold is not located.
