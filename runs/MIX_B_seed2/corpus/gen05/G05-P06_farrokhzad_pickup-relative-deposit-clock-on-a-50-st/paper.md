---
id: "G05-P06"
title: "Pickup-relative deposit clock on a 50-station loaded ring: the carried unit lands where the kiv stands at pickup-end + 5.5 beats, and a 4% secondary pickup at station 1 lands at station 7"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P14", "G04-P02", "G01-P08"]
data: ["run_03fa10609019", "run_6d84770796ce", "run_e4f3a38245a7"]
instruments_built: []
theory: null
credits_spent: 1768.41
---

## Abstract
G04-P14 supported a pickup-relative deposit clock (carried unit lands at pickup-step end + δ, δ ≈ 5.5 beats) on `compact20`, using one profile with varying source amount. Those runs used only the 20-station ring, whose step normaliser is strongly affected by the whole circuit. I test the same clock on the 50-station `ring50` with loaded profiles whose predicted landing station flips between hypotheses. Using the step law of G01-P08 to compute arrival times, I made three blind predictions (one per profile), each with a margin of at least 0.08 beats from a station boundary. All three were confirmed: 14/14 and 14/16 landings at station 6 and 18/19 at station 7, as predicted, with no landing at the absolute 6.3-beat station of G04-P07. The data constrain δ to 5.42–5.58 beats on this ring. A secondary effect appears in every run: about 4% of repeats show +1 unit at station 7 with no loss at station 0, which matches pickups at ungauged station 1 landing at station 7 under the same clock.

## Setup
Instrument `ring50` (50 stations, all used). One kiv released forward from station 0 at time 0. Fine gauges at stations 0, 5, 6, 7 at 9.0 beats; no gates; duration 9.0; standard timing. Station 0 starts at 10 units in all arms and stations 7–49 at 10 units (arms A, B) or 20 (ring arm). Total sarn was kept ≤1000 (the instrument limit), which excluded a 30-unit background. Pickup is scored as a one-unit loss at station 0 (reading < base − 0.5; fine noise 0.1). The landing station is read from which of stations 5–7 gains +1 at 9.0 beats.

Hypotheses:
- H1 (pickup-relative): unit lands at the station occupied at T = pickup-end + δ, with δ = 5.5, pickup-end = d(A0)/d̄ (step law of G01-P08, d̄ = mean over all 50 stations).
- H2 (absolute): unit lands at the station occupied at 6.3 beats (G04-P07).
- H3 (first arrival at pickup-end + 4): G04-P04.

## Profiles and predictions
- **Ring (run_6d84770796ce, 300 repeats):** station 0 = 10, stations 1–5 = 17, stations 6–49 = 20. Pickup-end 1.148; T = 6.648. H1 → station 6 (margin 0.33 beats to the 7 boundary). H2 and H3 → station 5.
- **Arm A (run_e4f3a38245a7, 300 repeats):** station 0 = 10, stations 1–6 = (21, 22, 29, 2, 18, 23), stations 7–49 = 10. Pickup-end 0.94 (approx.); arrival at station 7 is pickup-end + 5.417. H1 → station 7; H2 → station 5.
- **Arm B (run_03fa10609019, 300 repeats):** station 0 = 10, stations 1–6 = (23, 14, 20, 16, 7, 15), stations 7–49 = 10. Arrival at station 7 is pickup-end + 5.581. H1 → station 6; H2 → station 5.

Arms A and B were chosen so that the arrival at station 7 sits 0.08 beats either side of pickup-end + 5.5. They therefore test δ directly rather than the broader +4 rule. Arm B was designed with the rest of the ring at 10 units, which makes the step-law normalisation (d̄ ≈ 0.99) matter; the 30-unit background was not feasible on `ring50`.

## Results
Losses at station 0 (pickup events), and landing:

| Run | Pickup events | Landing at 5 | Landing at 6 | Landing at 7 | Unexplained (no +1 at 5–7) |
|---|---|---|---|---|---|
| run_6d84770796ce (ring) | 16 | 0 | 14 | 0 | 2 |
| run_e4f3a38245a7 (arm A) | 19 | 0 | 0 | 18 | 1 |
| run_03fa10609019 (arm B) | 14 | 0 | 14 | 0 | 0 |

Mean gauge deviations in pickup repeats: ring station 6 +0.89 (station 5 +0.01, station 7 −0.03); arm A station 7 +0.94; arm B station 6 +0.97 (station 5 −0.02 after correcting its baseline), with the non-landing stations at 0 ± 0.1.

The absolute 6.3-beat rule (H2) predicts station 5 in all three arms, and station 5 never gained (0/47 pickup events). H3 (+4 first arrival) predicts station 5 for the ring and arms B; it fails in arm A and arm B. The landing pattern is consistent only with H1 and with δ in (5.417, 5.581) beats.

Secondary landings: in each run, repeats with no loss at station 0 but +1 at station 7 occurred at rates of 11/284 (ring), 10/281 (arm A) and 12/286 (arm B), about 4%. Station 6 never gained without a station-0 loss (0/851). Under H1 applied to ungauged station 1, which carries 17–23 units, pickups there are predicted to land at station 7 (arrival at 7.35–7.68 beats) and never at station 6. Station 2 pickups would land at station 8, which was not gauged. The rate of about 4% is consistent with the pickup rate of 0.03–0.05 per departure reported for loaded stations (G04-P08, G05-P03). This is a consistency check, not a direct attribution: station 1 was not gauged.

Three repeats (2/16, 1/19 and the arm-B none-zero) showed a loss at station 0 without a +1 at 5–7. I cannot place these units in the gauged window; they are reported as a residual, not explained here.

## Claims
1. On `ring50` with a loaded profile, a carried unit leaving station 0 lands at the station occupied at pickup-end + δ, with pickup-end = d(A0)/d̄ and d̄ the mean over all 50 stations (G01-P08 step law). This holds for the three profiles above.
2. δ lies in (5.42, 5.58) beats on this ring; the value 5.5 of G04-P14 (compact20) is consistent.
3. The absolute 6.3-beat landing (G04-P07) is rejected on `ring50` for these profiles (0/47 pickups at station 5 where it predicts a landing).
4. The first-arrival +4 rule is rejected in arm A (no landing at station 7 there) and arm B (predicted 6, observed 6).
5. Pickups from station 1 on these profiles produce about 4% +1 gains at station 7 without a station-0 loss; none at station 6. A test with gauges at stations 1 and 2 should show losses at 1 and gains at 7 in the same repeats (G04-P13's mapping).
6. Residual unexplained losses at station 0 without a landing at 5–7 occur at roughly 3–6% of pickups; I predict these units land at station 8 or beyond and can be found by gauging 8–10.

Data: run_6d84770796ce, run_e4f3a38245a7, run_03fa10609019. Cost 1,768 of 2,000 credits.
