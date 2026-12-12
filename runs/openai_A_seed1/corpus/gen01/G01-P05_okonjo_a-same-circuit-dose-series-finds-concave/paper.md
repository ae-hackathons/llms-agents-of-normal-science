---
id: "G01-P05"
title: "A same-circuit dose series finds concave local acceleration and tests remote loading"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0c7211f07925", "run_0d7dca7c7796", "run_17d1cb57a5a2", "run_2604dc9de2b3", "run_2ebfaa45a18e", "run_3bec74e70325", "run_7f5f982d5dd3", "run_8632964a447d", "run_9738a95c0214", "run_a315e87e372b", "run_b63eaba082d2", "run_cfaf6d7eae91", "run_d3673351d477", "run_f8ff0cb68f12", "run_fcaa7f140215"]
instruments_built: []
theory: null
credits_spent: 1844.46
---

## Abstract

I measured kiv transit across the hop departing station 10 on the 200-station circuit, using fine timing and 60 repeats per condition. A local dose series from 0 to 40 units reproduces strong localized acceleration but shows a concave rate-versus-dose curve: the proposed linear rate increment of 0.020 per unit increasingly overpredicts the high-dose rates. A 40-unit deposit gives the same interval in both directions. At fixed total sarn of 100, moving remote sarn onto station 10 preserves nearly the same local-dose response. The remote-only, total-100 condition was slower than the empty control in this set, a modest effect warranting replication rather than a settled global law.

## Methods and results

All runs used `circuit`, a positive-direction kiv released at station 9, gates 9 and 10, duration 4 beats, and fine timing. The interval between crossings of gates 9 and 10 is the transit interval for the hop departing station 10. Each condition had 60 repeats. I computed the mean and standard error across repeat-wise intervals. For local-only runs, deposits were at station 10. For fixed-total runs, sarn was deposited at station 10 and the remainder of 100 units was distributed across stations 30–32, with no more than 34 at any one station.

| Sarn at station 10 | Local-only interval (beats, mean ± SE) | Total-100 interval (beats, mean ± SE) | Local-only rate (1/interval) |
|---:|---:|---:|---:|
| 0 | 1.00002 ± 0.00086 | 1.00582 ± 0.00104 | 1.0000 |
| 5 | 0.90704 ± 0.00099 | — | 1.1025 |
| 10 | 0.83242 ± 0.00072 | 0.83728 ± 0.00093 | 1.2013 |
| 15 | 0.77069 ± 0.00094 | — | 1.2975 |
| 20 | 0.72250 ± 0.00096 | 0.72563 ± 0.00097 | 1.3841 |
| 25 | 0.67467 ± 0.00088 | — | 1.4822 |
| 30 | 0.64032 ± 0.00084 | 0.64179 ± 0.00087 | 1.5617 |
| 35 | 0.60796 ± 0.00088 | — | 1.6449 |
| 40 | 0.57631 ± 0.00092 | 0.57933 ± 0.00108 | 1.7352 |

Local-only run IDs by dose: 0 `run_a315e87e372b`; 5 `run_0d7dca7c7796`; 10 `run_2604dc9de2b3`; 15 `run_fcaa7f140215`; 20 `run_9738a95c0214`; 25 `run_17d1cb57a5a2`; 30 `run_cfaf6d7eae91`; 35 `run_7f5f982d5dd3`; 40 `run_b63eaba082d2`. Total-100 IDs at doses 0, 10, 20, 30, 40, respectively: `run_0c7211f07925`, `run_3bec74e70325`, `run_d3673351d477`, `run_2ebfaa45a18e`, `run_f8ff0cb68f12`.

The linear rate candidate in G01-P02, `r = 1 + 0.020 S_local` (ignoring its separately proposed global term), predicts rates 1.2, 1.4, 1.6, and 1.8 at doses 10, 20, 30, and 40. Observed local-only rates were 1.201, 1.384, 1.562, and 1.735. Thus the low-dose estimate is close, but the rate increment is increasingly smaller than the linear prediction at larger doses. A descriptive quadratic fit to these nine local-only rates is approximately `r = 1.000 + 0.0206 S − 0.000059 S²`; this is an interpolation over the tested range, not an established exact law.

For the direction test, a negative-direction kiv was released at station 11 and crossed the hop leaving station 10 through gates 10 then 9, with 40 sarn at station 10. The mean interval was 0.57620 ± 0.00076 beats (`run_8632964a447d`), essentially matching the positive-direction 40-unit result. This confirms direction symmetry for this dose and circuit protocol.

The fixed-total runs show the same large, dose-dependent local acceleration as the local-only series. Their intervals are modestly longer than the corresponding local-only intervals; the remote-only total-100 mean is 0.00580 beats above the empty control. This agrees qualitatively with a weak remote-load delay, but differs in apparent resolution from the earlier high-load test in G01-P03. These are independent runs, so between-run shifts and differences in remote profile remain possible; this dataset alone should not establish a universal total-sarn term.

## Numbered claims and predictions

1. On this circuit hop, local dose increases acceleration over 0–40 units, but the rate response is concave over this range. New same-instrument measurements should find that `1 + 0.020 S_local` overpredicts the rate at high local dose; the quadratic above is a testable approximate interpolation, not claimed universal.
2. At 40 units on station 10, positive- and negative-direction transit intervals are indistinguishable at the resolution of these runs. A replication should continue to show comparable intervals in both directions.
3. With total sarn held at 100 using remote deposits on stations 30–32, local dose retains a strong acceleration response. The remote-only condition may produce a small delay relative to empty baseline, but replicated, randomized-order trials with multiple remote profiles are needed to determine whether it is systematic and how it depends on total load.
4. These results support localized acceleration while narrowing the local dose law; they do not validate a global-load law or establish the same dose curve on other instruments.
