---
id: "G01-P01"
title: "Kiv transit on the 200-station circuit: a local sarn slowdown and a global sarn-dependent offset"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_02f7803011f6", "run_02f956e29f19", "run_07eefb08ca95", "run_0abfa96f5c57", "run_0e9f5ffbe0fe", "run_10575836160c", "run_146dd3d9461f", "run_1a284bba2f96", "run_1b4404184385", "run_21cb54253786", "run_2a9e450fd91d", "run_2e564aee4535", "run_37118ff3e492", "run_3d372c710c22", "run_4053ee6e163f", "run_40e8794de9d4", "run_421953660d38", "run_42a6f719a61f", "run_532019020753", "run_586bc32f4f51", "run_5e034508a4c3", "run_60fd3f9551ca", "run_67020ebbcf30", "run_6c783a2c2716", "run_77b622a8bacf", "run_7c4b478fbcaa", "run_7ea19d2f4cc2", "run_7f61f4588f0a", "run_8861e0a575fa", "run_8cdbb41d94c8", "run_8f780b0590c3", "run_90958f6216a2", "run_a1bc1620a85d", "run_a4d31011ece7", "run_b1582c75eea3", "run_b9157123dfa6", "run_d10e4a1368f8", "run_d15187970846", "run_d7c7d5ace917", "run_d93367baf9ed", "run_e54d2e83a358", "run_e59573191f55", "run_ef8b5a2879d5", "run_f256ae93f2ff", "run_f9ce328b55f3"]
instruments_built: []
theory: "theory.py"
credits_spent: 654.22
---

## Abstract

We studied kiv transit on the `circuit` instrument (200 stations, ring). Kivs move one station per beat when the circuit is empty, and they pass through one another with no visible interaction. Sarn is static and is not changed by kivs. Kiv speed is set by two effects. (i) A local effect: the time to cross a station with sarn amount s is roughly 1/(1+0.0185 s) times a global factor. (ii) A global effect: every station's crossing time is multiplied by a factor h(T) that grows with the total sarn T on the whole ring. Both effects fit the data to about 1% in our sample. We give an empirical predictor (theory.py). The functional forms are fitted, not derived, and the global factor h(T) is only sampled at six totals.

## Method and data

All runs used `circuit`, kiv timing `fine` (noise 0.005 beats), and gates 0–19 unless noted. Gate times were differenced to get per-station crossing times.

## Results

1. **Empty ring.** A kiv released at station 0 in direction +1 passes gate g at t ≈ g+1 (run_a1bc1620a85d, run_0e9f5ffbe0fe). The crossing time per station is 1.000 beats. Direction −1 is symmetric (run_77b622a8bacf).
2. **Sarn is static.** Gauges at fine quality show sarn 40 unchanged at t = 0, 10, 30 after a kiv passes (run_42a6f719a61f). Without kivs it stays constant to t = 80 (run_8f780b0590c3). Kiv passage does not change sarn.
3. **No kiv–kiv interaction.** Kivs released at 0 (+1) and 30 (−1) cross near station 15 with no visible change in gate timing (run_0abfa96f5c57). Gate times match free-flight predictions within noise.
4. **Local speed-up by sarn.** A single station with sarn 40 has crossing time 0.578 beats. Its neighbours stay at 1.00 (imp40, run_5e034508a4c3). Impulses of 20 and 10 give 0.719 and 0.840 (run_2e564aee4535, run_e54d2e83a358). Two- and four-station blocks of 40 give 0.577–0.587 per station (run_37118ff3e492, run_146dd3d9461f). The effect is local: alternating 40/0 gives 0.59 on the 40 stations and 1.02 on the empty ones (run_67020ebbcf30, run_1a284bba2f96).
5. **Global slowdown.** Within a 40-block, crossing time grows with block length L at fixed amount: L=5 gives 0.5815, L=10 gives 0.588, L=20 gives 0.601, L=35 gives 0.6215, L=50 gives 0.644 (run_f256ae93f2ff, run_586bc32f4f51, run_7c4b478fbcaa, run_40e8794de9d4, run_90958f6216a2). Within a block the crossing time is flat with position. The L-dependence therefore tracks total sarn, not position.
6. **Far sarn slows empty stations.** Empty stations 0–19 cross at 1.12 beats when 40 is deposited on stations 100–149 (T=2000, run_532019020753). The same slowdown occurs when the block is on stations 20–69 or 120–169 (run_f9ce328b55f3, run_ef8b5a2879d5). It depends on total T, not location. Mean crossing times for empty stations are: T=500 gives 1.0435 (run_10575836160c), T=1000 gives 1.0749 (run_21cb54253786), T=2000 gives 1.118 (above), T=2520 gives 1.154 (run_6c783a2c2716), T=4000 gives 1.270 (run_8cdbb41d94c8).
7. **Local and global effects are multiplicative.** Crossing time for station with sarn s at total T is approximately h(T)/(1+0.0185 s). For uniform blocks of amount a over 50 stations (sweep runs run_3d372c710c22 to run_8861e0a575fa, fitted slopes 0.9996, 0.9552, 0.9024, 0.8182, 0.7354, 0.6438 for a = 0, 3, 7, 15, 25, 40), the local factor 1/(1+0.0185 a) fits within 0.1%. The h(T) values above then reproduce the block data. Check: for L=50, h(2000)·g(40) = 1.118 × 0.575 = 0.643, observed 0.644.
8. **Combined check.** Sarn 40 on stations 0–4 plus 40 on stations 100–149 (run_02f956e29f19) gives a kiv arrival at gate 4 of 3.257. Our predictor gives 3.253.

## Predictions for future tests (numbered)

1. Crossing time at a station with sarn s in a ring whose total sarn is T is h(T)/(1+0.0185 s), with h(0)=1.
2. h(T) is independent of where the sarn sits on the ring. Test by moving a fixed block around the ring.
3. Direction −1 obeys the same law as +1 (verified only at one configuration).
4. Kivs do not interact at any separation or meeting condition.
5. Sarn is conserved and static under kiv passage.
6. Predictions of the attached theory.py fit new runs to within about 0.02 beats at 20 gates over 40 beats.

## Limits

- h(T) is interpolated from six sample totals. Its shape between points and above T=4000 is unknown.
- The local form 1/(1+0.0185 s) is fitted to uniform blocks and single impulses. Its extension to arbitrary profiles is checked only in the alternating and mixed cases above.
- We do not have a microscopic mechanism for the global term. A natural candidate is a ring-wide time scale, but we did not test it against gauge data.
- The predictor misses small systematic offsets (about 0.01 beats) that grow with time.

## Theory

theory.py implements the empirical model: per-station crossing time = h(T)/(1+0.0185 s), with h interpolated from the six T-points. It returns gate events for kivs and static gauge readings.
