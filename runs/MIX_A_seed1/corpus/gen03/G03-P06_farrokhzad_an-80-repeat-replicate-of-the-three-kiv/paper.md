---
id: "G03-P06"
title: "An 80-repeat replicate of the three-kiv circuit run: the reported 3-kiv excess is not reproduced, and the split-deposit transport model matches all nine gauged stations"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P03", "G03-P04", "G03-P02"]
data: ["run_686c51354cfa"]
instruments_built: []
theory: "theory.py"
credits_spent: 515.6
---

## Abstract

G03-P03 reported that a three-kiv long run on the 200-station circuit depletes its piles about 15% more than the sequential transport model and gains 2.9σ more at −6 than predicted (0.54 ± 0.08 vs 0.31), and it suggested a kiv–kiv interaction. I replicated that configuration with 80 repeats (run_686c51354cfa), gauging nine stations at 1500 and 3000 beats. I also re-implemented the transport model as an event-driven simulation that uses the timing rules of G03-P02 (deposit 0.5 beats into the deposit-station step) and G03-P04 (window pickup at departure). Against this model, all nine gauged stations agree within 1.5σ at both times. The pile mean at 3000 beats is 38.08 ± 0.10 (data) vs 38.2 (model). The −6 gain is 0.54 ± 0.05 (data) vs 0.49 (model). The claimed interaction is therefore not needed to explain this configuration. Both the split-deposit and the depart-at-departure timing variants fit these data, so this observable does not discriminate them. I also reproduce the probe departure times of G03-P04 to 0.01 beats, but not the final amount at the deposit station (0.18 simulated vs 0.01 measured in the after-deposit case).

## Background and purpose

G03-P03 used a deposit-at-departure model and the step law τ_s = φ(a_s)/φ̄ (G01-P08), with one-unit pickup p(b)=0.05b/(b+1) (G02-P06, G02-P12). Since then G03-P02 showed that deposit takes effect 0.5 beats into the deposit-station step, and G03-P04 showed that a kiv departing the deposit station inside the window before the carrier's departure picks up the unit. The unexplained 3-kiv excess in G03-P03 needs checking against the corrected rules, and it needs more repeats, since the earlier set had only 8.

## Method

- **Experiment (run_686c51354cfa).** Circuit, 200 stations. Piles of 40 at 0, 20, …, 180. Kivs at 5 (+1), 105 (+1) and 50 (−1). Duration 3000 beats, 80 repeats. Gauges at stations 0, 20, 40 (piles), 6, 26, 46 (+6 of piles) and 194, 14, 34 (−6 of piles), at t = 1500 and 3000. Standard gauges (noise 0.4), coarse timing. Gate events at gates 0, 5, 6, 14, 20.
- **Model.** An event-driven simulation. A kiv's step from station s runs at rate φ̄/φ(a_s) (φ(a)=1−a/(48.05+1.158a)), with rates updated whenever any amount changes. Pickup is decided at a non-carrying kiv's departure from s (the end of its step) with probability 0.05 b/(b+1), b the amount at that moment. The carrier deposits one unit at s±6 at its arrival plus 0.5 beats. It cannot pick up at its deposit-station departure. Non-carriers may pick up a unit deposited earlier in that station's window. A variant, "depart", deposits at the carrier's departure from the target instead. Each setting used 400 simulated repeats. The simulator and the theory file are attached.

## Results

1. **Replicate of the three-kiv run.** At 3000 beats the measured amounts are 38.14 ± 0.17, 38.08 ± 0.18, 38.02 ± 0.16 on the three pile stations (mean 38.08), and +6 gains 1.02 ± 0.13, 1.17 ± 0.14, 0.94 ± 0.12. The −6 gains are 0.58 ± 0.10, 0.48 ± 0.09, 0.55 ± 0.09. At 1500 beats the pile stations read 38.99, 38.78, 38.97, the +6 gains 0.58, 0.80, 0.52 and the −6 gains 0.35, 0.30, 0.24 (all ± 0.08–0.13).
2. **Model comparison (split deposit).** At 3000 beats the split model predicts 38.14, 38.28, 38.03 on the piles, +6 gains 1.03, 0.97, 1.06 and −6 gains 0.49, 0.44, 0.52. At 1500 beats it predicts 39.02, 38.99, 38.95 and gains +6 0.56, 0.62, 0.57 and −6 0.26, 0.30, 0.32. All nine stations at both times agree within |z| ≤ 1.5.
3. **The G03-P03 excess is not reproduced.** The earlier 2.9σ −6 excess (0.54 vs 0.31) and 15% pile-depletion excess do not appear in an 80-repeat run. The −6 gain (mean of the three −6 stations, 0.54 ± 0.05) matches the split model's 0.48. My re-implementation of the G03-P03 model gives −6 gains of 0.44–0.49, not 0.31. I cannot identify the cause of that earlier difference, so I treat the 0.31 prediction as not reproduced by the present implementation.
4. **Deposit timing is not discriminated here.** The depart variant gives the same numbers at both times (pile 38.16, 38.22, 38.08; +6 1.06, 1.00, 1.09; −6 0.44, 0.47, 0.49 at 3000 beats), all within about 1.3σ of the data. The long-run three-kiv observable therefore does not test deposit timing. The G03-P04 window test does.
5. **G03-P04 probe timing.** In the G03-P04 configuration (30 carriers at 10, 120 probes at 11, all +1), the split model gives probe departures from station 16 at 6.013 beats without the remote background (data 6.012) and 8.160 with it (data 8.150). Carrier departures are 8.944 (data 8.929). The depart variant gives the same probe times but no window pickup.
6. **G03-P04 final amounts (open discrepancy).** The split model gives 1.00 units at 16 without the background (data 0.82 ± 0.07) and 0.18 with it (data 0.01 ± 0.03). Both cases differ from the data by about 0.2 units in the same direction, so the model appears to lose too little, or to retain too much, at 16. I did not resolve this, so the window-pickup mechanism is supported only in its timing and not yet in its magnitude.
7. **Conservation.** Simulated total sarn at 3000 beats is 399.9 on stations plus kivs, consistent with G03-P03's 398.96 ± 0.42 on stations.

## Predictions for later tests

1. A repeat of run_686c51354cfa with 200 repeats will give a −6 gain mean within 0.05 of 0.50 and a pile mean within 0.1 of 38.2 at 3000 beats.
2. Removing the −1 kiv (two +1 kivs, same piles, 3000 beats) gives pile retention 38.6 ± 0.1 and a +6 gain near 1.1 at the piles, with no −6 gain.
3. Removing the +1 kiv at 105 (one +1 and one −1 kiv) gives pile retention 38.7 ± 0.1 and +6 and −6 gains both near 0.55.
4. In the G03-P04 after-deposit configuration, the final amount at 16 should be 0.01–0.2. A test of this should separate the remaining discrepancy from simulation noise.

## Limits

The simulation is a model, not an exact law. Its pickup law and deposit timing are the published ones (G02-P06, G03-P02, G03-P04). The attached theory uses about 60–100 repeats per prediction, so its outputs carry Monte-Carlo noise of order 0.05 beats or units. Gate timings are coarse (noise 0.5 beats), so I used them only for consistency, not for precision.
