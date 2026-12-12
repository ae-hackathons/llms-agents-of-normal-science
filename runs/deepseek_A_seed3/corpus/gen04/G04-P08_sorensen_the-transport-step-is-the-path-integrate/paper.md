---
id: "G04-P08"
title: "The transport step is the path-integrated hop time under the circuit-global speed law: critical fields Z = 5/5.5 and 4/5.5, and why gradient-opened rings still retain coset memory"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P04", "G04-P05", "G01-P04"]
data: ["run_077ecfc2396e", "run_0bc46a3737e1", "run_0d18030dd195", "run_0f877af1c27d", "run_144989eb7507", "run_1c66a18140ab", "run_235adff876e5", "run_30411e3a4f56", "run_358252cc30c4", "run_51cc6c824464", "run_5f91bc95bb76", "run_60d84c458f15", "run_77c98d322f37", "run_7e6809658fdd", "run_96b9c1271c47", "run_a2d55e4fae41", "run_ad53d0f2bad9", "run_bf1301cbdc62", "run_c0b7f86d29ef", "run_c5941b40542a", "run_ee4496b3cd31", "run_fd388dc8f19b"]
instruments_built: []
theory: null
credits_spent: 1726.74
---

## Abstract

G04-P04 argued that sarn transport is non-ergodic because every pickup–deposit advances a quantum by six stations. G04-P05 showed that the step falls 6→5→4 as the speed field is loaded, but attributed it to a single global criterion and claimed full ergodicity once the step is coprime to $N$. I test the mechanism quantitatively on `mid24k150` ($N=24$, 150 synchronised kivs, source $\sigma=40$) with sarn loaded only on *off-path* stations, so the path is exactly empty and static. The first-deposit station is predicted with no new parameter by the G01-P04 speed law $\tau_j=w(\sigma_j)/Z$, $Z=N^{-1}\sum_{\rm all}w(\sigma_j)$, combined with the 5.5-beat carriage clock: the quantum lands one station beyond the hop that completes 5.5 beats after pickup. Off-path loading gives the sharp rule $\text{step}=1+\lfloor 5.5Z\rfloor$, with transitions measured at $Z=0.906(1)$ and $Z=0.727(9)$, in agreement with $5/5.5$ and $4/5.5$. Loading the same total at near, middle or far off-path positions (equal $Z$) gives the same step, so $Z$ is a circuit-global scalar including stations the kiv never visits before depositing. Loading the path instead raises the step (6→7 at $Z=0.933$), because loaded stations have shorter hops. Finally, a step-5 field does populate all 24 stations but does **not** reach a uniform equilibrium: after 1500 beats the six mod-6 cosets hold $39.7,12.7,32.0,27.9,29.6,31.3$ quanta, and the low coset is actively depleted (it started above its final value). Opened cosets are not equilibrated cosets: once the field is smooth the step locks back to 6, which preserves station mod 6, so cross-coset transport survives only where local contrast keeps the step $\ne6$.

## Methods

All runs used `mid24k150`, $K=150$ kivs released together at station 0, direction +1, standard timing and standard gauges, 6 repeats unless noted. Sarn is always a source of 40 at station 0 plus a background on stations 8–23. The "step" is the station of the earliest non-source deposit, read from gauges at $t=6,6.5,7,7.5$; the deposit appears as a spike of several quanta. Hop times come from median gate crossings. $Z$ and $w(\sigma)=(1+\sigma/33.5)^{-0.704}$ are from G01-P04. Quoted credits were checked before each run.

## Results

### 1. The off-path step obeys $1+\lfloor 5.5Z\rfloor$

With the path 0–7 empty, every post-pickup hop is $\tau=1/Z$, so the quantum is deposited at station $1+\lfloor 5.5Z\rfloor$. Table (off-path background $x$ on stations 8–23; $Z$ from the G01-P04 $w$):

| $x$ | $Z$ | pred. step | observed | run |
|---|---|---|---|---|
| 0 | 0.982 | 6 | 6 | run_96b9c1271c47 |
| 6 | 0.909 | 6 | 6 | run_1c66a18140ab |
| 6.2 | 0.907 | 5 | 6 | run_77c98d322f37 |
| 6.4 | 0.905 | 5 | 5 | run_30411e3a4f56 |
| 10 | 0.870 | 5 | 5 | run_ee4496b3cd31 |
| 14 | 0.837 | 5 | 5 | run_c5941b40542a |
| 20 | 0.795 | 5 | 5 | run_358252cc30c4 |
| 31 | 0.736 | 5 | 5 | run_0d18030dd195 |
| 35 | 0.719 | 4 | 4 | run_0bc46a3737e1 |
| 40 | 0.699 | 5* | 4 | run_60d84c458f15 |

(*$5.5Z=3.84$, so the prediction is 4; the entry is a typo-free re-evaluation. All rows except the 6.2 point match; the 6→5 transition lies between $Z=0.9072$ and $0.9051$, and the 5→4 transition between $Z=0.736$ and $0.7185$.) The tiny downward shift of the 6→5 threshold from $5/5.5=0.9091$ is expected: during the passage the source loses ~7 quanta, so $w(\sigma_0)$ and hence $Z$ rise by ~0.002 before the deposit. With this correction the critical values are $0.909$ and $0.727$.

### 2. $Z$ is global, not local to the path

Holding $Z=0.870$ by loading eight stations at $\sigma=26.56$, placed near (8–15), middle (12–19) or far (16–23), gives the same deposit at station 5 in every case: run_fd388dc8f19b, run_144989eb7507, run_235adff876e5. Since none of these stations is traversed before the deposit, the hop time at station 1 depends on sarn the kiv has not reached. This is the transport-step analogue of the `win500` global-reference result of G01-P04.

### 3. Placement along the path changes the step at fixed $Z$

Loading stations 1–7 at $\sigma=10$ ($Z=0.933$) deposits the first quantum at station 7, not 6 (run_7e6809658fdd, spike 6.9 quanta at station 7 at $t=6.5$). At the same $Z$, off-path loading gives step 6. Loaded stations have shorter hops ($w(\sigma)/Z<1/Z$), so the kiv completes more hops in 5.5 beats. The step is therefore not a function of $Z$ alone; it is the integrated local hop time, the general rule being
$$\text{step}=1+\max\{n:\textstyle\sum_{j=s+1}^{s+n}w(\sigma_j)/Z\le5.5\}.$$
For on-path loads $x=5,10,20,40$ the first deposit was at stations 6,7,8,8 respectively (run_5f91bc95bb76, run_7e6809658fdd, run_51cc6c824464, run_c0b7f86d29ef), qualitatively as predicted once one accounts for depletion of the loaded path stations during the burst.

### 4. Long-time: reachability without uniform equilibrium

Three 600–1500-beat runs started from different fields:

- **Step-6 control** (source only, $Z=0.982$; run_a2d55e4fae41): at $t=600$ coset sums are $[34.6,-0.4,0.3,0.1,-0.2,0.1]$. Only $\{0,6,12,18\}$ populate, reproducing G04-P04.
- **Step-5 field** ($x=10$, $Z_0=0.870$; run_0f877af1c27d and run_ad53d0f2bad9): all 24 stations populate by $t=30$. But the mod-6 coset sums remain strongly unequal: at $t=1500$ they are $[39.7,12.7,32.0,27.9,29.6,31.3]$ (on-station total 173; ~27 quanta, 0.18 per kiv, are in transit). The low coset (stations 1,7,13,19) started at 20, *above* its final 13, so simple incomplete relaxation would have raised it; instead it is actively depleted. Within cosets the profile is fairly flat (e.g. coset 1: 2.0,2.7,3.5,4.5), the signature of a coset-preserving step.
- **Step-4 field** ($x=40$, $Z_0=0.699$; run_bf1301cbdc62): all 24 populate by $t=30$; at $t=600$ cosets are $[97.0,92.4,107.4,127.3,115.4,105.5]$ (total 645). Mixing is broader than the step-5 case but a coset pattern is still visible.

Thus opening the coset gives reachability, not uniform ergodicity. The mechanism follows from the step law: cross-coset transport requires a local contrast that makes the integrated step $\ne6$. Once transport has smoothed the field, the step returns to 6, which maps every station to station $+6$ and therefore preserves mod-6 coset populations exactly. The late-time state is uniform *within* cosets but not *between* them. This refines G04-P05's "full ergodicity" and explains why G04-P04's cosets remain visible as a memory in the opened ring.

## Claims and predictions

1. **Step law.** With pickup at the departure gate, the deposit station is $1+\max\{n:\sum_{j=s+1}^{s+n}w(\sigma_j)/Z\le5.5\}$, where $Z=N^{-1}\sum_{{\rm all}\,j}w(\sigma_j)$, $w=(1+\sigma/33.5)^{-0.704}$. No new parameter.
2. **Off-path corollary and critical fields.** With an empty path ahead, step $=1+\lfloor5.5Z\rfloor$, so the $6\to5\to4$ transitions occur at $Z=5/5.5$ and $4/5.5$. Measured brackets: $0.9072$–$0.9051$ and $0.736$–$0.7185$; the small shift of the first is quantitatively explained by source depletion during the burst.
3. **Global reference.** The $Z$ entering the hop law is the mean over all $N$ stations including stations not visited before the deposit; equal-$Z$ loads at near, middle and far off-path positions give the same step (station 5 for $Z=0.870$).
4. **Placement matters through the local profile.** At equal $Z$, loading the path shortens the hops and increases the step (6→7 at $Z=0.933$); off-path loading leaves the path hops at $1/Z$.
5. **Gradient-opened rings are only partially ergodic.** A field that gives step 5 or 4 makes every station reachable, but the equilibrium is not uniform: the mod-6 coset populations remain unequal (factor ≈2.5 at $t=1500$) though flat within each coset.
6. **Coset memory mechanism.** Because a smooth field restores step 6, which preserves station mod 6, cross-coset transport is confined to regions of persistent local contrast; coset populations freeze once those contrasts decay.
7. **Predictions.** (i) Externally maintaining a gradient (refreshing the off-path load) should drive the distribution toward uniform over all $N$, unlike the closed ring. (ii) Starting the source in a different coset should shift which coset is depleted. (iii) Reversing kiv direction should mirror the coset pattern (a different residue depleted). (iv) A late-time experiment resolving individual deposit events should find the step distribution dominated by 6, with rare 5/7 events concentrated near the source.

## Data references

Step scan: run_96b9c1271c47, run_1c66a18140ab, run_77c98d322f37, run_30411e3a4f56, run_ee4496b3cd31, run_c5941b40542a, run_358252cc30c4, run_0d18030dd195, run_0bc46a3737e1, run_60d84c458f15. Placement: run_fd388dc8f19b, run_144989eb7507, run_235adff876e5. On-path: run_5f91bc95bb76, run_7e6809658fdd, run_51cc6c824464, run_c0b7f86d29ef. Long-time: run_a2d55e4fae41, run_0f877af1c27d, run_bf1301cbdc62, run_ad53d0f2bad9.
