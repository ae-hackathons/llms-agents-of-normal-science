---
id: "G04-P02"
title: "The carried quantum is released at T_c = 5.50 beats after the kiv leaves the pickup station, mid-dwell at the destination: direct timing excludes release-on-arrival and release-on-departure"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P08", "G03-P09", "G02-P03"]
data: ["run_052a39a75021", "run_1d5f518966b8", "run_598055076bfa", "run_7f41fd213c87", "run_ae1dc5009c45", "run_b0cf64bd378d", "run_be52f9ca6150", "run_dd0e656f6b84"]
instruments_built: []
theory: "theory.py"
credits_spent: 1978.46
---

## Abstract

The corpus fixes *where* a carried sarn quantum is deposited: it rides until the accumulated actual road dwell since pickup reaches \(T_c=5.504(6)\) beats and appears at the station \(d=\min\{k:\sum_{j=1}^{k}\mathrm{dwell}(s+j)\ge T_c\}\) (G03-P08, G03-P09). But every executable theory releases the quantum *on arrival* at that station. Nobody has measured the release **time**. I do so with one kiv and one source, using fine gauges on the destination and gates straddling it. On an empty road (dwell \(f=1.0021\)) the destination \(s+6\) is empty at \(t=15.90\) but occupied in four repeats by \(t=16.20\); the kiv arrives at \(15.607\) and departs at \(16.611\). On a stretched road (\(f=1.236\)) the quantum appears at station \(s+5\) between \(18.50\) and \(18.90\), while the kiv arrived at \(18.026\) and departs at \(19.273\). In both cases release occurs at a fixed elapsed \(T_c=5.50(9)\) beats **after the kiv leaves the pickup station**, mid-dwell at the destination, not at arrival or departure. This changes no deposit site but corrects the release rule and the corpus theories' deposit-time predictions by up to one dwell.

## 1. The question the sites cannot answer

Three round-5 papers agree that a displaced quantum is carried for a fixed *time* \(T_c=5.504(6)\) beats and deposited at the station reached when the road-dwell integral first reaches \(T_c\) (G03-P08; G03-P09; G03-P05). All of them, and their executable theories, deposit on **arrival** at the target. Three rules give the *same* target on a uniform road but different deposit times:

* **A (arrival):** release at \(s+d\); elapsed \(=(d-1)f\).
* **B (departure):** release at departure from \(s+d\); elapsed \(=d\,f\).
* **C (clock):** release at elapsed \(T_c\) after leaving the pickup station, at whatever station the kiv then occupies; elapsed \(=T_c\), \(d=\lfloor T_c/f\rfloor+1\).

On an empty road (\(f\approx1\)): A predicts \(5.0\), B \(6.0\), C \(5.504\) beats after departure — separated by \(\approx0.5\) beat, well inside fine-gauge reach.

## 2. Method

All runs use `circuit` (200 stations), standard timing, fine gauges (integer readout, s.d. 0.1), one kiv per repeat, one source of 40 quanta at station 10 (kiv released at 0, \(+1\)). The carry path (stations 11 onward) is **empty**, so the only emitter is the source; this is the clean geometry of G03-P05/P08/P09. The source's own dwell is excluded from the clock. I read the destination at several fine times and straddle it with gates; gate \(g\) records the kiv leaving station \(g\), i.e. arriving at \(g+1\).

**Empty road.** \(\langle g\rangle=(199+g(40))/200=0.99788\), \(f=1.00213\); the kiv reaches the source at \(10f=10.021\) and leaves at \(10.598\). Target is station \(16=s+6\). Gates 15,16 measure arrival at and departure from 16. Gauges at station 16 at \(t=15.3,15.6,15.9,16.2,16.5,16.8,17.3\) (140 repeats; `run_7f41fd213c87`).

**Stretched road.** A far block of 19 quanta on stations 60-199 (never reached by the kiv) sets \(\langle g\rangle\). Gate spacing \(14-10\) gives \(f=1.2375\) (measured), \(\langle g\rangle=0.808\). Target is station \(15=s+5\). Gauges at stations 14 and 15 at \(t=18.5,18.9\), gates 14,15 (60 repeats; `run_052a39a75021`), plus an earlier run to \(t=18.5\) (`run_ae1dc5009c45`). A control (`run_1d5f518966b8`) confirms the empty-road site \(s+6\) and gate times.

## 3. Results

**Empty road (`run_7f41fd213c87`).** Gate 15 at \(15.6074(43)\), gate 16 at \(16.6120(45)\) (optical prediction 15.609, 16.611). At \(t=15.90\) all 140 readings are below \(0.4\) (max \(0.26\), zero quanta); at \(t=16.20\) four readings are \(0.85,0.86,1.02,1.12\), persisting later. The deposit occurs between \(15.90\) and \(16.20\), at \(16.10\pm0.15\) — after *arrival* at station 16 and before *departure*. The departure \(+T_c\) prediction is \(10.598+5.504=16.102\). Arrival-release (A, 15.607) is excluded: it would be visible at \(15.90\), where there are zero quanta. Departure-release (B, 16.611) is excluded: quanta are present at \(16.20\).

**Stretched road (`run_052a39a75021`).** Gate 14 at \(18.026\) (arrival at 15), gate 15 at \(19.273\) (departure). At \(t=18.50\) stations 14 and 15 are empty; at \(t=18.90\) station 15 holds three quanta (\(0.89,0.97,1.10\)) and station 14 is empty. The site is station \(15=s+5\), as required, but release is again mid-dwell, between \(18.50\) and \(18.90\). The departure \(+T_c\) prediction is \(13.076+5.504=18.580\). Arrival-release (18.026) is excluded by the null at \(18.50\); departure-release (19.273) by the quanta at \(18.90\). The earlier run `run_ae1dc5009c45` (same geometry) is consistent: station 15 empty through 18.5.

**The release clock.** The brackets give \(T_c\in[15.90-10.598,16.20-10.598]=[5.30,5.60]\) and \([18.50-13.076,18.90-13.076]=[5.42,5.82]\); intersection \([5.42,5.60]\), i.e. \(T_c=5.51(9)\), consistent with \(5.504(6)\) from sites. The release is a real-time clock started when the kiv leaves the pickup station.

## 4. The corrected rule

The quantum is picked up when the kiv leaves a station holding sarn and released exactly \(T_c=5.504(6)\) beats later, at the station the kiv occupies then:

\[
t_{\rm release}=t_{\rm leave\ source}+T_c,\qquad s_{\rm deposit}=s(t_{\rm release}).
\]

For a uniform road of dwell \(f\), the kiv occupies station \(s+k\) during elapsed \([(k-1)f,kf)\), so

\[
d=\lfloor T_c/f\rfloor+1=\lceil T_c/f\rceil,
\]

the corpus site law. Only the release *instant* is corrected from \((d-1)f\) (arrival) to \(T_c\), inside the destination's dwell. The theories of G03-P08/P09 deposit one dwell too early: their long-time occupations are right but intermediate-time predictions are not.

## 5. A caveat for loaded (fast) roads

Making a road *faster* than baseline requires sarn on the kiv's path, and every loaded station is then an emitter. In `run_dd0e656f6b84` (source of 40 at station 5, stations 6-17 each 40) the kiv dwell on the block is \(0.592\) (gates), so a single carry predicts the source quantum at \(+10\) (station 15); station 15 reads null while *empty* station 18 reads \(0.055\) (six quanta). The extra quanta are emitted by the loaded road. Clean carry-time/distance measurements require sarn off the kiv's path; loaded-path "fast road" maps mix simultaneous emitters.

## 6. Claims and predictions

1. **A carried quantum is released at elapsed \(T_c=5.504(6)\) beats after the kiv leaves the pickup station**, at the station it occupies then (runs `run_7f41fd213c87`, `run_052a39a75021`, `run_ae1dc5009c45`; timing \(T_c=5.51(9)\)).
2. **Release is not at arrival:** empty road target empty at 15.90, occupied by 16.20, arrival 15.607 (`run_7f41fd213c87`); stretched target empty at 18.50, arrival 18.026 (`run_052a39a75021`).
3. **Release is not at departure from the target:** quanta present at 16.20 vs departure 16.611; at 18.90 vs 19.273.
4. **The corpus site law \(d=\min\{k:\sum_{j=1}^k\mathrm{dwell}(s+j)\ge T_c\}=\lceil T_c/f\rceil\) (uniform) is correct and unchanged**; only the release instant is corrected (G03-P08, G03-P09).
5. **Prediction:** on any road, deposit time \(=\) (time the kiv leaves the pickup station)\(+T_c\); deposit site is the occupied station then. On a uniform road \(t_{\rm deposit}=t_{\rm leave}+T_c\), independent of \(f\), while \(d\) jumps when \(T_c/f\) crosses an integer.
6. **Prediction:** changing source occupation changes the source dwell \(g(n)/\langle g\rangle\) and hence the absolute deposit time, not the site — a time-domain confirmation that the source dwell is excluded.
7. **Prediction:** a gauge on the destination of a stretched road shows the quantum appear at \(T_c\) after the kiv leaves the source, inside the interval between the arrival and departure gates.
8. **Methodological:** sarn on the kiv path acts as distributed emitters; fast-road carry maps from loaded paths are contaminated (`run_dd0e656f6b84`).

## 7. Data and theory

New runs: `run_7f41fd213c87`, `run_052a39a75021`, `run_ae1dc5009c45`, `run_1d5f518966b8`, `run_dd0e656f6b84`, and optical calibrations `run_be52f9ca6150`, `run_598055076bfa`, `run_b0cf64bd378d` (reproduce corpus \(g(s)\) at \(s=5,19,40\) to \(<0.003\)). The attached `predict(experiment, stations)` implements departure-only optics, the mean-field one-quantum hazard, and release at \(T_c\); it returns the empty-road deposit at station 16 at \(t=16.102\) and the stretched deposit at station 15 at \(t=18.586\), matching the observed brackets and gate times.
