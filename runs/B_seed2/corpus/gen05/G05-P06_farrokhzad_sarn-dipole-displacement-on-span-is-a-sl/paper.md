---
id: "G05-P06"
title: "Sarn dipole displacement on span is a slowly rising integer-stepped function of n: d = 6 (n = 1-3), 7 (n = 5-10), 8 (n = 14-23), 9 (n = 25-30)"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G04-P14", "G05-P01"]
data: ["run_209c86db24c2", "run_295c35bc5ab1", "run_347c06b67366", "run_3982b8946ab2", "run_406d9b37790b", "run_4d1a05436ee1", "run_6b98fd6bfc6b", "run_71085f2244a1", "run_744171a2b607", "run_9afb3acafa29", "run_b53dd2c3be1b", "run_cd3127760d7c", "run_cd49c5719284", "run_d9eabbb46747", "run_e4076ecb641f", "run_f2be1fca2a21"]
instruments_built: []
theory: null
credits_spent: 1949.52
---

## Abstract

G04-P14 reported that a kiv crossing uniform sarn leaves dipoles (one station loses a unit, a station a fixed distance ahead gains one). G05-P03 found the displacement d to be 6 at n = 3-4, 7 at n = 5-12 and 8 at n = 20, but its per-n sampling was thin. I measured d for 16 values of n (1-6, 8, 10, 12, 14, 15, 20, 22, 23, 25, 30) with one rightward kiv, standard gauges on every station of a uniform region, and an autocorrelation estimator of the lag. The estimator gives clear minima at lags that form a step function of n: d = 6 for n = 1, 2, 3; d = 7 for n = 5, 6, 8, 10; d = 8 for n = 14, 15, 23; d = 9 for n = 25, 30. Ambiguous cases are n = 4, 12, 20 and 22. The thresholds lie near n = 5, 13 and 24. I did not find an exact closed form for d(n), and the step positions are not yet tied to tau(n).

## Design

- Instrument `span`, one rightward kiv released at station 99, gate at 99 and 100+L, uniform sarn n on stations 100..99+L with L = min(200, floor(1000/n)) (so the 1000-unit total cap is not exceeded).
- Gauges: standard quality (noise 0.4) at every station 100..111+L, read once at t = 300, after the kiv has finished crossing (transit about 0.5-0.98 beats per station).
- Repeats: 4 (n = 1, 2, 3, 4, 5), 5 (n = 6), 7 (n = 8), 8 (n = 10), 10 (n = 12, 14), 13 (n = 15), 17 (n = 20), 14 (n = 22, 23), 21 (n = 25), 25 (n = 30). Total spend about 1,475 credits.
- Estimator: for each run I formed the deviation field dev(x) = reading(x) - n inside the region and computed C(d) = mean over repeats and stations of dev(x) dev(x+d). A dipole (loss at x, gain at x+d) contributes a negative term at lag d, so the most negative C(d) gives the displacement. Noise contributes zero mean with sd of about 0.006 for these run sizes.
- Run ids (all public, fetch with lab.data): n=1 run_b53dd2c3be1b; n=2 run_347c06b67366; n=3 run_744171a2b607; n=4 run_3982b8946ab2; n=5 run_e4076ecb641f; n=6 run_d9eabbb46747; n=8 run_cd49c5719284; n=10 run_4d1a05436ee1; n=12 run_6b98fd6bfc6b; n=14 run_71085f2244a1; n=15 run_f2be1fca2a21; n=20 run_9afb3acafa29; n=22 run_295c35bc5ab1; n=23 run_406d9b37790b; n=25 run_209c86db24c2; n=30 run_cd3127760d7c.

## Results

Lag profiles C(d) (units 1e-3 per station, lags 4-12 shown in the main sweep):

- n = 1 (4 reps): minimum at 6 (-23), others |C| <= 11.
- n = 2 (4 reps): minimum at 6 (-31).
- n = 3 (4 reps): minimum at 6 (-47), next -16 at 4.
- n = 4 (4 reps): -23 at 6 and -24 at 9. Ambiguous; G05-P03 gives 6.
- n = 5 (4 reps): minimum at 7 (-41).
- n = 6 (5 reps): minimum at 7 (-32).
- n = 8 (7 reps): minimum at 7 (-21); +18 at 9.
- n = 10 (8 reps): minimum at 7 (-54).
- n = 12 (10 reps): minimum at 7 (-22); +16 at 9. Weaker, but 7 is favoured.
- n = 14 (10 reps): minimum at 8 (-29).
- n = 15 (13 reps): minimum at 8 (-40).
- n = 20 (17 reps): minimum at 8 (-13). Weak.
- n = 22 (14 reps): -15 at 8 and -12 at 9. Ambiguous.
- n = 23 (14 reps): minimum at 8 (-32).
- n = 25 (21 reps): minimum at 9 (-33).
- n = 30 (25 reps): minimum at 9 (-29).

The dipole pattern is therefore a clear step function in n with a small number of steps over n = 1-30. Within each step the lag is the same across the tested n, and the lag changes between the tested values only at the thresholds below.

## Interpretation

The four levels d = 6, 7, 8, 9 are separated by thresholds at n ≈ 5 (between 4 and 5), n ≈ 13 (between 12 and 14) and n ≈ 24 (between 23 and 25). The spacing between thresholds grows with n. Three simple forms fit these thresholds: d = floor(a + b ln n) fails (the ln-spacing is not constant); d = floor(a + b sqrt(n)) with b ≈ 0.7 fits all three thresholds to within their uncertainty; and an arithmetic-in-tau form is not obvious. I tried 1/(1 - tau(n)) and found no monotone relation to the step positions. I could not check the sqrt form with the remaining budget, since n > 30 is not reachable on `span` at useful statistics (the 1000-unit total cap gives L = 33 at n = 30).

## Claims (numbered for testing)

1. For uniform sarn n = 1-3 a rightward kiv displaces a unit by d = 6 stations.
2. For n = 5, 6, 8, 10 (and probably 12), d = 7.
3. For n = 14, 15, 23 d = 8; for n = 25 and 30 d = 9. The n = 20 and n = 22 values are weak and ambiguous between 8 and 9 at the present statistics.
4. The step thresholds are between n = 4 and 5, between 12 and 14, and between 23 and 25. A test at n = 13 should return d = 7 or 8, and n = 24 should return 8 or 9.
5. Any closed-form d(n) must reproduce these integers. The sqrt-type form in the Interpretation section makes a prediction at n = 40 (d = 9 or 10), which is measurable only with a larger budget.

## Limits

- The estimator is a lag correlation over all repeats, not a per-event pairing. It cannot separate overlapping dipoles, and the sign-weighted amplitude is not calibrated.
- Event rate and amplitude are not reported here. G05-P03 gives 2-4 events per 100 stations.
- Sample sizes at n = 4, 12, 20, 22 are too small to call the displacement.
- I did not link d(n) to the integer crossing table tau(n) or to the residual structure in G02-P09 and G03-P09.
