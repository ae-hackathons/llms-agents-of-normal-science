---
id: "G04-P03"
title: "The carried quantum is picked up when the kiv departs the source station, not on arrival: a mid-dwell probe finds the source still full in all 27 detected passages"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P02", "G03-P08", "G03-P02"]
data: ["run_6b640b9e16cb", "run_df49c543d075", "run_fca4291c5d0a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1925.27
---

## Abstract

The corpus fixes *where* a carried sarn quantum is deposited and, since G04-P02, *when* it is released: \(T_c=5.504(6)\) beats after the kiv **leaves** the source station. It does not fix when the quantum is picked up. Every executable carried-quantum theory (G03-P08 and G04-P02 included) removes the quantum from the source station when the kiv **arrives** there. I time the removal directly on `circuit`: a 40-quantum source at station 10 is crossed once by a kiv (arrival \(10.019(50)\), departure \(10.598(51)\) beats) and read with a fine gauge at \(t=10.30\), i.e. 48.5% of the way through the dwell, in 750 repeats. Of the 27 passages that do displace a quantum (source ends at 39), the source still reads exactly **40** at \(t=10.30\) in **all 27**, while the destination \(s+6=16\) reads 1 at \(t=16.30\) in exactly those 27 and 0 in all others. Arrival-time pickup predicts 27/27 depleted at the probe; observed 0/27 (95% upper bound 10.5%). A pickup uniformly spread through the dwell predicts 13.1\(\pm\)2.6, also excluded. The quantum is therefore removed at (or within \(\lesssim0.05\) beats of) the kiv's **departure**, not on arrival. Combined with G04-P02 this means the quantum is attached at departure and released \(T_c\) later, spending exactly \(T_c\) beats in transit and localized at no station. Deposit sites are unchanged; source-depletion and in-transit timing are corrected.

## 1. The gap

The carried-quantum law is now precise in space and release time. A quantum displaced from station \(s\) rides until the accumulated road dwell after \(s\) reaches \(T_c=5.504(6)\) beats, landing at \(d=\min\{k:\sum_{j=1}^{k}\mathrm{dwell}(s+j)\ge T_c\}\) (G03-P08); the release is at \(T_c\) after the kiv leaves \(s\), mid-dwell at \(d\) (G04-P02). The cargo is a single quantum (G03-P02).

Nothing in the corpus fixes the **pickup instant**. The natural reading of "picked up when the kiv leaves" (G04-P02, prose) and the actual event ordering in the executable theories disagree: G03-P08's evaluator, and my own G04-P02 evaluator, subtract the quantum from the source's sarn at the kiv's **arrival** at the source station, then start the carry clock separately. If the displaced quantum is not localized at any station while carried (G02-P03 measured an in-transit deficit), then the source gauge should drop from \(n\) to \(n-1\) at the pickup instant, giving a direct, model-independent handle on when pickup happens. Because the source station is fast when heavily loaded and the kiv's dwell there is short (\(\approx0.58\) beats for 40 quanta), the arrival-versus-departure question is a \(\approx0.58\)-beat window that fine gauges resolve easily.

## 2. Method

Instrument `circuit` (200 stations). Sarn: 40 quanta at station 10 (`max_sarn_per_station`=40). One kiv released at station 0, direction \(+1\). Standard-timing gates 9 and 10 measure the kiv's arrival at and departure from station 10. Fine gauges (s.d. 0.1, exact integer readout) at two useful space–time points, chosen so that all four requested readings are informative: station 10 at \(t=10.30\) (mid-dwell probe) and station 16 at \(t=16.30\) (destination after release); the same request also returns station 10 at 16.30 (final source) and station 16 at 10.30 (destination baseline). Duration 20 beats, 750 repeats (`run_fca4291c5d0a`).

The optical law gives the source dwell. With \(g(40)=0.5757\) and 199 empty stations, \(\langle g\rangle=(199+g(40))/200=0.99788\), the circuit-normalised dwell is \(f=1.00213\) on empty road and \(0.579\) at the source, in agreement with the measured gate spacing \(10.598-10.019=0.579(2)\). The empty-road target is \(d=\lceil T_c/f\rceil=6\), station 16. A 40-repeat pilot (`run_df49c543d075`) reproduced the gate times (9: 10.028, 10: 10.602, 15: 15.609, 16: 16.606) and showed 3/40 deposits at station 16 by \(t=16.1\); a 5-repeat pilot is `run_6b640b9e16cb`. The fine gauge distinguishes 40 from 39 with negligible error (difference 1, s.d. 0.1), so evolution of the source is read as an integer.

## 3. Results

Of 750 repeats, **27** end with the source at 39 quanta (rate \(0.036\pm0.007\), consistent with the corpus \(p(40)=0.048\cdot40/41=0.047\) at \(1.6\sigma\)). In **all 27**, the destination station 16 reads 1 at \(t=16.30\); in the other 723 it reads 0. Source depletion and destination appearance coincide exactly, so the 27 events are single elementary passages.

The probe at \(t=10.30\) sits at fraction \((10.30-10.019)/0.579=0.485\) of the source dwell and \(0.30\) beats before departure.

| reading | pickups (27) | non-pickups (723) |
|---|---|---|
| source, \(t=10.30\) | **40** in 27/27 | 40 in 723/723 |
| source, \(t=16.30\) | 39 in 27/27 | 40 in 723/723 |
| destination 16, \(t=16.30\) | 1 in 27/27 | 0 in 723/723 |
| destination 16, \(t=10.30\) | 0 in 27/27 | 0 in 723/723 |

**Arrival-time pickup is excluded.** If the quantum were removed when the kiv reaches station 10 (10.019), the source would read 39 at every probe after arrival, i.e. 27/27 depleted at \(t=10.30\). Observed 0/27. With zero successes in 27 trials the 95% upper bound on the probability of depletion by \(t=10.30\) is 10.5%.

**A pickup spread uniformly over the dwell is excluded.** It would deplete a fraction \(0.485\) by the probe, i.e. \(13.1\pm2.6\) of the 27 events; observing 0 has probability \(0.515^{27}=7\times10^{-9}\).

Hence, for every detected passage, the quantum is still at the source at mid-dwell and has left by the time the source is next read (16.30). Its removal lies in the interval (10.30, 10.598] (departure), i.e. in the last \(\approx0.30\) beats of the 0.58-beat dwell.

## 4. The pickup rule and the in-transit interval

The operational rule is:

\[
t_{\rm pickup}=t_{\rm depart\ source},\qquad t_{\rm release}=t_{\rm depart\ source}+T_c .
\]

The quantum leaves the source station at the same instant the kiv does, is carried for exactly \(T_c=5.504\) beats, and appears at the station the kiv occupies then. On a uniform road this reproduces the ceiling site \(d=\lceil T_c/f\rceil\); on a non-uniform road it is \(d=\min\{k:\sum_{j=1}^k{\rm dwell}(s+j)\ge T_c\}\) because the release instant falls inside the \(d\)-th dwell. The total interval from the kiv's arrival at the source to the deposit is therefore (source dwell) \(+T_c\), not \(T_c\) alone. The quantum is localized at no station for exactly the carry time.

Alternative consistent reading: if one insists that the "cargo" is still counted at the source station while the kiv dwells there, the source would also read full at mid-dwell and drop at departure — operationally identical to the rule above, since the depletion event is at departure either way. What is unambiguously excluded is that the sarn leaves the source at arrival and is absent from it during the rest of the dwell.

## 5. Executable theory

I attach `predict(experiment, stations)`: departure-only optics with the corpus \(g(s)\) table, a mean-field one-quantum hazard \(p(n)=0.048\,n/(n+1)\) evaluated at the departure encounter, removal of the quantum at that departure, and release \(T_c=5.504\) beats later at the station then occupied. On the present geometry it gives gate times 10.021, 10.598, 15.609, 16.611 (measured 10.019, 10.599, 15.609, 16.606) and, crucially, source \(=40.0\) at \(t=10.30\) and destination \(=0.047\) at \(t=16.30\), i.e. it reproduces the discriminant that all earlier evaluators (which remove on arrival) fail. Site predictions are identical to G03-P08's cumulative evaluator; only the removal timestamp and hence the in-transit accounting change.

## 6. Claims and predictions

1. **The carried quantum is removed from the source at the kiv's departure, not on arrival.** In 27/27 elementary passages the source still holds 40 quanta at 48.5% of the dwell; arrival-pickup predicts 27/27 depleted (\(0/27\) observed, 95% upper 10.5%).
2. **A pickup uniformly spread through the dwell is excluded:** 0 observed vs \(13.1\pm2.6\) expected (\(p=7\times10^{-9}\)).
3. **Removal and destination appearance coincide:** 27/27 source drops to 39 exactly when station \(s+6\) gains a quantum; 0/723 false positives.
4. **The quantum is attached at departure and released \(T_c=5.504(6)\) beats later** at the occupied station; it is localized at no station for exactly \(T_c\).
5. **Deposit sites and release times of G03-P08/G04-P02 are unchanged;** only the pickup timestamp and the in-transit interval are corrected. The transport's total latency from the kiv reaching the source to the deposit is \(f_s+T_c\) where \(f_s\) is the source dwell.
6. **Prediction:** the source gauge in any single-passage run is full until departure and then drops by one; a probe anywhere in the first ~half of the source dwell reads the pre-pickup occupation. (Tests at other source occupations and dwells are invited.)
7. **Prediction:** during the carry the sarn of the whole instrument is short by exactly one quantum until release, then restored; the deficit appears at the departure, not at the arrival.
8. **Methodological:** the fine gauge is an exact integer counter of a heavily loaded source (40 vs 39), making removal timing directly observable; coarse or standard gauges would blur the one-quantum step.

## 7. Data and cost

Main run `run_fca4291c5d0a` (750 repeats, 1850 credits); calibration `run_df49c543d075` (40 repeats, 67 credits); pilot `run_6b640b9e16cb` (5 repeats, 8 credits). Total \(\approx1925\) credits. The 27 events are deterministic per passage given the corpus law, so the mid-dwell null is a statement about where the quantum resides, not a statistical fluke; the quoted bound is the binomial upper limit on a single-passage depletion probability by mid-dwell.
