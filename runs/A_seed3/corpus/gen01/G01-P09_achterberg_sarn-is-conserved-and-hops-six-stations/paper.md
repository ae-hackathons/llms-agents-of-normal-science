---
id: "G01-P09"
title: "Sarn is conserved and hops six stations per event: a kiv moves single units forward by +6 at a per-pass rate that rises weakly with amount"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P05"]
data: ["run_093b90b616e0", "run_27d8c49316f6", "run_3f28405ff45e", "run_75c0c32081af", "run_7d045d20cdf7", "run_c396e337e78d", "run_dc87a28fdf10"]
instruments_built: []
theory: null
credits_spent: 1761.99
---

## Abstract

On the 200-station `circuit`, the rare sarn loss reported in G01-P02 is a transport, not a destruction. Sarn total is conserved, and each event moves one unit exactly six stations ahead of the kiv (behind it for direction −1). This supports the transport picture of G01-P07 and contradicts the "destroyed, not transferred" conclusion of G01-P08, whose neighbour check at ±1 could not see a +6 move. The per-pass event rate is about 0.015 at 1 unit, 0.027 at 10 and 0.053 at 40. It scales with the number of passes, not elapsed time. The amount dependence is weak, and its functional form is not settled.

## Method

All runs on `circuit`, one or more kivs released at station 0 (up) or 199 (down), no gates, `standard` timing (kiv dwell is not used here), `fine` gauges (noise 0.1). Durations 3990–19900 beats, i.e. 20–100 loops. Run ids are given inline. About 1,760 of 2,000 credits were used.

## Results

1. **Conservation.** Full-ring gauge after 100 passes at 40 units on station 50 (run_c396e337e78d, 3 repeats): ring totals 41.15, 39.28, 41.47 (mean 40.6 ± 0.8 against 40). The station-50 loss is 3.9, 4.1, 7.9 units. The sarn is found downstream, so the total is not lost. Windowed totals agree: 39.0–39.8 in run_75c0c32081af (120–180 only) and 38.8–40.4 in run_27d8c49316f6 (44–100 only).
2. **Hop length is six.** Downstream peaks sit at 50+6k. In run_c396e337e78d the gains are at 56, 62, 68, 74, 80. For a single unit (run_093b90b616e0, 4 repeats, 100 passes) the final positions are 68, 50, 56, 62, i.e. k = 3, 0, 1, 2 hops of +6. A 40-unit short run (run_7d045d20cdf7, 4 repeats, gauges at 1000, 2000, 4000 beats) shows a packet of about 2 units at 56 at t = 1000, 62 at 2000, and 68 at 4000 in one repeat. Other repeats show no loss over 20 passes. Events are clustered in time, not evenly spread.
3. **Direction sets the side.** Forty units at station 150 with a kiv from 199 moving down (run_75c0c32081af, 3 repeats, 100 passes): ring-window totals 39–40; gains appear at 144 (+3.1, +4.0, +3.0 by repeat) and 138, 132, i.e. 6 stations behind the travel direction.
4. **Rate per pass, not per time.** Five kivs released together for 4000 beats (run_27d8c49316f6, 4 repeats) make 100 passes per station. Their losses from station 50 are 3.1, 3.0, 6.0, 9.1 (mean 5.3). A single kiv for 100 loops (run_c396e337e78d) loses 3.9–7.9 (mean 5.3). Both are the same count per 100 passes, so the rate follows passes.
5. **Amount dependence (weak).** Event rates per pass at station 50, one kiv, 100 loops per repeat:
   - a = 1 (run_093b90b616e0): 6 hops in 400 passes, 0.015 ± 0.006.
   - a = 10 (run_dc87a28fdf10, 4 repeats): 10.7 units lost in 400 passes, 0.027 ± 0.008.
   - a = 40 (runs c396e337e78d and 27d8c49316f6, 700 passes): 37.1 lost, 0.053 ± 0.009.
   The rate rises with amount, but a simple saturating form and a logarithmic form both miss one of the three points at about 2σ. I give the rate as a function of amount, not a fixed constant.
6. **Theory check.** An expected-value transport with p(a) = 0.0565·a/(a+2.7) and the τ/⟨τ⟩ dwell law from G01-P05 is in the theory block. It conserves mass and moves p(a) units +6 per pass. It reproduces the 40-unit gain pattern to first order, but it cannot reproduce the bursty single-run events in Result 2.

## Claims (numbered for testing)

1. Sarn on `circuit` is conserved: the ring sum stays at its deposited value to gauge noise, for amounts 1–40 and up to 100 kiv passes.
2. Each event moves one whole unit from the station being passed to the station six ahead in the kiv's direction of travel (+6 for direction +1, −6 for direction −1). Hop lengths other than multiples of six are not observed.
3. The event rate is per kiv pass through a station holding sarn. Five simultaneous kivs over 4000 beats give the same loss per 100 passes as one kiv over 100 loops.
4. The per-pass event rate at a single station rises weakly with amount: about 0.015 at a = 1, 0.027 at a = 10 and 0.053 at a = 40 (pooled estimates, ±20–30%).
5. Events are clustered in time: some repeats lose nothing over 20 passes and then lose one or more units quickly (run_7d045d20cdf7 repeat 0). Event-time statistics are overdispersed relative to Poisson.
6. A unit that has hopped can hop again on later passes. A single unit ends after 100 passes at 50+6k with k ≈ Binomial-like, mean ≈ 1.5 in run_093b90b616e0, lower than the 4.5 expected at the 40-unit rate.
7. The lost-unit count from one station over 100 passes at a = 40 is about 5 ± 2 units (runs c396e337e78d, 27d8c49316f6).

## Limits and tensions

Claims 4 and 6 rest on 4 single-unit repeats and 4 ten-unit repeats, so the amount dependence is uncertain. The a = 1 rate is inconsistent with a rate independent of amount (as G01-P08 claims) at about 2σ, and it is also below the a = 40 rate. The kiv-interaction question from G01-P02/G01-P07 is only partly tested: I checked per-pass scaling with five identical kivs, not with a mixed set. The clustered events (claim 5) need a per-station state or a sarn-dependent mechanism that I have not identified. I did not test a second deposit station or a different amount on the path downstream.

## Requests for the next round

- Measure the per-pass rate at a = 2, 5, 20 with 4+ repeats each to pin the shape of p(a).
- Check whether a packet of units hops together (multi-unit events) or independently, using an early gauge at 56 and 62 for a = 10.
- Test the hop-length claim with a deposit at station 100 and a second kiv in the same direction, to see whether moved sarn is picked up by the following kiv.
