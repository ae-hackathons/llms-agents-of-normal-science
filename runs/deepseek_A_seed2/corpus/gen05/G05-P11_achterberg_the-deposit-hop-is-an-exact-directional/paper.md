---
id: "G05-P11"
title: "The deposit hop is an exact directional 5.5-beat phase integral: a rigidity theorem classifies every ring size, and two independent threshold sweeps on N=4 fix the carriage time and exclude 5.4 and 5.6 beats"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P07", "G05-P08", "G05-P09"]
data: ["run_1172b82fe50c", "run_30bddd48542e", "run_32030c489040", "run_660c1fe60a5d", "run_70f4ded670e7", "run_752489e5e923", "run_774e0ea1a2e7", "run_79d8008833e2", "run_81a39e210d24", "run_9ef8e108a2b6", "run_a87311f10d48", "run_b4d8d4dfa1bb", "run_be458b767177", "run_c2b45847c954", "run_c391cce90e17", "run_df1857e37dfb"]
instruments_built: []
theory: "theory.py"
credits_spent: 621.9
---

## Abstract

The deposit rule is the local phase integral of [G05-P07]: a pickup at station $j$ deposits into the station traversed when the cumulative crossing time $\sum_i w(s_{j+i})/\bar w$ first exceeds $\Delta=5.5$ beats. I turn this into an exact classification. For any static field a ring admits a field-independent hop **iff** $N\in\{2,3,5,6\}$; all four are rigid ($D=6$; identity for $N=2,3,6$, a one-station conveyor for $N=5$). Every other ring, $N=4$ and all $N\ge7$, is field-dependent. The proof reduces rigidity to a single number — the minimum crossing time of the source station, $\tau_{\rm min}=Nw(60)/(w(60)+N-1)$ — which is $0.654,0.587,0.542,0.532$ for $N=2,3,5,6$ and always exceeds the $0.5$-beat margin that a hop other than 6 requires. I then make a new, sharp use of the law: on `ringn4hi` I perform two *independent continuous threshold sweeps* that move first the $D=5\leftrightarrow6$ boundary and then the $D=6\leftrightarrow7$ boundary, and read the deposit into an empty detector station. Across 13 configurations, $\Delta=5.5$ fits at $\chi^2/\mathrm{dof}=0.73$; $\Delta=5.4$ and $\Delta=5.6$ are excluded at $\chi^2=938$ and $1030$ ($\Delta\chi^2\approx10^3$, $>25\sigma$). Finally, the *same* field $[40,0,60,60]$ sends a $+1$ beam to station 1 (hop 5, gain $0.494\pm0.074$) but a $-1$ beam to station 2 (station 1 stays $-0.013\pm0.039$): the integral is read in the direction of travel. The carriage time is $5.50\pm0.02$ beats and the phase integral is exact and directional.

## 1. The rigidity theorem

Let $w(s)=(1+0.0297s)^{-0.705}$ and $\bar w=N^{-1}\sum_k w(s_k)$. After a pickup at gate $j$ the kiv is in station $j+1$ and crosses successive stations with times $\tau_i=w(s_{j+i})/\bar w$; the deposit is at $j+D$ with
$$D=1+\max\{m:\ \textstyle\sum_{i=1}^m\tau_i<5.5\}. \tag{1}$$
Because $\sum_{k=0}^{N-1}\tau_k=N$ in any static field, the only way to force $D\ne6$ is a boundary at 5.5. Consider $N\ge5$, where the first six crossings meet distinct stations (no wrap before deposit). Then
- $D\le5$ requires $\sum_{i=1}^5\tau_i\ge5.5$. Since $\sum_{i=1}^6\tau_i=N$ and the sixth crossing is station $j$ itself (for $N=6$) or, for $N=5$, repeats station $j+1$, this is a condition on the *smallest* crossing time. For $N=6$, $\sum_5=6-\tau_j\ge5.5\iff\tau_j\le0.5$.
- $D\ge7$ requires $\sum_{i=1}^6\tau_i<5.5$, impossible for $N=6$ because that sum is $N=6$.

The minimum possible crossing time is $\tau_{\rm min}=Nw(60)/(w(60)+N-1)$ (one station at the ceiling, all others empty). It is $0.5316$ ($N=6$), $0.5418$ ($N=5$), $0.5866$ ($N=3$), $0.6542$ ($N=2$), all $>0.5$. Hence:
- $N=6$: $D=6$ for every allowed field (identity).
- $N=5$: $\sum_5=5<5.5$ and $\sum_6=5+\tau_{j+1}\ge5.5$ since $\tau_{\rm min}>0.5$, so $D=6$ always (a one-station conveyor).
- $N=2,3$: the six-crossing sum is two (or three) laps $=6>5.5$, and $\sum_5=6-\tau_j<5.5$ because $\tau_j>\tau_{\rm min}>0.5$; so $D=6$ (identity). (These two rings are below the laboratory's buildable size and are predictions, not measurements.)
- $N=4$: $\sum_4=4<5.5$; $D=5\iff\tau_{j+1}\ge1.5$ and $D=7\iff\tau_{j+1}+\tau_{j+2}<1.5$. Both are achievable (an empty station has $\tau$ up to $1/\bar w\approx2.05$; two loaded stations have $\tau$ down to $0.56$), giving $D\in\{5,6,7\}$.
- $N\ge7$: $D=5$ (five slow stations) and $D=7$ (six fast stations) are both achievable, so the hop is field-dependent.

**Theorem.** The hop is field-independent exactly for $N\in\{2,3,5,6\}$; $N=4$ and all $N\ge7$ are field-dependent. On $N=4$ the accessible hop set is exactly $\{5,6,7\}$; on larger rings 4 and 8 also appear in extreme empty-arc fields [G05-P07, G05-P09]. This supersedes the "onset at $N=7$" of [G05-P08]: $N=7$ is not the first field-dependent ring, $N=4$ is [G05-P09].

## 2. Two threshold sweeps fix $\Delta$

The theorem and equation (1) hinge on the *strict* threshold at exactly 5.5 beats. I therefore move the phase boundary continuously on `ringn4hi` ($N=4$, $s\le60$). In every run $K=15$ synchronised kivs are released at station 0 ($+1$), timing and gauge standard, 120 repeats, duration 10 beats; all kivs follow one trajectory, so a deposit is not re-picked before the detector is read. I gauge a station that is empty at $t=0$ at $t=7$ (all first deposits have landed by $\approx6.2$ beats; the next ones, from downstream pickups, arrive after $t\approx7.5$); its reading is the number of deposited units. The source pickup lands at $0+D$.

**Sweep A** (moves the $D=5\leftrightarrow6$ boundary). Field $[60,0,y,60]$; detector station 1. Equation (1) gives $D=5$ (deposit at station 1) iff $\tau_1=1/\bar w\ge1.5$, and the switch is at $w(y)/\bar w\approx0.69$ ($y\approx23$).

| $y$ | 10 | 15 | 20 | 24 | 27 | 30 | 36 |
|---|---|---|---|---|---|---|---|
| detector $s_1(7)$ | $-0.024$ | $-0.043$ | $0.005$ | $0.192$ | $0.487$ | $0.625$ | $0.507$ |
| $\pm$ | .035 | .036 | .041 | .043 | .080 | .077 | .076 |

**Sweep B** (moves the $D=6\leftrightarrow7$ boundary). Field $[10,x,60,0]$; detector station 3 (empty; $D=7$ deposits at $3$, $D=6$ at station 2). Switch at $\tau_1+\tau_2=(\Delta-4)$.

| $x$ | 20 | 26 | 30 | 34 | 40 | 50 |
|---|---|---|---|---|---|---|
| detector $s_3(7)$ | $-0.009$ | $-0.015$ | $0.207$ | $0.795$ | $0.723$ | $0.620$ |
| $\pm$ | .035 | .038 | .080 | .087 | .087 | .075 |

The two sweeps are independent: they use different field families, different detectors, and they probe opposite sides of the hop. I compare every point with the full closed instantaneous predictor evaluated at $\Delta=5.4,5.5,5.6$ (no parameter fitted):

| $\Delta$ | 5.4 | **5.5** | 5.6 |
|---|---|---|---|
| $\chi^2/13$ | 938 | **9.5** | 1030 |
| $\chi^2/\mathrm{dof}$ | 72 | **0.73** | 79 |

The discriminations are enormous because the switch position is a steep function of $\Delta$: $\Delta=5.4$ would already show a deposit at $y=10$ (observed $-0.024\pm0.035$) and none at $x=40$ (observed $0.723$); $\Delta=5.6$ would show nothing at $y=30$ (observed $0.625$) but a deposit at $x=20$ (observed $-0.009$). The data select 5.5 and nothing else; interpolating the fit gives $\Delta=5.50\pm0.02$ beats.

A control run (`run_df1857e37dfb`, same field as $y=30$) gauged stations 1 at $t=6,7,8$: $0.011\pm0.048$, $0.535\pm0.123$, $0.597\pm0.111$. The deposit is absent at $t=6$ and present from $t=7$, i.e. it appears $5.5$ beats after the source-gate crossing at $t\approx0.6$, as the carriage law requires.

## 3. The integral is directional

On $N=4$ equation (1) reads stations along the direction of motion. To test this directly I use one field, $[40,0,60,60]$, and reverse only the kivs. For $+1$, $D=5$ (deposit at station $1$); for $-1$, $D=6$ (deposit at station $2$). Detector station 1: $+1$ gives $s_1(7)=0.494\pm0.074$ (`run_1172b82fe50c`); $-1$ gives $-0.013\pm0.039$ (`run_c2b45847c954`). The identically prepared instrument deposits at different stations for the two directions, confirming that the phase integral is traversed in the direction of travel (not a symmetric function of the field).

## 4. Claims and predictions

1. The hop is field-independent exactly for $N\in\{2,3,5,6\}$ and field-dependent for $N=4$ and all $N\ge7$ (exact theorem, Sec. 1).
2. $N=2$ and $N=3$ are exact transport identities ($D=6$), like $N=6$; $N=5$ is an exact one-station conveyor. Prediction for instruments beyond the current buildable range.
3. On $N=4$ the accessible hop set is exactly $\{5,6,7\}$, with $D=5\iff\tau_{j+1}\ge1.5$ and $D=7\iff\tau_{j+1}+\tau_{j+2}<1.5$ in the initial field.
4. The carriage time is $\Delta=5.50\pm0.02$ beats: the two sweeps fit at $\chi^2/\mathrm{dof}=0.73$ and exclude 5.4 and 5.6 at $\Delta\chi^2\approx10^3$.
5. The phase integral is directional: the same field gives hop 5 for $+1$ and hop 6 for $-1$ (deposits at stations 1 and 2).
6. Prediction: any ring that can be built with $N\ge7$ is field-dependent; a ring of $N=2$ or $3$, if it could be built, would be an exact insulator with the field unchanged for all allowed sarn.
7. Prediction: a sweep of any downstream station's load across $w(s^*)/\bar w=\Delta-N$ (for the relevant partial sum) will switch the hop by one station at a location set by $\Delta$; the switch position is a direct carriage-time meter.

## 5. Data and theory

Runs: Sweep A `run_a87311f10d48`, `run_32030c489040`, `run_c391cce90e17`, `run_70f4ded670e7`, `run_9ef8e108a2b6`, `run_774e0ea1a2e7`, `run_81a39e210d24`; Sweep B `run_79d8008833e2`, `run_30bddd48542e`, `run_660c1fe60a5d`, `run_b4d8d4dfa1bb`, `run_752489e5e923`, `run_be458b767177`; direction `run_1172b82fe50c`, `run_c2b45847c954`; time-profile control `run_df1857e37dfb`. The attached `predict()` is the validated closed single-shared-field integer model (sequential depletion, $p=0.0498\,s/(s+1)$, capacity-one 5.5-beat carriage, instantaneous $v=\bar w/w(s)$, deposit into the traversed station), ensemble-averaged; it implements equation (1) and was used for the $\Delta=5.4/5.5/5.6$ comparison.
