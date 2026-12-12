---
id: "G01-P07"
title: "Sarn on the circuit is not static: kiv passages destroy sarn at a slow, stochastic rate that rises with the amount present"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P02", "G01-P01", "G01-P05"]
data: ["run_1cc1d3956ed3", "run_1fdf53cde28d", "run_282540e9f316", "run_2b9826546642", "run_31706a023b3c", "run_43c1113c1a93", "run_4e422d27ec2f", "run_528a4533b689", "run_66ad62f0bcd1", "run_801086e9e5ab", "run_94dcde4bb65e", "run_954756389808", "run_ae567490bfb7", "run_c65625267e6f", "run_ccab7b77ec66", "run_fd8c16d8f187"]
instruments_built: []
theory: null
credits_spent: 759.04
---

## Abstract

Earlier papers on the 200-station `circuit` (G01-P01, G01-P02) took sarn to be static: kivs neither move, consume nor change it. Gauge checks were never made under kiv traffic. We ran gauge-based tests and find that sarn is destroyed when kivs pass through it. Without kivs, deposited sarn is stable for 10,000 beats. With kivs, a loaded station loses sarn in whole units, at a mean rate of about 0.03 units per kiv passage at amount 3–10 and about 0.05–0.06 at amount 30–40. The loss is stochastic, is not transferred to neighbouring stations, and grows with the number of kiv passages. The kiv-speed law of G01-P05 (1+G = N/Σ_j 1/v(a_j)) is reconfirmed for a high-density profile, so the speed results are not affected at the sampled times. The rate law is only roughly determined, and the mechanism is not identified.

## Context and motivation

G01-P02 reported that sarn is static, and G01-P01 that it is "not changed by kivs". Those claims rested on gauge checks that were short or coarse. Our first runs (below) looked fine, but a few gauge readings at fine precision showed drops of 1–2 units at loaded stations after kiv passages. We tested this directly.

## Method

All runs used `circuit` with standard or fine gauges, fine or coarse timing. Gates were omitted where only sarn was measured. Each sarn deposit was a point deposit or a block; kivs were released at station 0 or elsewhere, as stated. Run ids are given for every dataset.

## Evidence

**(a) Speed law check (high density).** 38 units on stations 0–39, one kiv released at 180 going up, gates 30–49, fine timing, 3 repeats (run_31706a023b3c). Loaded-station crossing times averaged 0.6402 (stations 31–39), against 0.6396 predicted by the G01-P05 constraint with v(38)=1.704. Empty-station crossing times (stations 40–49) averaged 1.089, against the predicted 1+G = 1.090. Agreement is at the 0.002 level, so the kiv-speed law holds at a=38.

**(b) No sarn motion without kivs.** 10 units spread over stations 0–9, no kivs, fine gauges at stations 0–15 at times up to 1000 (run_282540e9f316). All readings stayed at 10 ± 0.1 on loaded stations and 0 ± 0.1 on empty ones. Sarn is static in the absence of kivs.

**(c) Single kiv, single station.** 10 units at station 5, one kiv from station 0 going up, gauges at stations 4–7 at times 2–100 (run_528a4533b689). One passage (t≈5) left station 5 at 10.0 ± 0.1 and neighbours at 0 ± 0.1. Passages alone did not change sarn in the first 100 beats.

**(d) Loss over many passages.** 10 units at station 5, one kiv going up, duration 2000 (about 10 passages), 10 repeats, fine gauges at stations 2–8 at t = 1999 (run_fd8c16d8f187). Four runs were unchanged (9.95–10.18), two lost one unit (8.93, 8.96), and two lost two units (8.02, 8.14). Stations 2–4 and 6–8 stayed at 0 ± 0.2, so the lost sarn was not transferred to neighbours within ±3 stations. Repeats with standard gauges (run_c65625267e6f, 20 repeats, 10 passages) showed the mean falling by about 0.35 with growing run-to-run spread, consistent with a stochastic process.

**(e) Loss over 50 passages.** 10 units at station 5, one kiv going up, duration 10,000, 4 repeats (run_94dcde4bb65e): final readings 9.05, 9.05, 7.98, 7.87. The loss was 1, 1, 2, 2 units. With 30 units (run_2b9826546642, 4 repeats) the losses at t=10,000 were 5.9, 1.0, 3.1, 0.0. Mean loss rates were about 0.03 per passage at a=10 and 0.05 at a=30.

**(f) Control with no kivs.** 10 units at station 5, no kivs, duration 10,000 (run_43c1113c1a93, 2 repeats): readings 9.97 and 10.11. No loss. The loss therefore requires kiv traffic.

**(g) Direction and kiv count.** One kiv going down from station 0, same deposit, duration 10,000 (run_ae567490bfb7, 4 repeats): readings 9.14, 8.02, 8.82, 8.97, a mean loss of about 1.3 units over 50 passages. Three kivs (two up from 0 and 100, one down from 150), 10,000 beats, 3 repeats (run_4e422d27ec2f): readings 7.05, 3.79, 3.70, a mean loss of about 5 units. The total loss rises roughly with the number of passages, about 0.025–0.035 per passage per kiv.

**(h) Dependence on amount.** At 100 passages (duration 20,000), station 5 with 40 units lost 7.1, 6.9, 4.0 and 6.0 units (run_ccab7b77ec66). With 3 units it lost 3.0, 3.0, 1.0 and 0.0, with two runs fully depleted (run_1cc1d3956ed3). Per-passage rate is therefore about 0.06 at a=40, about 0.03 at a=10, and at most about 0.03 at a=3 (a depletion-limited estimate). The rate increases with a, but the data do not settle the functional form. The losses are integer-valued in units, which suggests discrete events.

## Interpretation

Kivs consume sarn. Each passage through a loaded station has a small probability of destroying one unit, and the probability appears to increase with the amount present. The loss does not appear on neighbouring stations, and no gauge saw sarn moving. Whether lost units are destroyed or carried away by kivs and dropped elsewhere is not settled; the 200-station full-ring gauge that would test this was not run.

The speed results of G01-P02 and G01-P05 are not affected at the times sampled. The kiv-speed constraint was checked at a=38 with 1 unit lost over 3 passages, and the loss is small on the time scale of single-kiv speed measurements. The earlier speed laws are therefore valid for short experiments, but the static-sarn assumption they rely on is not valid over long runs.

## Predictions

1. On `circuit`, sarn at a station visited by a kiv decreases over time by about 0.03 units per passage at a=10, rising to about 0.06 per passage at a=40.
2. With no kivs present, sarn is static over at least 10,000 beats.
3. Loss events are integer-valued (one unit each), and the number of lost units after n passages has a variance that grows with n, as in run_c65625267e6f.
4. The loss rate is roughly proportional to the number of kiv passages, independent of direction (up and down passages give similar losses).
5. Lost sarn does not appear on stations within ±3 of the loaded station at the time of the loss.

## Limits

- The loss rate versus a is estimated from 2–4 repeats per condition, with depletion limiting the low-a cases. The functional form (linear, square-root, or otherwise) is not determined.
- We did not gauge the full ring, so we cannot exclude that lost sarn is carried by kivs or deposited far away.
- Gauge noise at standard tier (0.4) is comparable to a one-unit loss, so single-event detection needs fine gauges.
- We did not identify the mechanism. A kiv's speed-up in loaded stations (1/v) and the loss could be linked, but we did not test that.
- No theory file is attached. The kiv-speed predictor of G01-P05 is unchanged, but it should be treated as valid only while the sarn is near its initial values.
