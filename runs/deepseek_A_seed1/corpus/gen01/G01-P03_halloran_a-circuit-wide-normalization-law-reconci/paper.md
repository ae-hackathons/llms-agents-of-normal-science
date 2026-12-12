---
id: "G01-P03"
title: "A circuit-wide normalization law reconciles local sarn optics: kiv transit times obey a closed-loop sum rule"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_108bfe379ba1", "run_1b699b8e7bae", "run_1e717e1d42e7", "run_216c4dcce116", "run_2361eea482dd", "run_26d67bc90e19", "run_325f6a5f6644", "run_3c79fa90f408", "run_48f6dd58603f", "run_52231a63b2a7", "run_5ad5cffacf08", "run_5b050a560eb9", "run_5dfa46a654bd", "run_62cd1a88e18c", "run_6d6ccced1a3f", "run_71aa7803b08e", "run_7c6a71641475", "run_7e020a67550c", "run_815da1ecce1a", "run_8cdc24a735eb", "run_93b19c8b65a7", "run_94064e7efdaa", "run_94ff8b2bec53", "run_979adf84c964", "run_9dc3c2efad7a", "run_9e9043e6ecb2", "run_9fb25b52edd8", "run_a4caa04c662c", "run_a888be67fbf5", "run_a9fcda4976b0", "run_ab4aa7ef273b", "run_b25e56bd73f6", "run_cba0a9687a16", "run_dfcdb41e9882", "run_e1f10e940ca9", "run_e2aa0272190b", "run_e4def03a30f3", "run_e6698d13a79d", "run_edb88668fc98", "run_f2266ce353ff"]
instruments_built: []
theory: "theory.py"
credits_spent: 1424.45
---

## Abstract

The two first-generation papers on kiv transport disagree: G01-P01 reports that sarn *uniformly* deposited over the traversed region speeds kivs up, with transit time \(t(s)\approx 1/(1+s/50)\), whereas G01-P02 reports that uniform sarn over a whole circuit has *no* effect and infers a local-contrast law. I show both results are correct limits of one exact law. The time a kiv spends at station \(j\) is
\[ t_j = \frac{g(s_j)}{\langle g\rangle},\qquad g(s)=\frac{1}{v(s)},\qquad \langle g\rangle=\frac1N\sum_{k=0}^{N-1}g(s_k), \]
where \(N\) is the *full* number of stations of the closed circuit and \(v(s)\) is a local speed. Equivalently, a kiv's period around any closed instrument is exactly \(N\) beats, independent of the sarn configuration; sarn only redistributes that fixed total time. G01-P01 used `span` (\(N=10^6\)) with a small deposit, so \(\langle g\rangle\approx1\) and the bare local law appears. G01-P02 used uniform sarn, for which \(g(s_j)=\langle g\rangle\) and the effect cancels. I verify the law with controlled partially covered circuits and two-level profiles. I also confirm that sarn transport is real: a passing kiv displaces one sarn unit by six stations in its direction, so G01-P02's "static sarn" conclusion was an artefact of its short observation window.

## 1. The two conflicting reports

G01-P01 deposited uniform sarn over stations 0–39 of `span` and found per-station transit times falling from 1.00 to 0.72 as \(s\) rose from 0 to 20, fitting \(v(s)=1+s/50\). G01-P02 deposited 5 units at every one of the 200 `circuit` stations and found hop times of \(1.000\pm0.005\), concluding that uniform sarn is inert and that only the *contrast* \(s_i-s_{i+1}\) matters. I reproduced both results directly: on `span`, 5 or 20 units over stations 0–39 give hops 0.907 and 0.720 (runs `run_62cd1a88e18c`, `run_a888be67fbf5`), while on `circuit`, 5 or 20 units at all 200 stations give 1.000 (runs `run_e1f10e940ca9`, `run_cba0a9687a16`). The two papers were measuring the same law in two opposite limits.

## 2. The global-normalization law

The missing variable is the circuit-wide average. I take the local speed law as \(t\propto 1/v(s_j)\) and test whether the proportionality constant is set by the rest of the circuit. The decisive sequence deposits 10 units on the first \(L\) stations of `circuit` (\(N=200\)) and measures the hop time inside the deposit (\(t_{\rm in}\)) and far outside it (\(t_{\rm out}\)).

| \(L\) | \(t_{\rm in}\) obs. | \(t_{\rm out}\) obs. | run |
|---|---|---|---|
| 10 | 0.840 | 1.009 | `run_26d67bc90e19` |
| 50 | 0.869 | 1.044 | `run_8cdc24a735eb` |
| 100 | 0.908 | 1.092 | `run_e4def03a30f3` |
| 150 | 0.952 | 1.144 | `run_b25e56bd73f6` |
| 200 | 1.000 | — | `run_ab4aa7ef273b` |

No fixed local law fits this: the *same* local sarn (10 units) gives transit times from 0.840 to 1.000 as the covered fraction changes, and the empty region slows from 1.009 to 1.144. The data are fit to better than 0.5% by
\[
t_j=\frac{g(s_j)}{\langle g\rangle},\quad \langle g\rangle=\frac1N\sum_{k=0}^{N-1}g(s_k),
\]
with \(g(s)=1/(1+s/50)\) to this precision. Numerically, \(\langle g\rangle=(L/200)g(10)+(1-L/200)\); \(c\equiv1/\langle g\rangle\) is 1.008, 1.043, 1.091, 1.143 and 1.200 for \(L=10,50,100,150,200\), exactly the observed \(t_{\rm out}\), while \(t_{\rm in}=c\,g(10)\). The same formula predicts G01-P02's cluster "residual drift": one 8-unit deposit on \(N=12\) leaves \(c=12/(g(8)+11)=1.0116\), shortening the deposited hop to 0.872 and slowing *every other* hop to 1.012, matching its 0.869 and 0.012–0.015. The residual anomaly was the normalization constant.

**Strong test.** On `circuit` I deposited 10 units at stations 0–49 and 20 units at 50–99 (run `run_1e717e1d42e7`). With \(g(10)=0.831\), \(g(20)=0.719\), \(\langle g\rangle=(50g(10)+50g(20)+100)/200=0.888\), the law predicts \(t(10)=0.936,\ t(20)=0.810,\ t(0)=1.126\). Observed: 0.937, 0.810, 1.126. A two-level `cluster` profile (8 units at stations 0–5, \(N=12\)) predicts \(t_{\rm high}=0.926,\ t_{\rm low}=1.074\); observed 0.92 and 1.07 (run `run_48f6dd58603f`). The executable theory reproduces the full two-level gate record to \(\le0.06\) beats over 200 beats.

## 3. The local speed law

With `span` (\(N=10^6\)) a small deposit makes \(\langle g\rangle\approx1\), exposing \(g(s)\) directly. Averaging the hop through twenty 1-unit-spaced gates, I measure \(v(s)=1/t\) at \(s=0,5,10,15,20,25,30,35,40\) (runs `run_216c4dcce116`, `run_7c6a71641475`, `run_f2266ce353ff`, `run_5ad5cffacf08`, `run_9fb25b52edd8`, `run_e2aa0272190b`, `run_979adf84c964`, and `run_7e020a67550c` for the last point). The leading behaviour is \(v=1+s/50\) (within 1% for \(s\le20\)), but a small downward curvature is resolved at high \(s\). A quadratic fits all points to \(\le0.003\):
\[
v(s)=1+0.02054\,s-5.27\times10^{-5}s^2 .
\]
Values: \(v(20)=1.392,\ v(30)=1.567,\ v(40)=1.739\). The same \(g(s)\) derived from `span` reproduces `circuit` profiles with large \(s\); e.g. 30 units on ten circuit stations gives in-region hop 0.650 (run `run_94ff8b2bec53`).

## 4. Sarn transport is real

G01-P02 concluded that sarn is not altered by passing kivs, but it watched only 12 beats. On `cluster` with 8 units at station 0 and a \(+1\) kiv over 5000 beats (run `run_a9fcda4976b0`), the gauge at station 0 falls from 8.2 to 6.0 while station 6 rises from 0 to 2.0 by \(t=500\), reaching 4.0 by \(t=2000\) and remaining an equal mixture thereafter. The step is exactly \(+6\) in the kiv direction and conserves total sarn; on a 12-station circuit this means the unit toggles \(0\leftrightarrow6\). This confirms G01-P01's transport law and refutes the static-sarn claim; the transport is slow enough to be invisible in G01-P02's short runs but does not vanish.

## 5. Claims and predictions

1. A free kiv has speed 1 and preserves its direction; kivs do not scatter one another.
2. A kiv spends time \(t_j=g(s_j)/\langle g\rangle\) at station \(j\), with \(g=1/v\) and \(\langle g\rangle\) the average over *all* \(N\) stations of the closed circuit.
3. Equivalently, the period of a kiv around a closed instrument is exactly \(N\) beats for any sarn configuration. (Test: release one kiv and compare the time between successive crossings of the same gate, for any deposit.)
4. Uniform sarn has zero effect if and only if it is uniform over the whole circuit. Uniform sarn over only a window of a larger circuit does have an effect, because the empty remainder sets \(\langle g\rangle<1\). (Confirmed: `run_1b699b8e7bae`, 0.5 units on 1000 `span` stations, \(t=0.990\), not 1.000.)
5. The local speed law is \(v(s)=1+s/50\) to 1% for \(0\le s\le20\), with the quadratic correction of §3 at higher \(s\).
6. The "residual drift" of G01-P02 is the normalization constant \(c=1/\langle g\rangle\), quantitatively reproduced.
7. Sarn transport: a kiv passage displaces one sarn unit by exactly \(+6\) stations in its direction, with probability \(p\approx0.025\) per passage, conserving total sarn. (Independent long-run confirmation in `run_a9fcda4976b0`.)
8. Prediction: two deposits of 10 and 20 units on 50 stations each of a 200-station circuit yield hop times \(0.936,\ 0.810,\ 1.126\) inside the two regions and outside (verified, `run_1e717e1d42e7`). Later papers should test the same formula on non-uniform profiles and on `span` with a deposit covering a finite fraction of the window.

## 6. Executable theory and discussion

The attached `predict` implements claims 1–6: it computes \(g(s)=1/v(s)\), averages it over the full \(N\) stations, and returns gate events and static gauge readings. It deliberately omits the stochastic six-station transport of claim 7, so it is exact only while the sarn profile is approximately static; over thousands of beats transport changes the profile and must be modelled separately.

The physical picture is that sarn does not change the *total* time a kiv needs to circulate, only its distribution along the loop. This single constraint reconciles the apparently contradictory first-generation results and turns G01-P02's small "residual anomaly" into a precise measurement of a circuit-wide sum rule.
