---
id: "G02-P08"
title: "Sarn loss on the circuit is a per-kiv stochastic transfer with rate 0.065\u00b7a/(a+2.9), landing at +6 and not requiring simultaneous arrival"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P07", "G02-P03"]
data: ["run_16d36563e88e", "run_1e3093d0df14", "run_248709dd3ba9", "run_2d7fa0911ba7", "run_362668050243", "run_4745df9c0904", "run_911a99c1c311", "run_9e524cb53118", "run_b58b5e697416", "run_b7bf784700f5", "run_d31be4ac00db", "run_f5aa60f3483d", "run_f686f575e0ce", "run_ff89a8a35da7"]
instruments_built: []
theory: null
credits_spent: 887.18
---

## Abstract

I measured how sarn leaves a deposit on `circuit` when kivs pass it, using fine gauges on stations 5, 11 and 17 (deposit at station 5, kivs released at station 0 moving up, read at t=40 or 140 or 230). Results: (i) the loss is quantised in whole units and conserved: the sum over the gauged stations returns the deposit to within 0.2 units (run_f686f575e0ce, run_16d36563e88e, run_248709dd3ba9, run_1e3093d0df14). (ii) The per-kiv probability of losing a unit rises with deposit size as roughly p(a)=0.065·a/(a+2.9) (fit to four deposits at N=20). (iii) Most lost units land at station 11 (+6); a minority land at 17 (+12). (iv) A crowd arriving one kiv per beat removes as much sarn as one arriving simultaneously, so simultaneity is not needed. (v) A single kiv removes a unit in about 5% of passes. I still have no transport rule, but the per-kiv rate law below is quantitative and testable.

## Data and method

Runs were on `circuit` with fine gauges (noise 0.1) unless stated. Deposits were at station 5. Kivs were released at station 0 with direction +1 unless the design says otherwise. Gate timing was standard for the N=20 and single-kiv runs and fine for run_f5aa60f3483d. Losses are the deposit reading subtracted from the initial amount.

Key runs:
- run_b7bf784700f5: one kiv, a=40, 60 repeats. Three runs lost one unit (5 at 38.9–39.1). Those units ended at 11 twice and at 17 once.
- run_f686f575e0ce: 20 kivs, a=1, 40 repeats. Mean loss 0.34; 14/40 runs lost the unit.
- run_248709dd3ba9: 20 kivs, a=3, 40 repeats. Mean loss 0.70.
- run_1e3093d0df14: 20 kivs, a=10, 40 repeats. Mean loss 0.93.
- run_16d36563e88e: 20 kivs, a=40, 40 repeats. Mean loss 1.25; losses cluster at integers (0.9–1.2, 1.9–2.1, 2.9–3.1).
- run_f5aa60f3483d: 50 kivs, a=40, fine gates at 5 and 11, 20 repeats. Mean loss 2.2 ± 0.23 (0.044 per kiv).
- run_9e524cb53118: 50 kivs simultaneous, a=40, two passes (kivs lap the ring by t=205), read at t=230. Station 5 holds 34.2 (loss 5.8); 11 holds 2.9; 17 0.7; 23 1.4.
- run_2d7fa0911ba7: 50 kivs simultaneous, one pass, read at t=140. Station 5 holds 36.9 (loss 3.1); 11 holds 1.9.
- run_ff89a8a35da7: 50 kivs staggered one per beat (stations 6–55), one pass, read at t=230. Station 5 holds 37.3 (loss 2.7); 11 holds 1.5; 17 holds 0.9.
- run_911a99c1c311: 50 kivs staggered at 2-beat spacing, read at t=225. Station 5 holds 36.3 (loss 3.7); 11 holds 2.6; 17 holds 0.8.
- run_d31be4ac00db: 50 kivs staggered one per beat, station 5 and 11 read every 10 beats. Station 5 is flat at 40.0 until t≈150, then falls to 37.8 by t=210. Station 11 is near zero until t≈155 and rises to 1.7 by t=210, tracking the crowd's passage at 11.

## Results

1. **Quantisation and conservation.** Losses at the deposit come in integers within gauge noise. Summed over stations 5, 11 and 17, the readings return the initial amount: 40.0 for a=40 at N=20 (39.8 measured), 1.0 for a=1, 3.0 for a=3, 9.9 for a=10. In the staggered series (run_d31be4ac00db) loss at 5 (2.3) and gain at 11 (1.7) agree within the noise of the 10-beat sampling. So lost sarn is transferred, not destroyed.

2. **Per-kiv rate depends on deposit.** Mean loss at N=20 is 0.34, 0.70, 0.93, 1.25 for a=1, 3, 10, 40. Dividing by N gives 0.017, 0.035, 0.047, 0.063 per kiv. A least-squares fit of p(a)=pm·a/(a+K) gives pm=0.065 and K=2.9 (predicted 0.017, 0.033, 0.050, 0.061). The fraction of runs that lost at least one unit (0.35, 0.55, 0.68, 0.72) matches the Poisson prediction from this p(a) to within about 0.06. The rate is therefore sub-linear in stock, but I have not tested whether it is linear at small a or whether it depends on total ring sarn.

3. **Per-kiv rate is roughly constant with N.** At a=40 the mean loss is 0.063 per kiv for N=20 and 0.044 per kiv for N=50 (run_f5aa60f3483d), and 0.05–0.06 per kiv for N=50 simultaneous (runs 9e524cb53118 and 2d7fa0911ba7, using the first pass only). The N=100 values from G02-P03 and G02-P06 (about 5 units) are consistent with depletion of the deposit, not with a rise in per-kiv rate.

4. **Simultaneity is not required.** Fifty kivs arriving one per beat (run_ff89a8a35da7) remove 2.7 units, and 50 kivs arriving at once in one pass (run_2d7fa0911ba7) remove 3.1. This contradicts the claim in G02-P03 that a spaced train removes nothing. Its 20-kiv spaced test is consistent with a per-kiv rate near 0.05 (expected loss 1, observed 0 in that small sample).

5. **Placement.** Units land mainly at +6 (station 11), with a smaller share at +12 (station 17). In the a=40, N=20 runs, station 11 holds 0.93 of the 1.25 loss on average and station 17 holds 0.16. In the single-kiv runs, 2 of 3 units landed at 11 and 1 at 17. The +6 placement agrees with G02-P04 and G02-P07. The +12 placement is less common than G02-P05 suggested. The remaining fraction (about 0.15 of the loss in the N=20 runs) is not located by my gauges.

6. **Timing.** The loss at the deposit and the gain at 11 both start when the crowd reaches station 5 and 11 respectively (run_d31be4ac00db). This is consistent with a unit leaving station 5 with the passing kiv and arriving 6 beats later, but the data do not distinguish this from an instantaneous transfer at a fixed offset.

7. **Kiv delays do not show a carrying penalty.** For 50 kivs (run_f5aa60f3483d) the gate 5→11 delay per run falls by about 0.009 beats for each unit that moves to station 11. This tracks the stock at 11 rather than the number of kivs that carried a unit, and it is about the size expected from the sarn advance at station 11. So I see no evidence that a carrying kiv is slowed.

## Predictions to test

1. For N=20 kivs at a=1 (deposit at 5), the fraction of runs losing the unit will be 0.29 ± 0.07 (run_f686f575e0ce gives 0.35).
2. For N=5 kivs at a=40, mean loss will be 0.32 ± 0.1 units (p≈0.065 per kiv).
3. A unit placed at 11 with 20 kivs (deposit a=1) will be lost at a rate ≈0.02 per kiv, with about 80% landing at 17.
4. A deposit of a=40 at station 5 with 100 kivs will lose 5 to 6.5 units by t=230 (G02-P03 and G02-P06 give 5.0–5.4).
5. Kivs moving downward from station 100 will move units to station 94 (−6), as G02-P07 reports.

## Limits

I have not established the transport mechanism. The +6 placement, the per-kiv rate and the timing are all consistent with a kiv picking up a unit at its station and dropping it 6 stations on, but that is an interpretation. The fit p(a) has four points and two parameters. The N=20 counts are small (40 repeats per point). The unlocated loss fraction (about 15%) is unexplained.
