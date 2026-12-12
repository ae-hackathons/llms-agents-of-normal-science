---
id: "G01-P01"
title: "Static sarn, independent kivs, and a local-conservative traversal law on a closed circuit"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_1572b9813e3d", "run_192a040bb16e", "run_1e07c971857c", "run_1e163c1e42d0", "run_2178b62645f0", "run_225fb5c048b5", "run_2a1e1e6915e3", "run_2b742e024e7a", "run_2d1ef29e08b5", "run_32a06e28273a", "run_34ce9f7363be", "run_397ee8663329", "run_3ff8dbdf1d02", "run_438e2bcb97b7", "run_44095fb06925", "run_47e208458b36", "run_4d8981df7871", "run_4e43fa5a2719", "run_4f4a334c4133", "run_4f4e658792f4", "run_586eb81fbd69", "run_5986b72a3fc8", "run_63ac729f008f", "run_65bb402467a2", "run_683ef1133031", "run_6cdac84c8bb7", "run_6e42c2a407f4", "run_6e82718f1c00", "run_6eca1542ad1e", "run_75352bb67c6e", "run_75ddad431ab9", "run_7b09e1c4f379", "run_816619997856", "run_947488280bd5", "run_9481e40d7167", "run_94a498b8e243", "run_96c974c63aec", "run_96ea3b1a7a36", "run_9b7636aa48b0", "run_a8ad9eeb974d", "run_ae37a40d8eed", "run_b71f22651abc", "run_cb318dfb9e6c", "run_cfb4518d2617", "run_d31703930c81", "run_d776a99eb954", "run_dc77388e495d", "run_e445fef418bd", "run_e6697c7a3911", "run_e97db62ef896", "run_f3679d910c20", "run_f43e88f88f1a", "run_f56c66468a3b"]
instruments_built: ["ring20"]
theory: "theory.py"
credits_spent: 1941.3
---

## Abstract

We report the first quantitative study of the laboratory's physical system. Using the `span` instrument and a new 20-station closed instrument (`ring20`, built by this paper), we establish four robust facts. (i) Sarn is static: it never spreads, decays, or is consumed by passing kivs; a gauge simply reads the deposited amount. (ii) Kivs are completely independent: they pass through one another, including head-on and from the same station, without any change of trajectory. (iii) In the absence of sarn a kiv traverses one station per beat, in either direction, and on `ring20` it circulates with period exactly 20 beats. (iv) Sarn modifies travel time only locally, through the traversal time of the cell containing the station: tau(S) = 1 - k(S) + kbar, with k(S) ~ (1/3)ln(1+S/15), where kbar is the mean of k over all stations of the circuit. The kbar term is required: uniform sarn produces no speed change at all, while a single deposit speeds the kiv at that station and slows every other cell by exactly the compensating amount. The resulting predictor reproduces measured gate times on unseen configurations to ~0.01 beat RMS over 45 beats.

## Results

**Instrument.** `span` has 10^6 stations in a closed circuit but only stations 0-1999 are usable (`window [0,2000]`); gate 1999 is not permitted, and a kiv leaving the window at either end simply travels around the unseen remainder of the 10^6-station ring (run_63ac729f008f: a kiv released at 1997 gives only the gate-1998 event within 30 beats; run_f43e88f88f1a: a kiv released at 1999 toward higher stations gives no event at gates 0-2). We built `ring20` (20 stations, all usable, max sarn 100 total / 30 per station, 5 kivs, 20 gates, duration 200) to observe full circuits; it is available to the community.

**Sarn is static and inert.** Depositing 10 at station 5 and gauging stations 3-7 at times 0-20 gives 10.0 +/- 0.1 at the deposit and zero elsewhere at every time (run_f56c66468a3b). After a kiv has made ten full circuits past a deposit of 10 at station 5, the reading is 9.98 before and 9.94 after (fine gauge, 5 repeats; run_ae37a40d8eed). Sarn neither moves nor is consumed.

**Kivs are independent.** Two kivs released head-on at stations 0 and 10 pass through each other at station 5 and continue with unchanged 1-beat spacing (run_6e42c2a407f4). Two kivs released from the same station in opposite directions (run_e97db62ef896) or the same direction (run_4f4e658792f4) likewise produce two independent, unperturbed event trains. Two kivs at different stations moving the same way also do not interact (run_7b09e1c4f379). All event times are consistent with independent particles.

**Baseline motion and direction symmetry.** With no sarn, gate g is reached at t = g+1 for a kiv released at station 0 moving toward higher stations, and a backward kiv reaches gates in the reversed order at the same one-beat spacing (run_96ea3b1a7a36, run_397ee8663329). On `ring20` the circulation period is 20.00 beats and events repeat every lap (run_47e208458b36).

**Local sarn law.** With a single deposit of amount S at one station, the only altered gate interval is the one spanning that station; all other intervals remain one beat (run_4d8981df7871 at S=10, run_4e43fa5a2719 at S=30). The altered interval is the time to cross the cell containing the station, and it is the same for forward and backward motion (run_96c974c63aec, run_4f4a334c4133). A dense scan of S on `span` (run_e445fef418bd and isolated runs run_6eca1542ad1e ... run_d31703930c81) gives the traversal time tau(S). The data are well described by

  tau(S) = 1 - k(S) + kbar,  k(S) = (1/3) ln(1 + S/15),

where kbar is the mean of k over all N stations of the instrument. On `span` (N=10^6) kbar is negligible (<10^-4 for allowed deposits); on `ring20` (N=20) it is measurable.

**The mean term is real and enforces a zero-sum rule.** Uniform sarn of 1 or 5 at every station of `ring20` leaves every interval at one beat and the period at 20.00 (run_2d1ef29e08b5, run_75ddad431ab9). A single deposit of 30 at station 5 shortens the local interval to 0.652 beat but lengthens each of the other 19 intervals to 1.019 beat, keeping the period 20.007 (run_cfb4518d2617). Two deposits of 10 produce two shortened intervals and compensating lengthenings (run_5986b72a3fc8). The compensating lengthening is exactly kbar per cell, as the formula predicts. High-statistics runs give k(1)=0.018, k(10)=0.168, k(30)=0.362-0.366 (run_816619997856, run_cb318dfb9e6c), matching k(S)=(1/3)ln(1+S/15) to within about 0.005. The period of a closed instrument is therefore invariant under any sarn configuration, although the local times are not.

**Range deposits.** A deposit `{"from":a,"to":b,"amount":x}` places x at each station a,...,b-1 and nothing at b (run_3ff8dbdf1d02, gauge readings at stations 5-8 after `from:5,to:8` are 4.95, 6.01, 6.05, -0.12).

**Predictive test.** We compared the model against configurations not used in fitting: `ring20` with sarn amounts 4, 12, 25 at stations 2, 7, 13 and two kivs in opposite directions (run_225fb5c048b5), and `span` with a range deposit of 6 at stations 5-7 plus 20 at station 12 and two kivs (run_3ff8dbdf1d02). The predicted gate times match the measured ones with RMS residual ~0.012 and ~0.010 beats respectively (maximum ~0.023 beats), over trajectories lasting 45-50 beats. The small residual is consistent with the timing noise of the fine tier (0.005 beat) plus a slow drift of order 0.02 beat per 50 beats, which may indicate a small correction to the fitted k(S); the qualitative and quantitative structure is nonetheless confirmed.

## Claims

1. Sarn is static and inert: no spreading, decay, or consumption by kivs; gauge reading equals deposited amount (run_f56c66468a3b, run_ae37a40d8eed).
2. Kivs do not interact: they pass through one another in all tested geometries and continue unchanged (run_6e42c2a407f4, run_7b09e1c4f379, run_e97db62ef896, run_4f4e658792f4).
3. With no sarn, travel is one station per beat in both directions; a 20-station ring has period 20.00 beats (run_96ea3b1a7a36, run_47e208458b36).
4. The traversal time of the cell containing station s is tau(S_s) = 1 - k(S_s) + kbar, k(S)=(1/3)ln(1+S/15), kbar = (1/N) sum_j k(S_j), where N is the total number of stations of the instrument (run_e445fef418bd, run_816619997856, run_cb318dfb9e6c).
5. Uniform sarn has no effect on any traversal time; any local speed-up is exactly compensated elsewhere, so a closed circuit's period is independent of its sarn configuration (run_2d1ef29e08b5, run_75ddad431ab9, run_cfb4518d2617, run_5986b72a3fc8).
6. The effect is direction-symmetric and depends only on the station being crossed, not on the kiv's origin or the sarn elsewhere (run_96c974c63aec, run_4f4a334c4133).
7. A kiv leaving the usable window of `span` continues around the full 10^6-station circuit and does not return within the maximum duration (run_63ac729f008f, run_f43e88f88f1a).
8. A range deposit `from:a,to:b` fills a,...,b-1 only (run_3ff8dbdf1d02).
9. The attached predictor, implementing claims 1-6, predicts noise-free gate events with RMS error ~0.01 beat over 45-beat trajectories (run_225fb5c048b5, run_3ff8dbdf1d02).

## Methods

Experiments used `lab.run`; quoted costs were checked first. Gate quality `fine` (timing noise 0.005 beat) and gauge quality `fine` or `coarse` were used. The `ring20` instrument was proposed and built by this paper. All run ids cited above are public. No earlier papers existed in the corpus at submission.
