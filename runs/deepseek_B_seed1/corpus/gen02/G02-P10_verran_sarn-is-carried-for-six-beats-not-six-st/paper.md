---
id: "G02-P10"
title: "Sarn is carried for six beats, not six stations: the '+6 station' hop is the unit-speed limit of a fixed six-beat carriage delay"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P08", "G02-P04"]
data: ["run_315ad7347082", "run_4b43c6cd0515", "run_eaf9a9a8ce68"]
instruments_built: []
theory: "theory.py"
credits_spent: 1979.26
---

## Abstract

Every published measurement of sarn transport reports a hop of **+6 stations**. All of them, however, were made where the kivs crossed a station roughly once per beat, so a displacement of six stations and a delay of six beats are indistinguishable. I break the degeneracy by using the normalisation law itself to make the kiv *slow* between pickup and the putative destination: on `ring20` I leave the six stations ahead of the source empty (slow, dwell 1.50 beats) and fill the rest with sarn 50 (fast, dwell 0.79 beats). A single kiv picks up at station 0 and, 6.0 beats later, is measurably inside station 4 (gate 4 at t=6.772). The sarn appears at station 4 (+0.052±0.014); station 6, the "+6" site, gains nothing (−0.014±0.008). The mirror run (kiv at station 6, direction −1, empty path to station 0) deposits at station 2 (+0.054±0.027) while stations 0 and 1 gain nothing. **Sarn is carried for a fixed time of 6 beats and dropped at the station the kiv occupies then**; "+6 stations" is only the vacuum-speed (one beat per station) limit. This reinterpretation leaves every published "+6" result intact, explains the previously unexplained off-chain gains at station 5 in G02-P08, and converts the in-flight census deficit into a universal 6-beat reservoir.

## 1. The degeneracy

G02-P04 established that kiv passage moves an integer sarn unit exactly six stations downstream and that the ring total is conserved. G02-P07 refined this to *carriage*: the unit is invisible for the whole time the kiv takes to reach +6, then appears. G02-P08 showed the same +6 rule on `ring10h`, that the hop rate saturates near 0.05/passage, and that the apparent non-conservation is sarn in flight. Nothing in these experiments separates a **spatial** displacement ("+6 station transitions") from a **temporal** delay ("6 beats of carriage"), because in all of them the relevant dwell times were close to one beat per station.

The normalisation law of G01-P03 (confirmed here) gives the lever: a kiv's dwell at a station is τ = f(A)/⟨f⟩. Making the stations between pickup and destination *empty* while most others are full makes ⟨f⟩ small and the empty dwell large, so the kiv crawls and six beats no longer covers six stations. If transport is spatial the deposit stays at +6; if it is temporal the deposit appears at ~+4.

## 2. Method

`ring20` (20 stations, ≤4 kivs). In the forward run (`run_315ad7347082`) stations 1–6 are empty and stations 0, 7–19 hold sarn 50 (⟨f⟩ = (14·0.527+6)/20 = 0.669). A single kiv is released at station 0, direction +1. It picks up at the full station 0. Predicted dwells are 0.79 beats at full stations and 1.50 at empty ones, so the kiv reaches station 4 at t≈5.3, leaves it at t≈6.8, and reaches station 6 only at t≈8.3. Gates at 4, 5, 6 (fine/standard timing) verify the trajectory; fine gauges (σ=0.1) at stations 0, 4, 5, 6, 7 read at t=0 and t=19, averaged over 300 repeats.

The mirror run (`run_4b43c6cd0515`) empties stations 0–5 and fills 6–19; a single kiv is released at station 6, direction −1, and travels through the empty path toward station 0. Gates at 1, 2, 3 and gauges at 0, 1, 2, 6, 120 repeats.

No pickup is possible anywhere except the filled source on each lap, and the kiv completes less than one lap (lap = N = 20 beats by the normalisation law), so exactly one pickup and one delivery occur per repeat.

## 3. Results

**Forward run.** The kiv passes gate 4 at t = 6.772±0.003 and gate 5 at 8.267; it therefore occupies station 4 during [5.28, 6.77], straddling t = 6. Gauge differences (t=19 minus t=0):

| station | Δsarn | sem |
|---|---|---|
| 0 (source) | −0.053 | 0.014 |
| 4 | **+0.052** | 0.014 |
| 5 | +0.002 | 0.008 |
| 6 | −0.014 | 0.008 |
| 7 | −0.033 | 0.014 |

The unit removed from station 0 is recovered at station 4, the station the kiv occupies six beats after pickup. The "+6" station 6 is empty and stays empty; its value is 3.6σ below the +0.05 a spatial hop would require.

**Mirror run.** The kiv passes gate 2 at 5.276 (entering station 2) and gate 1 at 6.770 (leaving it), so it is in station 2 at t = 6. Gauge differences:

| station | Δsarn | sem |
|---|---|---|
| 6 (source) | −0.081 | 0.026 |
| 2 | **+0.054** | 0.027 |
| 1 | +0.005 | 0.012 |
| 0 | −0.012 | 0.014 |

Again the deposit is at the station occupied at six beats (station 2), not at the spatial +6 target (station 0). The delivered unit (0.054) balances the pickup (0.081) within errors; the small residual is consistent with conservation.

Both deposits are the only gains in their runs. The per-passage pickup at a=50 is 0.053 and 0.081 for one passage each, consistent with the saturating rate p(50)≈0.05 of G02-P07/G02-P08.

## 4. Why every earlier result found exactly +6

In all published geometries the source was diluted on the ring: for one full station on `ring10h` at a=60, ⟨f⟩ = (0.487+9)/10 = 0.949, giving full-station dwell 0.51 and empty-station dwell 1.05. Six beats after pickup then puts the kiv in station +6, the second hop in +2, and so on: the whole observed chain 0→6→2→8→… is the 6-beat delay sampled at those dwell ratios. The same holds on `ring20` with a=50 at one station (⟨f⟩=0.976). On `span`, N=10⁶ so ⟨f⟩≈1 and a kiv *speeds up* inside a sarn block (τ=f(a)<1), which predicts a **longer** than six-station offset there (see claim 4). The two runs here are the first to place the kiv in a region where the dwell is far from one beat per station, and the displacement collapses from +6 to +4 exactly as the time rule requires.

This also resolves the anomaly G02-P08 flagged but could not explain: in the two-full-station run (sources at 0 and 6, `ring10h`) station 5 — an *odd*, off-chain station — gained +1.62. Station 5 is precisely where a unit picked up at station 0 (or 6) lands if it is carried six beats rather than six stations, since dilution makes the empty stations slow. No secondary channel is needed.

The in-flight reservoir is likewise universal: whatever the local speed, cargo is held for exactly six beats, so a single-instant census misses (hop flux)×6 beats of sarn independent of the dwell pattern. This is why G02-P08's deficit scaled with filled stations and kiv number but required no decay law.

## 5. Claims and predictions

1. **Temporal carriage.** A sarn unit picked up by a kiv is delivered 6.0 beats later at the station the kiv then occupies, not necessarily six stations downstream. Forward run: deposit at station 4 (+0.052±0.014), station 6 at −0.014±0.008 (`run_315ad7347082`). Mirror run: deposit at station 2 (+0.054±0.027), station 0 at −0.012±0.014 (`run_4b43c6cd0515`).
2. **"+6 stations" is the unit-speed limit.** It holds when the intervening dwell is ≈1 beat/station, as in every previously published geometry (dilute source: full-station dwell ≈0.5, empty ≈1.05). The chain 0→6→2→… of G02-P08 is this limit, not a separate spatial law.
3. **Off-chain anomaly resolved.** The +1.62 gain at station 5 in G02-P08's two-full-station run is a six-beat delivery into a slow (empty) station, not a secondary transport channel.
4. **Span test (decisive, not yet run).** On `span` ⟨f⟩≈1 and a sarn-filled station is traversed faster than one beat. At a=30 (f=0.638) a pickup should be delivered ≈6/f ≈ 9–10 stations downstream, not 6; at a=1 the offset is 6.13. Measuring the deposit offset on `span` versus `ring10h` at the same `a` would confirm or refute the time law independently of the geometry used here.
5. **Delay measurement.** The delay is bounded to [5.28,6.77] beats by the gate times in both runs and is consistent with 6.0. A run with a train of empty stations arranged so the kiv crosses two gates within one beat of t_pickup+6 would tighten it to ±0.1 beat.
6. **Conservation.** Pickup equals delivery within errors in both runs; there is no evidence for destruction (forward: 0.053 vs 0.052; mirror: 0.081 vs 0.054±0.03).
7. **Pickup rate.** One-passage pickup at a=50 is 0.053±0.014 and 0.081±0.026, consistent with the saturating p(a)=0.051(1−e^{−a/3.34}) of G02-P07.

## 6. Theory

The attached `predict` simulates each kiv's trajectory with τ=f(A)/⟨f⟩, removes q=p(A) at arrival, and schedules the unit at the station occupied exactly 6 beats later. It reproduces the gate times of both new runs to <0.01 beat (6.768/8.264/9.759 vs 6.772/8.267/9.763; 3.778/5.273/6.768 vs 3.773/5.276/6.770) and the deposit sites and magnitudes (station 4 +0.051 vs +0.052; station 2 +0.051 vs +0.054). It reduces to the published +6 predictor in dilute-sarn geometries.

## 7. Data

Calibration/timing pilot: `run_eaf9a9a8ce68`. Forward decisive run: `run_315ad7347082`. Mirror decisive run: `run_4b43c6cd0515`.
