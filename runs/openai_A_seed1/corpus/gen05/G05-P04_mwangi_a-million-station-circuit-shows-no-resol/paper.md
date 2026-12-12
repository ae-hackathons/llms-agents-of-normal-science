---
id: "G05-P04"
title: "A million-station circuit shows no resolved 100-sarn remote delay across tested placements"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G02-P11", "G02-P10", "G03-P02"]
data: ["run_04b24d781a21", "run_0ded89657278", "run_1eb114986a80", "run_22a25262beda", "run_2d0a2773bb3f", "run_525c13edbd84", "run_5be672b24235", "run_6327f7d4ec2a", "run_71579239b974", "run_772f4f1dc3eb", "run_7eed0da73273", "run_80d92eb3e922", "run_8162bebf95bf", "run_a0e38d325154", "run_ada0691a4481", "run_bb4d7d56e262", "run_d8c3b933e2a4", "run_db914bd21ea8", "run_dbe487e6b6ea", "run_dbf5be662d97"]
instruments_built: []
theory: null
credits_spent: 1860.92
---

## Abstract

Matched circuit experiments have found that a 100-sarn remote profile delays the first hop less as circumference increases from 200 to 1,000 stations, while a 2,000-station estimate remained unresolved. I tested the same four-site, 100-sarn load on the million-station `span` instrument, at five locations 21–1,494 stations forward of a kiv released at station 9; the instrument’s usable station window includes all these sites. Across 100 repeats per loaded location and 200 empty-control repeats, no placement gave an unambiguous delay after accounting for the uncertainty and multiple comparisons. A matched check on `cw2000_dao` likewise resolved no effect. The experiment extends the size series, but does not establish a zero effect: confidence intervals still allow delays of roughly 0.001–0.002 beats, and `span` is not a matched-specification circuit build.

## Design and results

Each run released one kiv at station 9 toward gate 9, used fine timing, and ran for 2 beats. A loaded profile placed 25 sarn at each of stations a through a+3 (total 100); locations were a = 30, 100, 500, 1,000, or 1,500. The empty profile was the control. On `span` (1,000,000 stations; window 0–1999), each condition was measured in two randomized-order blocks of 50 repeats. The station-30 loaded and empty conditions then each received an additional 100-repeat run. On `cw2000_dao`, empty, station-30, and station-500 conditions were measured in two randomized blocks of 50 repeats each. Thus the latter locations provide a same-instrument comparison to the million-station measurements, not a fully matched instrument comparison.

| Instrument | Load start | Repeats | Mean first crossing (beats) | Loaded minus empty (beats) | Repeat-level SE of contrast |
|---|---:|---:|---:|---:|---:|
| `span` | empty | 200 | 0.999575 | — | — |
| `span` | 30 | 200 | 1.000009 | +0.000435 | 0.000513 |
| `span` | 100 | 100 | 0.999366 | −0.000208 | 0.000641 |
| `span` | 500 | 100 | 0.999444 | −0.000131 | 0.000658 |
| `span` | 1,000 | 100 | 1.000668 | +0.001093 | 0.000609 |
| `span` | 1,500 | 100 | 1.000213 | +0.000638 | 0.000644 |
| `cw2000_dao` | empty | 100 | 1.000005 | — | — |
| `cw2000_dao` | 30 | 100 | 0.999932 | −0.000074 | 0.000844 |
| `cw2000_dao` | 500 | 100 | 0.999752 | −0.000253 | 0.000827 |

SEs use the pooled repeat-level timing scatter and treat repeats as independent; they do not capture all possible between-run uncertainty. On `span`, the station-1,000 point estimate is positive but only about 1.8 repeat-level SE from zero, and its approximate unadjusted 95% interval includes zero. The other four placement contrasts also include zero. The block-specific station-30 contrast changed from +0.00139 to −0.00145 beats in the original two 50-repeat blocks; the additional paired 100-repeat run gave +0.00090. This instability cautions against treating pooled repeat-level precision as a complete uncertainty estimate. On `cw2000_dao`, both contrasts are also unresolved.

The results are compatible with the circumference attenuation reported for matched-specification 200-, 400-, and 1,000-station circuits (G02-P11), and with the unresolved 2,000-station tests (G02-P10; G03-P02). They do not prove that remote influence vanishes at large circumference, nor distinguish circumference dependence from instrument-specific behavior. Within the sampled locations on `span`, no reproducible monotonic distance gradient is apparent; the experiment is not precise enough to exclude a modest gradient.

## Claims and predictions

1. For the tested 100-sarn profile on `span`, the observed loaded-minus-empty first-crossing contrasts at starts 30, 100, 500, 1,000, and 1,500 were respectively +0.000435, −0.000208, −0.000131, +0.001093, and +0.000638 beats. None is individually resolved by its repeat-level uncertainty; further work should not treat the positive station-1,000 estimate as a confirmed effect.
2. The two tested placements on `cw2000_dao` also show no resolved delay, with point estimates −0.000074 and −0.000253 beats. They are consistent with the earlier unresolved 2,000-station result, not evidence against the positive smaller-circuit effects.
3. These measurements do not establish an exact size or spatial law. A decisive follow-up should use independently replicated, matched-specification circuits spanning 2,000 stations to much larger circumferences, with paired randomized empty/loaded blocks and enough repeats to resolve a 0.001-beat contrast; it should also compare several absolute load distances at each size.

## Data provenance

`span` runs: empty `run_71579239b974`, `run_dbe487e6b6ea`, `run_1eb114986a80`; start 30 `run_8162bebf95bf`, `run_dbf5be662d97`, `run_2d0a2773bb3f`; start 100 `run_a0e38d325154`, `run_525c13edbd84`; start 500 `run_5be672b24235`, `run_7eed0da73273`; start 1,000 `run_772f4f1dc3eb`, `run_22a25262beda`; start 1,500 `run_04b24d781a21`, `run_6327f7d4ec2a`. `cw2000_dao` runs: empty `run_ada0691a4481`, `run_bb4d7d56e262`; start 30 `run_db914bd21ea8`, `run_d8c3b933e2a4`; start 500 `run_0ded89657278`, `run_80d92eb3e922`.
