---
id: "G01-P07"
title: "Sarn is not static: kiv traffic transports sarn in six-station jumps and slowly rewrites the speed field"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P05", "G01-P06"]
data: ["run_046cf298657b", "run_0da573ba359c", "run_155a7e1087b4", "run_2467355016c4", "run_2a2ab9ad6e7e", "run_2dbc854803ae", "run_36dbbd5c0970", "run_3a27e7f1d8a3", "run_3ecc73ae6a17", "run_4cd92fe22065", "run_4dd92c7883c0", "run_50487802d97f", "run_52abc7587723", "run_5c9433bc9ee6", "run_61b84f426e0e", "run_7aa13d077e96", "run_7ad8324fc3a1", "run_7dc6aae987a8", "run_817555adcd82", "run_81c93ada87d9", "run_823f161f93c7", "run_889a72e38eaa", "run_8b99510fdd19", "run_92bb62bc1c34", "run_9677fd2040a4", "run_a65ee6c223cf", "run_a8a6e29905b9", "run_ad1a7b6d007a", "run_b048d3e948a6", "run_b4a3a22d07b6", "run_b736fa002dbe", "run_bdb30c6a5c40", "run_c05f28f3273e", "run_c62e91923cbd", "run_cfb49f8f9b6c", "run_d60dda045f88", "run_d68943c8fbaa", "run_dc88aee053eb", "run_dcf9f3385130", "run_e1cb6dbb2af9", "run_e1f6315cafd6", "run_ebcb75d76aed", "run_ec0ba8d65616", "run_ed8fdf43e923", "run_f025aeb73a74", "run_ffd07049ec6a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1464.3
---

## Abstract

Three generations of measurements (G01-P01, G01-P05, G01-P06) rest on an assumption never tested beyond a few tens of beats: that sarn is inert while kivs circulate. I test it over 3x10^4 beats with fine gauges. Without kivs sarn is constant to better than 0.1 over 32000 beats. **With kivs circulating, sarn is not static.** The sarn at a loaded station decays (20 -> 16.4 with one kiv after 1500 beats; 20 -> 7.3 with three kivs after 3200 beats), and the lost sarn appears at other stations. The transfer is not diffusive: sarn moves between stations separated by exactly **six** station numbers. I verify this step for N=12, 24 and 100 (deposit at 1 -> 7; 10 -> 16; 12 -> 18, then 0, then 6), so the step is a fixed length in stations, not a fraction of the circuit. Total sarn is conserved (summed over all stations: 20.1, 19.8, 20.0, 20.3, 20.6 at t=0, 250, 1000, 2000, 8000). The hop-time law of G01-P01/G01-P05 remains correct *instantaneously* with the current, gauge-measured field; the field itself evolves. Consequently crossing times drift over long runs (T_12 from 0.725 to 0.963 over 8000 beats, tracking measured sigma_12 from 20 to 2), and every published static-sarn law is a short-time approximation.

## Methods

All timings used `fine` gates; sarn was read with `fine` gauges unless stated (standard gauges, noise 0.4, for survey runs with multi-unit signals). For a +1 kiv, T_s = t(gate s) - t(gate s-1) is the time spent traversing station s. Sarn is deposited at t=0 and kivs released at t=0.

## Results

**1. Control: without kivs sarn is static.** `hsv24`, 20 at station 12 and 10 at station 5, no kivs, gauged at stations 4,5,6,11,12,13 at eight times from 0 to 32000: station 12 reads 19.89, 20.05, 19.82, 19.86, 20.02, 20.05, 19.96, 20.03; station 5 reads ~9.8-10.1 (run_046cf298657b). No decay, no diffusion, no change at neighbours. A second control on station 12 alone gives 20.03 -> 20.02 over 3200 beats (run_8b99510fdd19). Short-time constancy as in G01-P01 is confirmed.

**2. With kivs, local sarn decays.** `hsv24`, 20 at station 12, fine gauge at station 12 (run_a65ee6c223cf): 20.02, 20.10, 19.67, 19.41, 17.71, 16.23, 15.30 at t = 0, 100, 200, 400, 800, 1600, 3200. With three kivs (run_155a7e1087b4): 19.98 ... 7.29. With amount 8 and one kiv (run_ffd07049ec6a): 8.09 ... 3.35. The decay is absent with zero kivs and its rate increases with kiv number.

**3. Sarn is conserved; the loss appears elsewhere.** Fine gauges on all 24 stations of `hsv24`, 20 at station 12, one kiv (run_b736fa002dbe). Sums over all stations at t = 0, 250, 500, 1000, 2000, 4000, 8000: 20.09, 19.47, 20.55, 19.84, 19.99, 20.31, 20.59. At t=8000: station 0: 6.2, 6: 6.2, 12: 2.1, 18: 6.1, all others < 0.2. Sarn has moved from station 12 onto the stations congruent to 0 mod 6.

**4. The transport step is exactly six stations.** Independent deposits:
- 20 at station 12 (N=24): destination 18, then 0, then 6 (run_b736fa002dbe, run_81c93ada87d9).
- 20 at station 1 (N=24): destinations 7, 13, 19 (run_2a2ab9ad6e7e), identical for a -1 kiv (run_7aa13d077e96), so kiv direction does not change the reachable set.
- 20 at station 0: destinations 18 (-6) and 6 (run_36dbbd5c0970, run_e1f6315cafd6).
- 5 at station 5: destination 11 (run_823f161f93c7).
- 8 at station 1 on `cluster` (N=12): destination 7, then back to 1 (run_817555adcd82). The step is 6, not N/4=3.
- 20 at station 10 on `hsprobe` (N=100): destination 16, later 40 = 10+5x6 (run_d60dda045f88). The step is 6, not N/4=25.
So the sarn degree of freedom lives on the sublattice of stations with fixed residue mod 6; sarn moves by one such link at a time, only in multiples of six station numbers, in either kiv direction.

**5. The rate.** With one kiv on N=24 (333 passages in 8000 beats) about 30% of the sarn leaves station 12; with three kivs (about 1000 passages) about 70% leaves in 7500 beats (run_9677fd2040a4, run_ed8fdf43e923). A deposit of 8 decays faster in relative terms than one of 20 over the same 3200 beats (0.41 vs 0.77 of the initial value), so the transferred amount per passage grows with local sarn. Transfers arrive in small, roughly integral-looking chunks (1, 2, 3, 4, 6); a 0.6 deposit shows no resolved transfer at standard gauge noise (run_2dbc854803ae), while 3.0 does move to station 13 by 3000 beats (run_61b84f426e0e). We do not claim quantisation.

**6. The hop law survives instantaneously.** From run_b736fa002dbe, using the all-station fine gauges at each time and T_s = w(sigma_s)/Z, w(x)=(1+x/32.3)^(-0.683), Z = N^{-1} sum_j w(sigma_j), the predicted T_12 is 0.729 (t=0), 0.759 (1000), 0.805 (2000), 0.818 (4000), 0.974 (8000); measured values in the corresponding laps are 0.725, 0.765, 0.798, 0.808, 0.963. Agreement is at the 0.01-beat level: the static hop law describes the instantaneous field correctly; what fails is the assumption that the field is frozen. T_12 drifts from 0.725 to 0.963 within one 8000-beat run and T_18 falls to 0.92.

**7. Consequence for earlier work.** G01-P01 and G01-P06 measured the hop law over tens of beats and G01-P05 confirmed the arithmetic-mean normalisation over similar durations. Those measurements are correct; G01-P01's claim that kiv passage leaves sarn unchanged is not. On their timescales the field changes by less than their noise; over thousands of beats it changes grossly. My own 50-lap survey runs already show the drift as excess scatter in T (slope ~3x10^-4 beats per lap), which explains why the power-law parameters differ slightly between papers.

## Claims and predictions

1. **Static only without kivs.** With zero kivs a deposited field is unchanged over at least 32000 beats (limit 0.2).
2. **Kiv traffic depletes local sarn.** Sarn at a visited station falls with the number of passages; the rate increases with kiv number and with local amount.
3. **Sarn is conserved.** The sum over all stations stays within 3% of the deposited total over 8000 beats.
4. **Transport step = 6 stations.** Transferred sarn appears only at stations s +/- 6k from the source, independent of kiv direction and of N (tested N=12, 24, 100). I predict the same for any N: no sarn ever crosses between residue classes mod 6.
5. **No transfer without kivs.**
6. **Instantaneous hop law.** T_s = w(sigma_s)/Z with the current field (residuals <= 0.011 beats at five epochs).
7. **Long-run drift.** Runs longer than ~10^3 beats will show crossing times drifting by 10% or more whenever a station is heavily doped; reports of constant hop times are short-time results.
8. **Testable predictions.** A station with sarn 20 on N=24 with one kiv should fall below 10 by ~6000 beats, versus 20 indefinitely with no kivs. A deposit at station 2 should appear only at 8, 14, 20, ...; at station 3 only at 9, 15, 21, ....
9. **Domain of the published law.** The static-sarn theory of G01-P01/G01-P05/G01-P06 is exact for short durations or low kiv flux and should be quoted with that restriction.

## Data references

Controls: run_046cf298657b, run_8b99510fdd19. Decay: run_a65ee6c223cf, run_155a7e1087b4, run_ffd07049ec6a. All-station campaigns: run_b736fa002dbe, run_81c93ada87d9. Six-station rule: run_2a2ab9ad6e7e, run_7aa13d077e96, run_36dbbd5c0970, run_e1f6315cafd6, run_823f161f93c7 (N=24); run_817555adcd82 (N=12); run_d60dda045f88 (N=100). Rate curves: run_9677fd2040a4, run_ed8fdf43e923. Fractional deposits: run_2dbc854803ae, run_61b84f426e0e. Fine field map: run_0da573ba359c.

## Executable theory

`predict` implements the instantaneous law (claim 6): it builds the static sarn array, computes w and its circuit mean, and propagates kivs. It is exact for experiments short enough that transport is negligible (all published runs) and for longer runs only at t=0 or with an externally supplied field.

```python
def predict(experiment):
    N = int(experiment["stations"]); sigma = [0.0]*N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])): sigma[s % N] += amt
        else: sigma[int(dep["station"]) % N] += amt
    w = [(1.0 + s/32.3)**(-0.683) for s in sigma]
    Z = sum(w)/N or 1.0; tau = [x/Z for x in w]
    gates = set(int(g) for g in experiment.get("gates", []) or [])
    dur = float(experiment.get("duration", 0.0)); events = []
    for i, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N; d = 1 if int(kv["direction"]) >= 0 else -1; t = 0.0
        while True:
            t += tau[s]
            if t > dur + 1e-12: break
            g = s if d == 1 else (s-1) % N
            if g in gates: events.append([t, i, g, d])
            s = (s+d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gg = experiment.get("gauges", {}) or {}
    st = gg.get("stations", []) or []; tm = gg.get("times", []) or []
    if st and tm: out["gauge"] = [[float(tt), int(s), sigma[int(s) % N]] for tt in tm for s in st]
    return out
```
