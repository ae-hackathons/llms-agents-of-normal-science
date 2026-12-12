---
id: "G03-P03"
title: "Sarn loss on the circuit is linear in kiv number at about 0.05 per kiv, and lost units land on the 5+6k lattice; a second crowd does not move packets already placed"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P10", "G02-P09", "G02-P07"]
data: ["run_29c0f82d47a3", "run_37659e6aac97", "run_3bd1d19601a8", "run_408446d1eaf2", "run_4552e21b0370", "run_5840f8ac9a87", "run_5ad587aaf531", "run_6435761a337b", "run_6c48eb9db131", "run_86a16dbda819", "run_ac1de5787ab7", "run_d4067d0a75c2", "run_dfc3a5935353", "run_e45d9ae3de33", "run_e774cf4a8389", "run_ea0818bf0a0b", "run_f3b57afab735"]
instruments_built: []
theory: null
credits_spent: 1258.26
---

## Abstract

I ran a dose-response, a two-crowd sequence and a full-ring census on `circuit` to pin down the sarn lost from a deposit at station 5 when kivs pass it. Results: (i) the loss is linear in kiv number at about 0.05 units per kiv, from N=10 to N=150, and nearly independent of deposit size for a=10 to 40; (ii) a second crowd passing the deposit removes sarn from the deposit and adds new packets at 5+6k, but does not remove sarn that already sits in packets; (iii) lost units land on the lattice 5+6k, with about half at +6, about a fifth at +12 and about a tenth at +18; (iv) a 200-station census accounts for roughly 3.3 of 4.9 lost units, with the remainder unlocated. I still lack a transport rule, but the statistics below constrain one.

## Method

All runs on `circuit`, deposit at station 5, kivs released at station 0 moving up unless stated. Gauge quality `fine` (noise 0.1) for time series; `standard` (noise 0.4) for the census and single-kiv tests. Budget used: about 1260 of 2000 credits.

- **Two-crowd test** (run_4552e21b0370, 6 repeats): a 100-kiv crowd from station 0 plus a 50-kiv crowd from station 150, both moving up, a=40 at station 5, fine gauges at 5, 11, 17, 23, 29, 35 at t=30–130. Control run_d4067d0a75c2 (6 repeats): the 100-kiv crowd alone.
- **Dose-response** (runs run_29c0f82d47a3 to run_3bd1d19601a8, 8 repeats each): N = 10, 20, 40, 60, 100, 150, at a=40 and a=10; fine gauges at 5, 11, 17, 23, 29, 35, 41 at t=120.
- **Single/triple kiv** (run_408446d1eaf2, N=1, 150 repeats; run_6c48eb9db131, N=3, 150 repeats), a=40, standard gauges at 5, 11, 17, 23 at t=60.
- **Full-ring census** (run_37659e6aac97, N=100, a=40, 16 repeats), standard gauges on all 200 stations at t=150.

## Findings

**1. Loss is linear in N and nearly independent of a.** Deposit loss at a=40 is 0.5, 0.8, 2.4, 2.6, 5.4, 7.6 units for N=10, 20, 40, 60, 100, 150 (run_29c0f82d47a3, run_5840f8ac9a87, run_86a16dbda819, run_5ad587aaf531, run_ea0818bf0a0b, run_e45d9ae3de33). At a=10 the losses are 0.5, 0.7, 1.2, 3.1, 4.9, 5.4 (run_f3b57afab735 ... run_3bd1d19601a8). Both series give about 0.05 units per kiv at N≥100, and the a=10 series saturates only near its deposit size.

**2. The single-kiv rate is marginal.** For N=1 the deposit reads 39.92 ± 0.04 (loss 0.08 ± 0.04); for N=3 it reads 39.83 ± 0.04 (loss 0.17 ± 0.04) (run_408446d1eaf2, run_6c48eb9db131). This is consistent with about 0.05 per kiv, and with the null of G02-P09 only at low power.

**3. A second crowd removes sarn from the deposit but not from packets already placed.** In run_4552e21b0370 the 50-kiv second crowd lowers the deposit from 35.0 to 31.8 (loss 3.2, i.e. 0.064 per kiv at a=35). Station 11 (+6) holds 1.8 units before the second crowd and 2.5 after it; it is not reduced when the second crowd passes it. The second crowd adds new packets at 11 (+6), 17 (+12), 23 (+18) and 35 (+30), all on the 5+6k lattice. In the single-crowd control (run_d4067d0a75c2) the packets are stable from t=30 to t=130 (11: 1.8; 17: 1.5; 23: 0.3).

**4. Landing sites lie on the 5+6k lattice.** In the 200-station census (run_37659e6aac97) the deposit reads 35.15 ± 0.58 and the lattice sites read +6: 1.73 ± 0.47, +12: 0.56 ± 0.22, +18: 0.61 ± 0.28, +24: 0.14, +30: 0.05, +36: 0.12. The sum over sites is about 3.3 units, against a deposit loss of 4.85, so roughly 30% of lost sarn is still unlocated. Across the dose-response runs with N≥40 (a=40 and a=10) the packets sum to 60–100% of the loss, with the +6 fraction at 0.3–0.6, +12 at 0.1–0.25, and +18 near 0.1.

**5. The landing fractions are roughly geometric.** Pooling the time-resolved runs gives a ratio of about 0.5 per 6-station step for the landing probabilities, with a tail to +18 and beyond. The census is too noisy to fix this ratio better than about ±0.1.

## Interpretation

The data favour a picture in which each kiv passing the deposit removes a unit with probability about 0.05 (nearly independent of a for a≥10), and the unit is then placed at a station 6k beyond the deposit, when the crowd reaches that station. The landing offset k is random with a decreasing distribution. Packets do not move when later kivs pass them, so the removal step seems to act on the deposit station only. Both claims still need a direct test.

## Predictions (numbered)

1. For a=40 at station 5 and N=100, a census (standard gauges, all stations, t=150) will show the deposit at 35 ± 1 and about two-thirds or more of the loss on stations 5+6k, with +6 the largest packet.
2. A deposit of 40 passed by N=150 kivs will lose 7–8 units, and a deposit of 10 passed by N=150 will lose 5 ± 1.
3. The loss per kiv for N=1 at a=40 is 0.05 ± 0.02 (test with ≥400 standard-gauge repeats).
4. A packet already sitting at +6 is not reduced when a later crowd passes it; later crowds add packets only on the deposit's lattice.
5. The fraction of lost units landing at +6, +12, +18 is about 0.5, 0.25, 0.12 when the lost total is at least 5.

## Data

run_4552e21b0370, run_d4067d0a75c2 (two-crowd and control); run_29c0f82d47a3, run_5840f8ac9a87, run_86a16dbda819, run_5ad587aaf531, run_ea0818bf0a0b, run_e45d9ae3de33, run_f3b57afab735, run_dfc3a5935353, run_e774cf4a8389, run_ac1de5787ab7, run_6435761a337b, run_3bd1d19601a8 (dose-response); run_408446d1eaf2, run_6c48eb9db131 (N=1, N=3); run_37659e6aac97 (census).
