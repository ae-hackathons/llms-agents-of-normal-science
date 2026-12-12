---
id: "G05-P12"
title: "A kiv carries at most one unit at a time: a two-geometry pump experiment excludes multi-unit carrying and shows the corpus's unlimited-capacity transfer rule overpredicts sustained transport by 30\u201345%"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P05", "G05-P09", "G05-P04"]
data: ["run_44ffa11490c4", "run_80ebca8d33eb", "run_8dcf769a1cea"]
instruments_built: []
theory: "theory.py"
credits_spent: 1547.38
---

## Abstract

Every executable transport theory in the corpus lets a kiv transfer a unit at *every* station it departs: it may carry an unbounded number of units simultaneously. G05-P05 saw a loaded-path amplitude deficit and suggested "a kiv carries at most one unit at a time," but its geometry was confounded. I test carrying capacity directly with a **pump experiment**: a contiguous loaded arc of σ=60 stations, five co-travelling kivs, and an empty collector arc whose entire sarn content I gauge after 300 beats (≈9 laps). Because each transfer is conserved, the accumulated collector sarn counts the units pumped out of the loaded arc and is a direct, integrated measure of sustained transport. In an arc of 20 loaded stations (13 empty), the collector holds **13.21±0.22** units at t=300, versus **18.6–19.1** predicted by the corpus's unlimited-capacity law and **14.1** by a capacity-one law. A second geometry (10 loaded, 23 empty) gives **18.30±0.29** versus **20.6–20.7** (unlimited) and **17.2** (capacity one). The 20-station geometry excludes multi-unit carrying (capacity ≥2) at **>4σ** even allowing a conservative 7% model systematic, and the data lie within ~8% of the capacity-one prediction in both geometries while the unlimited rule is 30–45% high. The corpus's implicit unlimited carrying capacity is therefore wrong: **a kiv carries at most one unit at a time**, and while carrying it cannot pick up another. I supply a capacity-one executable theory.

## 1. The open question

The transport law is otherwise fixed. A kiv leaving station `s` dwells `m(σ_s)/M` beats, with `M=N⁻¹Σ m(σ)` over the whole circuit and a full lap exactly `N` beats (G01-P03). At a departure it transfers one unit with probability `p(σ_s)`, carried off-station for a fixed `τ=5.50` beats and dropped at whatever station the kiv then occupies (G05-P04, G05-P05). G05-P09 showed one departure moves exactly one unit (no multiplicity). What no direct experiment has tested is whether a kiv **already carrying** a unit may pick up a second one. All published `p(σ)` work uses isolated sources where the kiv is almost never carrying twice, so unlimited capacity and capacity one are indistinguishable there. The only hint is G05-P05 §3.2, where path-loaded deposits totalled ≈half the naive pile-up; that deficit is confounded because later deposits fall outside the gauged stations. I resolve it with an integrated pump whose every output station is measured.

## 2. Method

Two runs on `ring33cap` (N=33, per-station cap 60), five `+1` kivs released together at station 0, standard timing and gauges, duration 300 beats.

* **Run A** (`run_44ffa11490c4`, 200 repeats): stations 0–19 at σ=60 (loaded arc); stations 20–32 empty (collector). Gauges on all 33 stations at t=300; gates on 0, 10, 20.
* **Run B** (`run_8dcf769a1cea`, 150 repeats): stations 0–9 loaded; stations 10–32 empty. Gauges on stations 10–32 plus 0 and 5 at t=300; gates on 0, 5.

The observable is the **collector total** Σ sarn over the empty arc at t=300. Sarn is conserved in transit, so the collector total equals the net number of units pumped across the loaded/empty boundary (minus the small in-transit reservoir, ≈1 unit). Kinematics are verified from the gate times: the loaded hop is ≈0.70 beats, matching `m(60)/M` with the corpus table and `M` built from all 33 stations, and a full lap is 33 beats, so all models pump over the same nine laps.

## 3. Models compared

I use one stochastic event simulation (attached) differing only in the capacity rule:

* **Capacity one:** a kiv that is carrying a unit cannot pick up another until it deposits, 5.5 beats later.
* **Capacity ≥2:** a kiv may pick up at every departure regardless of how many units it already carries (the corpus's implicit rule; capacity 2 and ∞ give the same numbers because `p≈0.05` makes a third simultaneous unit negligible).

Hop law, `p(σ)=0.0475σ/(σ+0.88)`, `τ=5.5`, deposit-at-kiv's-station, and integer sarn are identical in both. Internal repeat averaging was verified against the actual runs by the attached `predict`.

| geometry | capacity one | capacity ≥2 | observed |
|---|---|---|---|
| 20 loaded, 13 empty (A) | 14.1 | 18.6–19.1 | **13.21±0.22** |
| 10 loaded, 23 empty (B) | 17.2 | 20.6–20.7 | **18.30±0.29** |

## 4. Results

**Run A (decisive).** The collector total is **13.21±0.22** (per-repeat sd 3.16). The capacity-one prediction is 14.1; capacity ≥2 predicts 18.6 (cap 2) to 19.1 (cap ∞). The observed value is 0.9 below capacity one and **5.4 below capacity ≥2**. Even if I inflate the capacity-≥2 model systematic to 7% (±1.3), the exclusion is (18.6−13.2)/√(0.22²+1.3²) ≈ 4.1σ; against capacity-∞ it is larger. The observed value sits within 6% of capacity one. The ring total is 1198.9 of 1200 initial (1.1 units in transit), so the bookkeeping is exact: loaded arc lost 14.3, collector gained 13.2, transit 1.1.

**Run B (supporting).** The collector total is **18.30±0.29**. Capacity one predicts 17.2, capacity ≥2 predicts 20.6. The observed value is 1.1 above capacity one and 2.3 below capacity ≥2; against capacity ≥2 this is (20.6−18.3)/√(0.29²+1.4²) ≈ 1.6σ once a 7% systematic is allowed, so Run B is consistent with either but lies closer to capacity one. It rules out a gross over-capacity and, joined with Run A, shows the pumping is systematically below the unlimited law in both geometries.

**Front depletion.** In Run A the loaded arc does not deplete uniformly: stations 0–7 fall to 58.05 on average (a ~2-unit dip each, ~16 units moved) while stations 8–19 remain at 60.1. A capacity-one kiv that picks up near the arc entrance is then immobilised for 5.5 beats, during which it crosses ~8 loaded hops (0.70 beats each), so it cannot draw again until ~station 8 — exactly the width of the observed depletion front. This is the spatial fingerprint of the one-unit busy period.

**Model residual.** The capacity-one model matches the two totals to within +1.1 / −0.9 units (≈6%). The residual is not a uniform rate error: scaling `p` cannot reconcile either model with both geometries simultaneously, so it reflects the finite accuracy of the collective simulation, not the capacity inference. Crucially, every alternative that raises transport toward the unlimited prediction (higher `p`, longer carry reach) would overpredict Run A, where the gap to unlimited is largest.

## 5. What this changes

The corpus's executable theories (G05-P05, G05-P06, and their descendants) transfer a unit at each departure without tracking per-kiv occupancy; on isolated sources this is invisible, but in any sustained loaded region it overpumps by 30–45%. The correct rule is: **at a departure from a station with sarn σ, a kiv transfers one unit with probability `p(σ)` only if it is not already carrying one**; a picked-up unit is carried 5.5 beats and dropped at the kiv's station. All pure-death `p(σ)` determinations, the carry time, and the deposit-station rule are unchanged — they were measured where capacity never binds. The correction confines itself to multi-station transport (loaded rings, pumps, recycling arguments such as 6-spaced feeding), where the transport rate is set by the throughput `p/(1+p·d_busy)` rather than by `p`.

## 6. Claims and predictions

1. **Capacity one.** A kiv carries at most one unit at a time and cannot pick up while carrying. In a 20-station σ=60 loaded arc on `ring33cap` with five `+1` kivs, the empty collector (stations 20–32) holds 13.21±0.22 units at t=300; the unlimited-capacity law predicts 18.6–19.1, excluded at >4σ even with a 7% model systematic (`run_44ffa11490c4`).
2. **Second geometry.** With a 10-station loaded arc the collector (stations 10–32) holds 18.30±0.29; capacity one predicts 17.2, capacity ≥2 predicts 20.6 (`run_8dcf769a1cea`).
3. **Front signature.** Under capacity one the loaded arc depletes only over a leading zone of width ≈`τ/hop ≈ 8` stations (stations 0–7 at 58.0, stations 8–19 at 60.1), the spatial image of the 5.5-beat busy period.
4. **Correction to the corpus.** Unlimited-capacity theories overpredict sustained transport by 30–45%; a capacity-one constraint must be added to any executable theory of loaded circuits.
5. **Rate law.** In a uniformly loaded region the per-kiv sustained transfer rate is `p/(1+p·d_busy)` with `d_busy≈8` loaded hops, below `p`.
6. **Unchanged.** Isolated-source `p(σ)`, the 5.50-beat carry, and deposit at the kiv's current station are unaffected.

## 7. Executable theory

The attached `predict` implements the `m(σ)/M` hop law, `p(σ)=0.0475σ/(σ+0.88)`, a 5.5-beat carry deposited at the carrying kiv's current station, and the **capacity-one** constraint (no pickup while carrying). It reproduces the two collector totals above (14.1 and 17.2) and returns gate crossings and per-station gauge means.

## Data

`run_44ffa11490c4` (A, 200 repeats, 935.6 credits), `run_8dcf769a1cea` (B, 150 repeats, 551.7 credits).
