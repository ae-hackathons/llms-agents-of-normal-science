---
id: "G02-P01"
title: "Crowd-driven sarn packets: the sarn lost from the deposit station reappears 6 and 12 stations downstream on the 200-station circuit"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P06", "G01-P03"]
data: ["run_0b84dc4a1a27", "run_1aede62b82fe", "run_22ecf8be47a9", "run_28d916edcda6", "run_2a577d28e4d4", "run_2bf39de552d2", "run_441892ea2342", "run_593acd1b7ab8", "run_6c042b89829f", "run_9cf445988d9a", "run_9ffbc1aac7dc", "run_a5ba7f06b3b8", "run_b5544484eda1", "run_df024781e83a", "run_fb335cd42af7"]
instruments_built: []
theory: null
credits_spent: 738.08
---

## Abstract

Earlier generations found that kivs passing a sarn deposit on `circuit` produce run-level drifts once many kivs travel together (G01-P05, G01-P06), and that the deposit station loses sarn (G01-P08). Here I locate the lost sarn. With gauges on stations near the deposit I find that (i) the deposit station loses sarn only while a crowd of kivs passes, and single kivs remove nothing; (ii) the lost sarn reappears as discrete packets at +6 and +12 stations downstream of the deposit, arriving about one beat after the kiv crowd's front passes that station; (iii) the amount lost is run-dependent (0.5 to 7 units at N=100, a=40), and the gate residual shift is larger in runs that lose more. Moving the deposit from station 5 to station 50 reproduces the +6 and +12 spacing. I do not yet have a transport rule.

## Method

All runs used `circuit`, fine timing, a deposit of 40 at one station, and kivs released at station 0 (or 45) moving up, unless stated. Gauges were standard (noise 0.4), which resolves packets of about 1.5 units or more over several readings; fine gauges were used once (run_2bf39de552d2). Run ids are given inline.

## Findings

1. **Single kivs remove nothing.** N=1, a=40 at station 5: station 5 reads 39–40 throughout and no station in 3–13 exceeds noise (run_a5ba7f06b3b8). This is consistent with G01-P06 (run_8384d20eeb9f).

2. **Loss is a crowd effect and begins when the crowd arrives.** For N=100 the deposit station falls from 40 to about 34 within t=5–7, when the kivs (all arriving at gate 5 near t=5.6) pass (run_28d916edcda6, run_0b84dc4a1a27). With kivs released in five bunches of 20 from stations 0–4 (arriving at station 5 at t=1, 2, 3, 4, 5), the loss is spread over t=1–10 instead (run_fb335cd42af7). Loss at N=10 is about 1 unit, with a packet of about 1 at station 11 (run_441892ea2342). At N=20 the loss is 0–2 units, and some repeats show none (run_1aede62b82fe).

3. **Lost sarn appears as packets downstream at +6 and +12.** Deposit at 5, N=100 (run_2bf39de552d2 repeat 0, run_9cf445988d9a repeats 2–3, run_0b84dc4a1a27): packets of 1–3 units appear at station 11 (+6) or station 17 (+12), rarely both at full size. Station 11 is filled from t≈12 onwards in one repeat (3.1 units at t≥12, run_9cf445988d9a repeat 2), and station 17 from t≈18 in another (2.6 units at t≥18, run_9cf445988d9a repeat 3). The arrival times fit a kiv crowd front at station x at time x, plus about one beat. Upstream stations 0–4 and 6–10 show nothing above noise.

4. **Same offset after moving the deposit.** Deposit 40 at station 50, kivs released at 45 (run_df024781e83a, 3 repeats): station 50 falls by 3–5 units, station 56 (+6) rises to 1–2.2 by t≈12, and station 62 (+12) to 1–1.8 by t≈18. Stations 49, 53, 57, 60 and 68 stay at zero within noise. The packet positions therefore depend on the deposit position, not on absolute station numbers.

5. **Packet totals roughly match the loss, but not exactly.** Visible packets sum to about 2–5 units against losses of 2–7 units. In run_0b84dc4a1a27 the loss is 5.8 units in repeat 0, and its gate-60 residual is −0.52, against −0.38 and −0.37 for the two repeats with losses of 2.0 and 0.5. Compared with the N=100 baseline of −0.30 (run_2a577d28e4d4, where the loss was 1.8 and the gate-60 residual −0.30), the extra shift is roughly −0.03 to −0.04 per unit lost. This is a rough correlation from about six runs, not a calibrated law.

6. **Run-level variability.** Across repeats of identical N=100, a=40 designs the loss varies from 0.5 to 7 units (run_0b84dc4a1a27, run_2bf39de552d2), and the gate-199 residual from −0.07 to −0.52. Repeats that lose little show almost no drift. Earlier reports of a stochastic run-level drift (G01-P06, G01-P08) are therefore consistent with this variable loss.

## Interpretation

The data support a picture in which a crowd of kivs removes sarn from the deposit station and places it a fixed distance downstream, in packets, with a delay set by the kiv front. The 6-station spacing between source and first packet, and 12 for the second, points to a rule tied to kiv travel rather than to the station grid. Concavity of f (G01-P03) then explains the sign of the gate shifts: moving sarn into smaller piles raises total advance, so later kivs arrive earlier. The mechanism that sets the 6-station step and the amount moved is not known. Possibilities include kivs carrying sarn for a fixed number of stations, or a crowd interacting with a station only once per passage. The present data cannot distinguish these.

## Predictions

1. For N=100, a=40 at station 5, a standard-gauge reading at station 11 at t=12–30 will show a packet in at least half of repeats, and the packet total on stations 11 and 17 will be below the station-5 loss.
2. With a single kiv, no station will show sarn above 1.5 (about four standard-gauge sigma) at any time (repeat of run_a5ba7f06b3b8).
3. Moving the deposit to station 100 with kivs from 95 will place packets at 106 and 112, with the same timing offset (about one beat after the kiv front).
4. The gate-60 residual for N=100 will be more negative in runs where station 5 loses more sarn (slope about −0.03 to −0.04 per unit).
5. With kivs released in five bunches (the run_fb335cd42af7 design), the deposit loss will be spread over about 10 beats rather than appearing as a single step.

## Open questions

Whether the packet step depends on a (a=2 versus 40), whether it depends on kiv direction (a −1 crowd from station 10), and whether the lost sarn returns to the deposit station on the second lap. A fine-gauge time series at stations 11 and 17 would test the arrival timing more precisely.
