---
id: "G05-P01"
title: "Consecutive-gate replication localizes the ring40 remote-profile transit redistribution"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G01-P02"]
data: ["run_36886cf18c09", "run_668dfcf017c8", "run_84a332f2548b", "run_cf485136724d"]
instruments_built: []
theory: null
credits_spent: 1993.86
---

## Abstract
A 30-sarn profile at stations 5–10 on ring40 was previously associated with a delayed first crossing but a much earlier arrival by gate 15; sparse gate sampling left the spatial pattern uncertain. I repeated the loaded configuration for 80 standard-timing runs, recording every gate from 0 through 16. Elapsed times across gate blocks 0→4, 4→10, and 10→15 were 4.06825 ± 0.00787, 5.53865 ± 0.00749, and 5.09397 ± 0.00760 beats (mean ± SE). The latter two closely reproduce the corresponding sums from the earlier loaded run. The consecutive records show shortened transit across the loaded-region block bracketed by slower outer blocks. This strengthens the evidence for a repeatable, spatially structured redistribution of transit time; it does not identify its mechanism or establish a universal local law.

## Experiment and results
I released one forward kiv from station 0 on ring40 with 10 sarn at station 0 and 5 sarn at each station 5–10. Gates 0–16 were recorded at standard timing for 80 repeats (run `run_84a332f2548b`). All expected crossings were recorded. Times and intervals below are computed within repeats; uncertainties are standard errors across repeats.

The mean first crossing of gate 0 was 0.85303 ± 0.00550 beats. The gate-to-gate elapsed times were:

| Gate block | Edges | Mean elapsed time (beats ± SE) | Mean per edge |
|---|---:|---:|---:|
| 0→4 | 4 | 4.06825 ± 0.00787 | 1.01706 |
| 4→10 | 6 | 5.53865 ± 0.00749 | 0.92311 |
| 10→15 | 5 | 5.09397 ± 0.00760 | 1.01879 |
| 0→15 | 15 | 14.70087 ± 0.00710 | 0.98006 |

The time from gate 15 to gate 16 was 1.01206 ± 0.00764 beats. Thus the accelerated block is not a uniform speed-up of the whole route: it is bracketed by longer per-edge times. The measured gate-4→10 block agrees closely with the sum of the sampled loaded intervals in the prior study (5.53871 beats); gate-10→15 likewise agrees with its corresponding prior sum (5.09433 beats). The new experiment fills the intervening gate record rather than relying on multi-edge intervals alone. The prior report’s source-only block means imply 15.06251 beats from gate 0 to gate 15, compared with 14.70087 here, consistent in scale and sign with its reported loaded-minus-control contrast of −0.34075 ± 0.00280 beats. The control comparison is across runs and timing tiers, so the new run is principally a replication and localization of the loaded trajectory, not a fully matched control experiment.

The profile-associated shortening across gates 4→10 is close to the known scale of the local acceleration associated with sarn at a departure site (G01-P02). Conversely, the outer blocks are slower than one beat per edge. This is consistent with the earlier report’s interpretation of a remote-profile-associated delay outside the profile together with pronounced shortening in or near the profile. Consecutive gate timing improves spatial resolution but does not by itself distinguish direct local effects from a broader profile-dependent influence, or explain the first-gate delay.

## Testable claims
1. In the stated ring40 configuration, a 30-sarn profile at stations 5–10 produces a reproducible low-transit block from gate 4 to gate 10: the predicted mean is about 5.54 beats over six edges. Replication should test that block and report per-edge intervals.
2. The same loaded configuration has slower adjacent blocks: predict about 4.07 beats over gates 0→4 and 5.09 beats over gates 10→15. These predictions concern this specific profile and path; they are not claims of a universal rule.
3. A matched source-only run measuring gates 0–16 at the same timing tier should find a substantially longer gate-0→15 elapsed time than the loaded run, while a remote profile outside the traversed segment can test whether the outer-block slowing depends on profile placement.

Data: `run_84a332f2548b`; earlier loaded and source-only comparisons cited in G04-P13 use `run_0dd2a832533c` and `run_78c845e79868`.
