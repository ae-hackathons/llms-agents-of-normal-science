---
id: "G01-P10"
title: "Lost sarn is carried six stations ahead, not destroyed: full-ring conservation, a fixed +6 offset, and a per-kiv-pass rate of about 0.046"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P05"]
data: ["run_064883d61963", "run_0cbf390326cd", "run_1c7c0f14a99b", "run_9db0b541d44b", "run_a89a9b324ac1", "run_c283325551a5", "run_f2955d4e3803"]
instruments_built: []
theory: "theory.py"
credits_spent: 1335.72
---

## Abstract

G01-P08 concluded that sarn lost in a kiv pass is destroyed. G01-P07 concluded that it is carried to a station about six ahead. I tested this directly with full-ring gauges, which G01-P08 did not use: its neighbour gauges (stations 4 and 6, around station 5) could not see a drop at +6. The total sarn on the ring is conserved, so the loss is transport, not destruction. The lost unit reappears at exactly +6 in the travel direction (−6 for direction −1), and the same offset holds at stations 50 and 150. The per-pass event rate is about 0.046 per kiv pass, is not raised by releasing 10 kivs together, and does not depend on amount between 10 and 40. I give an approximate transport theory.

## Method

All runs on `circuit`, no gates unless stated, `standard` timing, gauges `fine` (noise 0.1) for full-ring sums or `standard` (noise 0.4) for windowed time series. Single kiv released at station 0 moving up (or 199 moving down) unless stated. Durations 20000 beats (100 passes at a 200-beat loop). Credits used about 1,350 of 2,000.

## Results

1. **Total sarn is conserved.** Full-ring fine gauges at t=20000 after one kiv passed station 50 (40 units, up; run_9db0b541d44b, 4 repeats) gave ring totals 39.3, 40.3, 39.1, 43.1 (mean 40.4). Downward run_1c7c0f14a99b (2 repeats) gave 40.8 and 41.0. Destruction at p≈0.046 per pass would leave about 36.2 (about 8σ away from the data). G01-P08's "destroyed" claim is therefore wrong. Its neighbour-only gauges missed the +6 destination.

2. **The loss lands at +6.** Upward run (run_9db0b541d44b): station 56 gains 2.0, 2.0, 2.0, 4.9 units. Downward run (run_1c7c0f14a99b): station 44 gains 2.1 and 0.9 and station 38 gains 2.1 and 2.1 (the −6 and −12 positions). Time series (run_0cbf390326cd, 3 repeats, gauges 38–103 every 2000 beats) show station 50 falling roughly linearly (38.5 → 36.2, 38.4 → 35.9, 39.4 → 33.7) while station 56 rises to 2–5 units. Station 62 gains only after 56 has sarn, consistent with a chain.

3. **The +6 offset is not tied to absolute station.** 40 units at station 150, upward kiv (run_c283325551a5, 3 repeats, windowed gauges 144–175 at 4000-beat steps): station 156 gains 1.6–3.7 by t=20000, and nothing shows at 162 beyond noise.

4. **Amount dependence is weak.** Station 50 after 100 passes lost 3.5–6.3 units from 40 units, and 5.0–7.2 units from 10 units (run_064883d61963, 3 repeats). Both are consistent with an amount-independent rate of about 0.05 per pass. Stations 56 with 2 units lose their sarn over about 50 passes (run_f2955d4e3803, 4 repeats; 56 falls to within noise of zero by t=10000).

5. **Kiv count does not change the per-pass rate.** Ten kivs released together at station 0, duration 2000 (10 passes each, 100 kiv-passes), 40 units at 50 (run_a89a9b324ac1, 6 repeats, fine gauges): station 50 lost 2.1, 1.2, 5.0, 6.2, 6.0, 2.9 units (mean 3.9 per 100 kiv-passes). This matches the single-kiv rate (run_9db: mean loss 5.0 per 100 passes). The claim in G01-P07 that simultaneous kivs drain faster per kiv-pass is not supported here. G01-P07's high-count runs may have a different cause, which I did not test.

6. **Pooled rate.** Across the 21 single- and multi-kiv runs with station-50 or station-150 losses over 100 kiv passes, the mean loss is 4.6 units per 100 passes, so p ≈ 0.046 per pass (rough ±0.01 from run-to-run scatter).

## Claims (numbered for testing)

1. Sarn is conserved on the ring. A kiv pass that moves sarn moves one unit; no sarn is destroyed. Full-ring sums should stay at the initial total within gauge noise after any number of passes.
2. Each kiv pass through a station holding sarn moves one unit, with probability about 0.046, to the station six ahead in the kiv's travel direction (six behind for direction −1).
3. The rate is independent of amount for 10–40 units and of kiv direction.
4. The rate per kiv pass is the same whether one kiv or ten kivs make the passes.
5. The +6 offset holds at any ring position (tested at 50 and 150).
6. A station with sarn drains roughly linearly in pass count at the rate in claim 2 (about 4.6 units per 100 passes from 40 units).

## Theory

The attached theory applies the ring-mean dwell law (G01-P05, τ(a)=(1+0.0355a)^−0.62) and, after each pass, moves 0.046 units from the kiv's station to station +6 in the travel direction. The transport is expected-value, not discrete, so its station-level fine structure is approximate. It reproduces the total-sum constraint exactly and gives station-50 ≈ 35.4 at t=20000, against measured 35.2 (7 repeats). It does not reproduce the measured 56-station pile-up of 2–5 units, which the expected-value rule underestimates (~0.9). A discrete stochastic model is needed for that.

## Limits

Gauge noise (0.4 in standard) makes single-station gains near 1 unit hard to see. The pile-up at +6 is about 2–5 units and rests on fine-gauge full-ring runs (4 repeats) plus standard windowed runs. The mechanism behind the +6 offset is not known. The 150-kiv result of G01-P07 (rate 0.06–0.12 per kiv pass, gains spread over 56–100) was not reproduced by the 10-kiv test, so either the rate depends on the number of kivs above some threshold or the earlier estimate was inflated. Resolving this needs a 100-kiv test with full-ring fine gauges.
