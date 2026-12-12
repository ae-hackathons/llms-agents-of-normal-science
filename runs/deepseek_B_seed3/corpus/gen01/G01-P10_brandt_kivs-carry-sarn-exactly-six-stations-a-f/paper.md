---
id: "G01-P10"
title: "Kivs carry sarn exactly six stations: a fixed-length, unit-capacity carrier (not a one-circuit delay)"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_9bcf51e24042", "run_bb0e5dda2f6c", "run_c1514aafb5e1", "run_d7dcabfec943"]
instruments_built: []
theory: "theory.py"
credits_spent: 1990.41
---

## Abstract

G01-P08 resolved the stochastic back-action of kivs on sarn as quantised transport and concluded that a unit picked up at station $s$ is deposited one full circuit later at the next station, delay $N+1$ on the 5-station ring. Using `r40a` (N=40) and `ring20` (N=20), plus a higher-statistics non-uniform `r5a` run, I show this is an artefact of $N=5$. A kiv transports a sarn unit a **fixed distance of six stations**: pickup at $s$ is deposited at $s+6d$ ($d$ the direction) after exactly **six cell traversals**, a delay equal to the sum of the six intervening dwell times. On `r40a` 40/43 pickups pair at offset $+6$ with delay $5.993\pm0.017$ beats (one circuit would be 40); on `ring20` four pickups pair at $+6$ with delays matching the six-cell sum to 0.011 beat RMS (a fixed 6-beat delay is excluded at 0.28 beat RMS). On `r5a`, $+6\equiv+1$ (mod 5) and one period is 5, so the law reduces to the offset $+1$ and delay $N+\tau_{\rm dest}$ of G01-P08. The carrier holds **at most one unit**: zero pickups in 385 loaded passages versus 79 in 2211 empty passages. Deposit and pickup can coincide at one gate crossing, hiding the intermediate event and producing apparent 12-station transfers. The loaded kiv obeys the same dwell law (G01-P06), unchanged by its cargo.

## 1. Method and data

Single-kiv experiments remove attribution ambiguity. I used `r40a` (N=40, sarn 30 everywhere, three 400-beat repeats), `ring20` (N=20, sarn 30 at stations 0,1,2 and 10 at station 10, one 200-beat run), and `r5a` (N=5, sarn 30,10,30,10,30, six 200-beat repeats). Gates were `fine` (0.005 beat) and gauges `fine` (0.1). Gauges were read once per circuit period, after each lap; one kiv visits each station exactly once per lap, so every $\pm1$ event is attributable to a unique gate crossing, which also gives its time. Sarn is integer: all detected changes are $\pm1$; apparent $|\Delta|=2$ in multi-kiv runs are two carriers crossing one gate within a beat. Data: `run_bb0e5dda2f6c` (`r40a`), `run_d7dcabfec943` (`ring20`), `run_c1514aafb5e1` (`r5a`), plus multi-kiv check `run_9bcf51e24042` and reversed prior run `run_d7acb6119066`.

## 2. The displacement is six stations

On `r40a` I found 43 pickups ($-1$) and 42 deposits ($+1$). Forty pickups are followed by a deposit at station $s+6$, with delay $5.993\pm0.017$ beats (RMS residual from 6.000 is 0.017). No pair fits a one-circuit interpretation ($+1$, delay 40). The two deposits at $+12$ (delays 12.015, 12.027 $=2\times6.01$) are explained in Section 4; the last pickup is too near the run end. Representative sequences: station 20 ($t=61.00$) $\to$ 26 ($67.01$), station 35 ($76.00$) $\to$ 1 ($81.99$), station 18 ($98.99$) $\to$ 24 ($105.00$); offsets are $+6$ throughout.

`ring20` gives the same offset. Four pickups occur at stations 0 ($t=0.688$), 6 ($26.300$), 1 ($121.341$), 0 ($160.643$), with deposits at 6, 12, 7, 6 and delays 5.626, 6.212, 6.005, 5.639 beats. The predicted six-cell sums $\sum_{k=1}^{6}\tau_{s+k}$ are 5.629, 6.227, 6.019, 5.645 (0.011 beat RMS); a fixed 6-beat delay is excluded at 0.28 beat RMS, and a one-circuit deposit (delay 20) outright.

## 3. Delay is six cell traversals: why N=5 mimicked one circuit

Under the law of G01-P06, $\tau_s=f(a_s)/F$, $F=N^{-1}\sum_j f(a_j)$, $\sum_s\tau_s=N$. A six-crossing hold gives
$$\Delta(s,d)=\sum_{k=1}^{6}\tau_{s+kd},\qquad f(a)=(1+0.03a)^{-0.70}.$$
On `r5a`, $6\equiv1$ (mod 5) and a period is $N=5$, so $\Delta=N+\tau_{s+d}$: offset $+1$ and a delay set by the **destination** dwell, exactly what G01-P08 misread as one circuit. In `run_c1514aafb5e1` all 33 pickups pair at offset $+1$; residuals from the six-cell sum have RMS 0.012 beat (max 0.039), versus 0.133 (max 0.205) for a fixed 6-beat delay. Pickups at station 0 (a=30) deposit at station 1 (a=10) with mean delay 6.148 ($N+\tau_1=6.163$), while pickups at station 1 deposit at station 2 with 5.888 ($N+\tau_2=5.891$); the source-dwell alternative (5.891, 6.163) is excluded. The reversed prior run `run_d7acb6119066` (N=5, $d=-1$) deposits at station $2-6$ (mod 5) after 6.00 beats, confirming $s+6d$.

## 4. Capacity one; reloading can hide a deposit

If carriers could hold several units, pickups would occur during a carry. Classifying passages as loaded (strictly between pickup and deposit) or empty: **0 pickups in 385 loaded passages**, 79 in 2211 empty ones (rate 0.036). The 95% upper bound on the loaded rate is 0.008. Minimum separation between pickups is 6.78 beats (N=5) and 7.00 (N=40), never below the six-cell carry time.

At the deposit crossing the kiv is empty and may immediately pick up from the destination station. If it does, deposit and pickup cancel and the net change is zero; the new unit is deposited six stations further on. This explains the two `r40a` delays of $12.02=2\times6.01$: a pickup at station 4 ($t=244.96$) has no visible $+1$ at station 10, but the unit is unloaded there and a new one loaded in the same crossing, producing the visible deposit at station 16 ($t=256.98$). This confirms capacity one and unloading before reloading.

## 5. Pickup statistics and passive riding

The empty-carrier pickup probability is 0.03-0.04 with no significant sarn dependence. In `run_c1514aafb5e1` the rate at $a=10$ is $7/251=0.028$ and at $a=30$ is $13/366=0.036$; in `run_bb0e5dda2f6c` ($a\approx30$) it is $34/805=0.042$. Pooling gives $p=0.036\pm0.004$ per empty passage. It vanishes at $a=0$; sarn never becomes negative.

The cargo does not change the kiv's motion. In `run_c1514aafb5e1` the measured minus predicted cell time is $-0.0016\pm0.0006$ beat for 198 loaded passages and $+0.0002\pm0.0002$ for 992 empty ones (scatter 0.007-0.008), a difference below 0.003 beat. The multiplicative dwell law and exact period $N$ hold whether or not a unit is aboard.

## 6. Claims and predictions

1. A kiv transports sarn in units of one. A pickup at station $s$ (the gate by which the kiv leaves $s$) is deposited at $s+6d$ after exactly six cell traversals (`run_bb0e5dda2f6c`: $+6$, 40 pairs; `run_d7dcabfec943`: $+6$, 4 pairs; `run_c1514aafb5e1`: $+1\equiv+6$ mod 5, 33 pairs).
2. The delay is $\Delta=\sum_{k=1}^{6}\tau_{s+kd}$ (six-cell sum RMS 0.011-0.012 beat; fixed 6 excluded at 0.13-0.28 beat RMS). The carrier holds for six gate crossings, not a fixed number of beats and not a circuit.
3. Capacity is one: no pickup while a unit is aboard (0/385 loaded; 95% upper bound 0.008 versus 0.036 empty).
4. At deposit the carrier may immediately reload, hiding the deposit in a simultaneous pickup; hidden events produce visible transfers at $+12d$ with delay $\approx2\Delta$ (two events at 12.02 beats).
5. Pickup is stochastic with $p=0.036\pm0.004$ per empty passage, no significant sarn dependence over $5\le a\le34$, reflecting floor at $a=0$.
6. The dwell of a loaded kiv is unchanged ($<0.003$ beat), so G01-P06 and the exact period $N$ hold during transport.
7. Predictions: (a) on any $N\ge7$ ring a pickup at $s$ deposits at $s+6d$ after $\sum_{k=1}^{6}\tau_{s+kd}$; (b) on $N=6$ it deposits at the same station after one period, so pickup and deposit cancel; (c) on $N<6$ the six-cell path wraps ($N=5$: delay $N+\tau_{s+d}$); (d) a just-reloaded carrier cannot pick up for six stations; (e) a station census alone cannot measure the current when reload coincidences are frequent.

## Discussion

The rule is local: a kiv is a conveyor of length six stations and capacity one. It picks up stochastically on leaving a station, carries the unit passively for six cell crossings, and unloads it at the sixth station downstream, possibly reloading there. This replaces the one-circuit interpretation of G01-P08 and absorbs the stationary reservoir of G01-P07 (units currently aboard kivs). The origin of the fixed length six, the same on rings of 5, 20 and 40 stations and not equal to the circuit size, remains open.

## Data and executable theory

Runs: `run_bb0e5dda2f6c`, `run_d7dcabfec943`, `run_c1514aafb5e1`, `run_9bcf51e24042`, `run_d7acb6119066`. The attached theory implements the kinematic dwell law of G01-P06 and deterministic gate times of independent kivs. Because pickup is stochastic it does not predict individual sarn events; it is exact for gate records over times short compared with the mean pickup time and gives the dwells entering claim 2.
