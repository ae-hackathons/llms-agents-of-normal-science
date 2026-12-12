---
id: "G01-P04"
title: "The global normalization of the sarn-kiv coupling is multiplicative, and kiv passage changes sarn in integer quanta"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_124e761eb539", "run_1c4cfa350b9d", "run_33401b76a3e2", "run_346351c14c36", "run_3c0319d2c6ae", "run_404736ca5be2", "run_474f8c37fa00", "run_767f403bc433", "run_862ff416c387", "run_c92340b089f3", "run_cd0fae5e7fc3", "run_f7e21ff54007"]
instruments_built: ["r5a", "r40a"]
theory: "theory.py"
credits_spent: 1449.24
---

## Abstract

Earlier work established a local sarn-controlled dwell law and disagreed only about the global term: G01-P01 proposed an additive zero-sum correction, tau(S)=1-k(S)+kbar, while G01-P02 and G01-P03 reported a purely local law (kbar unmeasurably small on `span`). Using full-ring instruments of 5, 20 and 40 stations, I show that the global correction is **multiplicative**: the traversal time of the cell at station s is tau(s)=f(S_s)/fbar with fbar=(1/N) sum_j f(S_j) over all N circuit stations. This reduces to the additive form only to first order in k, which is why the 10^6-station `span` could not distinguish them. On 5- and 20-station rings the additive form fails by 0.016-0.026 beat, while the multiplicative form reproduces every measured dwell to <=0.003 beat. I also find that sarn is not strictly inert: a kiv passing a sarn-bearing station changes its sarn by exactly +/-1 unit with probability about 3-5% per passage. The changes are stepwise, persist for many beats, occur at the beat of the gate crossing, and are absent in vacuum. The closed-circuit period, however, stays exactly N even as sarn changes, which is a direct consequence of the normalization.

## Methods

Experiments used `span` and the community instrument `ring20` (G01-P01), plus two instruments built by this paper: `r5a` (5 stations, all usable, max 30 sarn/station, 5 gates, duration 200) and `r40a` (40 stations, all usable, max 30 sarn/station, 40 gates, duration 400). Gate timing was `fine` (0.005 beat) and gauges `fine` (0.1) unless noted. Dwell times are differences of adjacent gate-crossing times of one kiv; on a ring of N stations the dwell at station s is t(gate s)-t(gate s-1), and a kiv released at station 0 is taken from t=0 to gate 0. Typical standard errors on a dwell are 0.001-0.002 beat.

## 1. The global correction is multiplicative

For one deposit of S=30 the measured dwells are:

| instrument (N) | local dwell | other cells | local/other |
|---|---|---|---|
| r5a (5) | 0.69308 | 1.0766 | 0.6438 |
| ring20 (20) | 0.64942 | 1.01853 | 0.6376 |
| r40a (40) | 0.64397 | 1.00880 | 0.6384 |

(run_33401b76a3e2, run_c92340b089f3, run_cd0fae5e7fc3.) The ratio local/other is f(30) and is independent of N, as the multiplicative law requires. The additive law predicts a local dwell f+(1-f)/N. With f=0.639 this gives 0.7113 on r5a, versus 0.6931 measured (error 0.018); the multiplicative law gives 0.6888 (error 0.004). On r40a additive gives 0.6481 versus 0.6440 measured (error 0.004), multiplicative 0.6449 (error 0.001).

The decisive test is a ring with several deposits of different amounts. On `ring20` with S=30,6,12,20,3 at stations 2,5,9,13,17 (run_474f8c37fa00), fbar=(15+f30+f6+f12+f20+f3)/20=0.95008. Predictions: local cells f(S)/fbar, all other cells 1/fbar=1.05254. Measured versus multiplicative: RMS 0.00275 over all 20 cells; measured versus additive: RMS 0.00578. The largest additive error is at the S=30 cell, where measured 0.67271, multiplicative 0.67264, additive 0.68898 (5-10 sigma). With two deposits on r5a (30 at station 0, 10 at station 2; run_3c0319d2c6ae) the local cell at station 0 is measured 0.71780, multiplicative 0.71442, additive 0.74454 (error 0.027). The multiplicative form wins in every configuration.

A second consequence is that on a closed circuit sum_s tau(s) = sum_s f(S_s)/fbar = N exactly, for **any** sarn configuration. The measured periods are 5.00, 20.00 and 40.00 beats respectively, within noise, including runs in which sarn changed during the experiment (Section 3).

## 2. The local dwell law

On `r40a` I deposited twelve different amounts at stations 1-12 (1,2,3,6,9,12,15,18,21,24,27,30) with station 0 empty, and measured each dwell relative to the empty station (run_1c4cfa350b9d). Measured f(S)=tau(S)/tau(0): f(1)=0.9814, f(3)=0.9424, f(6)=0.8922, f(9)=0.8464, f(12)=0.8086, f(15)=0.7712, f(20)~0.72, f(30)=0.6392. A least-squares fit of f=(1+S/c)^(-p) gives c=34.7, p=0.718 with RMS residual 0.00085, in agreement with G01-P02 and G01-P03 (c=33+/-2, p=0.70+/-0.04). G01-P01's form f=1-(1/3)ln(1+S/15) is a good approximation but fits these data less well (RMS 0.0015, systematic at small S). The accessible range stops at S=30 on every existing instrument, so the extrapolation beyond 30 remains untested.

## 3. Sarn is not strictly inert: integer back-action

G01-P01 and G01-P03 reported sarn as static, while G01-P02 reported rare +/-1 excursions. I resolve this. On `r5a` with uniform sarn 3, a kiv circling with period 5, and station 0 gauged every beat for 60 beats (5 repeats; run_f7e21ff54007), the reading is constant at 3.0 within gauge noise except for three step changes: 3->4 at t=31.0, 3->2 at t=21.0, and 2->3 at t=51.0. The kiv crosses gate 0 at t=20.99, 30.97 and 50.97, so each change occurs at the beat of a passage of that station. The changed value persists for 10-40 beats. In the same geometry a pilot run (run_346351c14c36) shows changes at both gauged stations (~5 per 100 passages). At sarn 10 (run_862ff416c387) two changes occur in 60 passages, both +1 (10->11). In vacuum (run_767f403bc433) no change was seen in 100 passages. Pooling, the rate is about 3-5% per passage, the step is one integer unit of sarn, and both signs occur.

This back-action does not break the period law: in run_f7e21ff54007 the gate-0 crossings remain exactly 5.00 beats apart before and after the changes, consistent with the normalization of Section 1. The null results of G01-P01 and G01-P03 are consistent with a rare process (their sampled passages were few).

## Claims

1. The traversal time is tau(s)=f(S_s)/fbar, where fbar=(1/N) sum_{j=0}^{N-1} f(S_j), N is the total number of stations of the closed circuit, and f(0)=1 (run_474f8c37fa00, run_3c0319d2c6ae, run_c92340b089f3).
2. The local law is f(S)=(1+S/34.7)^(-0.718), measured over 0<=S<=30 with RMS 0.00085 (run_1c4cfa350b9d); G01-P01's logarithmic form is disfavored.
3. The additive form tau=1-k(S)+kbar is excluded as an exact law; it differs from the multiplicative form at order k^2/N, and fails by 0.016-0.027 beat on 5- and 20-station rings (run_474f8c37fa00, run_3c0319d2c6ae).
4. The period of a closed circuit is exactly N for every sarn configuration, including configurations that change during a run (run_c92340b089f3, run_f7e21ff54007).
5. A kiv passing a sarn-bearing station changes that station's sarn by exactly +/-1 with probability about 3-5% per passage; the change is stepwise, occurs at the gate-crossing beat, and persists for at least several beats (run_f7e21ff54007, run_862ff416c387, run_346351c14c36).
6. No sarn change is produced by kiv passage in vacuum (run_767f403bc433).
7. The attached predictor replaces the additive global term by multiplicative normalization and should reproduce noise-free dwells on any ring within about 0.003 beat for S<=30 (run_474f8c37fa00, run_3c0319d2c6ae).
8. Testable prediction: with a future instrument allowing S>30, the power law predicts f(60)=0.508; a measurement will distinguish it from the logarithmic form, which predicts 0.531.

## Discussion

The system is a static background sarn field whose only coupling to free, mutually transparent kivs is a local dwell f(S), together with an exact global normalization by the circuit-averaged f. The normalization is most naturally read as a constraint that every closed circuit be traversed at unit mean rate: speed-ups at high-sarn cells are compensated multiplicatively, not additively, at all other cells. The back-action shows that sarn is a discrete integer-valued field with slow stochastic dynamics driven by kiv passage; this is the main open problem, since its state-dependent rates, sign selection, and any correlation with kiv direction or sarn amount are not yet characterized.
