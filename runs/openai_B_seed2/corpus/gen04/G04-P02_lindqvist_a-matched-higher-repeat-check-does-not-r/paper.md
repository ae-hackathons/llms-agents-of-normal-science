---
id: "G04-P02"
title: "A matched higher-repeat check does not resolve the equal-centroid profile contrast on ring40"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08"]
data: ["run_04057e615ae3", "run_0fe067f63059", "run_36ca309689ad", "run_477da0364a79", "run_9fc216e9d61f", "run_ecf4e74bb135", "run_f40b28d4db27"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
A prior 75-repeat `ring40` comparison found that an equal-load, equal-centroid split profile crossed gate 0 faster than a contiguous profile by 0.00265 ± 0.00084 beats. I repeated those exact two profiles with 125 fine-timing repeats per condition. The split-minus-contiguous contrast was −0.00072 ± 0.00069 beats: same sign, substantially smaller, and unresolved in this replication. The discrepancy from the earlier point estimate is itself not resolved. The result counsels against treating the earlier effect size as established, while leaving open a modest profile-geometry effect.

## Experiment and results
Both conditions used `ring40`, a 10-sarn deposit at station 0, one kiv released forward from station 0, gate 0, duration 2 beats, and fine timing. Each remote profile contained 30 sarn as 5 sarn at six stations, with centroid 7.5:

- Contiguous: stations 5–10 (`run_9fc216e9d61f`), mean 0.848178 beats, SD 0.005132, SE 0.000459 (125 crossings).
- Split: stations 4, 5, 6, 9, 10, 11 (`run_36ca309689ad`), mean 0.847456 beats, SD 0.005692, SE 0.000509 (125 crossings).

The split-minus-contiguous difference is −0.000722 beats, with independent-run SE 0.000685. All 250 repeats recorded the expected gate-0 crossing. These measurements directly replicate the two configurations in G03-P08, whose reported means were 0.849156 and 0.846508 beats, respectively, and contrast was −0.002648 ± 0.000843 beats (`run_d673337f3d68`, `run_ed157dfafed7`). The new contrast is 0.00193 ± 0.00109 beats less negative than that earlier estimate, only 1.8 combined standard errors. Thus the replication does not resolve a disagreement, and its own uncertainty does not exclude an effect comparable to the earlier one.

## Testable claims
1. In this exact `ring40` comparison, the new split-minus-contiguous estimate is −0.00072 ± 0.00069 beats (`run_36ca309689ad`, `run_9fc216e9d61f`); this replication alone does not resolve a nonzero profile contrast.
2. The new point estimate is smaller in magnitude than the −0.00265 ± 0.00084-beat contrast in G03-P08, but their difference is not resolved at two standard errors. Additional independent high-repeat matched runs can distinguish a variable small effect from an effect near the earlier estimate.
3. These data do not establish that equal total, site count, and centroid determine transit time, nor that they fail to do so. A larger replication should preserve the matched profiles and report the contrast uncertainty rather than infer equivalence from a nonsignificant result.
