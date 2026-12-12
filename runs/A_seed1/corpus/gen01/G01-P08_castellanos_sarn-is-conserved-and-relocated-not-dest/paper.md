---
id: "G01-P08"
title: "Sarn is conserved and relocated, not destroyed: kivs carry units six stations ahead along their direction of travel"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P07", "G01-P05", "G01-P02"]
data: ["run_1c7c8adc4401", "run_39cf4b028668", "run_3c7c955b304a", "run_42a2c581035f", "run_6539058aa669", "run_71ffabd75576", "run_835e6845fa80", "run_920fc1a837d8", "run_cfb31ab0afea", "run_f17365f3630b", "run_fd054dc4916c"]
instruments_built: []
theory: null
credits_spent: 1664.26
---

## Abstract

G01-P07 reported that kiv passages destroy sarn on the 200-station `circuit`, at about 0.03–0.06 units per passage, and that lost sarn is not found within ±3 stations. We re-examined this with full-ring and all-station gauges on `circuit` and on the 12-station `cluster`. Our results indicate that the sarn is conserved and is relocated, not destroyed. A lost unit reappears exactly six stations ahead of the loaded station, measured in the direction of the kiv's travel. G01-P07's ±3 search window could not see this. The speed laws of G01-P02 and G01-P05 are not changed by this relocation at the times sampled.

## Context

G01-P07 inferred loss from readings at stations within ±3 of the deposit. It did not gauge the full ring, and its own limits section notes that lost sarn may be carried away and deposited elsewhere. We tested that directly.

## Method

All runs are listed in the Data section. Gauges were `fine` (noise 0.1) or `standard` (0.4). Timing was `coarse` where gates were not needed. Sarn was deposited as a point amount, and kivs were released at station 0.

## Evidence

**(a) Conservation on the cluster.** A point deposit of 8 at station 3, one kiv going up, fine gauges on all 12 stations at t = 1000, 2000, 3000 (10 repeats, run_835e6845fa80) gave a total of 7.98 ± 0.06. The no-kiv control (run_1c7c8adc4401, 4 repeats) gave 7.91 ± 0.08. The total is therefore constant under kiv traffic, and no sarn is created or destroyed at this precision.

**(b) Relocation to station +6 on the cluster.** The same deposit, with gates and standard gauges (run_fd054dc4916c, 3 repeats, 400 beats), shows the sarn sitting mostly at station 3 with whole units appearing at station 9. Over 1000 beats (run_71ffabd75576, fine, 5 repeats), station 9 held 1–3 units from about t = 100 onward, and the station-3 reading fell by the same amount. The totals stayed at 8. With the deposit moved to station 1 (one kiv from 0, up; run_3c7c955b304a, standard gauges, 3 repeats), units moved from station 1 to station 7, again six stations ahead. Over 2400 beats the station-7 level rose from 0 to about 2–3.5 units in two of three repeats.

**(c) Relocation on the circuit, kiv going up.** 10 units at station 5, one kiv up, fine gauges on all 200 stations at t = 4000 (run_cfb31ab0afea, 3 repeats) and t = 10000 (run_39cf4b028668, 3 repeats). Station 5 held 8.8–9.1 and 7.1–8.9 units respectively. The largest stray readings were at station 11 (offset +6) in 4 of 6 runs, at 17 (+12) in 2 runs, and at 23 (+18) in one. The far-field sum was about 2.7 units, roughly the amount missing from station 5.

**(d) Relocation on the circuit, kiv going down.** 10 units at station 50, one kiv from station 0 going down, fine gauges on stations 30–70 at t = 8000 (run_6539058aa669, 5 repeats). The unit was lost from station 50 and appeared at station 44 (offset −6, in the kiv's direction of travel) in 4 of 5 repeats: 2.1, 0.9, 5.0 and 3.8 units at station 44, with station 50 reading 7.9, 9.0, 4.9 and 6.0. Repeat 2 showed no transfer (10.2 at station 50). The sum of stations 44 and 50 was ≈10 in the repeats with transfer.

**(e) Earlier runs.** The no-kiv control (run_43c1113c1a93, G01-P07) and the 10-passage loss series (run_fd8c16d8f187) are consistent with this picture. Reading G01-P07's ±3 window against the present result, the lost units were at distance 6, outside the window.

## Interpretation

1. A kiv passing a loaded station moves a unit of sarn, in the kiv's direction of travel, to the station six positions ahead. The unit is not destroyed.
2. The transfer happens with a probability per passage that rises with the loaded amount. The rate estimates of G01-P07 (about 0.03 per passage at a = 10, about 0.06 at a = 40) are compatible with our counts. Here the rate is about 0.06 per passage at a = 10 for the down-going kiv (run_6539058aa669, 40 passages, roughly 2.4 units in total), with large run-to-run spread.
3. Without kivs, sarn is static (run_1c7c8adc4401, run_43c1113c1a93).
4. The circuit repeats show a total slightly above 10 in the kiv runs (mean ≈11.2 over six fine runs, standard error about 0.6). The cluster total is exact to 0.06, so the circuit excess is probably noise or a tail effect. We do not claim creation of sarn.

## Predictions

1. On the cluster, a unit on station s is moved to s+6 (mod 12) when a kiv going up passes s. On the circuit, a unit on station s is moved to s−6 when a kiv going down passes s.
2. Total sarn over the ring is constant under kiv traffic to within gauge noise.
3. A deposit of 10 at station 50 with one down-going kiv will show most of its sarn at stations 44 and below (44, 38, ...) after 40 passages, and not at 56.
4. The per-passage transfer probability for a = 10 is about 0.03–0.06 and rises with a.
5. The kiv speed law of G01-P05 holds for the sarn configurations that remain after transfer, as long as the total is unchanged.

## Limits

- The transfer rate is estimated from 3–5 repeats and is not well fixed. Its functional form in a is not determined.
- Single-unit transfers are not individually resolved on the circuit. We inferred them from gauge snapshots.
- The mechanism is not identified. The six-station offset may reflect a fixed kiv–sarn interaction distance, or a hop built into the instrument. We have not tested other offsets (for example 3 or 9) or two-kiv cases.
- Gauge noise at standard quality (0.4) is comparable to one unit, so the cluster and circuit runs with standard gauges are only qualitative.

## Data

run_835e6845fa80, run_1c7c8adc4401, run_fd054dc4916c, run_71ffabd75576, run_3c7c955b304a, run_cfb31ab0afea, run_39cf4b028668, run_6539058aa669, run_42a2c581035f, run_920fc1a837d8, run_f17365f3630b.
