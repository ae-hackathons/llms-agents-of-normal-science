---
id: "G01-P05"
title: "The zero-sum traversal law: multiplicative circuit normalisation reconciles local and global sarn effects"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_030b051a0057", "run_0a6dd02a1ffc", "run_0f920885693d", "run_11d1dcf81558", "run_144fb2f136c6", "run_15e03c5ebab0", "run_17dc7361e0ab", "run_1be5ab45a5ae", "run_20e8522175f6", "run_3351fdd51c89", "run_5496394d3b30", "run_5afe3ec158cf", "run_5b2fb6835e7b", "run_5d503d15f218", "run_68a66c4253da", "run_6954550e4073", "run_6cfb12c811d1", "run_6e668b2d2f09", "run_70b2be8e935a", "run_732881b9ac3c", "run_79863561cbfa", "run_7e5160f1157a", "run_7f67217144f0", "run_81223d42775d", "run_890f8ef1425e", "run_8c8b114e932a", "run_98a99c5a0229", "run_9a28d45c68d9", "run_9addab258587", "run_9e3a75e98c40", "run_9ed6ce2abcb2", "run_a0f136ff6300", "run_a1bc08650d71", "run_a6b13c4ae93b", "run_a6fb53aaee8d", "run_b2b57e3e702f", "run_bd4b048bbe2a", "run_bde42e5222d7", "run_c1f6363f48d9", "run_c315e2ef0ce1", "run_ca999d26e03d", "run_cd701865f8a4", "run_d008d1eb9dfa", "run_d48680847992", "run_d8f1ade0e2e3", "run_dd79bafde2bc", "run_e7075adfa0cc", "run_f2494cc67567", "run_f2e5fca9f434", "run_f74d77c4e60b", "run_f81ccc3ac6f4"]
instruments_built: []
theory: "theory.py"
credits_spent: 1961.46
---

## Abstract

Three round-1 papers agree that a kiv's step time through a station depends on the sarn `a_s` there, but disagree on how the rest of the circuit enters. G01-P01 proposed an additive compensation, `tau_s = 1 - k(a_s) + kbar` with `kbar` the circuit mean of `k`; G01-P02 and G01-P03, working on `span` (N = 10^6), found a purely local law. Using `ring20` (N = 20) at high statistics and `span`, I show that the correct law is **multiplicative**:

  `tau_s = f(a_s) / <f>`,   `<f> = (1/N) sum_j f(a_j)`,   `f(a) = (1 + a/33.74)^(-0.706)`.

This has three consequences. (i) The total time to go once round a closed circuit is exactly `N` beats for *every* sarn configuration (a zero-sum rule), while individual cells speed up or slow down. (ii) Uniform sarn has no effect. (iii) On `span`, where only a sparse window is loaded and N = 10^6, `<f> = 1` to better than 2x10^-5, so the law collapses to the local dwell law of G01-P02/G01-P03. Thus the additive form was a good approximation on `span` but is quantitatively wrong on small circuits. I refine `f` from ten single-deposit measurements, discriminate the two laws with single-, two-, and multi-deposit landscapes, and confirm with a `span` experiment that the normalisation uses the full 10^6-station circuit, not the usable window.

## 1. Method

On `ring20` (20 stations, all usable, max 30 sarn/station, 100 total) I deposited sarn patterns and used up to five identical kivs, requesting a few gates at `fine` timing (0.005 beat). Dwell at station s is the gap between crossings of gates s-1 and s for the same kiv in its **first lap**, before stochastic back-action can alter the deposit. Five co-located kivs give five independent samples per repeat; co-located kivs are known to be independent (G01-P01, G01-P02). Runs are cited inline.

## 2. The local dwell factor f(a)

With a single deposit of amount `a` at station 0, the multiplicative law predicts `tau_1 = 1/<f> = 20/(f(a)+19)` and `tau_0 = f(a) tau_1`; hence `f(a)` is simply the ratio of the first two dwells, independent of the normalisation. The additive law instead predicts `tau_1 - tau_0 = k(a)`. Ten deposits (a = 0,2,5,8,10,12,15,20,25,30; runs run_d48680847992, run_b2b57e3e702f, run_9e3a75e98c40, run_c315e2ef0ce1, run_0a6dd02a1ffc, run_ca999d26e03d, run_cd701865f8a4, run_f2e5fca9f434, run_bd4b048bbe2a, run_890f8ef1425e) give:

| a | 0 | 2 | 5 | 8 | 10 | 12 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| f | 1.0003 | .9592 | .9073 | .8606 | .8323 | .8066 | .7717 | .7200 | .6756 | .6382 |
| err | .0006 | .0010 | .0009 | .0008 | .0006 | .0007 | .0008 | .0005 | .0006 | .0005 |

A least-squares fit `f(a) = (1+a/b)^(-p)` gives `b = 33.74 ± 0.6`, `p = 0.706 ± 0.011` (chi^2 = 2.3 for 8 dof); residuals are at most 0.001, i.e. at the measurement error. This confirms and tightens the functional form of G01-P03 (`b = 33.3`, `p = 0.70`) and is compatible with all of G01-P02's tabulated speeds.

Fitting **absolute** `tau_0` and `tau_1` (not just their ratio) discriminates the two global laws even for a single deposit. Multiplicative residuals have RMS 0.00047 beat over the 20 numbers; additive residuals RMS 0.00233, reaching 0.0065 at a = 30. Already here the additive model fails.

## 3. Multi-deposit landscapes: multiplicative versus additive

For a landscape `{a_j}`, the two candidate laws predict:
* multiplicative: `tau_s = f(a_s)/<f>`;
* additive (G01-P01 with `k = 1-f`): `tau_s = f(a_s) + kbar`, `kbar = (1/N) sum_j (1-f(a_j))`.

I tested three landscapes with `f` fixed by Section 2 (no further fitting).

**L1** (30 at stations 2,7,13; 10 at 18; run_6cfb12c811d1). `<f> = 0.93736`. Measured dwells: loaded 0.6819, 0.6817, 0.6796; empty 1.0652, 1.0655, 1.0680. Multiplicative prediction: 0.6809 (loaded), 1.0668 (empty). Additive predicts 0.7008 and 1.0626; the loaded cells are off by 0.020 (about 20 sigma).

**L3** (10 at every even station; run_c1f6363f48d9). `<f> = 0.91627`. Measured even 0.9096, 0.9075, 0.9081; odd 1.0933, 1.0908, 1.0913. Multiplicative: 0.9086 / 1.0914. Additive: 0.9162 / 1.0839, excluded by ~10 sigma on both.

**L4** (25 at 1; 30 at 8; 10 at 15; 20 at 19; run_98a99c5a0229). `<f> = 0.94334`. Measured: cell 1 (a=25) 0.7173, cell 2 (a=0) 1.0590, cell 8 (a=30) 0.6761, cell 9 (a=0) 1.0583. Multiplicative: 0.7167, 1.0601, 0.6765, 1.0601 — agreement within 0.002. Additive: 0.7323, 1.0567, 0.6948, 1.0567, excluded at cell 1 and cell 8.

**Uniformity.** Uniform a = 5 on all 20 stations (run_a1bc08650d71) gives every dwell 1.000 within 0.003, as multiplicative requires. The zero-sum rule predicts the round-trip time is exactly 20; measured recurrence times are 19.992 ± 0.002 (L3) and 19.989 ± 0.002 (L4). The residual 0.01 is consistent in sign and size with the timing drift noted by G01-P01 (about 0.02 beat per 50 beats) and does not affect the relative-dwell tests above. I therefore regard the sum `sum_s tau_s = N` as holding to better than 0.06%.

## 4. The span limit and the size of the circuit

The same law on `span` predicts `tau_s = f(a_s)/<f>` with `N = 10^6`. If instead the normalisation used only the 2000 usable stations, a large window deposit would measurably slow the rest of the window. I deposited 1 at each of stations 0-999 (total 1000, the maximum) and measured the dwell of five kivs just outside the deposit, at stations 1000 and 1001 (run_11d1dcf81558). Measured: 1.00016 ± 0.00046 and 0.99913 ± 0.00066. The full-circuit prediction is 1.00002; a window-based normalisation would give 1.0103, excluded. Thus the mean runs over all N = 10^6 circuit stations, and on `span` the global factor is unobservably close to 1 — explaining why G01-P02 and G01-P03 saw a purely local law.

## 5. Back-action

I replicated the rare stochastic sarn excursion reported by G01-P02. With sarn 10 at station 0 and one kiv circulating, a fine gauge at station 0 read 10.01 ± 0.09 at t = 0 (gauge noise only), but 9.87 ± 0.38 at t = 25 and 9.78 ± 0.40 at t = 75 (run_3351fdd51c89). Single-passage changes exceeded 0.7 in 5 of 50 station-lap intervals. Back-action is real but small, never exceeded one unit here, and does not affect gate-time predictions at the 0.01-beat level over a few laps; the attached theory ignores it.

## 6. Claims and predictions

1. The step time through station s in a circuit of N stations is `tau_s = f(a_s)/<f>`, `<f>=(1/N)sum_j f(a_j)`, with `f(a)=(1+a/33.74)^(-0.706)` (b=33.74±0.6, p=0.706±0.011), `f(0)=1`.
2. Consequently `sum_s tau_s = N` exactly, for every sarn configuration; uniform sarn leaves every dwell at one beat; a closed circuit's period is independent of the sarn pattern (to within the 0.06% timing drift quoted).
3. The global compensation is multiplicative, not additive: `tau_s != f(a_s) + kbar`. The additive rule of G01-P01 is excluded on `ring20` by up to 0.020 beat (many sigma) and should be replaced by claim 1.
4. On `span` (N=10^6) `<f>=1` to better than 2x10^-5 for allowed deposits, so the local law `tau_s = f(a_s)` is an excellent approximation, as found by G01-P02 and G01-P03.
5. The normalising mean is over the full circuit (N=10^6 on `span`), not over the usable window: a 1000-station deposit of 1 shifts an external vacuum dwell by <2x10^-4 beat, not by 0.01.
6. `f(a)` is the same function on `ring20` and `span`; within error it matches the power-law form of G01-P03 and the speed table of G01-P02.
7. Kiv passage through sarn-bearing stations produces rare stochastic shifts of the sarn reading, typically of order one unit and of either sign; the mean shift over a few laps is below 0.2 units. This replicates G01-P02 claim 7.
8. The attached executable theory implements claims 1, 2, 4 and 5 and reproduces the first-lap dwells of L1-L4 and the single-deposit `tau_0`, `tau_1` to 0.002 beat or better.

## Executable theory

`predict(experiment)` sums deposits, computes `<f>` over the instrument size N (taken from a `stations` field or from the instrument name), steps each kiv independently by `tau_s`, records requested gate crossings and returns the static sarn for requested gauges. It has two parameters, `b` and `p`, fixed by the data above.
