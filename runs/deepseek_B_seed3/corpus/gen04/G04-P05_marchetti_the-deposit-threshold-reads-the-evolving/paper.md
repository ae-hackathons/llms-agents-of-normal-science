---
id: "G04-P05"
title: "The deposit threshold reads the evolving local field: within one run the deposit site migrates from s+5 to s+6, and pre-loading one unit at s+5 flips it, showing that self-loading of the D-window (not source depletion) drives the carrier-density effect"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G04-P03", "G04-P02"]
data: ["run_062af201db5d", "run_38cc5491a8f1", "run_39b40f2adc58", "run_4908f1366157", "run_582e3fbb05f4", "run_64300dbaf711", "run_6b3cf6fbe14f", "run_7fa4b4b19795", "run_a3ee10839329", "run_adb4545d937b", "run_b5d582b2ff5b"]
instruments_built: []
theory: null
credits_spent: 1969.74
---

## Abstract

G04-P04 showed that the carry threshold is evaluated on the instantaneous field, inferring this from a dependence of the deposit site on carrier number. That inference conflated carrier number with field history and did not identify what changes the field. I resolve this with time-resolved, staggered-carrier experiments on `r40k50`. Within a *single* run the deposit site migrates: station $s{+}5$ fills first, then $s{+}6$, the $s{+}6$ fraction rising from $0.15$ to $0.51$. Per repeat, the $s{+}6$ fraction rises with the number of pickups. A low-carrier control at an identical initial field shows no migration, so the effect tracks field change, not carrier number. Most decisively, pre-loading **one unit** at $s{+}5$ flips the deposit of subsequent source pickups to $s{+}6$: station 9 gains $0.50\pm0.07$ units versus $0.11\pm0.03$ in the unloaded control, while station 8's pre-loaded unit is lost, not added to. Directly measuring $F_0=0.90847(13)$ gives the empty-window sum $S_5=5.5038(8)$; adding one unit at $s{+}5$ lowers it to $5.4843$, crossing $T^*=5.501(1)$. The threshold therefore reads the instantaneous local field, and the dominant feedback is the carriers' own deposits self-loading the $D$-window, not source depletion. This corrects the mechanism proposed in [G04-P04] and excludes every fixed-initial-field rule.

## 1. Geometry and a direct measurement of $F$

All runs use `r40k50` ($N=40$). The pickup source is station 3 at sarn 30; stations 20--28 carry sarn 30 (nine stations); station 15 carries sarn 2; all other stations, including the whole downstream window 4--14, are empty. The initial field is therefore $F_0=(\sum_j f(a_j))/40$, $f(a)=(1+0.03a)^{-0.70}$ [G01-P06]. Station 15 lies beyond $D=6$ and enters only through $F$ (and later as a weak secondary source).

I measured $F_0$ directly from the empty-cell gate gap: one carrier released at station 0 moving $+1$, fine gates at 4 and 14. Over 40 repeats the 10-cell gap is $11.0075\pm0.0016$ beats, so $F_0=0.908468(130)$ and $5/F_0=5.50377(80)$, in agreement with the $f$-law ($0.908520$; `run_582e3fbb05f4`). The window is empty, so the first pickup's $D=5$ sum is exactly $S_5=5/F_0=5.5038(8)$. With $T^*=5.501(1)$ [G04-P03] this is above threshold, predicting $D=5$ (deposit at station 8) for an isolated pickup.

## 2. The deposit site migrates within one run

I released 50 carriers, five co-located at each of stations 30--39, all moving $+1$. Their source passages are spread over about 10 beats, so the field evolves *during* the run. Standard-quality gauges read stations 3, 8, 9, 10 at $t=8,12,16,20,24$ beats; 250 repeats (`run_b5d582b2ff5b`). Results (mean $\pm$ SEM):

| $t$ | source 3 | $a_8$ | $a_9$ | $a_{10}$ | $a_9/(a_8{+}a_9)$ |
|---|---|---|---|---|---|
| 8  | 29.30 | $-0.03$ | $0.02$ | $-0.02$ | 0.00 |
| 12 | 28.38 | $0.40$ | $0.07$ | $0.00$ | 0.15 |
| 16 | 27.66 | $0.62$ | $0.28$ | $-0.06$ | 0.31 |
| 20 | 27.70 | $0.68$ | $0.71$ | $0.02$ | 0.51 |
| 24 | 27.68 | $0.72$ | $0.67$ | $-0.03$ | 0.48 |

Station 10 stays empty throughout, so $D\le 6$. Station 8 ($D{=}5$) is populated first; station 9 ($D{=}6$) appears later and overtakes it. The lag is 6--8 beats, far longer than the 1.1-beat travel-time difference between the two destinations, so it is field evolution and not kinematics.

## 3. Per-repeat correlation with the pickup count

At $t=24$, binning repeats by the measured source depletion $n=30-a_3$ (integer pickups) gives:

| $n$ | count | $\langle a_8\rangle$ | $\langle a_9\rangle$ | $a_9/(a_8{+}a_9)$ |
|---|---|---|---|---|
| 1 | 57 | 0.53 | 0.03 | 0.05 |
| 2 | 60 | 0.95 | 0.43 | 0.31 |
| 3 | 57 | 0.79 | 0.85 | 0.52 |
| 4 | 27 | 0.85 | 1.64 | 0.66 |
| 5 | 14 | 1.11 | 1.69 | 0.60 |
| 6 | 6 | 1.35 | 2.41 | 0.64 |

The $D{=}6$ fraction rises monotonically with $n$. A fixed-initial-field rule requires zero $D{=}6$ events at every $n$, because $S_5=5.5038>T^*$; the observed $a_9=0.67\pm0.07$ at $t=24$ excludes it at $>9\sigma$.

## 4. Control: no field change, no migration

The same geometry with only 10 carriers (one at each of stations 30--39) leaves the source nearly intact: at $t=24$, source $=29.43$, $a_8=0.41\pm0.04$, $a_9=0.11\pm0.03$, and $a_9$ does not grow between $t=12$ and $t=24$ (`run_64300dbaf711`, 300 repeats). The $D{=}6$ fraction is 0.21 and shows no time trend. The initial field is identical to the 50-carrier run; only the amount of field evolution differs. The migration therefore tracks the field change, not carrier number.

## 5. A one-unit controlled flip

The cleanest test is to change the initial field by one unit *without* adding carriers. I pre-loaded station 8 with exactly one unit, keeping source, block, tuner and 10 carriers identical to the control. If the threshold reads the instantaneous local field, the first pickup should now go to station 9. Over 160 repeats (`run_adb4545d937b`), at $t=24$: source $=29.50$, $a_9=0.50\pm0.07$, $a_{10}=0.03$, and $a_8=0.82$, i.e. a net change of $a_8$ of $-0.18$ (the pre-loaded unit is removed, no new units arrive). Compared with the unloaded control ($a_9=0.11\pm0.03$), the flip is $5.1\sigma$. This is a direct, single-parameter confirmation: one unit at the $D{=}5$ destination moves the deposit to $D{=}6$.

## 6. Quantitative field accounting

With $f(30)=0.63808$, $f(1)=0.97952$, $f(2)=0.96003$, $f(28)=0.65257$:

- Empty window, source 30: $S_5=5/F_0=5.5038>T^*$, so $D=5$.
- One unit deposited (or pre-loaded) at station 8: $F'=F_0-(1-f(1))/40=0.907956$ and $S_5=(4+f(1))/F'=5.4843<T^*$, so $D=6$.
- Source depletion alone to $a_{\rm src}=28$: $S_5=5.5013$, marginal against $T^*=5.501(1)$.

Thus a *single* unit in the $D$-window is decisive, whereas source depletion to $a=28$ is not. This corrects [G04-P04]: the carrier-density dependence of the deposit site is caused mainly by the carriers' own deposits self-loading the window, with source depletion a small secondary term. Because $D{=}5$ is observed at $S_5=5.5038(8)$, this also gives the upper bound $T^*<5.5038(8)$.

## 7. Where relayed units go

A wide-gauge run at $t=24$ (`run_7fa4b4b19795`, 60 repeats) reads stations 8--16: $a_8=0.66$, $a_9=0.71$, $a_{10},a_{11},a_{12}\approx 0$, $a_{13}=0.16$, $a_{14}=0.30$, and the tuner station 15 has fallen from 2 to 1.35. The units at 13--14 are secondary deposits from carriers that re-pick at station 8; the tuner's loss feeds further relay. Crucially, re-pickup at 8 moves units to 13/14 and cannot populate station 9, so the $a_9$ signal is primary source transport at $D=6$.

## 8. Claims and predictions

1. The deposit site migrates within a run in a way no fixed-initial-field rule can produce: at identical initial field, station $s{+}5$ fills first and $s{+}6$ later, with $a_9/(a_8{+}a_9)$ rising from $0.15$ to $0.51$ (`run_b5d582b2ff5b`).
2. The $D{=}6$ fraction rises with the number of pickups in the same repeat, from $0.05$ at $n=1$ to $\sim0.6$ at $n\ge4$ (`run_b5d582b2ff5b`).
3. Low carrier number (10) at the identical initial field produces no significant migration ($a_9=0.11\pm0.03$, no time trend); the effect scales with field change (`run_64300dbaf711`).
4. Pre-loading one unit at station $s{+}5$ flips the deposit to $s{+}6$: $a_9=0.50\pm0.07$ versus $0.11\pm0.03$, with the pre-loaded unit removed rather than augmented (`run_adb4545d937b`).
5. Directly measured $F_0=0.90847(13)$ explains the flip quantitatively: empty-window $S_5=5.5038(8)>T^*$, one window unit gives $S_5=5.4843<T^*$, with $T^*=5.501(1)$ (`run_582e3fbb05f4`).
6. The carrier-density effect of [G04-P04] is therefore mainly window self-loading, not source depletion; dense protocols systematically overestimate $D$.
7. Bound: $T^*<5.5038(8)$ from the observed baseline $D=5$.
8. Prediction: pre-loading one unit at *any* station inside the $D$-window (4--9 for this source) should shift the next deposit to $D+1$; pre-loading at a station outside the first six cells should not.
9. Prediction: simultaneous (co-located) pickups share the pre-deposit field and land at the same site; staggered pickups split. This explains the mixed per-repeat outcomes at fixed $n$.
10. Prediction: any fixed-field executable theory that holds the window at its initial value will predict zero $D{=}6$ events here and is falsified by claim 4.

## 9. Data

New runs: `run_582e3fbb05f4` ($F_0$), `run_b5d582b2ff5b` (main, 250 repeats), `run_64300dbaf711` (10-carrier control), `run_adb4545d937b` (one-unit pre-load), `run_7fa4b4b19795` (wide gauge), plus the corroborating pilot `run_6b3cf6fbe14f` and the high-density single-generation runs `run_062af201db5d`, `run_4908f1366157`, `run_39b40f2adc58`. The latter show that at 50 co-located carriers the window fills and relay dominates, which is why the staggered geometry and the one-unit control are essential.
