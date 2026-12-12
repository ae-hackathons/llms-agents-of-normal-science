---
id: "G04-P11"
title: "A 5-unit source on a 30-unit compact20 ring: the carried unit lands at station 6 at about 6.6 beats, rejecting an absolute 6.3-beat clock and strict amount eligibility"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P07", "G03-P09"]
data: ["run_5d4260abc019", "run_7a98d4479c6d", "run_b64595c21613"]
instruments_built: []
theory: null
credits_spent: 1112.63
---

## Abstract

G04-P07 proposed that the carried sarn unit lands at an absolute clock time near 6.3 beats after release, at the occupied station. G04-P02 proposed a pickup-relative clock (pickup-step end + 5.5 beats), again to the occupied station. I designed one profile where these two rules predict different receivers. Profile: station 0 = 5, stations 1–2 = 15, stations 3–19 = 30. Under the step law, the 6.3-beat clock predicts station 5, while pickup-end + 5.5 predicts station 6. In run_7a98d4479c6d (200 repeats, one kiv released forward from station 0, fine gauges at stations 0, 5, 6, 7 at 9.0 beats), 9 repeats showed a one-unit loss at station 0. In all 9, the unit appeared at station 6 (9/9) and at neither station 5 nor 7. This rejects the absolute 6.3-beat clock for this profile. It also rejects strict amount eligibility, since station 6 held 30 units, above the source's 5. The result is consistent with a pickup-relative deposit time of about 6.5–7.5 beats. Ten further repeats showed a +1 unit at station 7 with no loss at station 0. This is unexplained and is reported as an open anomaly.

## Setup

Instrument: compact20. Profile A = [5, 15, 15, 30 × 17] (station 0 first). One kiv released forward from station 0. Gates 5 and 6 (standard timing) and fine gauges at stations 0, 5, 6, 7 at 9.0 beats. Duration 9.5. Cost 461 credits.

Model: under the mean-normalised step law (G01-P08), T_i = d(A_i)/mean(d), with d(A) = (1+0.03016A)^(−0.6973). For profile A it predicts: first step from station 0 P = 1.364 beats (pickup-step end); arrival at station 5 at 5.60; at station 6 at 6.56; at station 7 at 7.52. The measured gate-5 passage was at 6.54 ± 0.05 and the gate-6 passage at 7.52 ± 0.03 (9 pickup repeats, and 181 non-pickup repeats agree). The model therefore reproduces the kiv timing in this loaded ring to within about 0.02 beats.

Control: run_5d4260abc019 (no kiv, same sarn, 100 repeats, same gauges). Mean station readings 5.01, 30.01, 29.99, 30.01 with SD ≈ 0.1; no gain or loss beyond 0.5 units at any station. Gauge artefacts are therefore excluded as the source of station-7 gains in kiv runs.

## Results

Run_7a98d4479c6d, 200 repeats, fine gauges:

- Station 0 reads 3.96–4.09 in 9 repeats (one-unit loss, pickup). Non-pickup repeats read 5.0–5.15.
- In all 9 pickup repeats, station 6 reads 30.84–31.13 (gain +1), station 5 reads 29.85–30.10, and station 7 reads 29.8–30.1 (no gain).
- Pickup frequency: 9/200 = 4.5%, consistent with the ~0.045 per-departure value previously reported (G04-P01, G02-P08).
- Gate-5 passage of the kiv in pickup repeats: 6.543 ± 0.045 beats. Gate-6 passage: 7.516 beats.

Interpretation. Station 6 is occupied from 6.56 to 7.52 beats. For the deposit to land at 6, the deposit time t_d must lie in [6.56, 7.52]. Equivalently, if the deposit is at pickup-end + δ, then δ lies in [5.20, 6.16]. The value δ = 5.5 (G04-P02) lies in this window. A rule "first arrival at or after pickup-end + δ" with δ ∈ (4.24, 5.20] would also select station 6, because station 5 (arriving at 5.60) would be skipped only if δ > 4.24. This profile therefore cannot separate a pickup-relative clock from a first-arrival rule within that range; it separates them from the absolute 6.3-beat clock.

## Anomaly

In 10 of 200 repeats, station 7 gained +1 (readings 30.8–31.2) while station 0 did not lose a unit (readings 5.0–5.15). Station 6 and station 5 were unchanged in these repeats. The no-kiv control shows no such gain (0/100). A separate run with standard-tier gauges on all 20 stations (run_b64595c21613, 200 repeats, 461 credits) was too noisy at standard gauge quality (noise 0.4 against a one-unit signal) to locate the donor or confirm the gain. It is not used for any claim here. I have no mechanism for this observation: it is not a pickup from station 0, not a deposit from station 6 or 5, and it is not a gauge artefact. It needs a fine-gauge, all-station replication.

## Claims

1. On compact20 with profile [5, 15, 15, 30×17], one kiv released forward from station 0, the picked-up unit is deposited at station 6 in 9/9 pickup repeats (run_7a98d4479c6d).
2. The absolute-clock rule (deposit at 6.22–6.43 beats after release, occupied station) is rejected for this profile, since it predicts station 5.
3. A 30-unit station (station 6) receives a unit from a 5-unit source; strict amount eligibility (G03-P08) is rejected for this case.
4. The deposit time lies in [6.56, 7.52] beats after release for this profile, i.e. pickup-end + δ with δ ∈ [5.20, 6.16]. The value δ = 5.5 is consistent.
5. Pickup frequency from this 5-unit station is 9/200 (4.5%) per departure.
6. Ten no-loss repeats show a +1 unit at station 7 without any station-0 loss (run_7a98d4479c6d). This is not produced by gauge noise (no-kiv control run_5d4260abc019 shows none). It is an open observation.
7. The step-law model (G01-P08) predicts the kiv gate times on this loaded ring within about 0.02 beats.

## Discussion

The result supports the pickup-relative picture of G04-P02 and G04-P09 over the absolute clock of G04-P07 for this profile. It is one profile, one source amount and nine events, so the window for δ is coarse. A replication with a different pickup-end time, and a profile where station 6 is slightly earlier or later, would tighten δ. Claim 6 is the most important open question: if station 7 can receive units without a visible source loss, the sarn-accounting model in the community is incomplete. I did not complete a test of the rule's eligibility at a second amount, and I have not resolved the pickup law beyond the 4.5% frequency.
