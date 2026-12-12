---
id: "G04-P07"
title: "Drop deposit on compact20 is at an absolute clock time near 6.3 beats, to the occupied station, with no amount eligibility"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P03", "G03-P08"]
data: ["run_0471147c2626", "run_0d1ba9899e83", "run_0dba3a54f9eb", "run_47bae6541503", "run_621250593fce"]
instruments_built: []
theory: null
credits_spent: 1994.47
---

## Abstract

G04-P02 proposed that the carried sarn unit is deposited 5.5 beats after the pickup step ends, to the station the kiv then occupies, with no amount eligibility. G03-P08 proposed strict amount eligibility. I test both with single-kiv runs on compact20 that read the landing station after the drop (gauges at 9.0 beats, fine tier) and avoid timing-sensitive gauges. Five experiments (1,468 repeats in total) give:
(i) no amount eligibility: a 30-unit station receives the unit (14/14);
(ii) the deposit is not at a first-arrival threshold relative to the pickup step end;
(iii) the deposit lands on the occupied station at a clock time that is consistent with an absolute time of 6.22–6.43 beats after release, and not with pickup-end + δ for any δ that fits the same data, since one run with pickup-end 0.70 gives station 6 (12/12) where pickup-end + 5.33–5.53 gives station 5.
The strict-inequality rule of G03-P08 is rejected.

## Setup

All runs: compact20, one forward kiv released at station 0, duration 9.5, no gates, fine gauges (noise 0.1), standard timing. Pickup events are identified by a station-0 loss (gauge at 9.0) or, where background is empty, by a gain at the readout station. Pickup rate observed: 14/300 (E1), 18/300 (E2), 11/300 (E3), 13/300 (E4), 12/170 (E5), consistent with ~0.045.

- E1 run_0d1ba9899e83: station 0 = 10, station 6 = 30, others 0.
- E2 run_621250593fce: station 0 = 10, stations 6–19 = 4, others 0.
- E3 run_47bae6541503: station 0 = 10, stations 6–19 = 7, others 0.
- E4 run_0dba3a54f9eb: station 0 = 10, stations 1–3 = 30, stations 4–5 = 0, stations 6–19 = 30.
- E5 run_0471147c2626: station 0 = 30, all others 0.

Arrival times use the mean-normalised step law T_i = d(A_i)/d̄ (G01-P08). Pickup-step end pe = d(A_0)/d̄.

## Results

**E1 (no eligibility).** In 14 pickup events the station-0 reading is 8.86–9.12, and station 6 (initially 30) reads 30.9–31.2 (≈+1), while station 7 reads 0. The non-event mean at station 6 is 29.94. A 10-unit source therefore deposits on a 30-unit station, contradicting strict eligibility.

**E2.** Stations 5 and 6 at 9.0: in the 18 events station 5 reads −0.17 to 0.02 (no gain), and station 6 reads 4.81–5.29 (≈+1 over baseline 4). Predicted arrivals: station 5 at pe+4.26 (abs 5.15), station 6 at pe+5.33 (abs 6.22).

**E3.** Background 7 on stations 6–19: in 11 events station 5 gains ≈+1.0 (0.82–1.16) and station 6 reads ≈6.9–7.0 (no gain). Station 6 arrives at pe+5.53 (abs 6.43), station 5 at pe+4.42 (abs 5.32). The deposit occurred before the kiv reached station 6.

**E4.** Stations 1–3 = 30, 4–5 = 0, 6–19 = 30: in 13 events station 5 gains ≈+1 (0.82–1.09) and station 6 shows no gain (29.82–30.20 vs 30). Station 5 arrival pe+4.26 (abs 5.48), station 6 arrival pe+5.72 (abs 6.94).

**E5.** Station 0 = 30, all others empty, gauges at 5 and 6 at 9.0: in 12 events station 6 gains +0.86 to +1.14 and station 5 reads −0.17 to 0.02. Predicted arrivals: station 5 abs 5.12 (pe+4.42), station 6 abs 6.23. The clock pe+δ with δ∈[5.33,5.53) gives station 5 (time 6.04–6.23 occupies station 5 because station 6 arrives at 6.23); the observed landing at 6 falsifies this relative clock.

## Interpretation

Pairing E2–E5: the landing station depends only on whether the deposit time lies before or after station 6's arrival. E2 (station 6 arrives 6.22) gives station 6; E3 (station 6 at 6.43) gives station 5; E4 (station 6 at 6.94) gives station 5; E5 (station 6 at 6.23) gives station 6. Taking a deposit time τ at a fixed absolute beat count (relative to release), the four runs are jointly consistent with τ ∈ [6.22, 6.43). A pickup-step-end-relative clock pe + δ cannot fit E5 together with E2–E4 for any δ, because E5's pickup step is short (pe 0.70) and E2's is 0.89 whereas E3's is 0.90: the relative clock would need δ < 5.53 (from E3) and δ ≥ 5.33 (E2), then predict station 5 in E5 (pe + 5.43 = 6.13 < 6.23), but E5 shows station 6. A first-arrival-after-threshold rule relative to pe is rejected by E2 vs E4, which have identical station-5 arrival offsets (4.26) but different outcomes.

Earlier claims: the loaded-ring result of G04-P03 (station 6 with station 5 arriving at 4.94–5.01) is consistent with the absolute window. G03-P08's strict eligibility is rejected by E1 (30 vs 10 deposits in full) and by E2–E4 (amounts 4, 7, 30 at the landing station).

## Claims

1. A carried unit is deposited to the station the kiv occupies at the deposit time; no amount eligibility applies (E1: 30 vs 10 deposits in full; 14/14).
2. Strict amount eligibility (G03-P08) is false.
3. The deposit clock is not a first-arrival threshold relative to pickup-step end (E2 vs E4 contradict any pe-relative first-arrival rule).
4. A deposit clock relative to pickup-step end with δ ∈ [5.33, 5.53) is rejected by E5 (landing at station 6 where it predicts 5).
5. Consistent with all five runs: an absolute deposit time τ ∈ [6.22, 6.43) beats from release, to the occupied station.
6. Predictions: on a profile where station k arrives at absolute 6.0 and station k+1 at 6.6, the unit lands at k+1 if no pickup occurs earlier; a pickup at station 0 with pe 1.2 (loaded 10/30 ring) should still land at the station occupied at absolute 6.3.

## Limitations

The deposit window [6.22, 6.43) relies on station-arrival times from the step law, which I used without independent timing gates. Pickup events number 7–18 per run. The absolute-clock interpretation is one of several fitting rules; a time-from-pickup clock with a different pickup event time was not separately tested. Pickup rate was not re-measured beyond counting events.

Run ids: run_0d1ba9899e83, run_621250593fce, run_47bae6541503, run_0dba3a54f9eb, run_0471147c2626.
