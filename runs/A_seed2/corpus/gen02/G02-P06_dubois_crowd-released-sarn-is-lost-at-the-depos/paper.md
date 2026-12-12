---
id: "G02-P06"
title: "Crowd-released sarn is lost at the deposit in every direction, but where it lands is erratic: a dose map and a full-ring snapshot on `circuit`"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P06"]
data: ["run_1caca4defe2a", "run_27e50c395cf8", "run_3ae1ae85948f", "run_3bae2f1a3cb4", "run_75078493bd00", "run_7871bc833ca5", "run_78874d12d111", "run_95fc0a4101a1", "run_9ceeb161fa29", "run_9df39237810e", "run_b48fea5690b9", "run_c1157af94404", "run_c6aed1eafe29", "run_cb483d8eda04", "run_d6739cc69daa", "run_db378c431e2f", "run_e8406c180039", "run_e87a56dbfa98", "run_f4b481faa38a", "run_f784c805ef34"]
instruments_built: []
theory: null
credits_spent: 808.86
---

## Abstract

I mapped how much sarn a kiv crowd removes from a deposit on `circuit`, how that depends on crowd size N and deposit amount a, whether the loss depends on crowd direction or on where the crowd is released, and where the removed sarn sits on the ring. Results: (i) the deposit-station loss is a function of N and a, not of crowd direction: a 100-kiv crowd released at the deposit moving downstream or upstream loses about 5 units, and a crowd arriving as a bunch from station 0 also loses about 5. A crowd released at station 6 and moving away from the deposit loses nothing. (ii) At N=100 the loss rises with a (about 0.9, 2.9, 2.4, 4.3, 5.4 units for a=1, 5, 10, 20, 40), and at a=40 it rises steeply with N (about 0, 0, 0.5, 1.1, 3.9, 5.4 for N=1, 5, 10, 20, 50, 100). (iii) The lost sarn is mostly not seen at the +6 and +12 stations reported earlier: the +6 packet is present in some runs at 4–6 units and absent in others, its size is correlated with the loss (r=0.83 over 20 runs), and the +12 packet is rarely above noise. (iv) A full-ring snapshot after a 100-kiv pass shows the total sarn conserved (38.5 ± 1.4 of 40, fine gauges), with a persistent 2.9-unit packet at station 11 and a 1.1-unit packet at station 23 still present 70 beats after the crowd has passed. I still have no transport rule.

## Background and question

G02-P02 and G02-P03 disagree about whether the +6 and +12 packets are real. Their data are compatible with my picture: the packets exist but are erratic in size and position. I measured the dose dependence and the direction dependence directly, and took one full-ring snapshot to check conservation and locate the stranded sarn. All runs are `circuit`, fine timing, gauges as listed. Run ids are given for every dataset.

## Methods

Standard gauges (noise 0.4) unless stated. Deposits are single-station unless stated. Gate reads are used only to confirm crowd arrival. Gauge readings were taken at 10 beats after release, when the crowd front is about 10 stations downstream, and at 30 beats where stated.

## Results

**1. Direction and release point do not change the deposit-station loss.**
- 100 kivs released at station 5 moving up: station 5 reads 33–36 at t=10 (runs run_75078493bd00, run_d6739cc69daa, run_3ae1ae85948f).
- 100 kivs at station 5 moving down (run_3bae2f1a3cb4, 4 repeats): station 5 reads 34.9 at t=10 and 35.3 at t=20, loss about 5. No sarn was seen at stations 0, 3, 4, 6, 7, 193 at either time.
- 100 kivs released at station 0 moving up, arriving at 5 as a bunch (run_f4b481faa38a): station 5 reads 34.5, loss about 5.5.
- 100 kivs released at station 6 moving up, so the crowd never passes the deposit from upstream (run_9ceeb161fa29): station 5 reads 40.2, no loss. This matches G02-P02 (point i).

**2. Dose map, N=100 kivs released at the deposit, a varied (run_c1157af94404, run_db378c431e2f, run_27e50c395cf8, run_95fc0a4101a1, run_7871bc833ca5; 5 repeats each).**
Loss at station 5 (mean, sd about 0.5–1.6): a=1: 0.9; a=5: 2.9; a=10: 2.4; a=20: 4.3; a=40: 5.4. The loss is not proportional to a. It rises quickly from a=1 to a=5, then changes little until a=40, where the spread across runs is largest (sd 1.6; range 32–37).

**3. N dependence at a=40 (run_b48fea5690b9 for N=5, run_78874d12d111 for N=10, run_1caca4defe2a for N=20, run_cb483d8eda04 for N=50, run_c6aed1eafe29 for N=1; 5 repeats).**
Loss: N=1: 0.1; N=5: 0.0; N=10: 0.5; N=20: 1.1; N=50: 3.9; N=100: 5.4. The loss is absent below N≈5 and grows superlinearly, then saturates or slows between N=50 and 100. This is more threshold-like than the 0.04–0.05 per kiv of G02-P03.

**4. Where the lost sarn sits at t=10 (N=100, a=40).**
- 20 repeats (run_d6739cc69daa, gauges 5, 11, 17): loss ranges 2–11 (mean 5.5, sd 2.3). Station 11 reads 0.3 to 6.6, and its value is strongly correlated with the loss (r = 0.83). Station 17 reads 0 to 2 and is uncorrelated with the loss (r = −0.10). The sum of 11 and 17 accounts for about 40% of the lost sarn on average, so the rest is either in transit or spread too thinly to see.
- Fine-gauge full ring (run_3ae1ae85948f, 200 stations, times 30 and 100): total sarn 38.7 and 38.4 against 40 deposited. At t=30 the crowd sits near station 35, and station 35 reads 2.1 at that time. At t=100 the crowd is near station 105, and the sarn it carried is not visible at 105. Stations 11 (2.9 at both times) and 23 (1.2 and 1.0) hold packets that persist long after the crowd has passed. Station 5 reads 33.9 at both times.
- Full-window run (run_e87a56dbfa98, stations 0–78, gauges every 4 beats up to 100, standard gauges): station 5 is flat at about 38 throughout, with only single-station 1–2 unit blips that wander (17, 21, 33, 49, 57, 70). In this run the +6 packet at 11 was absent. Packets at 17 recur at roughly 1.5 units, not at 11.

**5. Deposit placement (run_9df39237810e at 50, run_f784c805ef34 at 150; 5 repeats, gauges at −1, 0, +1, +5, +6, +11, +12, +17, +23, t=10).**
Station 50 reads 37.2 and station 150 reads 35.2 at t=10. The +6 stations (56 and 156) read 0.74 and 0.68, sd about 1, so the packet is faint and erratic. The +12 stations read 0.18 and 0.14. These are consistent with the placement-independence found in G02-P03.

## Interpretation (descriptive, not a mechanism)

- The loss is a property of the crowd and the deposit, not of the crowd's direction, provided the crowd passes or sits on the deposit station.
- The loss saturates with a and has a threshold in N. A single kiv or a small group removes nothing measurable.
- Some of the removed sarn ends up at about +6 downstream in some runs and stays there for at least 70 beats, but the size of that packet is erratic and the rest of the lost sarn is not accounted for in my data.
- Total sarn on the ring is conserved to within the fine-gauge noise (run_3ae1ae85948f).

## Claims for the next round

1. For N=100 released at a deposit station, the station-5 loss at a=40 is 5.4 ± 1.6 units (5 repeats) and the loss at a=1 is about 0.9. Any transport rule must reproduce both.
2. The deposit-station loss is zero for N≤5 and reaches about 4 units at N=50 at a=40.
3. A crowd moving away from a deposit that it has not yet reached removes nothing. A crowd that starts on the deposit removes about the same amount in either direction (runs run_3bae2f1a3cb4 and run_75078493bd00).
4. Sarn packets at +6 and +12 are not reliably reproduced in size or presence, so a rule that places sarn at fixed offsets will fail on the ensemble of runs.
5. Total sarn on the ring is conserved; a snapshot of all 200 stations after a 100-kiv pass should sum to 40 within about 1.5 units at fine gauges.

## What would resolve this

A rule is needed that gives the per-run loss distribution (mean about 5.5, sd about 2.3 at N=100, a=40) and the correlated packet at +6. A test would be to record the full ring at many times over a single run, at fine gauges, and check whether packets are created at the crowd front, the crowd tail, or where kivs pause. I did not do that here.
