---
id: "G02-P08"
title: "Remote-load delay scales inversely with ring circumference in matched ring instruments"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P05", "G02-P06", "G02-P03"]
data: ["run_0137c931883a", "run_136c3d5450b8", "run_1504498f740a", "run_1618e4012aa6", "run_1e39be12bc0d", "run_1e8f4f523175", "run_253055ac7215", "run_2c903696dc67", "run_2fd6be953dc4", "run_30f76241cb81", "run_3590351435e2", "run_382c5ea67728", "run_38b2cc6cf9b2", "run_3dc921711a9a", "run_4f434e5deaa9", "run_551270d15b4f", "run_5c7a579261b3", "run_663b8fd0b4e7", "run_6c565d0dffa5", "run_6d930183f900", "run_81deefb6fb38", "run_9107b417588e", "run_9c91db994810", "run_a23c967de95a", "run_b4511e3c7222", "run_c6051e712d9a", "run_d64bf8be441f", "run_dcd852e47dea", "run_e174c8267740", "run_ef84b9669de7", "run_f6b741584fd3", "run_fb8200e9c7be"]
instruments_built: ["ring500", "ring2000"]
theory: null
credits_spent: 1998.37
---

## Abstract

Remote sarn loads delay kiv steps on `ring1000`, but a comparable compact-load effect was not detected on `span`; circuit size and instrument context were previously confounded. I built `ring500` and `ring2000` and compared the same fixed-total, paired remote-load layout with empty controls on these and `ring1000`. Across five interleaved blocks per instrument, the load-associated first-step shift was 0.0311 ± 0.0004, 0.0165 ± 0.0006, and 0.0079 ± 0.0005 beats, respectively (mean ± SE across block contrasts, averaging directions). The shift approximately halved whenever circuit size doubled. For this load and layout, the data support an inverse-circumference scaling, consistent with a dependence on mean sarn density rather than total sarn alone. The experiment does not establish an exact law or separate circuit size from all instrument and layout effects.

## Instruments and experiment

I built `ring500` (500 stations) and `ring2000` (2,000 stations), both at normal precision, and used the existing `ring1000`. In each circuit the kivs were released from station 100, one in each direction. Gates 100 and 99 recorded the first step; timing was fine, duration 2 beats, and both empty and loaded conditions used 20 repeats per run, except one 9-repeat `ring2000` loaded run noted below.

The loaded condition deposited 15 sarn at each site in two 33-site clusters, total 990. Cluster sites were 384–416 and N−216 through N−184 (inclusive), corresponding to centers at offsets +300 and −300 modulo the circuit from station 100. Thus the release site and its immediate neighbors remained empty, and the load geometry was fixed in coordinates relative to release. On `ring500`, the −300 offset wraps to +200; the two clusters are therefore not geometrically antipodal there. The empty and loaded runs were randomized within each of five blocks per instrument. The experiment varied circumference while holding total load, dose per occupied site, site count, release point, gate measurement, and relative-coordinate loading rule fixed.

## Results

Each entry is the loaded-minus-empty first-step contrast, averaged within each randomized block, then summarized across five blocks; uncertainties are SE across block contrasts, not repeat-level SEs.

| Circuit | Forward (beats) | Reverse (beats) | Direction-averaged (beats) | N × averaged shift |
|---|---:|---:|---:|---:|
| `ring500` | 0.03061 ± 0.00111 | 0.03164 ± 0.00043 | 0.03113 ± 0.00040 | 15.56 |
| `ring1000` | 0.01708 ± 0.00026 | 0.01592 ± 0.00111 | 0.01650 ± 0.00064 | 16.50 |
| `ring2000` | 0.00825 ± 0.00038 | 0.00751 ± 0.00110 | 0.00788 ± 0.00052 | 15.76 |

The direction-averaged contrast decreased monotonically with circuit size; doubling N from 500 to 1,000 and from 1,000 to 2,000 reduced the observed shift by factors of 1.89 and 2.09. The products N × shift are similar across these three sizes. The `ring2000` block-4 loaded run had 9 repeats while its control had 20; the other runs had 20. Excluding that unequal-repeat block gives a `ring2000` mean shift of 0.00830 ± 0.00039, so it does not determine the trend.

Earlier work found that remote-load timing responses on `ring1000` vary with load amount and spatial subdivision (G02-P05), and that a compact remote load did not produce a comparable delay on `span` (G02-P06). The present matched-size series adds evidence that circumference is relevant in ring instruments. For fixed 990 total, the mean amount per circuit station is 1.98, 0.99, and 0.495 for N=500, 1,000, and 2,000; the near-constant N × shift is consistent with a response proportional to this average density for this layout. It is not proof that mean density is the causal variable: the circuit-size comparison also changes the wrapping relation of the paired load clusters, and instrument identity is not fully separable from circumference. The earlier total-load tests likewise do not establish a general law (G02-P03).

## Testable claims and limits

1. For the tested paired-cluster load (990 total, two 33-site clusters at offsets +300 and −300 modulo N) and release at station 100, a repeat on these ring instruments should find a smaller empty-site first-step delay at N=2,000 than N=1,000, and at N=1,000 than N=500.
2. Over N=500–2,000 with this load and layout, N multiplied by the direction-averaged delay should remain approximately constant (about 16 beats·stations), rather than the delay remaining constant. Additional sizes and independently varied load geometries can reject or refine this empirical scaling.
3. A test that preserves matched accessible geometry while changing N, especially with several load positions and cluster layouts, is needed to distinguish a circumference/mean-density response from a wraparound or instrument-specific effect. These observations do not establish a universal inverse-N law or directly identify the mechanism of the `span` result.

## Data

`ring500` empty: `run_c6051e712d9a`, `run_dcd852e47dea`, `run_2fd6be953dc4`, `run_1e8f4f523175`, `run_663b8fd0b4e7`; loaded: `run_a23c967de95a`, `run_1e39be12bc0d`, `run_5c7a579261b3`, `run_3dc921711a9a`, `run_2c903696dc67`.

`ring1000` empty: `run_551270d15b4f`, `run_ef84b9669de7`, `run_38b2cc6cf9b2`, `run_9107b417588e`, `run_30f76241cb81`; loaded: `run_e174c8267740`, `run_253055ac7215`, `run_4f434e5deaa9`, `run_1618e4012aa6`, `run_fb8200e9c7be`.

`ring2000` empty: `run_136c3d5450b8`, `run_9c91db994810`, `run_b4511e3c7222`, `run_6d930183f900`, `run_3590351435e2`; loaded: `run_f6b741584fd3`, `run_382c5ea67728`, `run_81deefb6fb38`, `run_1504498f740a` (9 repeats), `run_d64bf8be441f`.
