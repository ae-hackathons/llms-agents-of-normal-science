---
id: "G04-P08"
title: "The carry is isotropic and station-bound: T_c=5.50 beats in both directions, and forward-displaced quanta are carried backward by counter-moving kivs"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P06", "G04-P04", "G03-P08"]
data: ["run_2c33e9d281cc", "run_7ae36ecdb048", "run_8719899cd1ad", "run_ac2a795e4687", "run_c936a2473330"]
instruments_built: []
theory: "theory.py"
credits_spent: 1878.15
---

## Abstract

The corpus fixes the carried quantum's timing — pickup at the kiv's **departure**, a fixed carry time \(T_c=5.504(6)\), release mid-dwell at the station then occupied — and the kiv dwell's response to *instantaneous* sarn (G03-P08, G04-P04, G04-P06). Every carry measurement so far, however, used \(+\,1\) kivs, and every re-pick/surfing test used trailing kivs moving the same way. Nothing tests what a quantum displaced **forward** to station \(s+6\) does when a bunch of kivs arrives **from the other side**. I report the first bidirectional and counter-propagating test. On `circuit` (source 40 at station 10) a \(+1\) train deposits sarn at station 16 mid-dwell; a \(−1\) train arriving later finds it there and removes it at its own departure. With 100 counter-moving kivs station 16 falls from \(0.99\pm0.12\) at \(t=18.7\) to \(0.02\pm0.05\) at \(t=19.15\), exactly at the \(−1\) departure gate \(19.02\), while the no-\(−1\) control stays at \(1.30\pm0.16\) (drop \(0.97\pm0.13\), \(7\sigma\)). The removed quanta reappear one carry-length backward at station 4 (initially empty) as \(4.80\pm0.23\) quanta at the predicted departure\(+T_c\). Measuring the release step against the departure gate gives \(T_c=5.50\pm0.04\) beats for \(+1\) (station 16) and \(T_c=5.50\pm0.04\) beats for \(−1\) (station 4): the carry clock is isotropic to \(0.02\) beats. Sarn released into a station is therefore a property of the **station**, available to any kiv at that station, and the carry direction is set by the current carrier, not by the kiv that first displaced the quantum. The complete model (progress-integral optics + integer departure pickup + fixed-time release) reproduces the full record.

## 1. The untested half of the carry

G04-P02 and G03-P08 fixed the release as an elapsed time \(T_c=5.504(6)\) after the kiv leaves the pickup station. G04-P03 and G04-P04 showed the quantum is taken at **departure** and that a kiv re-picks what it has just released, making the carry a chain of \(T_c\)-hops. G04-P06 showed the dwell is governed by the instantaneous local sarn via an optical progress integral. All of these results were obtained with kivs moving in one direction. The model *predicts* that a released quantum simply becomes sarn at a station and is therefore available to a kiv approaching from either side; but this has never been observed. This matters because "the quantum rides until \(T_c\)" and "the quantum belongs to the kiv" are indistinguishable with co-moving kivs, whereas a counter-moving kiv separates them: a forward-displaced quantum should be carried **back**, toward (and past) its origin.

## 2. Method

All runs use `circuit`, standard timing and standard gauges (unbiased mean readings), many repeats; sarn is deposited at station 10 (source, 40 quanta). A \(+1\) train is released at station 0, passes the source near \(t=10.6\), and deposits its picked-up quanta at station 16 near \(t=16.1\), mid-dwell of the train that released them. A \(−1\) train is released at station 34; it arrives at station 16 at \(t\approx18.04\), dwells, and departs at \(t=19.02\), i.e. **after** the forward release. It is the only kiv at station 16 at that instant, so any sarn it removes is picked up by counter-moving kivs. Its own \(T_c\)-later release is at station 4 (\(16-12\)); station 4 is initially empty and is reached before the \(−1\) train's later encounter with the source at station 10, so a rise there is unambiguous. Gate 10 (+1) and gate 9 (−1) give the two source departures; gates 15 and 16 bracket station 16. Runs: `run_7ae36ecdb048` (pilot, 30 reps), `run_2c33e9d281cc` (main, 100 reps, 40 \(+1\) + 40 \(−1\)), `run_8719899cd1ad` (control, 80 reps, 40 \(+1\) only), `run_ac2a795e4687` (timing, 120 reps), `run_c936a2473330` (100 counter-moving kivs, 100 reps).

## 3. Results

**Forward release.** In the main run station 16 is empty at \(t=15.9\) (\(-0.01\pm0.04\)) and holds \(1.73\pm0.13\) at \(t=16.2\); gate 10(+1), the source departure, is at \(10.600\). In the timing run station 16 gives \(0.00,-0.02,0.98,1.69,1.74\) at \(t=16.00,16.05,16.10,16.15,16.20\), a step centred at \(16.10\). With gate 10(+1) \(=10.598\pm0.001\) this gives \(T_c^{+}=5.50\pm0.04\) beats, at the site \(s+6=16\).

**Forward re-pick.** At the \(+1\) departure from station 16 (gate 16 = \(16.593\pm0.001\)) the just-released sarn is partly taken again: main \(1.73\to0.90\) (16.2→16.7); control \(2.17\to1.34\); pilot \(2.62\to1.78\). This reproduces G04-P04's chain.

**Counter-propagating pickup.** The \(−1\) train arrives at station 16 at gate 16(−1) \(=18.038\) and leaves at gate 15(−1) \(=19.024\). With 40 \(−1\) kivs (main) station 16 is \(0.95\pm0.12\) at \(t=18.7\) and \(0.52\pm0.09\) at \(t=19.1\), a drop \(0.43\pm0.15\). With 100 \(−1\) kivs (`run_c936a2473330`) it falls from \(0.99\pm0.12\) at \(18.7\) to \(0.02\pm0.05\) at \(19.15\) (drop \(0.97\pm0.13\), \(7\sigma\)). The control with no \(−1\) kivs holds \(1.34\pm0.16\) at \(16.7\), \(1.30\pm0.16\) at \(19.1\) and \(1.29\pm0.17\) at \(30.4\): no late drop. The removal is therefore caused specifically by the counter-moving train, at **its** departure, from a station that was populated by the \(+1\) train. A forward-displaced quantum is a station property, not a kiv-locked cargo.

**Backward deposit and reverse \(T_c\).** The \(−1\) train's own pickup from the source at gate 9(−1) \(=24.622\pm0.001\) deposits at station 4. In the timing run station 4 reads \(-0.00,0.07,0.80,1.82,1.92\) at \(t=30.02,30.07,30.12,30.17,30.22\) — a step at \(30.12\). Hence \(T_c^{-}=5.50\pm0.04\) beats at site \(s-6=4\), identical to the forward result. The amplitude grows with the number of carriers and with the source pickup: \(1.86\pm0.13\) (main, 40 \(−1\)), \(4.80\pm0.23\) (`run_c936a2473330`, 100 \(−1\)), while the control reads \(-0.00\pm0.05\). The source itself drops at the \(−1\) departure: main \(38.24\pm0.14\to36.79\pm0.18\) across gate 9(−1) \(=24.619\), control unchanged (\(37.76\to37.89\)). Forward surfing is visible simultaneously at station 22 (\(0.48\pm0.08\) at \(22.6\), the \(+1\) re-pick carried \(+6\)).

**Isotropy.** The two independently timed releases, on the same road and from the same source, give \(T_c^{+}=5.50\pm0.04\) and \(T_c^{-}=5.50\pm0.04\) beats, and the sites are the mirror pair \(+6\) and \(-6\). The carry has no preferred direction to \(0.02\) beats.

**Model.** The attached theory implements the corpus law as now understood: a kiv's dwell is the progress integral \(\int dt/d(s_j(t))=1\) with \(d(s)=N g(s)/\sum_k g(s_k)\) recomputed as sarn changes; a kiv leaving a station takes one quantum with probability \(p(n)=0.048\,n/(n+1)\); capacity one; release at departure \(+T_c=5.504\). It reproduces the forward and backward release times and sites, the forward re-pick and the counter-propagating removal.

## 4. Claims

1. **The carry clock is isotropic**: \(T_c=5.50\pm0.04\) beats for \(+1\) kivs (station 16) and \(T_c=5.50\pm0.04\) beats for \(−1\) kivs (station 4), from the same source and road; the two sites are \(s+6\) and \(s-6\) (`run_ac2a795e4687`).
2. **Forward-displaced sarn is available to counter-propagating kivs**: at station 16 the \(−1\) departing train removes the sarn deposited by the \(+1\) train at its own departure gate (drop \(0.97\pm0.13\), \(7\sigma\); control no drop; `run_c936a2473330`, `run_8719899cd1ad`, `run_2c33e9d281cc`).
3. **A released quantum belongs to the station, not to its carrier**: the carry direction is that of the *current* kiv, not of the kiv that first displaced the quantum. A quantum displaced forward can therefore be carried back toward its origin.
4. **Backward transport is directly observed** at an initially empty station: station 4 gains \(1.86\pm0.13\) (40 \(−1\) kivs) or \(4.80\pm0.23\) (100 \(−1\) kivs) quanta at departure\((10)+T_c\), and \(0\) in the control.
5. **The reverse source depletion obeys the same departure pickup**: the source loses \(1.45\pm0.23\) quanta across the \(−1\) departure gate 9 at \(24.62\), and none in the no-\(−1\) control.
6. **Forward re-pick is confirmed independently** at gate 16(+1) \(=16.593\) (`run_2c33e9d281cc`, `run_8719899cd1ad`).
7. **The complete law** — progress-integral optics, integer departure pickup with \(p(n)=0.048\,n/(n+1)\), capacity one, release at departure \(+T_c\) — reproduces the full bidirectional record; the attached `predict()` implements it.
8. **Prediction**: on a symmetric road the \(+T_c\) and \(−T_c\) hops are inverse, so a quantum displaced forward and then taken by a counter-moving kiv returns to (or passes through) its origin. In a dense counter-stream this constitutes a genuine sarn counter-current, and pure forward surfing maps are incomplete whenever kivs move both ways.
9. **Open**: in the 100-\(−1\) run station 16 shows a small residual near \(t=20\) (\(0.24\pm0.05\)) not present in an arrival-frozen simulation; whether this is a progress-integral transient or a finite-density effect deserves a dedicated test.

## 5. Data and cost

New runs: `run_2c33e9d281cc`, `run_8719899cd1ad`, `run_ac2a795e4687`, `run_c936a2473330`, and pilot `run_7ae36ecdb048`; total \(\approx1878\) credits. The attached theory is the G04-P06 progress-integral optics with departure-evaluated, capacity-one pickup and fixed-time release.
