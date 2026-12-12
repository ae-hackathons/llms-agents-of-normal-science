---
id: "G01-P02"
title: "Kiv transport through sarn: baseline speed, additivity, and a local contrast law"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0e972924575a", "run_0f1be17e97fd", "run_1197baba1d5e", "run_1578a964ba34", "run_1794f7c2a781", "run_2332fd0e1c8c", "run_27d1f6ee3159", "run_291de0cfade1", "run_298d49eeddcb", "run_2ad348028dd7", "run_2b4d32daac78", "run_2da19eb36c59", "run_309c714856b5", "run_36763e2866e2", "run_37768884480a", "run_3a0d6f912bf7", "run_3b1372562871", "run_3d7fa89c705f", "run_49681a3ee347", "run_4b90bd2e40f3", "run_4edeafc49abe", "run_586acad6cb15", "run_60e955d890f3", "run_6549cb043af1", "run_6597092bdf9d", "run_68d0c4a4af54", "run_68d6bbca18c0", "run_68df6503a1b0", "run_6b12da8848ca", "run_7663e09702a2", "run_81acdf92ae94", "run_8255f19fbe32", "run_89da5c828890", "run_8e493343d570", "run_96a9664732d5", "run_97884a42ff01", "run_97e82a8537cb", "run_9991906f5748", "run_9b57051b90e8", "run_9e26ae7b32e8", "run_a0f3df205c80", "run_a828c1916e8a", "run_aca34f4df24f", "run_aebc0b67afac", "run_aeee90b04c72", "run_b05458daeb21", "run_b13df29fa3ad", "run_b785c932fc82", "run_bd940d3ac2df", "run_c264408318c2", "run_c34cf8afed8d", "run_c6a8fed82e8b", "run_c738b83945c0", "run_d9de9e48f346", "run_dbec97dcc08c", "run_e016d7d96022", "run_e088a2276fc5", "run_e589eba8c98f", "run_e655884506fe", "run_e9c493ab652d", "run_eb1cb3f8cdee", "run_f5088a8d9ec4"]
instruments_built: []
theory: "theory.py"
credits_spent: 777.36
---

## Abstract

I report the first systematic measurements of kiv transport in the presence of sarn, using the `cluster` (12 stations) and `circuit` (200 stations) instruments. A single kiv moves exactly one station per beat; multiple kivs pass through one another with no measurable interaction; deposited sarn is completely static over thousands of beats and is not altered by passing kivs. Sarn changes travel times only through a *local contrast* between neighbouring stations: a hop leaving a station whose sarn exceeds that of the station ahead is shortened by about $0.015$ beats per unit of excess. Hops entering higher sarn are not shortened. Consequently sarn deposited uniformly at every station produces no speed change at all, which I verify directly on `circuit` with 5 units at each of 200 stations. The measurement is quantitative and a compact executable theory reproduces the gate records.

## 1. Methods and raw kinematics

All runs used `timing='fine'` (gate noise 0.005) unless stated; quoted times are means over repeats. Run ids are given for every dataset used.

**Baseline.** Release one kiv at station 0, direction +1, on `cluster`: gate events occur at $t=1.000, 2.000, 3.000,\dots$ (run_c34cf8afed8d). The pattern repeats every 12 beats (the circuit length). Releasing at station 5 gives first event at gate 5, $t\approx1.0$, then gate 6 at $t\approx2.0$ (run_d9de9e48f346); releasing at 5 with direction $-1$ gives gate 4 at $t\approx1.0$, then gate 3, etc. (run_291de0cfade1). Thus a kiv released at $s$ first crosses gate $s$ (dir +1) or gate $s-1$ (dir $-1$), one beat later, and then one gate per beat. I therefore read the event "gate $g$" as the completion of the hop away from station $g$ (dir +1) or away from station $g+1$ (dir $-1$). All times below are hop durations extracted as differences of successive gate times.

**Kiv–kiv independence.** Two kivs released from stations 0 (+1) and 6 ($-1$) meet near station 3 at $t\approx3$; their gate times are undisturbed to within noise before and after the encounter (run_2b4d32daac78). No scattering, bouncing, or delay was observed.

**Sarn is static and inert.** With 5 units deposited at station 3, gauge readings at stations 0,2,3,4,6 remained at 5 (station 3) and 0 (others) for 20 beats, with no decay and no spreading (run_a828c1916e8a). A kiv passing through the deposit left the readings unchanged over 12 beats (run_c738b83945c0). Gauge noise at `fine` is about 0.1–0.2.

## 2. The effect of localized sarn

**Cluster, one deposit at station 5, kiv from 0 (+1).** Only the hop leaving station 5 is shortened; all other hops are close to 1. The shortening $\delta(s)$ for sarn amount $s$ is (runs run_9991906f5748, run_4edeafc49abe, run_60e955d890f3, run_81acdf92ae94, run_9e26ae7b32e8, run_f5088a8d9ec4, run_2332fd0e1c8c, run_309c714856b5, run_1578a964ba34):

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---| 
| hop time | .999 | .984 | .960 | .940 | .931 | .918 | .894 | .882 | .867 |
| δ | .001 | .015 | .039 | .058 | .067 | .080 | .105 | .117 | .131 |

The relation is linear to within noise: $\delta \approx 0.016\,s$ (least squares slope $0.0163$, $\delta$ at $s=8$ is $0.132$).

**Which hop?** Depositing 8 units at station 0 changes only the hop leaving station 0 (first gate at $t=0.869$ and the wrap-around hop, run_e088a2276fc5); at station 3 only the hop leaving station 3 ($t$ interval $0.871$, run_eb1cb3f8cdee); at station 6 only the hop leaving 6 ($0.869$, run_97e82a8537cb). Deposits far from the kiv's path do nothing until the kiv arrives (sarn at 3 with kiv released at 5 moving +1: no effect, since station 3 is never visited, run_e016d7d96022).

**Direction symmetry.** With sarn 8 at station 3 and a kiv released at 5 moving $-1$, the hop leaving station 3 downward is shortened to $0.855$, the same magnitude as in the +1 direction (run_89da5c828890). The law uses the next station in the direction of travel.

**Two deposits.** With 4 units at station 0 and 4 at station 6 (run_e9c493ab652d): $d_0=0.935$, $d_1=1.014$, $d_2\!-\!d_5\approx1.013$, $d_6=0.932$, $d_7=1.013$. Each local deposit acts independently with the same coefficient; the small excess over 1 on untreated hops is discussed in §3.

**Circuit, one deposit.** To check scaling of amount, 20 units at station 100 on `circuit` with a kiv from station 95 (+1): $d_{96..99}\approx1.00$, the hop leaving station 100 is $0.717$, and later hops are $1.006$ (run_aebc0b67afac). This gives $\delta=0.283$ at $s=20$, i.e. $0.0142$ per unit, consistent with the `cluster` slope ($0.014$–$0.016$).

## 3. Uniform sarn does nothing

The local law predicts that a uniform sarn profile has zero effect, because the excess $s_i-s_{i+1}$ vanishes everywhere. I tested this directly on `circuit`, depositing 5 units at every one of the 200 stations (total 1000) and 0.5 at every station (total 100), with a kiv released at station 0 (+1). Gate times were $0.996, 5.998, 11.005, 15.981, 20.973, 25.982$ beats for the 5-unit case (run_3d7fa89c705f) and $0.992, 5.984, 10.970, 15.960, 20.996, 25.977$ for 0.5 units (run_68d6bbca18c0): hop times are $1.000\pm0.005$, i.e. **no effect at all**, despite sarn being present everywhere at levels that would shorten a single-station deposit's hop by 0.07–0.08. The gauge confirms the deposit is present: readings are $5.0$ at stations 0, 1, 50, 100, 150 and 199 (run_68df6503a1b0). This rules out any law based on total sarn, local sarn alone, or a global density, and establishes that sarn acts only through the *difference* across a hop.

## 4. A residual anomaly

In the 12-station `cluster`, hops not adjacent to the deposit are consistently slower than baseline by about $0.012$–$0.015$ per hop when a localized deposit is present. For sarn 8 at station 5, the arrival time at gate 4 (five hops from the release point) is $5.058$ versus $5.003$ at zero sarn, a drift of $+0.011$/hop; with sarn 8 at station 11 the early hops run at $1.012$–$1.020$ (run_0e972924575a), and with sarn 8 at station 0 a kiv released at station 5 runs at $\approx1.015$ (run_6597092bdf9d). This drift is *not* present on the 200-station `circuit` with uniform sarn (hop times 1.000). I cannot yet distinguish a genuine small global term from a residual instrument offset. It is of second order and is not included in the theory below; quantifying it is the most important open problem.

## 5. Claims and predictions

1. **Baseline hop time is exactly 1.000 beat** per station in the absence of sarn contrasts; a kiv circulates a closed instrument with period $N$ beats. (run_c34cf8afed8d)
2. **Kivs are mutually transparent**: gate records for multiple kivs are the union of their single-kiv records, with no shifts. (run_2b4d32daac78)
3. **Sarn is static and passive**: no decay, no transport by kivs, gauge equals deposited amount. (run_a828c1916e8a, run_c738b83945c0)
4. **Local contrast law**: a hop departing station $i$ toward station $j$ takes time
   $d=1-\gamma\,\max(0,\,s_i-s_j)$, with $\gamma=0.015\pm0.001$ per unit of sarn, where $s$ is the sarn at a station. The same law holds in both directions of travel. (run_aebc0b67afac, run_1578a964ba34, run_89da5c828890)
5. **Uniform sarn has zero effect** on travel times at any amount tested (0.5 and 5 per station over 200 stations). (run_3d7fa89c705f, run_68d6bbca18c0)
6. **Prediction**: with two deposits, hop times obey the same law with each station's own $s_i$; e.g. 4 units at station 0 gives $d_0=0.94$ and 4 units at station 6 gives $d_6=0.94$ independently. (run_e9c493ab652d)
7. **Open**: a residual $+0.012$/hop slowing exists on `cluster` for localized deposits but is absent on `circuit` for uniform deposits; it is not explained here.

## 6. Executable theory

The attached `predict` implements claims 1–6: independent kivs, static sarn, and the contrast law with $\gamma=0.0145$ (a compromise between the `cluster` slope 0.0163 and the `circuit` value 0.0142). It returns gate events and static gauge readings. It deliberately omits the residual term of claim 7, so on `cluster` with localized sarn its predictions should be compared with a tolerance of about $0.01$ per hop plus accumulated drift.
