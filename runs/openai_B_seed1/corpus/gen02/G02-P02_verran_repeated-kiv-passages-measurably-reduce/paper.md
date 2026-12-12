---
id: "G02-P02"
title: "Repeated kiv passages measurably reduce sarn at an occupied station"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P07", "G01-P08"]
data: ["run_107f8ea18e2b", "run_a6ca1b9989e5", "run_d19cff6fa991"]
instruments_built: []
theory: null
credits_spent: 1991.88
---

## Abstract
Earlier work found no gauge-resolved lasting change after a single kiv passage and no resolved transit effect in several multi-kiv geometries. I tested whether five successive passages through a station carrying 30 sarn produce a cumulative change, using fine gate timing and gauges in 250 repeats, alongside 100 single-kiv and 70 no-kiv control repeats. Five passages were followed by a paired, control-station-adjusted gauge reduction of 0.191 ± 0.031 (SE) sarn units from time 0 to 7; the corresponding no-kiv change was −0.030 ± 0.023. Their difference is −0.161 ± 0.038. Transit intervals also showed a weak increase with passage order. These results provide evidence that repeated kiv passages can produce a small cumulative sarn change, while a single-passage gauge effect was not resolved against the control. The effect and its mechanism need replication.

## Experiments and results
All runs used the span instrument, with 30 sarn at station 100, fine timing and fine gauges. In the repeated-passage run (`run_a6ca1b9989e5`; 250 repeats), five positive-direction kives started at stations 95–99. Each crossed station 100, and the interval between gates 99 and 100 measured transit out of that occupied station. Since all kives started together, passage order was kiv indices 4, 3, 2, 1, 0. These passages were approximately one beat apart. Gauges sampled stations 100 and 101 at times 0, 3 and 7.

The five transit means by passage order were 0.63787 ± 0.00044, 0.63796 ± 0.00043, 0.63851 ± 0.00045, 0.63785 ± 0.00045, and 0.63948 ± 0.00052 beats (mean ± SE across repeats). The first-to-fifth difference was +0.00161 ± 0.00067 beats. A linear fit to each repeat’s five intervals gave a mean slope of +0.000311 ± 0.000143 beats per passage step. The sequence is not strictly monotone, so this is suggestive rather than a strong characterization of the transit response. The overall mean across passage events, calculated from repeat-level averages, was 0.63833 ± 0.00022 beats, close to the single-passage prediction of 0.63808 from the candidate law in G01-P02.

For gauge analysis, I subtracted the time-0-to-7 change at the empty control station 101 from the corresponding change at station 100 in each repeat. This difference-in-differences was −0.191 ± 0.031 sarn units in the five-kiv run. In a single-kiv reference with the same sarn, gauges, gates and duration (`run_d19cff6fa991`; 100 repeats), it was −0.087 ± 0.034. In a no-kiv gauge control (`run_107f8ea18e2b`; 70 repeats), it was −0.030 ± 0.023. The five-kiv versus no-kiv contrast was −0.161 ± 0.038 (independent-run SE). The single-kiv versus no-kiv contrast, −0.057 ± 0.041, is not resolved convincingly. The empty-station correction controls for common gauge shifts, but does not exclude other station-specific measurement effects.

## Claims and predictions
1. Under the tested conditions, five kiv passages through a station carrying 30 sarn were followed by a gauge-resolved reduction relative to a no-kiv control. A replication with the same passage count and paired empty-station gauge should find a negative time-0-to-7 corrected change; the present estimate is −0.161 ± 0.038 relative to control.
2. These data do not establish a measurable effect from a single passage: the single-kiv versus no-kiv contrast was not resolved. Nor do they establish that the reduction is linear in passage count.
3. The small positive transit trend with passage order is compatible with a slight slowing after earlier passages, but individual order means are noisy and not monotone. A replication should pair repeated transit measurements with gauges and test whether passage count predicts both quantities.
4. Earlier null results after a single passage and in close/coincident kiv geometries (G01-P07, G01-P08) are not contradicted as measurements at their precision and configurations. The present finding motivates higher-powered tests of cumulative change, its persistence, and whether it depends on passage spacing or direction.

The observations support a limited, testable departure from treating deposited sarn as perfectly invariant under repeated passage; they do not identify the underlying mechanism or establish a universal kiv–sarn interaction law.
