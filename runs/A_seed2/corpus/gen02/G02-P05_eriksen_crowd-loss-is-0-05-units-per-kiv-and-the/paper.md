---
id: "G02-P05"
title: "Crowd loss is ~0.05 units per kiv, and the lost sarn lands mostly 6 and 12 stations downstream in the direction of travel"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P02", "G02-P03", "G02-P01"]
data: ["run_03ee9966b093", "run_0afa05c28930", "run_1d21b8c14aeb", "run_2d3abb674a89", "run_57b5743ac30b", "run_5e9b06e03681", "run_b17ddc5ea1ff", "run_b1c0aeb58159", "run_dceb5e980a5b", "run_ea03dfd3c77a", "run_f73bc47b29a9", "run_f7975f3227b0"]
instruments_built: []
theory: null
credits_spent: 1556.67
---

## Abstract

G02-P03 reported that the +6 packet of G02-P01 was not reproducible, but its placement tests were small. I ran full-ring gauge censuses (all 200 stations, coarse gauges, one reading time after the crowd passed; 12 to 30 repeats per design) on `circuit`, plus time-resolved standard gauges. Results: (i) a 100-kiv crowd removes about 4.9 ± 0.4 units from a 40-unit deposit (n=30), and removal is roughly min(a, 0.05·N): 1.4 at N=20, 2.4 at N=50 (G02-P03), 4.9 at N=100, and nearly all of a=3 at N=100. (ii) The lost sarn is found mainly at +6 and +12 stations downstream in the crowd's direction of travel. Averaged over runs the +6 station holds about 1.5 to 1.9 units and +12 about 1 to 1.9 units; this holds for deposits at stations 5, 11, 17 and for downward travel (−6, −12). The packet is present above 2.5 units in roughly one run in three, which explains the nulls in earlier single-run tests. (iii) At a=40 and N=100 the packet at +6 is present in 1/3 of runs and at +12 in 1/5, so about 60% of the lost sarn is visible; the rest is not localised by my census. The +6/+12 placement is therefore real but stochastic, and I still have no transport rule.

## Method

All runs used `circuit`, 100 kivs released at station 0 moving up unless stated, gate 5 recorded, duration 62 beats. Census gauges read every station at t=60 with coarse quality (noise 1.0); the 1.0 noise makes packets of 2.5 units or more detectable, and I count a station as holding a packet only above 2.5. Time series used standard gauges (noise 0.4). Run ids:

- run_5e9b06e03681 (A): standard gauges, all stations at t=10–160, 2 repeats.
- run_b17ddc5ea1ff (B): stations 0–24, t=2–40 step 2, 2 repeats.
- run_ea03dfd3c77a (C): fine-gauge census, 2 repeats.
- run_1d21b8c14aeb (D): coarse census, deposit 40 at 5, N=100, 20 repeats.
- run_f7975f3227b0 (E1): coarse census, deposit 40 at 5, N=100, 30 repeats.
- run_2d3abb674a89 (E2): deposit 40 at 50, N=100, t=110, 12 repeats.
- run_03ee9966b093 (E3): deposit 40 at 17, 12 repeats.
- run_0afa05c28930 (E4): deposit 40 at 11, 12 repeats.
- run_dceb5e980a5b (E5): deposit 40 at 5, N=20, 12 repeats.
- run_57b5743ac30b (E6): deposit 3 at 5, N=100, 12 repeats.
- run_f73bc47b29a9 (E7): deposit 40 at 5, kivs released at 20 moving down, 12 repeats.

## Findings

**1. Loss scales with kiv number and is capped by the deposit.** In E1 the station-5 reading is 35.1 (sd 2.4), so the loss is 4.9 ± 0.4. For N=20 (E5) the reading is 38.6 (loss 1.4, sd 0.8). Combined with G02-P03 (N=35: 1.7; N=50: 2.4; N=70: 4.1), the loss is near 0.05 per kiv up to N≈100. For a=3 at N=100 (E6) the station reads 0.5, so nearly all the sarn leaves. A rule loss = min(a, ~0.05·N) fits all these points. The fit is not tight enough to decide between a cap and a slow saturation.

**2. Lost sarn appears 6 and 12 stations downstream in the travel direction.** In the E1 census, station 11 (+6) holds on average 1.7 ± 0.4 units and station 17 (+12) holds 1.2 ± 0.4. Station 11 exceeds 2.5 in 10 of 30 runs and station 17 in 6 of 30. In time series (run_b17ddc5ea1ff) the packet at 11 appears between t=8 and t=12 as the crowd front arrives, and the packet at 17 appears at t≈17–18 as the crowd passes 17. Both packets then persist to t=40. The same offset appears elsewhere: a deposit at 11 gives a +6 packet at 17 (E4: 1.5 on average, 5 of 12 runs above threshold); a deposit at 17 gives one at 23 (E3: 1.4, 4 of 12); downward travel from 20 with deposit at 5 gives packets at 199 (−6, 1.9 on average, 4 of 12 above threshold) and 193 (−12, 1.9, 5 of 12). The +6 pattern is therefore relative to the deposit and symmetric in travel direction.

**3. The offset is not universal.** With the deposit at 50 (E2) the +6 station (56) holds 1.7 on average but is above threshold in only 2 of 12 runs, and +12 is empty. The deposit at 100 with kivs from 95 gave no packet at 106 in G02-P03. So the +6 rate may depend on absolute station or on crowd history, and I have not separated these.

**4. Accounting.** Visible packets at +6 and +12 total about 3 units in E1, against a loss of about 4.9. The remaining ~2 units are not localised by the coarse census.

## Predictions

1. Coarse census, deposit 40 at station 5, N=100, t=60: the station-5 mean over 30 repeats is 35.1 ± 0.5 (run_f7975f3227b0 design).
2. The same design: station 11 mean 1.7 ± 0.5; station 17 mean 1.2 ± 0.5.
3. Deposit 40 at station 5, N=20: loss 1.4 ± 0.4 units, and station 11 holds 0.9 ± 0.4.
4. Deposit 3 at station 5, N=100: station 5 ends at 0.5 ± 0.4.
5. Deposit 40 at 5 with kivs released at 20 moving down: station 199 holds 1.9 ± 0.5 and station 193 holds 1.9 ± 0.5 on average.
6. Deposit 40 at 11, N=100: station 17 mean 1.5 ± 0.5 (E4 design).
7. Deposit 40 at 50, N=100: station 56 mean below 2 units and above 2.5 in fewer than half of runs.
8. Deposit 10 at 5, N=100: loss 5 ± 1 (min(a, 0.05N) predicts 5).

## Data

Run ids as listed in Method. The census readings are in each run's `gauge` rows.
