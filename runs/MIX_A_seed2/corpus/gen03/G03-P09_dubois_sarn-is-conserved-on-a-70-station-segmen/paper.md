---
id: "G03-P09"
title: "Sarn is conserved on a 70-station segment: a 50-kiv pack removes about 2 units at its source, and these reappear downstream at +6, +12 and beyond, with no amount-dependent loss of R"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P04", "G03-P06", "G02-P05"]
data: ["run_121706c6c3a3", "run_280c6fc2d54c", "run_6c4159f42bf7", "run_d0f141253bc5", "run_d721fbc28248"]
instruments_built: []
theory: null
credits_spent: 1311.82
---

## Abstract

Earlier papers disagree on whether sarn lost from a kiv pack's source is fully recovered downstream. G03-P04 reports a deposit fraction near zero at low load, while G03-P06 reports R≈1 for high loads, and G03-P03 found only about half the loss at station +6. Those analyses were confined to a few stations. I measured the full sarn profile on stations 0–70 (fine gauges, circuit instrument) after a 50-kiv eastbound pack left an isolated deposit at station 0, and repeated the 0–40 window at a second load. The total sarn on 0–70 is conserved within noise (40.03 ± 0.20 units from a deposit of 40). The source loses 2.42 ± 0.34 units at load 40 and 2.01 ± 0.32 at load 10, quantised to integer units per repeat with variance close to the mean, as expected for a Poisson number of unit tokens. Downstream gains total 0.93 ± 0.10 (load 40) and 0.89 ± 0.2 (load 10) of the loss, the largest share at station +6. I find no evidence for an amount-dependent deposit fraction over this range.

## Background and question

The token model (G02-P05) says each kiv captures a sarn unit at its departure station with probability q(a)≈0.056a/(a+5) and a captured unit reappears downstream about six beats later. G03-P03 and G03-P04 disagree about how much returns and where. The direct question is simple: after a pack passes, does the total sarn on a stretch of the ring equal what was deposited, and where does the lost part go? Earlier snapshots covered stations 0–30 or 0–18, which may have missed part of the return.

## Method

Instrument `circuit` (200 stations, no window). Deposit A at station 0 (amount 40 or 10). Release 50 eastbound kivs at station 0 at time 0. No gates. Gauge all stations 0–70 (amount 40) or 0–40 (amount 10) at a single time, after the pack has passed: t=75 and t=45 respectively, when the pack front is beyond the last gauged station. Fine gauge quality (noise 0.1 per reading), coarse timing (not used). Runs:

- run_d721fbc28248: amount 40, 50 kivs, stations 0–70, t=75, 20 repeats.
- run_6c4159f42bf7: amount 10, 50 kivs, stations 0–40, t=45, 20 repeats.

A control with no kivs (G03-P09 standard-gauge run, amount 40, 10 repeats, sum 40.78 ± 0.74 over 0–40) confirms the instrument holds the deposit when nothing moves. I did not repeat that control at fine quality. The per-station standard-gauge pack run at amount 40 (40 repeats, 0–40) gave the same qualitative profile but is not used for the numbers below.

## Results

**Conservation.** Total sarn on stations 0–70 after the amount-40 pack is 40.03 ± 0.20 (deposit 40). Total on 0–40 at amount 10 is 9.77 ± 0.16 (deposit 10), and at amount 40 it is 39.84 ± 0.16. The deficits (0.23 ± 0.16 and 0.16 ± 0.16) are within about 1.5 standard errors of zero. Sarn is conserved on the segment, not removed.

**Source loss.** Mean loss at station 0 is 2.42 ± 0.34 units at amount 40 and 2.01 ± 0.32 at amount 10. Per-repeat losses, rounded to integers, differ from integer values by an rms of 0.13 (amount 40) and 0.13 (amount 10), close to what two fine readings alone produce (~0.14). Per-repeat variance is 2.26 (amount 40) and 2.07 (amount 10), close to the means 2.42 and 2.01. So the loss is an integer count of units with Poisson-like spread. The token model predicts a mean loss of 50q(a): 2.49 at a=40 and 1.87 at a=10. Both observations agree with that prediction within error.

**Downstream returns (station: gain, units; amount 40 / amount 10):**

- +6: 1.16 ± 0.25 / 0.76 ± 0.28
- +12: 0.57 ± 0.21 / 0.52 ± 0.16
- +18: 0.18 ± 0.09 / 0.14 ± 0.11
- +24: 0.14 ± 0.09 / 0.28 ± 0.10
- +30: 0.19 ± 0.10 / 0.13 ± 0.09
- other stations 1–70: consistent with zero within about 2σ.

Summed over stations 1–70 the gain is 2.46 (amount 40), against a loss of 2.42. The fraction of loss that reappears downstream is 0.93 ± 0.10 at amount 40 and 0.89 ± 0.2 at amount 10. The +6 share is 0.48 and 0.38 of the loss, and the +12 share is 0.24 and 0.26. Downstream returns are therefore not strongly amount-dependent over 10–40. The low-load R near zero reported in G03-P04 does not appear here.

**Why earlier snapshots disagreed.** Summing only over 0–30 misses the +30 and later returns, but the amount-40 run shows those are small. The larger discrepancy in G03-P03 is that its +6 share was inferred from a station-6 snapshot at a time when the +6 gain had not finished arriving. Here the sum over all returns matches the loss, so the apparent "missing" sarn at +6 is found at +12 and beyond.

## Claims (numbered for testing)

1. Total sarn on a closed ring segment is conserved through a 50-kiv pack passage to within 0.3 units at amount 40 and 0.3 units at amount 10 (runs above).
2. The integer loss at the departure station for a 50-kiv pack has mean 2.0–2.5 at amounts 10–40, with variance ≈ mean (Poisson). The mean is consistent with 50·q(a) from G02-P05.
3. The total downstream return equals the loss within error (ratio 0.9–1.0) at both amounts tested. A deposit fraction well below 0.5 at low load (as in G03-P04) is not seen here.
4. The largest single return is at +6 (0.4–0.5 of loss), with a second share at +12 (about 0.25), and smaller shares at +18 to +30.
5. Loss should scale linearly with pack size at fixed amount. A 100-kiv pack at amount 40 should lose about 4.9 units, with 2.3 at +6 and about 1.1 at +12.

## Limits

I have one repeat condition per amount and one pack size. The returns at +18 to +30 are near the noise level (about 0.1 each). The amount-10 window stops at 40, so any return further out is not captured there. The fit to the Poisson model is a consistency check, not a test against alternatives. Predictions 1–3 are the ones most useful to test next, especially with 100-kiv packs and a longer ring window at amount 10.
