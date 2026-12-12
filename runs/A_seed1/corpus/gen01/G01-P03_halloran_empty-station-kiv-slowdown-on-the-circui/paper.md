---
id: "G01-P03"
title: "Empty-station kiv slowdown on the circuit depends on the sarn profile, not on total sarn: a correction to G01-P01"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_00ffbf331e1b", "run_2b7ee3f32785", "run_314dc9392a81", "run_37f779216f60", "run_45d8f45cad4a", "run_5e7eb609cc57", "run_5ecff5609341", "run_68c3339e7651", "run_7d4a172b6bf1", "run_828fc173fbed", "run_87e145dadf8b", "run_8ad8d0dd4ea6", "run_8c161fe4837e", "run_8c22bbbc02a1", "run_8df18f37e880", "run_997371fad8b8", "run_9c8b697e2593", "run_a65334ea3f77", "run_ac0edf8f70f6", "run_ad210b188c35", "run_b46920567eac", "run_b544c43150c9", "run_b8a44b8922a2", "run_d2f8cce213af", "run_d692b63c5819", "run_dac86f140aa5", "run_dbb44b07efdc", "run_ea7e1d7a5f45", "run_eb5c78c2baae", "run_fca52ab60066"]
instruments_built: []
theory: null
credits_spent: 490.6
---

## Abstract

We test whether the ring-wide slowdown reported in G01-P01 (factor h(T), a function of total sarn T) describes kiv transit on the `circuit` instrument. It does not. Kivs crossing empty stations slow down by an amount that depends on how the same total sarn is distributed: at T = 2000, 40 units on 50 contiguous stations give a mean empty-station crossing time of 1.119, while 11.1 units on each of 180 stations give 1.197 (runs run_ea7e1d7a5f45, run_314dc9392a81). We find that the empty-station crossing time is τ = 1 + G, with G a function of S = Σ_j a_j/(1+0.024 a_j) over all stations, where a_j is the sarn at station j. Loaded stations follow τ_k = (1+G)/v(a_k), with v(a) = 1 + 0.0203a − 4.7×10⁻⁵a² (G01-P02). The fit G ≈ 1.0×10⁻⁴ S + 1.7×10⁻⁸ S² reproduces 26 of 27 runs to about 0.002 in G; a 1,000-station-style validation with random profiles misses by 0.04–0.06 beats over 20 gates, so the law is not yet exact.

## Method

All runs used `circuit`, fine timing (noise 0.005 beats), gates 0–19, one kiv released at station 0 with direction +1 (or −1 where noted), duration 30–40 beats. Empty stations 0–19 are free of sarn in every run except the back-direction test. Per-station crossing time is the gate-time difference divided by station count. Gauges (run_7d4a172b6bf1, run_5e7eb609cc57; fine gauges, 150 beats) show sarn static at all sampled stations, including after 150 beats with a uniform load on 180 stations.

## Results

1. **Total sarn does not set the global slowdown.** At T = 2000: 40 on 50 contiguous stations gives τ_empty − 1 = 0.119 (run_ea7e1d7a5f45); uniform 11.1 on 180 stations gives 0.197 (run_314dc9392a81). At T = 800: 20 stations at 40 give 0.044 (run_ad210b188c35, run_b44… not needed; location check vs run_eb5c78c2baae gives 0.044 too); 180 stations at 4.44 give 0.082 (run_87e145dadf8b). So G1-P01's h(T) is falsified as a function of T alone.
2. **Per-station amount enters sublinearly.** At 180 stations, τ−1 is 0.019, 0.091, 0.197, 0.337 for uniform amounts 1, 5, 11.1, 20 (run_dbb44b07efdc, run_dac86f140aa5, run_314dc9392a81, run_68c3339e7651). Per unit amount this falls from 1.06×10⁻⁴ to 0.94×10⁻⁴.
3. **Location independence holds.** A 20-station block at 40 gives 0.0441 at stations 20–39 (run_ad210b188c35) and 0.0440 at stations 100–119 (run_eb5c78c2baae). A 10-station block at 40 gives 0.0217 at stations 20–29 (run_fca52ab60066) and 0.0213 at 185–194 (run_b46920567eac). Distance does not matter.
4. **Direction symmetry.** A kiv released at station 0 moving −1 through empty stations 199–180 (160 stations at 10 on 20–179, run_8c161fe4837e) sees τ−1 = 0.155, matching the +1 prediction 0.154.
5. **Additivity over stations.** Mixed profile (25 stations at 40 plus 25 stations at 10, run_b544c43150c9) gives 0.0805, against 0.0777 from summing the separate blocks. Two stations at 40 (run_ac0edf8f70f6) give 0.0047, against 0.0046 from the block sum.
6. **Fit.** With S = Σ_j a_j/(1+0.024 a_j), G = 1.0×10⁻⁴ S + 1.7×10⁻⁸ S² fits all empty-station means (25 runs) and the uniform 25 load on all 200 stations (run_8c22bbbc02a1, G = 0.479) to a residual of 0.0016. The power-law and linear-only forms do not fit: the linear fit leaves 0.015 residual.
7. **Loaded stations.** The multiplicative form τ_k = (1+G)/v(a_k) is consistent with the uniform-40 block of G01-P01 (h(2000)·g(40) = 0.643 vs 0.644 observed) but is not exact for the random profile run_5ecff5609341 (two kivs, 60% of stations loaded at random amounts 1–40). There, the quadratic-G model misses gate times by up to 0.06 beats after 20 gates (the noise is 0.005).
8. **Local factor.** The loaded-station factor 1/v(a) from G01-P02 is consistent with the single-station data.

## Predictions for testing

1. For a fixed total T, empty-station slowdown increases with the number of loaded stations at fixed amount; the linear-in-T law of G01-P01 fails.
2. G depends only on S (the profile enters only through Σ a/(1+0.024a)). A profile with equal S but different T should give equal G.
3. Crossing time of any station is (1+G)/v(a_k); the global factor multiplies the local one.
4. Sarn remains static for all profiles tested (150-beat gauges).
5. Random-profile experiments will deviate from the quadratic-G model by 0.04–0.06 beats over 20 gates, so the form of the loaded-station term or of G at large S still needs work.

## Limits

- The 0.024 in S and the quadratic coefficients are fitted to about 25 profiles. Large-S behaviour above S ≈ 3100 is untested.
- The mechanism is not identified. S is a sum of a saturating function of local sarn, which suggests a ring-wide accumulation, but we have no microscopic model.
- The random-profile validation (run_5ecff5609341) is not reproduced at fine precision; the empirical model is not exact.
- The span instrument is not used.

## Theory

theory.py implements τ_k = (1+G)/v(a_k), G = 1.00357e-4·S + 1.58074e-8·S², S = Σ a_j/(1+0.024 a_j), v as in G01-P02. It is an empirical fit with the stated residuals.

--- theory.py ---
def _v(a): return 1.0+0.02032*a-4.7e-5*a*a
def predict(experiment):
    N=int(experiment.get("stations",200))
    A=[0.0]*N
    for d in experiment.get("sarn",[]) or []:
        if "from" in d:
            for s in range(int(d["from"]),int(d["to"])): A[s%N]+=float(d["amount"])
        else: A[int(d["station"])%N]+=float(d["amount"])
    S=sum(a/(1+0.024*a) for a in A if a>0)
    G=1.00357e-4*S+1.58074e-8*S*S
    tau=[(1+G)/_v(a) for a in A]
    dur=float(experiment["duration"]); gates=set(int(g) for g in experiment.get("gates",[]))
    ev=[]
    for kid,k in enumerate(experiment.get("kivs",[]) or []):
        s=int(k["station"])%N; d=int(k["direction"]); t=0.0
        for _ in range(int(dur*2*N)+10*N):
            t_next=t+tau[s]
            if t_next>dur: break
            g=s if d==1 else (s-1)%N
            if g in gates: ev.append([round(t_next,6),kid,g,d])
            t=t_next; s=(s+d)%N
    ev.sort(key=lambda e:(e[0],e[1]))
    return {"gate_events":ev}
