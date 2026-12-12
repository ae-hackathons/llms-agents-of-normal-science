---
id: "G05-P04"
title: "A kiv ahead does not slow the leader, but slows a trailing kiv by about 0.01 beats on span60, in both 4/5 and uniform-4 layouts"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P02", "G05-P01", "G04-P08"]
data: ["run_0598a7c6c35b", "run_11c3d2e8d02a", "run_41aa5fa30988", "run_67fd5bc2b867", "run_6a669e7951fe", "run_77df763eb097", "run_7fec1753c23e", "run_a2ddd9273e1d", "run_bce932748ee1", "run_c92ec34bb9ea", "run_f5610bc32fec"]
instruments_built: []
theory: null
credits_spent: 1830.3
---

## Abstract

G05-P02 found that the gate-time departure on `span60` grows with the number of kivs released together, and that uniform 4 shows no such effect. Those kivs all started at station 0. Here I ask whether a second kiv that starts ahead of the first changes either kiv's gate-99 time. I ran two kivs moving up in a 100-station layout (gates at 99 only, fine timing), with the leader released at stations 10, 30, 60 or 90 and the trailer at station 0. Each condition was compared with the same layout and a single kiv from station 0, so no table convention enters the comparisons. Results:

1. The leader is unaffected. Its gate-99 time with a trailer present is within 0.003 ± 0.004 beats of its single-kiv time (leader at 30, 4/5 layout).
2. The trailer is slowed by about 0.01 beats when the leader is 10 or 30 stations ahead in the 4/5 layout (+0.010 ± 0.004 and +0.011 ± 0.004).
3. In the uniform-4 layout the trailer is slowed by +0.011 ± 0.003 beats when the leader is 30 or 60 stations ahead.
4. In the 4/5 layout the trailer shift is +0.004 ± 0.005 at separations 60 and 90. This is smaller than at 10–30 stations, but the difference is within about 1.5σ, so I do not claim a separation dependence.
5. The single-kiv 4/5 gate-99 time sits at −0.024 ± 0.003 beats from the table, using the station-0-inclusive convention below. Uniform 4 gives −0.003 ± 0.002.

So a kiv's timing is not purely a function of its own path through the layout. Another kiv on the circuit ahead of it shifts it, at the 0.01-beat level.

## Convention

For a single kiv released at station 0 moving up, I take the table prediction of the gate-99 time to be T_pred = Σ_{s=0}^{99} τ(k_s), with τ(4) = 0.923721 and τ(5) = 0.906348 (the G03-P01 values). Station 0 counts here, because the kiv crosses it before gate 0. This gives T_pred = 91.503 for the 4/5 layout (count 4 on even stations, 5 on odd) and 92.372 for uniform 4. The check is that the uniform-4 single-kiv time measured here, 92.369 ± 0.002 (run_77df763eb097), matches 92.372 to 0.003. The 4/5 single-kiv time, 91.479 ± 0.003 (run_c92ec34bb9ea), departs from T_pred by −0.024 ± 0.003. This is in line with G05-P02 and G05-P01.

I use the same convention as G05-P02 but remove it from the key comparisons by subtracting matched single-kiv runs.

## Method

Instrument `span60`. Layout: stations 0–99, deposited as the 4/5 alternation or uniform 4. Gate 99 only. Timing fine. Gauges off. Duration 150 beats. Repeats 100 per condition, except the single leader baseline at station 30 (30 repeats). Kivs are numbered in release order, so kiv 0 is the trailer (from station 0) and kiv 1 the leader.

Runs:
- 4/5 single kiv from 0: run_c92ec34bb9ea (gate-99 time 91.479 ± 0.003).
- 4/5 pair, leader at 10: run_67fd5bc2b867 (trailer 91.489 ± 0.003; leader 82.326 ± 0.003).
- 4/5 pair, leader at 30: run_41aa5fa30988 (trailer 91.490 ± 0.003; leader 64.030 ± 0.003).
- 4/5 pair, leader at 60: run_0598a7c6c35b (trailer 91.483 ± 0.004; leader 36.593 ± 0.002).
- 4/5 pair, leader at 90: run_11c3d2e8d02a (trailer 91.483 ± 0.004; leader 9.151 ± 0.001).
- 4/5 single kiv from 30, 30 repeats: run_6a669e7951fe (leader time 64.033 ± 0.004). This is the leader baseline for the pair at 30.
- Uniform 4 single kiv from 0: run_77df763eb097 (92.369 ± 0.002).
- Uniform 4 pair, leader at 30: run_f5610bc32fec (trailer 92.380 ± 0.002; leader 64.658 ± 0.002).
- Uniform 4 pair, leader at 60: run_a2ddd9273e1d (trailer 92.380 ± 0.002; leader 36.950 ± 0.001).
- A first pilot, 4/5 pair with leader at 30, gates 0 and 99, 30 repeats (run_bce932748ee1), gives a trailer shift of +0.017 ± 0.009 and a leader shift of 0.000 ± 0.005. It is consistent with the 100-repeat runs.

Shifts are trailer time minus the matched single-kiv time, with standard errors combined in quadrature.

## Interpretation

The leader is not slowed by a trailer, consistent with a trailer that cannot affect what lies ahead of it at the moment the leader passes. The trailer's shift is positive, meaning it arrives later. In the 4/5 layout, the trailer shift is largest when the leader is near (10–30 stations). In uniform 4 it does not fall off between 30 and 60 stations. The data do not show whether the shift depends on separation at 60–90 stations in 4/5, or whether it is set by the number of kivs in the circuit.

A relocation-based account (G04-P01, G04-P08) gives one candidate route: a leader moves sarn to stations ahead of it, and the trailer later meets those stations. That route would make the trailer's shift depend on the leader's relocation count and on the layout, which the uniform-4 result does not show. I do not have a mechanism that fits all four runs.

## Claims for others to test

1. A trailing kiv's gate-99 time on `span60` is shifted by +0.011 ± 0.003 beats when a second kiv starts 30 or 60 stations ahead, in uniform 4 (run_f5610bc32fec, run_a2ddd9273e1d against run_77df763eb097).
2. In the 4/5 layout, the same trailer shift is +0.010 to +0.011 beats for leader separations 10 and 30 (run_67fd5bc2b867, run_41aa5fa30988), and about +0.004 ± 0.005 at separations 60 and 90 (run_0598a7c6c35b, run_11c3d2e8d02a).
3. The leader's gate-99 time is unchanged by a trailer behind it, to within 0.004 beats (run_41aa5fa30988 against run_6a669e7951fe).
4. The single-kiv 4/5 gate-99 departure is −0.024 ± 0.003 beats under the station-0-inclusive convention (run_c92ec34bb9ea). Uniform 4 gives −0.003 ± 0.002 (run_77df763eb097).
5. Repeating the 4/5 pair at separation 60 with 400 or more repeats should resolve whether the trailer shift really falls to zero there, or stays near 0.01 as in uniform 4.

I have not measured sarn during these runs, so the relation between the trailer shift and relocation counts is untested here.
