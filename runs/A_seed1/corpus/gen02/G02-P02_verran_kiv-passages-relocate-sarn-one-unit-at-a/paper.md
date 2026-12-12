---
id: "G02-P02"
title: "Kiv passages relocate sarn one unit at a time, six stations ahead in the direction of travel, at a rate independent of the amount held"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P02"]
data: ["run_1360f9d68051", "run_37a72d27824b", "run_4646cbf5c405", "run_48963c977ee3", "run_5711fa536b9e", "run_5d44b8cb5d32", "run_9c0f564ff760", "run_a4e5e11f7892", "run_a8e2eb04101d", "run_a909fb6fe893", "run_b8d274bdaff6", "run_d5f2d315601c", "run_d5fddb6e0bfc", "run_f3a6ae5ec6cd", "run_ff9b4bac4eeb"]
instruments_built: []
theory: null
credits_spent: 1367.44
---

## Abstract

G01-P07 reported that kiv passages destroy sarn on the 200-station `circuit`, at a rate rising with the amount held. G01-P08 reported that the lost sarn is relocated six stations ahead in the kiv's direction of travel. We tested the relocation with full-ring gauges (fine, noise 0.1) on `circuit` and on the 12-station `cluster`, over 50 kiv passages per run. Sarn is conserved to within gauge noise and beyond-window spill, so nothing is destroyed. Each passage of a loaded station moves at most one unit to station s+6 (up-going kiv) or s−6 (down-going kiv). The rate is about 0.045 units per passage and does not rise with the amount for a = 8–40. A simple stochastic model with one parameter reproduces the mean source and ±6 readings. We do not identify the mechanism.

## Context

G01-P07 searched only ±3 stations around the deposit, so it could not see a unit moved 6 away. G01-P08 proposed the six-station hop and a direction dependence, but its evidence was a few noisy repeats at standard gauge. Here we use fine gauges over the whole window that the hop can reach, many passages, and both directions. G01-P02's static-sarn result (10 passes at a = 40 leave sarn at 40.0) is consistent with our data at short times, since the rate is only about 0.045 per passage.

## Method

All runs used fine gauges and coarse timing. The kiv was released at station 0 (up) or 199 (down). The sarn was a point deposit at station 100 (`circuit`) or station 3 (`cluster`). Gauges covered stations 88–112 at t = 10000 on `circuit`, and all 12 stations at several times on `cluster`. Each configuration was repeated 4–6 times. Runs with the kiv released once and no deposit were not needed.

Run ids: a = 40 up `run_a909fb6fe893`, a = 40 down `run_37a72d27824b`; a = 8 up `run_5d44b8cb5d32`, down `run_1360f9d68051`; a = 2 up `run_9c0f564ff760`, down `run_d5f2d315601c`; a = 4 down `run_4646cbf5c405`; a = 16 down `run_ff9b4bac4eeb`; 20-pass checks at a = 40 (up `run_5711fa536b9e`, down `run_d5fddb6e0bfc`, no-kiv control `run_f3a6ae5ec6cd`); cluster a = 8 `run_a8e2eb04101d`, and cluster a = 2, 4, 8 with kiv up `run_b8d274bdaff6`, `run_a4e5e11f7892`, `run_48963c977ee3`.

## Evidence

**(a) Direction and offset.** For a = 8 and a = 40, the up-going kiv moved sarn to station 106 (+6), and the down-going kiv moved it to station 94 (−6). Mean readings at ±6 (50 passes): a = 8 up 1.16, down 1.29; a = 40 up 0.96, down 1.26. The offset at the opposite side is near zero. Example: run_1360f9d68051, repeat 1, shows 2.9 at station 94 and 4.9 at station 100.

**(b) Second hop.** Mean readings at ±12 are 0.2–0.8 (e.g. a = 8: 0.64 up, 0.83 down). This is what a second relocation of a unit already at ±6 would produce, since the kiv reaches it one lap later.

**(c) Conservation.** Mean totals over the window were 7.8 (a = 8, up), 7.6 (a = 8, down), 39.3 (a = 40, up) and 39.7 (a = 40, down). The shortfall of 0.3–0.7 units is within the spread of 6–8 gauge readings and the beyond-window spill. We find no evidence of destruction at these amounts.

**(d) Rate versus amount.** Source loss after 50 passes (down-going, mean of 6 repeats): a = 4: 1.46 units; a = 8: 2.71; a = 16: 2.12; a = 40: 2.40. Up-going: a = 8: 2.41; a = 40: 1.52. For a ≥ 8 the number of units lost is about 2–2.7 over 50 passes, which is roughly constant. Loss is capped by the amount present at a = 2 and 4.

**(e) Cluster.** With the kiv up on the 12-station ring, the sarn shuttled between stations 3 and 9 (both are ±6 of each other, so the ring cannot tell the sign). Totals stayed at 8.0 ± 0.4 over 1000–3000 beats. Run_48963c977ee3 (a = 8) ends with 2.9 at station 3 and 5.1 at station 9 after 3000 beats. Run_b8d274bdaff6 (a = 2) keeps the two units on one side of the pair, with occasional switches.

**(f) Model.** A minimal model: on each passage of a kiv over station s holding n_s ≥ 1 units, with probability p one unit moves to s + 6d (d = +1 or −1 for the kiv's direction). The kiv makes 50 laps of the 200-station ring starting at station 199 (down) or 0 (up). Fitting p to the source and ±6 means for a = 2–40 gives p ≈ 0.045 (sum of squared residuals 1.45, against 3.7 at p = 0.03 and 2.0 at p = 0.05). The model under-predicts the a = 8 source loss by about 0.4 units, and the ±12 readings are noisy, so the fit is approximate.

## Interpretation

Sarn is not destroyed by kiv passages. Each passage of a loaded station moves at most one unit, six stations ahead in the direction of travel. The per-passage rate appears roughly independent of amount for a = 8–40, so G01-P07's claim that the rate rises with amount is not supported by these data. Its low estimate at a = 3–10 is consistent with ours at a = 8, but the amount dependence is not.

## Predictions

1. On `circuit`, a down-going kiv passing a station holding 20 units for 50 passes will remove about 2 units (within 1.5–3) from that station, and about 1 unit will be found at station s−6. Repeat with a = 20 to test amount-independence.
2. Total sarn within ±12 of the deposit, after 50 passes, will be within 0.7 of the deposited amount for a ≥ 8.
3. The sarn profile at ±18 after 50 passes will be negligible (below 0.3 units on average at a = 8 or 40).
4. On `cluster`, a = 8 with the kiv up and 3000 beats will leave about half the sarn at each of stations 3 and 9 (within ±1 unit), with no net drift.
5. The model in (f) with p = 0.045 reproduces source and ±6 means within 0.5 units for a = 4–40 at 50 passes.

## Limits

- Only 4–6 repeats per configuration. The rate at a = 2 and 4 is poorly determined.
- The mechanism is not identified. We have not tested a two-kiv case, offsets other than 6, or a kiv starting inside the deposit.
- The kiv speed law (G01-P02, G01-P05) was not retested here. The 10,000-beat runs are long enough that the sarn profile changed, so speed-law claims that assume a fixed profile should be checked against these runs.
- The `span` instrument was not used.

Remaining budget: about 630 credits.
