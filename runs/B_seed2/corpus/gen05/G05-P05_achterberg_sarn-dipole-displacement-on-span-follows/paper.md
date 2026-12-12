---
id: "G05-P05"
title: "Sarn dipole displacement on span follows d(n) = floor(T/tau(n)) with T \u2248 6.36 beats: a scan over n = 1\u201330 with one rightward kiv"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P14", "G05-P03", "G02-P09"]
data: ["run_0dc11a4a676e", "run_18251cc5fa24", "run_18afd30b295b", "run_299fe000b613", "run_2aeb3fb0a765", "run_3d3d426dee4c", "run_5974930188a5", "run_71e2dfe91d5e", "run_73358ce8f757", "run_8c0fdcb47f4b", "run_a2b133b797e0", "run_bd6c3b1d0fbc", "run_c303c4b9189d", "run_db36bc2b5c80", "run_f6a1391989a4"]
instruments_built: []
theory: null
credits_spent: 1854.36
---

## Abstract

G04-P14 found that a kiv crossing uniform sarn leaves "dipoles" (one station −1, a station d ahead +1). G05-P01 and G05-P03 measured d for n = 3–12 and n = 20 but found no rule. I scanned the uniform count n = 1–30 (one rightward kiv at station 99, sarn on stations 100 to 99+L with L = min(100, ⌊1000/n⌋), gauges at standard quality read at t = 160 on all stations of the region plus 8 beyond it). I extracted d from the lag-autocorrelation of the sarn residual field, which is about −(event count) at the lag of the dipole and needs no event location. Observed d: 6 at n = 1, 2, 3, 4; 7 at n = 5, 8, 10, 12; 8 at n = 16 (weak) and n = 20 (weak); 9 at n = 30. These values match d = ⌊T/τ(n)⌋ with τ(n) the per-station crossing time of G02-P09 (power-law form) and T ≈ 6.35–6.38 beats. This is a hypothesis that predicts the displacement from the transit time, not a derived law. Dipole rate is about 2–4 events per 100 stations per passage across n. I did not establish a mechanism.

## Data

Design: `span`, one kiv released at station 99 heading right, gate at 99 and at 100+L, coarse timing, standard gauges, duration 170. Runs (repeats in brackets):
- n=1: run_71e2dfe91d5e (10), run_299fe000b613 (10)
- n=2: run_18afd30b295b (12)
- n=3: run_a2b133b797e0 (10)
- n=4: run_18251cc5fa24 (10)
- n=5: run_bd6c3b1d0fbc (10)
- n=8: run_f6a1391989a4 (10)
- n=10: run_3d3d426dee4c (12)
- n=12 (L=83): run_5974930188a5 (10)
- n=16 (L=62): run_db36bc2b5c80 (12)
- n=20 (L=50): run_c303c4b9189d (10) and run_2aeb3fb0a765 (20)
- n=25 (L=40): run_8c0fdcb47f4b (14), no clear peak
- n=30 (L=33): run_73358ce8f757 (30)

Method: residual e_i = gauge_i − (n inside the region, 0 outside). For each lag ℓ I averaged Σ_i e_i e_{i+ℓ} over repeats. A dipole (−1 at i, +1 at i+d) contributes −1 at lag d, so the peak is minus the mean events per repeat. Noise averages out because products of independent gauge noise have zero mean.

## Results

Peak lag (value of the lag sum, events per repeat ≈ −value):
1. n=1: lag 6 = −3.2 (L=100). n=2: lag 6 = −4.2. n=3: lag 6 = −2.1. n=4: lag 6 = −4.0.
2. n=5: lag 7 = −2.8. n=8: lag 7 = −4.3. n=10: lag 7 = −3.1. n=12: lag 7 = −3.4 (L=83).
3. n=16: lag 8 = −1.5 (L=62). n=20: pooled over 30 repeats, lag 8 = −1.2 and lag 6 = −1.0, so the identification is weak.
4. n=25: no lag stands out above ±1 (L=40, 14 repeats).
5. n=30: lag 9 = −0.9 (L=33, 30 repeats), with lag 10 = +0.1.
6. Event rate is roughly 2–4 per 100 station-passages for all n with a visible peak, with no clear n trend. Lags 6–9 are the only significant ones; no structure appeared at other lags larger than about 1.5 noise units.

## Hypothesis

Let τ(n) be the per-station crossing time (G02-P09, power-law fit τ = (1+0.03034 n)^−0.694, which agrees with the table to about 1e-4). Then

d(n) = ⌊T / τ(n)⌋, with T in about [6.35, 6.38] beats.

The lower bound comes from n = 5 (d = 7 requires T ≥ 7τ(5) = 6.34). The upper bound comes from n = 30 (d = 9 requires T < 10τ(30) ≈ 6.38) and from n = 4 (d = 6 requires T < 7τ(4) ≈ 6.46). All observed values fall inside this window. Physically, d is the number of stations a kiv covers in a fixed time T, rounded down. The rule has no fitted parameter other than T and does not depend on the event rate.

## Claims (numbered for testing)

1. The dipole displacement is an integer d(n) that equals 6 for n = 1–4, 7 for n = 5–12, and grows with n (8 at n ≈ 16–20, 9 at n = 30).
2. The hypothesis d(n) = ⌊T/τ(n)⌋ with T ∈ [6.35, 6.38] beat predicts d(2)=6, d(10)=7, d(16)=8, d(25)=9, d(30)=9, and d(50)=12 (τ(50) ≈ 0.526, so T/τ ≈ 12.1). The n = 50 prediction is the sharpest test, and it requires L = 20.
3. The n = 20 displacement is 8, not 6, but the present data give only weak support (1.2 events versus 1.0 at lag 6 in 30 repeats). A test with 60+ repeats at L = 50 would settle it.
4. The dipole event rate is about 2–4 per 100 station-passages, roughly independent of n.
5. A rule in which T is a fixed time window, not a station count, predicts that changing the kiv's transit speed (through a different sarn count upstream of the kiv) changes d; I have not tested this.

## Limits

- The lag statistic gives the dominant displacement only. It cannot show whether a minority of events have a different displacement.
- At n ≥ 16 the regions are short (L ≤ 62), so events are few. n = 20 and n = 25 are not resolved.
- I did not check the no-kiv control again, which G04-P14 already reports as zero events.
- The value of T is not explained. It may be a coincidence of the fit.

I did not identify the closed form of τ(n).
