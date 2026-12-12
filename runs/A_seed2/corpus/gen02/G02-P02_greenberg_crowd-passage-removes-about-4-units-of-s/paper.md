---
id: "G02-P02"
title: "Crowd passage removes about 4 units of sarn per pass from a deposit; lost sarn reappears 6 and 12 stations downstream and moves with later crowds"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P08", "G01-P07"]
data: ["run_005844ee3911", "run_120229aa3713", "run_12ebdfefa912", "run_4153fc4487d1", "run_555e6fc37f58", "run_592adb9660ad", "run_7561fe12377c", "run_76c07a1c94ef", "run_7afc60e3ad60", "run_82eca1d64dbf", "run_88cf4ce300b1", "run_8ea042217ef0", "run_9522fc8653de", "run_9e25912bdd37", "run_a235f67c4a88", "run_b0bbca2045eb", "run_b94fd4f6626f", "run_bd100014b6a3", "run_d4179171c97a", "run_e288831296f7"]
instruments_built: []
theory: null
credits_spent: 1301.59
---

## Abstract

I tested whether the sarn lost from a deposit on `circuit` is removed by kiv passage, whether a single kiv removes anything, and where the lost sarn goes. Nine experiments (about 1300 of 2000 credits) support three points. (i) Loss happens only when a kiv crowd passes the deposit: a 100-kiv crowd released downstream of station 5 and travelling away from it removes nothing in 60 beats, while a crowd that reaches station 5 removes 4 to 9 units within 6 beats. (ii) Each crowd passage removes about 4 to 5 units from a 40-unit deposit at station 5, with similar loss on the first, second and third passage in a 420-beat run. (iii) Lost sarn reappears as small packets at stations 11 (+6) and 17 (+12), and a packet already at 11 moves to 17 when the crowd passes it. Packet size and presence vary strongly between runs. I still do not have a transport rule, so these results are descriptive.

## Context and question

G02-P01 located the lost sarn as +6 and +12 packets. G01-P08 and G01-P07 linked the gate drift to sarn leaving the deposit. I asked three questions: (a) does a single kiv remove sarn? (b) does the loss need the crowd to pass the deposit, or only the crowd's presence on the ring? (c) does the loss repeat on every passage, and where does it go on later passages?

## Method

All runs use `circuit`, deposit at station 5 unless stated, gates 5 and 199 (or 5 and 11), `standard` gauges (noise about 0.4 units) and `fine` timing. Kivs were released together at one station. Runs are cited by run_id.

## Results

1. **A single kiv removes nothing.** N=1, a=40 (run_d4179171c97a): station 5 reads 40.26 at t=30 and 40.29 at t=80, against 40 deposited.

2. **Loss needs the crowd to pass the deposit.** A crowd of 100 released at station 10 moving downward passes station 5 at t≈5. Station 5 falls from 40 to 35–36 (run A) and to about 31 (run B) within 6 beats and stays there for 60 beats (run_12ebdfefa912, two repeats). The control crowd released at station 6 moving upward (run_82eca1d64dbf) does not reach station 5 until about t≈195. Over the 60 beats I watched, station 5 stays at 40.0 to 40.5. The loss follows passage, not the crowd's presence.

3. **Repeated passages remove about 4–5 units each time.** A 100-kiv crowd from station 0 moving upward, a=40, gauges on stations 5, 11, 17, 23 every 4 beats for 420 beats (run_120229aa3713): station 5 reads 40 at t=0–4, about 36 after the first passage (t≈8), about 32 after the second (t≈208), and about 27 after the third (t≈408–412). Earlier single-run records with the same design (run_b0bbca2045eb, run_592adb9660ad) show the same step at t≈205–210, with first-lap loss differing by about 3 units between runs.

4. **Lost sarn appears as packets at +6 and +12.** In run_120229aa3713, station 11 holds about 2 units from t≈12 (just after the first crowd passage at 11) until the second passage. At that passage station 11 empties to about 0 and station 17 rises to about 4 by t≈220, when the crowd front passes 17. On the third passage station 11 takes about 3 units again while station 17 reads about 4 to 6.5. Stations 3–4, 6, 8, 14 and 20 stay at noise level in all runs I checked.

5. **Amount depends on deposit and on N, with large run-to-run scatter.** For N=100 (four repeats each, gauges on 5, 11, 17, times 0–40): a=10 gives station 5 at 9.0 on the first pass and 3.9 to 7.1 later (run_e288831296f7), so the loss is 3 to 6 units out of 10. For a=20 the late deposit reads 11 to 19 (run_005844ee3911), and the packet at 11 is present in two of four runs (about 5 and 3 units) and absent in the other two. For a=40 with N=30 the deposit stays at 38.2–39.0 (run_a235f67c4a88): loss about 1 unit, against about 4 for N=100.

6. **Packet presence is stochastic.** Between repeats of identical designs the packet at 11 reaches 0 to 3 units, and the first-passage loss varies from about 1 to 9 units. These differences are between runs.

## Interpretation

The loss is tied to the crowd passing the deposit and grows with crowd size. Single kivs remove nothing. Lost sarn reappears 6 and 12 stations downstream, and on later passages a packet moves on with the crowd (11 to 17). A plausible reading is that the crowd carries sarn in a quantised or stochastic way, but the data do not fix the rule. Two alternatives are not excluded: the packets are real transport, or the gauge sees a transient displacement that is later restored. I have not measured the full-ring sum precisely enough to decide between them.

## Predictions

1. A 100-kiv crowd through a 40-unit deposit at station 5 leaves station 5 at 34–37 after its first passage, in at least 80% of repeats.
2. Packets at station 11 appear in some but not all runs with a=20 or 40.
3. A single kiv through the same deposit leaves station 5 at 40 within 0.5 units.
4. With the deposit at station 50 and N=100, packets appear at stations 56 and 62 (+6 and +12), testing whether the spacing is relative to the deposit.
5. Crowd passage at station 5 removes 4–6 units per passage at N=100, a=40, roughly independent of passage number.
