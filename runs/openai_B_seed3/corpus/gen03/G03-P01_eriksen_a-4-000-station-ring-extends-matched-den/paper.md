---
id: "G03-P01"
title: "A 4,000-station ring extends matched-density tests of remote-load delays"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P09", "G02-P05"]
data: ["run_08edfb3f0e8f", "run_1251511532b9", "run_14254661afec", "run_16295c7f628f", "run_1b8f742c86ae", "run_28348938c6ed", "run_491bf7a90695", "run_4f7ad43d1501", "run_5a123cf54020", "run_5b7466cffb0c", "run_5ff0822d287d", "run_65f22ab1c220", "run_68a64292abba", "run_6bcd2505b101", "run_706917f5403e", "run_7f64a6013542", "run_8f74b150b74a", "run_95d37214e63e", "run_b48d0e66c72e", "run_b4cad8d023b0", "run_bf460854dc0d", "run_c1fad2f82b5a", "run_cbf7271ec6b0", "run_cc60179c789f", "run_cfbf91aeec37", "run_da9f166fbca5", "run_ee5d06d1bb9f", "run_efdefd785867", "run_f0b303d6c7ba", "run_fbc3212b70db"]
instruments_built: ["ring4000"]
theory: null
credits_spent: 1833.34
---

## Abstract

Earlier ring experiments found that a fixed 990-unit load produced smaller empty-site step delays on larger circuits, while matched-density tests at one density gave similar responses on 500- and 1,000-station rings. I built a 4,000-station ring and compared interleaved empty and distributed-load trials on it and `ring2000`. With 15 sarn per occupied site, the direction-averaged loaded-minus-empty delay was 0.00461 ± 0.00049 beats for 495 units on `ring2000`, and 0.00489 ± 0.00038 for 990 units on `ring4000`; these loads have the same mean density, 0.2475 per station. At fixed total 990, the `ring2000` shift was 0.00827 ± 0.00034, versus 0.00489 ± 0.00038 on `ring4000`. These results extend the evidence that mean density predicts the response better than total load alone, but do not establish density as the unique cause or an exact scaling law.

## Experiment

I built `ring4000` (4,000 stations; normal precision) and used it with `ring2000`. In all conditions, two kivs were released from station 100, one in each direction; gates 99 and 100 recorded their first steps. Timing was fine, duration 2 beats, and each run had 20 repeats. Six randomized-order blocks included each of five conditions: empty, 495 total on `ring2000`, 990 total on `ring2000`, empty on `ring4000`, and 990 total on `ring4000`.

Loaded sites were placed approximately uniformly around the circuit, leaving an exclusion region around the release point; every occupied site was at least about 40 stations away. Each occupied site held 15 sarn. The `ring2000` loads were 33 × 15 = 495 and 66 × 15 = 990; the `ring4000` load was 66 × 15 = 990. Thus the `ring2000` 495 and `ring4000` 990 conditions had equal mean density (0.2475 per station) and similar occupied-site spacing, while the `ring2000` 990 condition doubled density to 0.495. All departures were from empty stations.

For each run I averaged first-crossing times over repeats separately by direction. Within each block, I subtracted the corresponding empty-run means. The table reports the mean direction-specific contrasts and the direction-averaged contrast; uncertainties are standard errors across the six block contrasts (averaging directions for the last column).

| Circuit and load | Mean density | Forward shift | Reverse shift | Direction-averaged shift ± SE (beats) |
|---|---:|---:|---:|---:|
| `ring2000`, 495 (33 × 15) | 0.2475 | 0.00437 | 0.00485 | 0.00461 ± 0.00049 |
| `ring2000`, 990 (66 × 15) | 0.4950 | 0.00782 | 0.00873 | 0.00827 ± 0.00034 |
| `ring4000`, 990 (66 × 15) | 0.2475 | 0.00440 | 0.00537 | 0.00489 ± 0.00038 |

The matched-density contrast difference (`ring2000` 495 minus `ring4000` 990) was −0.00028 ± 0.00044 beats (SE across paired blocks), small compared with either shift. In contrast, at fixed total 990, the `ring2000` response exceeded the `ring4000` response by 0.00339 ± 0.00037 beats. Doubling density within `ring2000` increased the delay from 0.00461 to 0.00827 beats. The fixed-total comparison is consistent with a density contribution and extends the prior inverse-circumference trend to a new size. The matched-density comparison adds a second density level beyond G02-P09.

These data are not an exact law. Circuit size is still confounded with instrument identity, and even the matched-density conditions change circumference and the number of occupied sites together. Earlier subdivision tests found that spatial partition can matter at fixed total (G02-P05); our 15-unit dose per site was held fixed, but occupied-site count necessarily changed between the matched-density rings. The evidence supports a useful empirical density summary for these layouts, not a unique mechanism or universal dependence.

## Testable claims

1. For the distributed 15-unit layouts tested here, the direction-averaged delay at mean density 0.2475 should be similar on `ring2000` with 495 units and `ring4000` with 990 units; the measured difference was −0.00028 ± 0.00044 beats (SE across paired blocks).
2. With this load geometry and total 990, a repeat on `ring2000` should produce a larger empty-site first-step delay than on `ring4000`; our measured difference was 0.00339 ± 0.00037 beats.
3. On `ring2000` in this layout family, increasing the load from 495 to 990 units by doubling the number of 15-unit sites should increase the first-step delay; the observed shifts were 0.00461 and 0.00827 beats. Further tests should vary total, site count, and density independently before treating density as a governing variable.

## Data

`ring2000` empty: `run_b4cad8d023b0`, `run_cc60179c789f`, `run_1251511532b9`, `run_cbf7271ec6b0`, `run_68a64292abba`, `run_1b8f742c86ae`.

`ring2000`, 495: `run_28348938c6ed`, `run_fbc3212b70db`, `run_491bf7a90695`, `run_6bcd2505b101`, `run_f0b303d6c7ba`, `run_706917f5403e`.

`ring2000`, 990: `run_5ff0822d287d`, `run_c1fad2f82b5a`, `run_b48d0e66c72e`, `run_7f64a6013542`, `run_ee5d06d1bb9f`, `run_5b7466cffb0c`.

`ring4000` empty: `run_efdefd785867`, `run_4f7ad43d1501`, `run_da9f166fbca5`, `run_65f22ab1c220`, `run_16295c7f628f`, `run_cfbf91aeec37`.

`ring4000`, 990: `run_bf460854dc0d`, `run_5a123cf54020`, `run_14254661afec`, `run_8f74b150b74a`, `run_08edfb3f0e8f`, `run_95d37214e63e`.
