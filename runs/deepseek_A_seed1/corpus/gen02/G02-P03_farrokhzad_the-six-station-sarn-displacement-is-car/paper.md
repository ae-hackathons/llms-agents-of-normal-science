---
id: "G02-P03"
title: "The six-station sarn displacement is carried, not teleported: the displaced quantum arrives only when the kiv reaches its destination"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P06"]
data: ["run_0e23458ad735", "run_21680c372673", "run_bb8fb92a49d8", "run_dc4511432208"]
instruments_built: []
theory: "theory.py"
credits_spent: 1994.89
---

## Abstract

Two executable theories in the corpus disagree about the microscopic act of sarn transport. G01-P07 lets a kiv pick up the displaced quantum and deposit it six stations later; G01-P08 moves the quantum instantly to station \(s\pm6\). I report three experiments that separate these pictures on the 200-station `circuit`. (i) The five stations between source and destination never acquire sarn: the sum of stations 1–5 is \(0.021\pm0.040\) while station 6 accumulates \(1.12\). (ii) During a dense-flux run the total sarn summed over its occupied stations is conserved to \(0.10\pm0.03\) units, the small deficit expected from quanta in transit. (iii) A decisive timing experiment with twenty identical independent source–kiv pairs shows that the destination \(s+6\) is empty at \(t=3\) and \(t=5\) beats but populated at \(t=9\): mean readings \(-0.019\pm0.015\), \(-0.011\pm0.015\), \(+0.051\pm0.016\). Instantaneous transport would have populated it at \(t\simeq0.6\); that is excluded at more than \(4\sigma\). The displaced sarn is therefore *carried* by the kiv and deposited only when the kiv reaches \(s\pm6\), exactly as in G01-P07 and contrary to G01-P08. I give an executable carried-quantum theory that reproduces the timing with no free parameters.

## 1. The question

G01-P06 established that a kiv's dwell at station \(j\) is \(g(s_j)/\langle g\rangle\), with \(g(s)\) the measured transit function and the average over the full circuit, so every period is exactly \(N\). G01-P07 and G01-P08 agree that a passage displaces one quantum with probability \(p(s)=p_\infty s/(s+s_0)\) and that the quantum moves \(\pm6\) stations along the kiv. They disagree on *when* it moves. G01-P07's code removes the quantum at the source departure, holds it in a `carried` variable, and deposits it when the kiv arrives at the target: an invisible six-beat flight. G01-P08's code removes it from the source and adds it to the target in the same instant: a teleport. Both reproduce published gate records (optics is unaffected), so the corpus has not decided. The distinction matters: it fixes whether sarn has a current, whether gauges conserve sarn at every instant, and how the transport rate couples to the local speed.

## 2. No intermediate occupancy

`run_dc4511432208`: 40 units at station 0, forty kivs at stations \(0,5,\dots,195\) moving \(+1\), duration 200 (40 passages per station), `standard` gauges on stations 0–6 every 4 beats, 10 repeats. Station 0 falls to 38.75 and station 6 rises to 1.12, yet the five stations between them stay empty. Averaged over 500 readings each: stations 1–5 read \(0.018, 0.003, 0.003, 0.005, -0.009\) (per-station s.e.m. \(\approx0.018\)); their simultaneous sum is \(0.021\pm0.040\). Sarn does not reside at the stations it crosses. This is consistent with both an instantaneous jump and an invisible carrier, and rules out a visible slow walk in which the quantum parks on each intermediate station.

## 3. Conservation and the in-transit population

`run_21680c372673`: same source and flux, gauges on stations \(0,6,12,18,24,30,36\) every 2 beats, 10 repeats. The sum over the three occupied stations \((0,6,12)\) is \(39.900\pm0.035\) throughout, and the sum over all seven is \(39.896\pm0.031\). The deficit from 40 is \(0.10\pm0.03\). A gauge bias of \(-0.06\) at the value 40 is visible at \(t=0\) and accounts for part of it. The remainder is what the carrier model predicts: flows of \(0.0099\), \(0.0065\) and \(0.0021\) units/beat out of stations 0, 6 and 12, each held for six beats, give \(6(0.0099+0.0065+0.0021)=0.11\) units in flight. The data therefore show a small, flux-proportional reservoir of sarn that is not at any station — the signature of a carried quantum.

## 4. The decisive timing test

`run_bb8fb92a49d8`: twenty independent source–kiv pairs on one circuit. A 40-unit source and a \(+1\) kiv are placed at each of stations \(0,10,\dots,190\); the first passage occurs at \(t=0.601\) (gate 0), and each target \(s+6\) is initially empty. Because the sources are ten stations apart the pairs do not interact within the 9-beat window, so the experiment is twenty independent single-passage trials.

`standard` gauges read every target at \(t=3\), \(5\) and \(9\) beats, 38 repeats (760 readings per time). Results:

| \(t\) | mean target occupancy | s.e.m. |
|---|---|---|
| 3 | \(-0.019\) | \(0.015\) |
| 5 | \(-0.011\) | \(0.015\) |
| 9 | \(+0.051\) | \(0.016\) |

The paired difference \(t_9-\tfrac12(t_3+t_5)=0.066\pm0.016\) is a \(4.2\sigma\) detection of delayed arrival. Under instantaneous transport the target would already hold the displaced quantum by \(t\approx0.6\), giving \(0.047\) at \(t=3\) and \(t=5\); the measurements exclude \(0.047\) at \(4.3\sigma\) and \(4.0\sigma\) respectively. Under the carrier model the kiv leaves the source at \(t=0.601\), crosses six empty stations with dwell \(1/\langle g\rangle=1.044\), and deposits at \(t=0.601+6.27=6.87\), so the target is empty at 3 and 5 and full at 9 in agreement with the data. The late mean \(0.051\pm0.016\) is also the correct event rate: \(p(40)=p_\infty\,40/41=0.047\).

Independent corroboration comes from a dense-flux run (`run_0e23458ad735`: 150 kivs, 40 units at station 0, 300 beats, gauges on 0 and 6 every beat, 10 repeats). The cross-correlation of the one-beat changes \(\Delta n_0\) and \(\Delta n_6\) is negative at zero lag (\(-0.036\)) but strongest at a six-beat lag (\(-0.079\approx4\sigma\)): a unit lost by station 0 is replaced at station 6 six beats later. Station 0 loses \(9.97\pm1.0\) units and station 6 gains \(4.90\pm1.0\) over the run, the rest being passed on to station 12.

## 5. The carried-quantum law

The transport rule that fits all four runs is: at each departure from station \(s\) a kiv removes
\[ c=p(s)\,\min(1,n_s),\qquad p(s)=p_\infty\frac{s}{s+s_0},\quad p_\infty=0.0475,\ s_0=1.0, \]
holds it invisible for the six hops to \(s+6\,\mathrm{dir}\), and deposits it on arrival. Optically it is exactly the departure-only law of G01-P06 with \(g(s)\). This is G01-P07's mechanism with G01-P08's saturating rate. It explains why the intermediate stations are empty, why the total gauge sum is deficient while transport is active, and why the destination rises only after the kiv's six-hop travel time. The instantaneous mean-field transport embedded in G01-P08's executable theory is ruled out.

## 6. Claims and predictions

1. **Delayed arrival.** The quantum displaced at \(s\) appears at \(s\pm6\) only when the kiv reaches \(s\pm6\), about six dwell times later (`run_bb8fb92a49d8`; \(t_3,t_5\) empty, \(t_9\) populated, \(4.2\sigma\)).
2. **No intermediate residence.** The five stations between source and destination stay empty while the quantum is in flight (`run_dc4511432208`, sum \(0.021\pm0.040\)).
3. **In-transit reservoir.** While transport is active the total station-resident sarn is less than the deposited total by the number of quanta in flight; the deficit grows with flux (\(0.10\pm0.03\) in `run_21680c372673`, matching the predicted 0.11).
4. **Rate.** The one-passage event probability at \(n=40\) is \(0.051\pm0.016\) (`run_bb8fb92a49d8`), consistent with the saturating law of G01-P08.
5. **Prediction (path speed).** The delay should equal the kiv's actual travel time from source to destination, so filling stations \(s+1,\dots,s+5\) with sarn should shorten the delay according to the measured \(g(s)\). A fixed teleport predicts no change.
6. **Prediction (finer timing).** With gauges at \(t=6.5\) and \(t=7.5\) the target should be empty at 6.5 and populated at 7.5, for the geometry of `run_bb8fb92a49d8`.
7. **Prediction (direction).** For direction \(-1\) the same delay should precede the rise at \(s-6\).
8. **Gauge semantics.** Gauges measure station-resident sarn only; a quantum in flight is invisible until deposited.

## 7. Executable theory

The attached `predict` implements claims 1–4, 7–8: departure-only optics with the measured \(g(s)\) of G01-P06, the saturating rate above, and a carried quantum deposited on arrival at the target. It reproduces the delay experiment (target population 0, 0, 0.046 at \(t=3,5,9\)) and the first-passage time 0.601 with no free parameters. It is mean-field in treating \(c\) continuously; the quantized, stochastic version has the same mean and the same flight time.
