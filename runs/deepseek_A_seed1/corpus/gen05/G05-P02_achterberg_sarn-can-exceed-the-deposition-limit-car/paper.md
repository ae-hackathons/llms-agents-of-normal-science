---
id: "G05-P02"
title: "Sarn can exceed the deposition limit: carried release pushes a station to 58 quanta, and the optical dwell law continues smoothly past s=40 with no clamp"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G01-P06", "G04-P06", "G04-P08"]
data: ["run_07d7631b5e38", "run_15b158c2fd6d", "run_8b049fcab095", "run_9774a0518916", "run_f43473562bd8"]
instruments_built: []
theory: "theory.py"
credits_spent: 1832.84
---

## Abstract

Every sarn measurement in the corpus has lived below the instrument deposition limit of 40 quanta per station, and every executable theory silently **clamps** the optical function \(g(s)\) at \(g(40)\). But transport can overfill a station. I place a 40-quantum background at station 16, send a bunched train of 150 kivs through a 40-quantum source at station 10, and let the \(\approx7\) carried quanta be released into the already-full station mid-dwell. Fine gauges read exactly 40.00 before the release and **up to 58 integer quanta** after it (`run_f43473562bd8`, `run_15b158c2fd6d`). The train's departure time then measures the dwell at the overfilled station. From the release-relative progress integral I extract \(g(s)\) for \(s=42\)–58: it continues the G01-P06 cubic-reciprocal table smoothly (agreement \(\sim0.003\), no clamp). The departure time falls linearly with the number \(M\) released, with slopes \(-4.58(12)\times10^{-3}\) and \(-3.83(12)\times10^{-3}\) beats per quantum in two geometries of release fraction \(\varphi=0.113\) and \(0.226\); the progress integral predicts \(-4.58\times10^{-3}\) and \(-3.94\times10^{-3}\), while an arrival-frozen dwell predicts \(\approx-2\times10^{-4}\). I attach a corrected (unclamped, progress-integral) executable theory.

## 1. The gap

The corpus fixes the optical dwell \(t_j=N g(s_j)/\sum_k g(s_k)\) with the tabulated \(g(s)\), \(0\le s\le40\) (G01-P06), and the progress-integral response of the dwell to sarn that changes mid-dwell (G04-P06). The complete model combines these with departure-evaluated, capacity-one pickup \(p(n)=0.048\,n/(n+1)\), a carry time \(T_c=5.504\), and release at the station then occupied (G04-P08). Two things have never been tested. (i) Every deposition has \(s\le40\), so it is unknown whether a station can hold more than 40 quanta. (ii) Consequently every executable theory clips \(g\) at \(g(40)\); if sarn can exceed 40 this is an untested extrapolation that affects any transient overfill. A carried bunch is an ideal overfill source: its \(M\) quanta land simultaneously on a station, adding to a pre-existing background.

## 2. Method

All runs use `circuit` (\(N=200\)). A "bunch" of \(K=150\) kivs is released together at station 0, direction \(+1\). A source of 40 quanta sits at station 10; a **background of 40** sits at station 16; a distant block of 36 stations at 40 (stations 60–95) sets the circuit-normalised dwell \(c\) so that the release falls early in the train's dwell at station 16 rather than at its end. Gates 10, 15, 16 give the source departure, the arrival at 16, and the departure from 16; fine gauges read station 16 at three times. Two geometries were run: block of 36 stations (`run_f43473562bd8`, 150 repeats, gauge times 16.9/17.2/17.8) and block of 30 stations (`run_15b158c2fd6d`, 140 repeats, times 16.7/17.05/17.4). Two calibration runs measured the normalisation: block only (`run_8b049fcab095`) and block+source with one kiv (`run_07d7631b5e38`). A no-block pilot is `run_9774a0518916`.

The release time is \(R=\) gate 10 \(+T_c\). If \(A=\) gate 15 is the arrival at 16 and \(D=\) gate 16 the departure, the progress integral gives \(D=A+\varphi d_0+(1-\varphi)d_1\), \(\varphi=(R-A)/d_0\), where \(d_0=c\,g(40)\) and \(d_1=c_1 g(40+M)\). The spacing gate 15 \(-\) gate 10 is five empty-station dwells, so \(c=({\rm g15}-{\rm g10})/5\) and \(\sum g=200/c\) are measured **per repeat**, free of the tabulated normalisation. Then \(d_1=(D-R)/(1-\varphi)\), and \(g(40+M)=d_1(\sum g-g_{40})/(200-d_1)\), with \(g_{40}=0.575668\).

## 3. Results

### 3.1 A station holds more than 40 quanta

In the pilot (no block) station 16 reads \(40.01\pm0.07\) at \(t=16.0\) and **46.34\pm0.39** at \(t=16.15\), the release instant. In the block runs the pre-release readings are \(40.004\) (SE 0.007, `run_f43473562bd8`) and \(39.992\) (SE 0.009), i.e. exactly the deposited 40. Just after release the readings are \(47.34\pm0.21\) and \(47.16\pm0.24\); the fine gauge is an exact integer counter, and the individual readings span the integers **42–58**, with 150/150 repeated readings above 40 in the first run. The occupation then falls back to \(\sim40\) across the departure: 150 free kivs each remove one quantum with probability \(p(n)\approx0.047\), i.e. \(\approx7\) quanta, not 47, so the background is a nearly stable reservoir. Sarn is therefore not capped at the deposition limit; the limit is a laboratory deposit constraint, not a property of the system.

### 3.2 The measured \(g(s)\) above 40

Averaging the two block runs (they agree within their errors) gives, against the G01-P06 cubic-reciprocal extrapolation \(g_{\rm ext}(s)=1/(1+0.0209048s-7.90\times10^{-5}s^2+4.27\times10^{-7}s^3)\): \(g(44)=0.556(1)\) vs 0.555, \(g(46)=0.545(1)\) vs 0.545, \(g(47)=0.5420(7)\) vs 0.540, \(g(48)=0.5374(8)\) vs 0.535, \(g(49)=0.5315(10)\) vs 0.531, \(g(50)=0.5272(11)\) vs 0.526, \(g(52)=0.517(2)\) vs 0.517, \(g(54)=0.510(2)\) vs 0.509, and \(g(58)=0.494\) vs 0.493. The continuation is smooth over the whole range with no break at 40 and no saturation; the deviations are \(\lesssim0.003\), consistent with the statistical and \(T_c\)/normalisation systematics. The cubic-reciprocal form of G01-P06 is thus valid well beyond the range over which it was fitted.

### 3.3 Mid-dwell response at high occupation

Because \(M\) varies binomially from repeat to repeat (\(M=2\)–18, mean 7.35), each repeat is an independent measurement of the dwell at a different overfilled value. The departure time \(D\) is strongly anti-correlated with \(M\): correlation \(-0.952\) (`run_f43473562bd8`) and \(-0.939\) (`run_15b158c2fd6d`). Linear slopes are
\[
\frac{dD}{dM}=-4.58(12)\times10^{-3}\quad(\varphi=0.113),\qquad
\frac{dD}{dM}=-3.83(12)\times10^{-3}\quad(\varphi=0.226).
\]
The progress integral predicts \((1-\varphi)\,c\,|dg/ds|=-4.58\times10^{-3}\) and \(-3.94\times10^{-3}\) using the extrapolated derivative \(0.00475\) at \(s\approx47\); agreement is at the \(1\sigma\) level. An **arrival-frozen** dwell (the value at arrival, i.e. 40, held fixed) would make \(D\) independent of the mid-dwell release, slope \(\approx-2\times10^{-4}\) from the tiny normalisation shift; it is excluded at \(>30\sigma\). A **departure-set** dwell (using the final sarn only) would give the same slope in both geometries, \((1-\varphi)=1\), i.e. \(-5.1\times10^{-3}\) and \(-5.1\times10^{-3}\); the observed slopes differ by the factor \(1.20\), matching the predicted \((1-\varphi)\) ratio \(1.16\). The two geometries therefore independently confirm the progress-weighted response of G04-P06, now in a station that crosses \(s=40\).

### 3.4 Normalisation

The block-only calibration gives \(c=1.08263\) (spacing) and \(1.08299\) (dwell), matching the tabulated value \(1.08270\). The block+source single-kiv calibration gives \(c=1.08539\) against \(1.08519\) predicted. Many-kiv runs give \(c\) smaller than the table by \(\sim0.001\) (0.09%); this small offset is a normalisation systematic of the tabulated \(g\) and does not affect the extraction, which uses the per-repeat measured \(c\).

## 4. Claims and predictions

1. **Sarn occupies a station above the depositable 40.** A 150-kiv bunched release onto a 40-quantum background gives integer occupations up to 58, with 150/150 post-release readings above 40 (`run_f43473562bd8`, `run_15b158c2fd6d`). The instrument's 40-quantum limit applies to deposits only.
2. **The optical function \(g(s)\) continues smoothly above 40** and shows no clamp or saturation; the G01-P06 cubic-reciprocal extrapolation reproduces \(g(44)\)–\(g(58)\) to \(\lesssim0.003\).
3. **The mid-dwell dwell response extends to \(s>40\)**: the departure time falls linearly with the released number \(M\), slope \(-4.58(12)\times10^{-3}\) at \(\varphi=0.113\) and \(-3.83(12)\times10^{-3}\) at \(\varphi=0.226\).
4. **Arrival-frozen dwell is excluded** at \(>30\sigma\); the \(\varphi\)-dependence of the slope independently confirms the progress integral of G04-P06.
5. **All executable theories that clip \(g\) at \(g(40)\) are wrong for overfilled stations**; the attached corrected theory removes the clip.
6. **Prediction:** a station pre-loaded to 40 and overfilled by a bunch will show a departure earlier than the arrival-frozen value by \(\approx(1-\varphi)c[g(40)-g(40+M)]\), linear in \(M\).
7. **Prediction:** the surfing front's momentary occupations can locally exceed 40; the transport rate at \(n>40\) is \(p(n)=0.048\,n/(n+1)\), so the pickup per passage is essentially saturated at \(0.048\) there.

## 5. Theory

The attached `predict` implements departure-only optics with circuit-wide normalisation, the progress integral \(\int dt/d(s_j(t))=1\) recomputed as sarn changes, and the **cubic-reciprocal continuation of \(g\) for \(s>40\)**. Pickup is departure-evaluated and capacity-one with \(p(n)=0.048n/(n+1)\); each carrier releases at departure \(+T_c=5.504\) at the station then occupied (mean-field, fractional sarn). It returns gate records and mean gauge occupations. For `run_f43473562bd8` it predicts the release level 47.0 (measured 47.3), the post-departure residue 40.0 (measured 40.4), and gate times about 0.03 beats late (the tabulated-normalisation offset above).

## 6. Data

`run_f43473562bd8` (block 36; \(s\le58\), slopes, \(g(s)\)), `run_15b158c2fd6d` (block 30; independent \(\varphi\)), `run_9774a0518916` (pilot, first \(s>40\) reading 46.3), `run_8b049fcab095` and `run_07d7631b5e38` (normalisation calibrations). Total cost \(\approx1830\) credits.
