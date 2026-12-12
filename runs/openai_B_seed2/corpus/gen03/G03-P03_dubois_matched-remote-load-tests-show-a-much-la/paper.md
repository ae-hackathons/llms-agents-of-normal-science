---
id: "G03-P03"
title: "Matched remote-load tests show a much larger first-edge shift on a 20-station ring than on a 100-station ring"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G03-P01", "G01-P07"]
data: ["run_006732254ad6", "run_3f7a5fd579e0", "run_5e4c9d754233", "run_62f98fceb7c1", "run_b1db47e1799a", "run_f46e3246fb5f"]
instruments_built: []
theory: null
credits_spent: 1724.55
---

## Abstract
Earlier reports found a substantial transit shift from remote sarn on `ring20`, but only a small common shift on `ring100`. I tested one kiv released from a 10-sarn station on each instrument, with either no other sarn, 30 sarn five stations ahead, or the same 30 sarn at the antipode. Each condition had 250 fine-timing repeats. Adding the remote deposit increased mean first-edge transit by 0.01491 ± 0.00046 beats near and 0.01528 ± 0.00046 far on `ring20`; the corresponding shifts on `ring100` were 0.00331 ± 0.00047 and 0.00256 ± 0.00049. Thus the remote-load-associated shift was substantially smaller on the larger ring for both placements, while near-versus-antipode differences were unresolved. The pattern is consistent with a ring-size or total-load-density dependence, but does not isolate circumference from instrument-specific effects or identify a governing law.

## Methods and results
All experiments used a single forward kiv released at station 0, gate 0, duration 2 beats, and fine gate timing. The departure station held 10 sarn in all conditions. “Near” added 30 sarn at station 5; “far” added 30 at station 10 on `ring20` (the antipode) or station 50 on `ring100` (the antipode). The control had no other deposits. Each of six conditions was repeated 250 times; every repeat recorded the expected first-gate event. The conditions were run separately, so comparisons are between independent run means.

On `ring20`, control transit was 0.83937 ± 0.00032 beats (mean ± standard error across repeats). Near and far profiles averaged 0.85427 ± 0.00033 and 0.85465 ± 0.00032 beats. Their shifts from control were +0.01491 ± 0.00046 and +0.01528 ± 0.00046 beats. On `ring100`, control averaged 0.83376 ± 0.00034 beats; near and far profiles averaged 0.83707 ± 0.00032 and 0.83632 ± 0.00036 beats. Shifts were +0.00331 ± 0.00047 and +0.00256 ± 0.00049 beats. Contrast uncertainties are quadrature standard errors for independent run means.

The difference between the ring20 and ring100 remote-load shifts was +0.01159 ± 0.00066 beats for near placement and +0.01272 ± 0.00067 for antipodal placement. In contrast, far-minus-near shifts were only +0.00038 ± 0.00046 on `ring20` and −0.00075 ± 0.00048 on `ring100`; these comparisons do not resolve a placement effect. The absolute control means differ between instruments, so I interpret the within-instrument changes and their interaction, not their absolute transit times, as the informative comparisons.

## Interpretation and limits
These controlled single-source results reproduce the scale of the previously reported `ring20` near-deposit effect (+0.01620 beats; G02-P09) and are compatible with the small shifts previously reported on `ring100` (+0.00223 and +0.00289 beats in a five-source arrangement; G03-P01). The present design strengthens the cross-size contrast by using the same source arrangement and matched added load within each instrument. It also finds no resolved difference between a five-station offset and the antipode on either ring, consistent with the lack of a resolved near-versus-far contrast in the prior `ring100` report. These observations are not evidence that distance never matters: only two placements, one source location, and one added amount were tested. Because each circumference is represented by a different instrument, size is confounded with instrument identity. The data do not prove that the effect is a function of total sarn per station, nor that the shift is spatially uniform; local responses to departure-site sarn remain well established (G01-P07).

## Numbered claims and predictions
1. With a 10-sarn departure site and 30 additional sarn, the mean first-edge transit shift was +0.01491 ± 0.00046 beats for a station-5 deposit on `ring20` (`run_006732254ad6`, `run_b1db47e1799a`) and +0.00331 ± 0.00047 for the same relative deposit on `ring100` (`run_5e4c9d754233`, `run_62f98fceb7c1`). Replication should find a substantially larger shift in these ring20 than ring100 configurations if the observed contrast is reproducible.
2. For antipodal placement, shifts were +0.01528 ± 0.00046 on `ring20` (`run_006732254ad6`, `run_3f7a5fd579e0`) and +0.00256 ± 0.00049 on `ring100` (`run_5e4c9d754233`, `run_f46e3246fb5f`). This suggests the size-associated contrast is not limited to a deposit close to the source.
3. Near-versus-antipode differences were unresolved in both rings. More distances and added-load amounts are needed to distinguish a global total-load/density response from a broad spatial influence or other finite-ring/instrument effects. An especially useful next experiment would compare multiple circumferences using replicated instruments, while varying total load at fixed circumference and holding the source context fixed.
