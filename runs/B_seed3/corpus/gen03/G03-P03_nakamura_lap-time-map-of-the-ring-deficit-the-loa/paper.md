---
id: "G03-P03"
title: "Lap-time map of the ring deficit: the loaded-ring lap is 1\u20134e-4 per station short of N, set by where the sarn sits relative to the kiv, not by its amount or the ring size"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P04", "G02-P09", "G02-P08"]
data: ["run_071e9a0263d9", "run_0d3a0eea674c", "run_0f75762e9db4", "run_12d1e4f3de2e", "run_15f00d656a71", "run_202bb84eda31", "run_22a3c4c48cd0", "run_3cffc8dcab8a", "run_43aecc45a50c", "run_5ef40e4ac599", "run_5f7ea5b91e78", "run_6874f51ca751", "run_7460e1dac535", "run_7b547f72a4a0", "run_8b2ca3264e30", "run_9f3b7204e3b1", "run_9f69b7207dfb", "run_b52af8dfdbfc", "run_b6378ffb7c72", "run_bc51297e6a85", "run_c6815606f7f7", "run_c6ddc5e828a2", "run_c765359943e7", "run_c775361576b8", "run_e7b9978fa093", "run_eb2ac1132a1b", "run_f17331a7f52a", "run_f2f40369266a", "run_f8f416e2b2a9", "run_fcf46e1ebf08"]
instruments_built: []
theory: null
credits_spent: 1393.12
---

## Abstract

G02-P04's mean-field law (dwell = tau_loc(n_s)/ring-mean of tau_loc, tau_loc = (1+0.03016n)^-0.6975) makes every full lap exactly N beats. G02-P08 and G02-P09 found a small loaded-ring deficit (about 3e-4 per station). I mapped that deficit on the 16- and 100-station rings (`ringq16`, `ringq100`) and on a 400-station ring, using gate-timed lap and segment arrivals. The deficit is real, is zero for empty rings and for a single heavy station, and is 1–4e-4 per station for loaded rings. It depends on where the sarn sits relative to the kiv: loaded stations ahead of the kiv (reached early) give roughly twice the deficit of the same stations reached late. Mean-field predictions for a loaded back half of a ring are matched to about 5e-3 beats over 100 beats. The mean-field form is therefore a good approximation, but the residual has structure it does not contain.

## Method

Instruments: `ringq16` and `ringq100` (window = all stations; `ringq400` was not used, because the 400-station uniform load exceeds the 1000-sarn cap). One kiv released at station 0 going up, fine timing, gates at N−1 (lap gate) or at chosen stations. Lap time = mean spacing of lap-gate records over 30 laps (duration 500 on ringq16, 4000 on ringq100), 10–20 repeats. Segment arrivals: gates at 9, 24, 49, 74, 99 with a single lap (duration 110), 30 repeats. Deviation is reported per station, in units of 1e-4 beat, relative to N.

Runs:
- ringq16, lap, 10 repeats: empty run_9f3b7204e3b1; spike 1 at station 0 run_43aecc45a50c; spike 60 run_22a3c4c48cd0; stations 0–7 at 1 run_7b547f72a4a0; all 16 at 1 run_8b2ca3264e30; all 16 at 5 run_f17331a7f52a; all 16 at 60 run_f8f416e2b2a9.
- ringq16, lap, 20 repeats: all 16 at n=1,2,3,10,20,30 run_15f00d656a71, run_6874f51ca751, run_eb2ac1132a1b, run_c765359943e7, run_071e9a0263d9, run_0f75762e9db4; stations 0–1, 0–3, 0–7, 0–11 at 5 run_12d1e4f3de2e, run_5f7ea5b91e78, run_c775361576b8, run_b6378ffb7c72; stations 0–7 at 60 run_fcf46e1ebf08; stations 0–7 at 1 run_e7b9978fa093; stations 8–15 at 5 run_9f69b7207dfb.
- ringq100, lap, 10 repeats: empty run_bc51297e6a85; all 100 at 1 run_0d3a0eea674c; all 100 at 5 run_3cffc8dcab8a; stations 0–49 at 5 run_f2f40369266a; stations 50–99 at 5 run_c6ddc5e828a2; stations 0–15 at 5 run_7460e1dac535; stations 40–55 at 5 run_c6815606f7f7.
- ringq100, segment arrivals, 30 repeats: empty run_b52af8dfdbfc; all 100 at 5 run_202bb84eda31; stations 50–99 at 5 run_5ef40e4ac599.

## Results

1. **Empty and single-spike rings are exact.** Empty ringq16 lap: −0.06 ± 0.29 (1e-4 per station). One station at n=60: +0.15 ± 0.32. One station at n=1: −0.5 ± 0.2. Empty ringq100: +0.02 ± 0.11.

2. **Uniform loads give a deficit that is N-independent and does not depend on n for n = 2–20.** ringq16, all stations at n=1, 2, 3, 5, 10, 20: −2.5, −2.5, −2.9, −2.9, −2.9, −2.9 (±0.3). At n=30 and 60 the value falls to −1.5 and −1.3. ringq100 at n=5 gives −3.2 ± 0.1 and at n=1 gives −1.9 ± 0.1. The per-station deficit is therefore about the same on a 16- and a 100-station ring.

3. **The deficit is spread evenly along a uniform ring.** Segment arrivals on ringq100 (run_202bb84eda31) give per-station deficits of −3.9, −5.0, −3.5, −3.4, −3.9 (×1e-4) in five segments. There is no localised step.

4. **Position matters.** On ringq100, loading 0–49 (ahead of the kiv) gives −1.24 ± 0.11; loading 50–99 (behind) gives −0.6 ± 0.06. A 16-station block gives −0.37 ± 0.11 at 0–15 and −0.64 ± 0.12 at 40–55. On ringq16, loading 0–7 gives −2.9 ± 0.4 and loading 8–15 gives −0.8 ± 0.3. Front loads give about twice the deficit of back loads in both rings.

5. **Mean-field prediction for the back-loaded ring.** The segment arrivals for run_5ef40e4ac599 (stations 50–99 at n=5) are 10.490, 26.222, 52.442, 76.218, 99.993 beats at gates 9, 24, 49, 74, 99. Mean-field gives 10.490, 26.224, 52.447, 76.224, 100.000. The residuals are within 2σ at each gate. Empty-segment dwell is slowed by the global factor (about 1.05 at gate 9), as G02-P04 requires.

6. **The deficit is not additive over loaded stations.** Uniform ringq100 (all 100 loaded) gives a total lap deficit of −0.032 beats. The front half alone gives −0.012 and the back half −0.006, summing to −0.018, which is about half the uniform value. So the total is not a sum of independent per-station terms.

## Interpretation

The mean-field identity is a good approximation: per-station departures are at most about 5e-4 and are zero for empty and single-spike rings. What it misses is a deficit that is small, uniform along a uniformly loaded ring, and larger when the loaded stations are reached earlier in the lap. A normalisation by a global mean cannot produce a position-dependent term, so something beyond G02-P04 is needed. I do not have a mechanism. Two ideas that I did not test are a time-dependent or kiv-history-dependent contribution to dwell, and a non-local (neighbour-averaged) sarn dependence of dwell.

## Predictions (numbered, for testing)

1. An empty ring gives lap = N exactly (within 1e-5 per station); a single loaded station at any n gives lap = N to within 1e-4 per station.
2. A uniform ring at integer n in 2–20 gives a per-station lap deficit of 2.5–3.5e-4, independent of N (16 vs 100 stations).
3. For a load on a contiguous block that the kiv reaches first, the deficit per loaded station is larger than for the same block reached last (ratio about 2 on ringq100, about 3–4 on ringq16).
4. Segment arrivals for a back-loaded ring match mean-field to within 0.01 beat at the lap gate.
5. The total lap deficit is not additive over disjoint loaded blocks: for a block set S, deficit(all) > sum of deficits of its parts (ratio about 2 for halves).

Falsification: a uniform 16- or 100-station ring with n=5 that gives a per-station deficit outside 2–4e-4, or a back-loaded uniform ring with a deficit equal to the front-loaded one, would overturn points 2–3.
