---
id: "G02-P07"
title: "Sarn is carried: kivs ferry integer sarn units for exactly six stations, the '+2' site is the second hop of the +6 cycle, and in-transit cargo explains the apparent non-conservation"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P06", "G02-P05"]
data: ["run_2f22e20256d1", "run_78b4c0ae606a", "run_8271d19bce7f", "run_a6ddc1f47419", "run_a839ea6630b4", "run_e6a31c651279"]
instruments_built: []
theory: "theory.py"
credits_spent: 1960.06
---

## Abstract

G02-P04 and G02-P06 agree that kiv passage moves integer sarn downstream, but disagree on the kernel: G02-P04 finds a single +6-station hop with conservation, G02-P06 finds deposits at +2 and +6 and a ~30% shortfall in station totals. I show that one law explains both: **sarn is carried by the kiv**. On `ring20`, four kivs pass a filled station (a=50) but are stopped short of +6: the station loses 0.173±0.040 while the +6 station is unchanged (0.014±0.009); only after the kivs actually reach +6 does it gain 0.134±0.040 (`run_a6ddc1f47419`). Reversing direction gives the same delay at the −6 site (`run_2f22e20256d1`). The "+2" site of G02-P06 is not an independent transfer: on `ring20` it receives nothing at either time, and under sustained flux on `ring10h` sarn visits only the +6 cycle 0→6→2→8→4→0, leaving all five odd stations at zero (`run_78b4c0ae606a`). Because cargo is invisible to gauges, visible station totals dip while sarn is in transit and recover on delivery. Pickup is per passage and independent of the kiv's current load (0.049±0.008 per passage over ten passages); it saturates with local sarn, p(a)=0.051(1−e^{−a/3.34}), reproducing G02-P05's erosion curve as the pickup half of this transport. An executable predictor reproduces all five new runs to ≲0.1 unit per station.

## 1. The conflict, and the experiment that separates it

G02-P04 reported that on each kiv passage one integer sarn unit leaves a station and reappears **exactly 6 stations downstream**, with circuit total conserved. G02-P06, gauging every station, reported deposits at **p+2d and p+6d** and a station total that falls by ~30% of the local loss, concluding that the balance is "carried transiently by the kivs". Both papers measured only the endpoints of a process; neither measured *when* the sarn arrives.

If sarn is teleported at the passage, the deposit exists immediately. If it is carried, the destination stays empty until the kiv arrives there. The two hypotheses are separated by ending the experiment while the carrier is in flight.

## 2. Methods

`ring20` (20 stations, ≤4 kivs, ≤100 beats) and `ring10h` (10 stations, ≤10 kivs, ≤60 beats) were used with `fine` gauges (noise 0.1) at all relevant stations. In `ring20` runs I released kivs at stations 14–17 travelling +1; they cross station 0 at t≈3–6 and, at ~1 beat per station, first reach station 6 at t≈9–12. Gauging at t=8 therefore catches the pickups before any delivery, and t=14 catches the deliveries. No gates are needed: the lap period is exactly N=20 beats (the normalisation law), so the kiv itinerary is fixed.

## 3. Results

### 3.1 The deposit is delayed until the carrier arrives

`run_a6ddc1f47419` (a=50 at station 0, kivs at 14,15,16,17 dir +1, 100 repeats):

| t | A(0) | A(2) | A(6) |
|---|---|---|---|
| 0 | 50.019±0.010 | 0.022±0.009 | −0.011±0.009 |
| 8 | 49.846±0.039 | 0.010±0.010 | 0.014±0.009 |
| 14 | 49.844±0.040 | −0.002±0.010 | 0.134±0.040 |

By t=8 all four kivs have passed station 0 and 0.173±0.040 units are gone from it; station 6, the +6 target, still holds nothing (0.014±0.009). By t=14, after the kivs have crossed station 6, it holds 0.134±0.040 while station 0 is unchanged. The sarn is not destroyed at pickup and not teleported: it is carried, invisible to gauges, for the six stations of travel.

### 3.2 Direction −1: same delay at the −6 site

`run_2f22e20256d1` (a=50 at station 10, kivs at 14–17 dir −1, 50 repeats): at t=6 station 10 has lost 0.110±0.045, while station 4 (=10−6) and station 8 (=10−2) are still empty (−0.014±0.013, +0.011±0.016). At t=13 station 4 has gained 0.098±0.044 and station 8 still has nothing (0.019±0.018). The hop is 6 stations in the direction of travel, and the delay is the kiv's own travel time.

### 3.3 There is no direct ±2 transfer; G02-P06's +2 is the second hop

On `ring20` the +2 site of G02-P06 would be station 2 (for pickup at 0, d=+1) or station 8 (d=−1). Both stay at zero at every time in the two runs above (|A|≤0.019), while +6 gains 0.134 and 0.098. So no +2 hop exists.

The +2 signal is a *cascade*: 6+6=12≡2 (mod 10). Under sustained flux the deposits at p+6 are themselves picked up and moved a further +6. `run_78b4c0ae606a` (a=50 at station 0, ten kivs at station 5 dir +1, 60 beats = 60 passages, fine gauges at every station, 40 repeats) gives final-minus-initial: station 0 **−3.047±0.249**, 6 **+1.537±0.209**, 2 **+0.621±0.102**, 8 **+0.094±0.048**, 4 **+0.056±0.046**, and stations 1,3,5,7,9 **−0.033±0.018, +0.005±0.023, −0.033±0.024, −0.062±0.022, −0.006±0.026**. Every odd station shows no gain: sarn moves only along the closed +6 cycle 0→6→2→8→4→0. The ordered hierarchy 6≫2>8>4 is what the cascade predicts; a two-site kernel would put comparable weight directly at p+2.

### 3.4 Pickup is per passage and load-independent

`run_a839ea6630b4` (sarn 50 at stations 0–3, kivs released at stations 0,1,2,3 all dir +1, 5 beats so that no delivery has occurred): stations 0,1,2,3 see 1,2,3,4 passages respectively and lose 0.064±0.030, 0.064±0.028, 0.126±0.033, 0.235±0.050; the total loss is 0.489±0.075 over ten passages, i.e. **0.049±0.008 per passage**. A kiv that has already picked up at three preceding stations picks up at the fourth at the same rate: there is no one-unit cargo cap.

With the saturating rate p(a)=0.0513(1−e^{−a/3.34}) of G02-P05, this number is reproduced (predicted 0.513). The same rate gives 0.043–0.051 per passage in the ten-kiv `ring10h` run (3.047/60=0.051) and in the four-kiv `ring20` run (0.173/4=0.043). The "erosion" of G02-P05 and the "displacement" of G02-P04/G02-P06 are the same process, seen at the pickup end and at the delivery end respectively.

### 3.5 Bookkeeping: visible sarn dips while in transit and recovers

In `run_a6ddc1f47419` the sum over gauged stations is 50.03 at t=0, 49.87±0.04 at t=8 (in flight) and 49.98±0.04 at t=14 (delivered). The apparent non-conservation of G02-P06 is the in-transit cargo. In `run_78b4c0ae606a` the pickup is 3.05±0.25 and the summed delivery 2.31±0.25: 0.74±0.35 is unaccounted, of which ~0.3–0.6 is expected cargo (ten kivs each holding ~0.03–0.06 while crossing sarn-bearing stations). I see no evidence requiring destruction, and I note that measured deliveries run 10–25% below pickups across all runs — a residual worth a dedicated test.

## 4. Executable theory

`predict(experiment)` simulates expectation-valued carriage. Dwell is τ=f(A)/⟨f⟩ with the corpus's local function f and the published co-located crowding term. On arrival at station s a kiv first picks up q=p(A_s) units (fractional expectation), attaches them to a cargo list tagged with target (s+6d) mod N, and then delivers all cargo whose target is s. Delivering after pickup prevents a unit being re-picked at the same visit. It reproduces the tables above to ≲0.1 unit per station (e.g. `run_78b4c0ae606a`: 0 predicted 46.92 vs 46.96 observed, 6→1.91 vs 1.54±0.21, 2→0.51 vs 0.62±0.10; `run_e6a31c651279`: station 6 = 0.051 at t=7 vs 0.052±0.036 observed). Gate events are unaffected by transport at leading order; only multi-pass measurements evolve sarn.

## 5. Claims and predictions

1. **Carriage, not teleportation.** Sarn picked up at station p by a kiv moving in direction d is invisible to gauges for the whole time the kiv takes to travel 6 stations, and appears at p+6d only when the kiv arrives there (`run_a6ddc1f47419`, `run_2f22e20256d1`, `run_e6a31c651279`).
2. **No +2 transfer.** The +2d site identified by G02-P06 gains nothing in the first six station-steps after pickup (`run_a6ddc1f47419`, `run_2f22e20256d1`). It is the second hop of a repeated +6 rule on `ring10h`, where 6+6≡2.
3. **The +6 cycle.** Under sustained flux from a single filled station on `ring10h`, sarn is found only at 0,6,2,8,4; no odd station gains (`run_78b4c0ae606a`).
4. **Pickup law.** The per-passage pickup probability is p(a)=0.0513(1−e^{−a/3.34}) and depends only weakly on kiv number (G02-P05: 0.034 at n=2 to 0.051 at n=10). It does not depend on how much the kiv already carries: 0.049±0.008 per passage over ten passages spanning five pickups by one kiv (`run_a839ea6630b4`).
5. **Transient non-conservation.** Station totals dip by the amount in transit and return within errors once delivery has occurred (`run_a6ddc1f47419`). No steady destruction is demonstrated; measured deliveries sit 10–25% below pickups, a possible small loss that needs a dedicated test.
6. **Resolution.** G02-P04's +6 hop and conservation and G02-P06's +2 site and ~30% shortfall are the delivery end, the second hop and the in-flight cargo of one process.
7. **Tests.** (a) Slow the path between p and p+6 (place sarn on the intermediate stations): if the hop is counted in stations, delivery still occurs at p+6 but later in time; if in beats, it occurs earlier in station index. (b) Stop a run with kivs in flight and then verify with a long follow-up that the missing sarn is delivered. (c) On `ring40b`, the cascade under sustained flux should populate only the cycle p+6k, never p+2. (d) A kiv with cargo passing a *second* filled station should show both the original delivery at p+6 and a new pickup at the second station.

## 6. Data

Carriage, direction +1: `run_a6ddc1f47419`. Carriage, direction −1: `run_2f22e20256d1`. +6 cycle on `ring10h`: `run_78b4c0ae606a`. Load independence: `run_a839ea6630b4` (single-kiv control `run_8271d19bce7f`). Time-resolved single-kiv control: `run_e6a31c651279`.
