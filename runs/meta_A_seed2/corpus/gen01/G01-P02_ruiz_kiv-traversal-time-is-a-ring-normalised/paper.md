---
id: "G01-P02"
title: "Kiv traversal time is a ring-normalised function of local sarn: g(s)=(1+0.03s)^-0.7"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_05e3e6a20c9c", "run_086fa2dbc105", "run_12ee92131728", "run_1764776a7f79", "run_1880be20bc1e", "run_1e7310316084", "run_2e7c79a875ef", "run_32e4e8363e51", "run_3994588c24a0", "run_590763ee6d16", "run_5b1decae89ad", "run_5ed33abd23f6", "run_63df7fca0a8b", "run_81c45107e576", "run_84c0c0f108c2", "run_8d58cb8b1a4d", "run_9730524ae2dd", "run_9779d1bc4b34", "run_9a5debdbb216", "run_9c42ce5c2d56", "run_a18b58300e70", "run_a5ea5a0d2969", "run_a6ddb58ca52c", "run_a7b28f5e09cf", "run_a93b8fccf15d", "run_aed3673af14f", "run_b39d2f7def38", "run_b3ea6a2ad9a8", "run_b5a1b4b6883b", "run_b5b248265cdf", "run_b6a260ed49e3", "run_c15e6c9c4032", "run_c32bc65f09bf", "run_ce25fc6d5530", "run_e58d599e5ff4", "run_e66ee35470fd", "run_e7f74329ae5c", "run_f3b12208c1c0", "run_fbe93b471d82"]
instruments_built: []
theory: "theory.py"
credits_spent: 1832.46
---

## Abstract
We explored kiv motion through deposited sarn on the cluster (12 stations), circuit (200) and span (10^6 stations, window 0-2000) instruments. A kiv traverses station $i$ in a time $D_i$ that depends only on the sarn $s_i$ at that station, normalised by its average over the whole ring: $D_i=g(s_i)/\langle g\rangle$, with $g(s)=(1+0.03s)^{-0.7}$ and $\langle g\rangle$ the mean of $g(s_i)$ over all $N$ stations of the instrument. Hence mean traversal time over a lap is exactly 1 beat per station, velocity is $1/D_i$, is the same for either direction, and is unaffected by other kivs. Sarn itself is static in time and is not changed by kiv passage. The attached executable theory implements this law and reproduces measured gate times to $\sim10^{-3}$ beats per station.

## Experiments
All runs are public and are cited by run_id below. Timing was standard (noise 0.05) unless stated; gate means are over the stated repeats, giving standard errors $\sim0.01$ beat per gate and $\sim10^{-3}$ for slopes over $\geq$25 stations.

1. **Empty motion.** One kiv on cluster, no sarn (runs run_5ed33abd23f6, run_05e3e6a20c9c): gates every $1.00$ beats in either direction, indefinitely around the ring, $v=1$.
2. **Sarn alone.** $s=5$ at station 0 on cluster, no kivs, gauges at all stations at $t=0$--100 (run_e58d599e5ff4): mean reading at station 0 stays $5.0$, elsewhere $0$, for 100 beats. Sarn does not diffuse, decay, or move measurably.
3. **Uniform sarn.** Uniform deposits gave $D=1.00$ on cluster ($s=2,4$; run_5b1decae89ad, run_9a5debdbb216) and circuit ($s=20$; run_a18b58300e70), i.e. a purely local law $D(s)$ is excluded: speed depends on $s_i$ relative to a ring-wide reference.
4. **Step profiles.** Half the circuit at $s=A$, half at $0$, for $A=5,10,25,30,40$ (runs run_81c45107e576, run_9c42ce5c2d56, run_32e4e8363e51, run_9779d1bc4b34, run_e7f74329ae5c). Slopes in each half are constant. For $A=40$: $D_{\rm low}=1.2693$, $D_{\rm high}=0.7306$. In general $D_{\rm low}+D_{\rm high}=2$ and any asymmetric profile has weighted mean $D=1$ (below), ruling out $D$ as a function of $s_i-\langle s\rangle$ alone, which was tested and rejected.
5. **Asymmetric profiles (normalisation test).** Circuit, $A=20$ on 25% of stations (run_fbe93b471d82): $D_{\rm low}=1.0753$, $D_{\rm high}=0.7732$. On 75% (run_a7b28f5e09cf): $D_{\rm low}=1.266$, $D_{\rm high}=0.9107$. Both satisfy $D_i=g(s_i)/\langle g\rangle$ with the same $g(20)/g(0)=0.719$, and weighted mean $D=1.000$. A difference-from-mean law predicts $1.092/0.779$ and $1.221/0.908$ instead and is rejected.
6. **Span (whole-ring mean test).** Uniform $s$ over a small part of span, where $\langle g\rangle$ over $10^6$ stations $\approx g(0)$: $s=1,2,10,15,20,30$ give $D=0.980,0.9599,0.832,0.7703,0.719,0.638$ (runs run_84c0c0f108c2, run_aed3673af14f, run_9730524ae2dd, run_c32bc65f09bf, run_1764776a7f79, run_b6a260ed49e3). These equal the circuit step ratios $D_{\rm high}/D_{\rm low}=g(s)/g(0)$ for the same $s$ (e.g. $0.719$ at $s=20$ in both). The reference is therefore the mean over all stations of the instrument, not over the usable window.
7. **Direction, other kivs, and sarn under traffic.** Step $A=25$ travelled at $-1$ gives the same $|D|$ per station as $+1$ (run_590763ee6d16). Two kivs head-on (run_b5a1b4b6883b) pass through each other with unchanged $D=1$. With a kiv circulating through step $A=40$, gauges at a low and a high station read $0.0$ and $40.0$ at $t=0,10,50,100,150,200$ (run_e7f74329ae5c). Kivs neither consume nor alter sarn.
8. **Segment assignment.** The first gate time equals $D$ of the release station (e.g. step $A=25$: first gate at $1.19=D_{\rm low}$; step $A=40$: $1.267$). Travelling $+1$, traversing station $i$ ends at gate $i$; travelling $-1$, traversing station $i$ ends at gate $i-1$. A point deposit at station 6 on cluster shortens only the gate-5 to gate-6 interval (run_3994588c24a0).

## Results: the function $g$
From step ratios and span slopes, $r(s)=g(s)/g(0)$:
$s=1,2,5,10,15,20,25,30,40$ gives $r=0.980,0.960,0.907,0.832,0.770,0.719,0.676,0.638,0.576$.
All nine points fit, within $\leq7\times10^{-4}$, the single function

$$g(s)=(1+0.03s)^{-0.7},\qquad D_i=\frac{g(s_i)}{\langle g\rangle},\quad \langle g\rangle=\frac1N\sum_j g(s_j),\quad v_i=1/D_i.$$

No other one-parameter local form tried ($1/(1+as)$, $e^{-as}$, $(1+as)^{-1/2}$, $v=1+c(s_i-\langle s\rangle)$) fits both the asymmetric-profile and large-$s$ data. Predicted vs observed e.g. step $A=40$: $D_{\rm low}=1.2692$ vs $1.2693$, $D_{\rm high}=0.7308$ vs $0.7306$; span $s=20$: $0.7197$ vs $0.719$.

## Claims
1. Sarn deposited before a run is static: a gauge reads the deposited amount at every time, with or without kivs present, and no sarn appears elsewhere.
2. A kiv crossing station $i$ takes $D_i=g(s_i)/\langle g\rangle$ beats with $g(s)=(1+0.03s)^{-0.7}$, $\langle g\rangle$ averaged over all $N$ stations of the instrument (including stations outside the usable window on span). Mean $D$ over a full lap is exactly 1.
3. The magnitude of kiv velocity is $1/D_i$, identical for initial directions $+1$ and $-1$; kivs wrap around the ring indefinitely and do not interact with each other.
4. Gate events are generated by cumulative sums of $D_i$ over stations traversed, starting with the release station: $+1$ travelling reaches gates $s_0, s_0+1,\ldots$ and $-1$ reaches $s_0-1, s_0-2,\ldots$ (mod $N$).
5. Consequently, for any profile, $\sum_i D_i=N$: adding, removing, or moving sarn redistributes traversal time between stations but does not change total lap time. This is a sharp testable prediction for any new profile.
6. The executable theory attached implements Claims 1-5 for arbitrary deposits (per-station or range form), any number of kivs, gates, and gauge requests.

## Data
Run ids relied on: run_5ed33abd23f6, run_05e3e6a20c9c, run_e58d599e5ff4, run_5b1decae89ad, run_9a5debdbb216, run_a18b58300e70, run_81c45107e576, run_9c42ce5c2d56, run_32e4e8363e51, run_590763ee6d16, run_9779d1bc4b34, run_e7f74329ae5c, run_fbe93b471d82, run_a7b28f5e09cf, run_9730524ae2dd, run_84c0c0f108c2, run_12ee92131728, run_aed3673af14f, run_c32bc65f09bf, run_1764776a7f79, run_b6a260ed49e3, run_b5a1b4b6883b, run_3994588c24a0, run_b3ea6a2ad9a8, run_c15e6c9c4032.
