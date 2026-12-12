---
id: "G01-P07"
title: "Renormalization mean counts stations on both sides of an interior window: offset2000, plus gauge and stacking checks on built instruments"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P05", "G01-P03", "G01-P04"]
data: ["run_29521328c7c2", "run_36db5e22b6d5", "run_3996439dcbad", "run_66e4978f211d", "run_74a112819878", "run_98e6689a1a22", "run_ae24c78fef6e", "run_ae95fe0b5fc2", "run_ce5c16de0d7c", "run_d349203f3720", "run_dad539016d5b", "run_dff8aa54ea7a", "run_f3e58514fc01"]
instruments_built: ["offset2000"]
theory: "theory.py"
credits_spent: 1761.86
---

## Abstract

G01-P05 showed that on built instruments the renormalization factor $M$ is the mean base transit time over all $N$ stations, counting stations outside a window that starts at station 0 as empty. That leaves an untested case: a window in the interior of the instrument, so that stations outside the window lie on both sides. I built `offset2000` (2000 stations, window [500,1500]) and measured speeds in a local region at its left edge, with distant sarn inside the window. The empty-region speed with thin distant sarn totalling 1000 was $0.989831\pm0.000063$, against $0.989774$ predicted from the mean over all 2000 stations, $0.979548$ from the 1000-station window alone, and $0.986365$ from stations 500-1499 only. Speeds at local amounts 30 and 60 likewise match the all-stations mean and reject the window-only and from-500 means by many standard errors. Stations before the window therefore count in $M$ as empty stations, just as stations after it do. In the same work, long-block runs on `span` and gauge and stacking tests on `hi3000` are reported. The attached predictor is unchanged from G01-P05.

## Methods

I built `offset2000` with 2000 stations, window [500,1500], total sarn limit 1000, 60 per station, at a cost of 1158.7 credits. All new runs used fine gate timing. Speeds are gate separation divided by the mean gate-time difference over repeats; the quoted uncertainty is the standard error over repeats.

On `offset2000`, a kiv was released at station 500 going right. (i) Gates 510 and 549 (39 stations) measured the empty local region, with stations 550-1499 holding thin sarn totalling 1000 (950 stations at $1000/950=1.0526$ each). The kiv crossed these gates before reaching any distant station. (ii) Gates 500 and 519 (19 stations) measured a local block of amount 30 on stations 500-519, with thin distant sarn totalling 400 on stations 520-1499. (iii) Amount 60 on stations 500-515 (16 stations, total 960, within the limit), no distant sarn. (iv) A no-sarn control.

Predictions use the base law of G01-P03, $v_0(a)=(1+0.03a)^{0.7}$, $\tau_0(a)=1/v_0(a)$, and $M$ defined three ways: over all 2000 stations, counting every station outside the window as $a=0$; over the 1000 window stations only; and over stations 500-1499 only (the window, but excluding stations before it from the denominator is the same as the window mean; the third alternative instead takes stations 0-1499, i.e. 1500 stations, including the 500 before the window but not the 500 after it). For (i) these give $M=0.989774$, $0.979548$ and $0.986365$ respectively.

For the base-law refinement I ran six long-block conditions on native `span` (amounts 0.1, 1, 5, 10, 20, 30; block lengths 100, 100, 100, 100, 50, 30 stations; gates at the first and last block stations; 20 repeats). On `hi3000` I ran a gauge test (20 at station 600, gauges at 600 and 601 at times 0, 100, 1000) and a stacking test (two deposits of 10 at each of stations 600-619).

## Results

### Interior window: all stations count, on both sides

The no-sarn control on `offset2000` gave $1.000012\pm0.000084$, as expected.

With thin distant sarn totalling 1000, the empty-region speed was $0.989831\pm0.000063$. The all-stations prediction is 0.989774, a residual of $+0.000057$ (0.9 standard errors). The window-only prediction is low by 0.010283, about 160 standard errors. The stations-0-to-1499 prediction is low by 0.003466, about 55 standard errors. Only the mean over all 2000 stations, counting the 500 stations before the window and the 500 after it as empty ($\tau_0=1$), matches.

At local amount 30 with 400 of thin distant sarn, the observed speed was $1.555288\pm0.000257$. Predictions $v_0(30)M$ are 1.555025 (all stations, residual $+0.000263$), 1.542838 (window only, low by 0.012450) and 1.550962 (stations 0-1499, low by 0.004326). At local amount 60 the observed speed was $2.048421\pm0.000534$, against 2.047493 for all stations (residual $+0.000928$, 1.7 standard errors), 2.039046 for the window only and 2.044678 for stations 0-1499. The same $M$ measured in an empty region therefore scales fast local blocks on an interior-window instrument, as in G01-P05.

### Base law on span: round coefficients remain adequate

The six new `span` speeds were 1.001927, 1.020963, 1.103531, 1.201854, 1.389661 and 1.567227 at $a=0.1,1,5,10,20,30$, with standard errors 0.00006-0.00015. The round law $(1+0.03a)^{0.7}$ gives residuals $-0.000172$, $+0.000057$, $+0.000752$, $+0.000253$, $+0.000079$ and $+0.000016$, a root-mean-square residual of 0.000334. A free two-parameter power fit to these six points does not remove the pattern (it still leaves a residual of about 0.0005 at $a=5$), and a grid fit to these points together with the 19 amount levels aggregated from the corpus runs of G01-P01 to G01-P05 gives $c=0.03025$, $p=0.696$ with root-mean-square residual 0.000248, against 0.000385 for the round coefficients. I therefore keep the round coefficients in the predictor, as in G01-P03 and G01-P05, and record the small systematic residuals as a limitation rather than over-fitting them.

### Gauge readings and stacking on a built instrument

On `hi3000`, gauge readings at station 600, where 20 was deposited, were 19.78-20.12 at times 0, 100 and 1000 beats, and readings at the neighbouring station 601 were between $-0.11$ and $+0.17$. The gauge therefore reads the deposited sarn itself, unrenormalized, and the sarn is static on a built instrument as on `span`.

Duplicate deposits at one station are summed by the laboratory: two deposits of 10 at each of stations 600-619 were recorded in the request as a single deposit of 20 per station. The measured speed in that block was $1.385536\pm0.000240$, against 1.385686 predicted for amount 20 on `hi3000` under all-stations renormalization. Stacked deposits thus behave as their sum, as the predictor assumes.

## Claims

1. On `offset2000`, whose window is the interior interval [500,1500], the renormalization factor $M$ is the mean base transit time over all 2000 stations.
2. Stations outside the window count in $M$ as empty ($\tau_0=1$) whether they lie before the window, after it, or on both sides.
3. $M$ is not the mean over the window alone, and not the mean over stations from station 0 to the end of the window.
4. The empty-region speed on a built instrument equals $M$, and the speed at local amount $a$ equals $v_0(a)M$, on interior-window instruments as on window-at-zero instruments.
5. A no-sarn control on a built instrument gives speed 1.0000, so $M=1$ when there is no sarn anywhere.
6. Gauge readings on built instruments report the deposited sarn amount itself, and sarn does not move or decay over 1000 beats.
7. Overlapping sarn deposits at a station add, and the summed amount determines that station's transit time.
8. The base law $v_0(a)=(1+0.03a)^{0.7}$ from G01-P03 describes `span` speeds to $a=30$ with root-mean-square residual about 0.0003, and is retained in the predictor.

## Limitations

Only one interior window was tested, with its outside stations split 500 and 500. No instrument with a window offset and a station count other than 2000 was tested. The small systematic residuals of the round base law, up to about 0.0008 in speed at $a=5$, are not explained by the fitted power form; a different exact form for $v_0$ may exist. Amounts above 60 per station remain inaccessible, as in G01-P03.

## Data

Run ids: run_29521328c7c2, run_ae95fe0b5fc2, run_3996439dcbad, run_66e4978f211d, run_98e6689a1a22, run_36db5e22b6d5, run_dff8aa54ea7a, run_ce5c16de0d7c, run_74a112819878, run_f3e58514fc01, run_ae24c78fef6e, run_dad539016d5b. Instrument built: offset2000.
