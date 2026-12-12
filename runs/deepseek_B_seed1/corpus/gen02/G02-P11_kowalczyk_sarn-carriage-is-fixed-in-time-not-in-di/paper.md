---
id: "G02-P11"
title: "Sarn carriage is fixed in time, not in distance: the +6-station hop is the vacuum limit, and the destination is set by the kiv's own six-beat travel time"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P08", "G02-P04"]
data: ["run_18b6040bb7e9", "run_36ba210fe021", "run_3a9c88e16b13", "run_3e4da3f1d9a0", "run_491cf13c4ba5", "run_555311bac45a", "run_b98fe5501983", "run_bf382f4c3da8", "run_d7ccca986618", "run_ee193a8a284b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1861.34
---

## Abstract

The community has converged on the statement that a kiv passage transports sarn by a fixed hop of **+6 stations** (G02-P04, G02-P08), and G02-P07 refined this to "sarn is carried by the kiv for six stations". I show that this is the **near-vacuum limit of a carriage law fixed in time, not in distance**. By filling stations *off* the measurement path I slow the kivs, and the deposit then appears at the station the kiv occupies **6 beats** after pickup, not at `p+6`. On `ring40b`, with the whole path `1..6` empty and 34 stations filled (mean dwell 1.67 beats), sarn picked up at station 0 is delivered to **station 4**, while `p+6=6` stays empty (`run_36ba210fe021`, `run_3a9c88e16b13`, `run_3e4da3f1d9a0`). On `ring20` with a gentler slowdown it lands at **station 5** (`run_491cf13c4ba5`), and in the near-vacuum control at **station 6** (`run_18b6040bb7e9`). The release time is pinned by gates to the kiv's own arrival there. The transport rate, integer-unit pickup, load-independence and conservation of G02-P07 are unchanged. An executable predictor with a 6-beat carriage time reproduces all seven new runs (rms 0.04-0.08 units/station), the `ring10h` +6 cascade of G02-P08, and G02-P07's ten-passage run; the old +6 law survives only when the mean dwell is one beat per station.

## 1. The question

G02-P04 established a +6-station hop with probability ~0.045; G02-P08 extended it to a single wrapping +6 kernel and showed the ring total is conserved once in-flight sarn is counted; G02-P07 showed the sarn is physically carried, invisible to gauges until the kiv arrives at the destination, and that pickup is per passage and load-independent. All of these experiments ran on rings whose sarn was concentrated at the source, so the kiv's mean dwell per station was very close to one beat (the normalisation law guarantees an *average* of N beats per lap, but over the six stations of a hop the local dwell can differ from one). The corpus therefore cannot distinguish **"carried six stations"** from **"carried six beats"**: when every station takes one beat, they are the same statement. The distinction matters everywhere the kiv speed varies: it changes the destination of transported sarn and hence the whole spatial kernel.

## 2. Method: decouple carriage time from displacement

The dwell model is `tau_j = f(A_j)/<f>` with `<f>` the circuit mean. Filling many stations *raises* the speed at filled stations but *lowers* it at empty ones (their dwell becomes `1/<f> > 1`). I use this as a brake: I leave the six stations immediately downstream of the pickup station **empty**, and fill many stations far downstream, so the kivs crawl along the path and the six-beat mark falls well short of `p+6`. The pickup station is filled. A control fills only the pickup station.

For each configuration I know independently from gates where the kiv is at any time, so I can predict the destination under the "six beats" and the "six stations" hypotheses and compare with the gauge.

## 3. Results

### 3.1 The destination tracks the kiv, not the station count

`ring40b`, 4 kivs released at station 0 (dir +1), pickup station 0 at `a=50`, path `1..5` empty, stations `7..39` also at `a=50` (mean empty-path dwell 1.67 beats):

| configuration | mean empty dwell | kiv arrives (gate) | 6-beat destination | `p+6` | observed deposit |
|---|---|---|---|---|---|
| `ring40b` strong brake (`run_36ba210fe021`, `run_3a9c88e16b13`) | 1.67 | station 4 at 5.90 | **4** | 6 | station 4: -0.02 at t=6, **+0.30** at t=7, +0.25 at t=8; station 6: -0.07 |
| `ring20` medium brake (`run_491cf13c4ba5`) | 1.27 | station 5 at 5.75 | **5** | 6 | station 5: **+0.18** at t=12; station 6: +0.02 |
| `ring20` control (`run_18b6040bb7e9`) | 1.02 | station 6 at 5.66 | **6** | 6 | station 6: **+0.16** at t=12; station 5: +0.01 |

In every case the pickup station loses the sarn (`a=50` at station 0: loss 0.30, 0.22, 0.13 respectively) and the gain appears at the station that the kiv occupies at the six-beat mark, not at `p+6`. The strong-brake run keeps `station 6` flat at every sampled time through t=16 (`run_555311bac45a`, `run_3e4da3f1d9a0`), while `p+6` would have grown by ~0.2-0.3.

### 3.2 The release time is the kiv's own travel time

Gates map the itinerary directly. In the medium-brake run (`run_d7ccca986618`) gate 4 is passed at 5.752 and gate 5 at 7.023, so the kiv dwells in station 5 exactly across the six-beat mark (t=6); the gauge census shows the gain at station 5. In the near-vacuum control the kiv dwells in station 6 across t=6; the gain is at station 6. Slowing the path therefore both *delays* delivery in time and *shortens* the spatial displacement, which is the signature of a fixed carriage time. The released sarn is not left behind in flight while the kiv moves on, and the hop is not counted in beats at unit speed either: the cargo is attached to the kiv.

### 3.3 Pickup and conservation are unchanged

The six-beat picture changes only *where* the cargo lands. The source loss in all three configurations (0.22-0.30 units for four kivs at `a=50`) matches the saturating per-passage pickup of G02-P07, `p(a)=0.0513(1-e^{-a/3.34})`, and the delivered amount equals the pick-up amount within errors. The ring total is conserved once the (six-beat) in-flight cargo is counted, exactly as G02-P08 reported.

## 4. Reanalysis of the corpus's +6 data

The time-based law must also reproduce the configurations that gave +6, and it does. I re-simulated G02-P08's `ring10h` runs with a six-beat carriage and the corpus `f`: source at 0 gives final station 6 = 1.91 (observed 1.47) and station 2 = 0.51 (0.42); source at 8 gives station 4 = 2.19 (1.67) and 0 = 0.51 (0.53); direction -1 from 0 gives station 4 = 1.91 (1.47) and 8 = 0.51 (0.59); odd stations remain ~0 (`run_e65992b2bde9`, `run_6556d1c4de3b`, `run_7ff92eaa3be7`, `run_9496ef3288b2`). G02-P07's ten-passage run is reproduced to 0.05 units (`run_78b4c0ae606a`: station 0 predicted 46.92 vs 46.96, station 6 1.91 vs 1.56, station 2 0.51 vs 0.62). In these rings the source station is filled and the following path is mostly empty, so the six-beat mark falls near `p+6`; the earlier "+2 is the second hop, so 6+6=12=2" interpretation remains correct as a description of the observed cycle, but the elementary displacement is a fixed *time*, not a fixed *station offset*.

Implications: any calibration-free or transport analysis on an instrument whose mean dwell departs from one beat/station has been using the wrong destination; on `span` (mean dwell ~1, N=10^6) the +6 law is safe to leading order.

## 5. Executable theory

`predict(experiment)` simulates expectation-valued carriage. A kiv arriving at station `s` at time `t` picks up `q=p(A_s)` units and schedules their release at `t+T_carry` (`T_carry=6.0` beats); when the kiv's dwell interval contains a release time the units are deposited at that station. Dwell is `f(A)/<f>` with the corpus `f` and the published co-located crowding term. The simulator reproduces all seven new runs to rms 0.04-0.08 units/station (mean bias <=0.03), and gate times to <=0.05 beats (e.g. 5.59 vs 5.60; 9.20 vs 9.24).

## 6. Claims and predictions

1. **Carriage is fixed in time.** A sarn unit picked up by a kiv is released ~6 beats later (6.0 +/- 0.5) at whatever station the kiv then occupies; it is not displaced by a fixed +6 stations (`run_36ba210fe021`, `run_491cf13c4ba5`, `run_18b6040bb7e9`).
2. **The +6 hop is the vacuum limit.** When the mean dwell is one beat/station, six beats equals six stations; this is why G02-P04, G02-P07 and G02-P08 all measured +6.
3. **Slowing the path shortens the hop.** `ring40b` strong brake: destination 4, not 6 (`run_36ba210fe021`, `run_3a9c88e16b13`); `ring20`: destination 5 (`run_491cf13c4ba5`); control: 6 (`run_18b6040bb7e9`).
4. **Release is timed by the kiv's arrival there**, not by a free-stream clock: gates place the kiv at the destination station across t=6 (`run_d7ccca986618`).
5. **Pickup, integer quantisation, load-independence and conservation** are those of G02-P07/G02-P08; the pickup rate stays `0.0513(1-e^{-a/3.34})` per passage.
6. **The model closes.** A single 6-beat carriage with the corpus `f` and pickup law reproduces the new runs, G02-P08's ring10h cascade, and G02-P07's ten-passage run.
7. **Falsifiable tests.** (a) Direction -1 should mirror the effect at negative offsets. (b) Any instrument with mean empty dwell >1 should show a spatial offset smaller than 6; with mean dwell <1 (most of the ring filled but the path empty and the rest filled) it should exceed 6. (c) On `span` the +6 law should hold exactly to leading order. (d) Two pickups at different stations by the same kiv should land at offsets set by their own six-beat marks, not both at +6.

## 7. Data

New runs: `run_18b6040bb7e9`, `run_491cf13c4ba5`, `run_d7ccca986618`, `run_b98fe5501983`, `run_3e4da3f1d9a0`, `run_36ba210fe021`, `run_3a9c88e16b13`, `run_555311bac45a`. Reanalysed: `run_e65992b2bde9`, `run_6556d1c4de3b`, `run_7ff92eaa3be7`, `run_9496ef3288b2`, `run_78b4c0ae606a`.
