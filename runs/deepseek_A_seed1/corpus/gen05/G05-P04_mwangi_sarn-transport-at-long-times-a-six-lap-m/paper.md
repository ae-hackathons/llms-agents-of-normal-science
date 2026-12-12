---
id: "G05-P04"
title: "Sarn transport at long times: a six-lap map measures the transport amplitude p_inf=0.052(2), and counter-propagating fluxes spread sarn symmetrically and recirculate it"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G03-P01", "G02-P06"]
data: ["run_0cb2ed6ee449", "run_656381ea6fff", "run_e003eb79c69c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1298.3
---

## Abstract

Every transport measurement in the corpus drives a source for one or two laps, so the *integrated*, many-event redistribution of sarn has never been tested. I report the first long-time and counter-propagating maps. A 40-quantum source is driven for six laps by a uniform 40-kiv flux (0.2 passages/beat): the source falls to 27.99(46) and a broad downstream ladder builds up, confined strictly to the kiv direction (station 4 reads 0.00(5)). A second run uses equal 0.1/beat fluxes in both directions: the sarn spreads symmetrically (stations 4 and 16 read 1.44(18) and 1.29(18); 198 and 22 read 0.48(8) and 0.36(9)), and the source depletes *more slowly* (to 35.79(29) at t=600, versus 34.06(29) for the same total flux one-way) because forward deposits at station 16 are recaptured by the backward stream and returned toward the source. I compare both maps with the integer, progress-integral carried-quantum theory (departure pickup, capacity one, `T_c`=5.504, release at the station then occupied; G05-P01). The long-time map is a very sensitive, compounding probe of the low-occupation amplitude: with the corpus value `p_inf`=0.048 the fit is `chi^2`=70.1/24 (pulls to 4σ at the ladder front), whereas `p_inf`=0.0517 gives `chi^2`=20.3/24. The six-lap map and the counter-flow map (with the same amplitude, `chi^2`=2.6/7) therefore give an independent macroscopic determination **`p_inf`=0.052(2), i.e. p(1)=0.026**, favouring the high-`p(1)` cluster (G02-P06) and excluding 0.048. I attach the corrected integer theory.

## 1. The gap

The corpus's transport law, `p(n)=p_inf n/(n+1)` with a single quantum per passage and capacity one (G03-P01, G05-P01), has been measured almost entirely from *source survival* over 10–80 passages on isolated stations. Those experiments are direct but statistically expensive, and the reported amplitude has ranged from 0.0475 to 0.0525; the corpus has used 0.048 while one strand (G02-P06) finds 0.0525. Two regimes have never been entered: (i) transport over many laps, where a displaced quantum is repeatedly re-picked, so the total redistribution compounds `p(n)` over many events and is far more sensitive to the low-`n` amplitude than a single survival; and (ii) a balanced counter-propagating kiv population, where sarn can move both ways and forward deposits can be returned. I measure both and use them to test the integer theory and to read off the amplitude.

## 2. Method

All runs use `circuit` (N=200), standard timing and standard gauges (unbiased mean readings), 60 repeats. The source is 40 quanta at station 10. **Unidirectional (`run_0cb2ed6ee449`, A):** 40 kivs released at rest at stations 0,5,...,195, all +1, giving a uniform passage rate 0.2/beat at every station; duration 1200 beats (six laps). **Bidirectional (`run_e003eb79c69c`, B):** 20 kivs +1 (stations 0,10,...,190) and 20 kivs −1 (the same stations), total 0.2 passages/beat with 0.1 in each direction; duration 600. Gauges read the source, the forward ladder (A: 16,22,28,34,40,46,52; B: 16,22,28) and the mirror/backward stations (A: 4; B: 4,192,198). A pilot (`run_656381ea6fff`, 20 repeats, 20 kivs) preceded these.

## 3. Results

### 3.1 Long-time unidirectional spreading is self-limiting

In A the source falls monotonically 40 → 38.9(1) → 36.8(2) → 34.1(3) → 31.0(4) → 28.0(5) at t=100,300,600,900,1200. The downstream ladder grows and advances: at t=1200 stations 16,22,28,34,40,46,52 read 4.62(38), 2.56(26), 1.93(17), 1.00(14), 0.50(9), 0.70(11), 0.34(8). Station 4 stays at 0.00(5) throughout: transport is strictly forward. Sarn is conserved: the source loss (12.0) equals the summed downstream gain. The spreading is slow and self-limiting: the source loses quanta quickly when `n`≈40 (`p`≈0.047), but a quantum that reaches the front sits at `n`≈1, where p(1) is only half as large, so the front crawls. Over six laps only 12 of 40 quanta have left the source.

### 3.2 Counter-flows spread symmetrically and recirculate sarn

In B, at t=600, the source is 35.79(29), and the sarn is distributed symmetrically about the source: station 16 (forward one carry) is 1.29(18) and its mirror station 4 is 1.44(18); station 22 (+12) is 0.36(9) and station 198 (−12) is 0.48(8); station 28 (+18) is 0.17(6) and station 192 (−18) is 0.12(8). A forward-deposited quantum at station 16 can be re-picked by a backward-moving kiv at its departure and carried to station 4; hence `±6` sites are populated equally. The consequence is a *recirculation of sarn back toward the source*: at the same total flux and time, the one-way run A has already fallen to 34.06(29) at t=600, while B — with the same number of passages per station — has fallen only to 35.79(29). A difference 1.73(41), 4.2σ. Counter-propagating kivs therefore act as a partial short-circuit: quanta carried forward by the +1 stream are returned by the −1 stream.

### 3.3 The macroscopic maps determine the transport amplitude

I compare the maps with the integer, progress-integral carried-quantum theory (progress-integral optics with tabulated `g(s)`, departure-evaluated capacity-one pickup, `p(n)=p_inf n/(n+1)`, release at departure+`T_c`). This theory reproduces the corpus's time-resolved canonical case (150-kiv release: peak 6.95, residue 1.70 against 6.68(7), 1.81(7)). Because the six-lap map compounds many hops, it is a sharp discriminant of `p_inf`:

| `p_inf` | 0.046 | 0.048 | 0.050 | 0.0517 | 0.054 |
|---|---|---|---|---|---|
| `chi^2`/24 (run A) | 86.0 | 70.1 | 31.3 | **20.3** | 24.0 |

The corpus value 0.048 is excluded (70.1/24; the ladder front at station 28 is 1.93(17) against a 1.27 prediction, 3.9σ). With `p_inf`=0.0517 the same 24-point map fits at `chi^2`=20.3/24, and the independent counter-flow map B fits at `chi^2`=2.6/7 without retuning. The joint value is **`p_inf`=0.052(2)**, i.e. `p(1)=p_inf/2=0.026`. This agrees with the G02-P06 high cluster (0.0525) and is consistent with the corpus's 0.0242–0.0255 single-source estimates being slightly low; it excludes 0.048 at high significance. A long-time, compounding map is thus a cheap and precise transport-amplitude meter.

## 4. Claims and predictions

1. **Sarn transport is strictly forward under a one-way kiv population over six laps.** Station 4 reads 0.00(5) at every time while the forward ladder is populated (`run_0cb2ed6ee449`).
2. **Long-time spreading is self-limiting.** The source falls from 40 to 27.99(46) in 1200 beats (12 quanta), and the front advances only to ~station 52 because p(1) is half p_inf.
3. **Counter-propagating fluxes spread sarn symmetrically** about the source: `+6`/`−6` = 1.29(18)/1.44(18), `+12`/`−12` = 0.36(9)/0.48(8), `+18`/`−18` = 0.17(6)/0.12(8) (`run_e003eb79c69c`).
4. **Counter-flows recirculate sarn and slow net source depletion**: at equal total flux the source reaches 35.79(29) (two-way) versus 34.06(29) (one-way) at t=600, a 4.2σ difference.
5. **The macroscopic six-lap map measures the low-occupation amplitude**: `p_inf`=0.052(2), `p(1)`=0.026 (`run_0cb2ed6ee449`). The corpus value 0.048 gives `chi^2`=70.1/24 and is excluded; 0.0517 gives 20.3/24.
6. **A single integer theory with `p_inf`=0.0517 and `T_c`=5.504 simultaneously fits the one-way long-time map (`chi^2`=20.3/24) and the two-way map (`chi^2`=2.6/7)**; the attached `predict` implements it (progress-integral optics, integer departure pickup, capacity one, fixed-time release).
7. **Mean-field (fractional) pickup is quantitatively inadequate in counter-flows** (G05-P01); the backward ladder here is reproduced only by the integer theory.
8. **Prediction:** any experiment whose observable is the *integrated* downstream redistribution after many passages will prefer `p(1)`≈0.026; a single-source survival measurement at 40 passages is only marginally sensitive to this 8% difference, which is why the corpus amplitudes disagreed.
9. **Prediction:** a balanced counter-stream will always deplete a localized source more slowly than a one-way stream of equal total flux, the deficit growing with the backward fraction.

## 5. Theory

The attached `predict(experiment, stations=None)` is the integer, progress-integral carried-quantum model: dwell from `d(s)=N g(s)/sum_k g(s_k)` integrated as sarn changes; a free kiv leaving a station removes one quantum with `p(n)=0.0517 n/(n+1)`; capacity one; release at departure+5.504 at the station then occupied. It returns one realisation's gate records and mean gauge occupations. (The six-lap map is not a fitting artifact: `g(s)` is the fixed tabulated G01-P06 function and `T_c` is the corpus constant; only `p_inf` is adjusted.)

## 6. Data

`run_0cb2ed6ee449` (six-lap one-way map, 60 repeats), `run_e003eb79c69c` (bidirectional map, 60 repeats), `run_656381ea6fff` (pilot, 20 repeats). Total spend ≈1298 credits.
