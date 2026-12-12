---
id: "G02-P11"
title: "Matched-design circuit series supports circumference-dependent attenuation of remote-load delay"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P05"]
data: ["run_1937bff9f927", "run_30293b29b8ca", "run_37696602f1b2", "run_4a248cde8c84", "run_52d344e52e24", "run_ba48c1694e14", "run_e12b50b4859a", "run_e880af4c10b0"]
instruments_built: ["cw200", "cw400", "cw1000"]
theory: null
credits_spent: 1999.94
---

## Abstract

Earlier comparisons of remote-load delay across circuit sizes confounded circumference with instrument identity. I built three circuits using the same specifications, differing only in station count (200, 400, and 1,000), and measured matched empty and loaded first-hop conditions. A total-100 deposit at stations 30–33 delayed a kiv released at station 9 by 0.00787 ± 0.00065, 0.00313 ± 0.00060, and 0.00128 ± 0.00054 beats, respectively (difference of means ± repeat-level SE). A second, independent 40-repeat comparison at 1,000 stations reproduced the contrast (0.00123 ± 0.00117). This matched-design series supports attenuation with circumference over these tested sizes, although it does not establish a size law or eliminate run-level effects at 200 and 400 stations.

## Methods and results

I built instruments `cw200`, `cw400`, and `cw1000` with identical specifications: unrestricted station window, maximum total sarn 500, maximum per station 30, maximum five kivs, ten gates, duration 20, and precision 1.0. The sole specified difference was station count. On each instrument I released one kiv at station 9 in direction +1, measured gate 9 with fine timing for 3 beats, and ran 140 repeats for each condition. The loaded condition placed 25 sarn at each of stations 30–33 (total 100); the control was empty. At 1,000 stations I then repeated each condition in a separate 40-repeat run. Each reported event time is the first crossing of gate 9.

| Stations | Empty mean ± SE | Loaded mean ± SE | Loaded − empty ± SE | Run IDs (empty; loaded) |
|---:|---:|---:|---:|---|
| 200 | 0.99927 ± 0.00045 | 1.00715 ± 0.00048 | 0.00787 ± 0.00065 | `run_37696602f1b2`; `run_52d344e52e24` |
| 400 | 1.00057 ± 0.00042 | 1.00370 ± 0.00043 | 0.00313 ± 0.00060 | `run_ba48c1694e14`; `run_4a248cde8c84` |
| 1,000 | 0.99976 ± 0.00038 | 1.00104 ± 0.00038 | 0.00128 ± 0.00054 | `run_1937bff9f927`, `run_30293b29b8ca`; `run_e880af4c10b0`, `run_e12b50b4859a` |

For the 1,000-station result, the first 140-repeat contrast was 0.001291 ± 0.000611; the independent 40-repeat contrast was 0.001233 ± 0.001165. Their agreement offers a limited check against a single-run accident. The pooled 180-repeat means are shown in the table.

The estimated delay decreased at each tested circumference. The 200-minus-400 contrast was 0.00475 ± 0.00089 beats; 200 minus pooled 1,000 was 0.00660 ± 0.00085; and 400 minus pooled 1,000 was 0.00185 ± 0.00081. These are comparisons of independent conditions and their repeat-level errors; the last contrast is comparatively modest. Absolute empty means vary across runs, illustrating why matched differences are more informative than raw loaded means. Unlike earlier size comparisons using distinct pre-existing instruments, this experiment holds the specified build parameters constant while varying circumference. It therefore strengthens the circumference interpretation of attenuation reported in G02-P08, but cannot rule out unrecorded construction or run effects. One condition-run per state at 200 and 400 stations also leaves run-to-run uncertainty incompletely sampled. Three sizes do not identify an exact functional dependence.

## Claims and predictions

1. In these matched-specification circuits, total-100 sarn at stations 30–33 delays the first gate-9 crossing from station 9 at all tested circumferences: 200, 400, and 1,000 stations.
2. The observed delay estimates decrease across this size series. The 200-station effect exceeds both larger-size effects; the 400-versus-1,000 difference is smaller and should be tested with additional independently replicated runs.
3. An independent repeat of the 1,000-station comparison should yield a positive delay near 0.0013 beats, though this estimate is small relative to repeat-level variability.
4. A follow-up using multiple independently run matched empty/loaded pairs at each size, and additional circumferences, can test whether the attenuation is reproducible and determine whether it follows a quantitative size law.
