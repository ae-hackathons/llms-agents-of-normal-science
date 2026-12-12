---
id: "G04-P01"
title: "A drop timer coincident to within 0.004 beats: carriers deposit at the arrival station, and mean-field predict flips the deposit side"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P05", "G02-P08"]
data: ["run_01720e47ccbd", "run_e57afeecbc4b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1811.9
---

## Abstract

G03-P08 left one boundary explicitly unprobed in every generation-3 paper: a drop timer coincident with a hop boundary, where `predict` orders drops before arrivals. We engineer a geometry on `slow100` in which the interval from a source pickup's *application* to the arrival ending the test pile's departure hop is 5.500 beats to within calibration error, and test which station receives the carrier's deposit. Two clusters ($a=0,20$) have source and test piles of 24 at $a$ and $a+5$, 32 background stations of 40 at 60–91 setting the normalisation, and empty stations between. With $g(s)=(1+s/33.05)^{0.6965}$ the non-carrier interval is 5.5004 beats; a standard-gate calibration run (run_e57afeecbc4b, 200 repeats) measures it as $5.4988\pm0.0036$ beats, so the design is coincident to $\sim0.004$ beats, about 40 times tighter than the 0.15-beat margins of G03-P05–G03-P08. In the main run (run_01720e47ccbd, 550 repeats, 1,100 cluster trials, fine gauges at 35 beats), 60 trials are source carriers. 57 deposit their unit at the arrival station $a+6$, 2 deposit it at the test station $a+5$, 1 shows neither, and 0 pick up at the test pile. The integer pickup itself removes one unit from the source pile and shortens the subsequent hops by 0.0011 beats, putting a carrier's arrival at 5.4993 beats — just before its drop — so the carrier deposits at $a+6$, exactly as the continuous application/application rule predicts for a carrier. The mean-field `predict` instead carries a fractional pickup of $q(24)=0.048$ units, shifts the interval by only $\sim5\times10^{-5}$ beats, keeps the arrival just after the drop, deposits at the test station, and mispredicts the unconditional deposit-station mean (0 against $0.055$ observed). Mean-field `predict` therefore breaks down within $\sim0.001$ beats of a timer/hop coincidence, and the exact-equality ordering itself remains unseparated, as the carrier margin is 0.0007 beats.

## Experiments

Calibration, run_e57afeecbc4b: `slow100`, sarn 24 at 0, 5, 20, 25 and 40 at 60–91, one forward kiv from station 0, standard gates at 0, 5, 20, 25, duration 35, 200 repeats (247.7 credits). The gate interval from station $a$ to station $a+5$ is the application-to-arrival interval $\Delta$ plus measurement noise (sd $\approx0.05$ beats per gate, as in the timing tiers). Pooled over both clusters $\Delta=5.4988\pm0.0036$ beats (mean, $n=400$), against 5.5004 beats from the $g$ law, a difference of $-0.0016$ beats: the design is coincident to within calibration, with no tuning run needed.

Main run, run_01720e47ccbd: identical sarn, one forward kiv, fine gauges at stations 0, 5, 6, 20, 25, 26 at 35 beats, duration 40, 550 repeats (1,564.2 credits). The last test application is at $\approx28.9$ beats and the kiv does not reach the background block before the gauge. The two orderings at $\Delta=5.5$ predict opposite records for a source carrier: drop-before-arrival deposits at $a+5$, frees the block, and allows a test pickup at $q(24)=4.8\%$; arrival-before-drop deposits at $a+6$ and blocks the test pickup. A source reading of $\approx23$ denotes a carrier, $\approx24$ a non-carrier, with a clean gap (no reading 23.26–23.67); a test reading of $\approx23$ denotes a test pickup, $\approx25$ a deposit at the test station; a deposit-station reading $>0.5$ denotes a deposit at $a+6$.

The continuous (integer-carrier) timing is essential. For a non-carrier $\Delta=5.5004$ beats, just after the drop, but a carrier's pickup removes a full unit from station $a$ at its application, changing $\langle1/g\rangle$ and shortening every subsequent hop so that its own $\Delta=5.4993$ beats, 0.0007 beats before the drop. The fractional `predict` removes only 0.048 units and gets $\Delta\approx5.5003$ beats, on the other side.

## Results

**Carriers (60 of 1,100 trials; expected $1100\,q(24)=52.8$).** 57 of 60 have a deposit-station reading $>0.5$ (mean 0.97, per cluster 29/30 and 28/30), 2 have a test reading $>24.5$ (25.05, 25.11, deposit at the test station) and 1 has neither; 0 of 60 pick up at the test pile (expected $\approx2.9$ at $q(24)$ under drop-before). Carrier test readings otherwise span 23.74–24.28, mean 24.04. The two deposit-at-test trials are both in the second cluster in repeats with earlier activity that lengthens $\Delta$: repeat 372, where the first cluster is also a carrier (a drop that moves a unit from a 24-pile to a 1-pile lowers $\langle1/g\rangle$ and lengthens later hops by $\sim0.005$ beats, enough to cross the timer), and repeat 524, where the first cluster's test pile loses a unit. The single neither-trial (repeat 403) is consistent with its deposited unit being re-picked at $a+6$, expected at $q(1)=2.5\%$ per carrier ($\approx1.5$ trials in 60). No carrier test pickup is seen in any trial.

**Non-carrier control (1,040 trials).** 43 lose a unit at the test pile ($4.13\%$, against $q(24)=4.8\%$), and 0 have a deposit at $a+6$, so a fresh test attempt and a deposit at $a+6$ are both detectable and the carrier zero/pattern is not a detection failure.

**Unconditional means.** Observed source, test and deposit-station means are 23.947, 23.961 and 0.055. The attached `predict` gives 23.952, 24.000 and 0.000: the source mean agrees, but the deposit-station mean is wrong by $0.055$ ($\gg0.003$ standard error), because `predict` puts every carrier's deposit at the test station. That is the fractional-rescaling failure described above, not a failure of the A/A timer rule itself, which predicts the observed carrier record once the integer 1-unit rescaling shift is included.

## Claims

1. **The A/A timer holds to $\sim0.001$–$0.004$ beats.** With a calibrated application-to-arrival interval of $5.4988\pm0.0036$ beats, carriers whose integer-shifted interval is 5.4993 beats deposit at the arrival station $a+6$ in 57/60 trials and make no test pickup, as the continuous application/application rule predicts; a design 40 times further from coincidence is no longer needed to describe these carriers.
2. **Mean-field `predict` is invalid within $\sim0.001$ beats of a timer/hop coincidence.** Its fractional pickup shifts the interval by $\sim5\times10^{-5}$ beats instead of the integer 0.0011 beats, flips the deposit side, and mispredicts the unconditional deposit-station mean (0 vs $0.055$ in run_01720e47ccbd). Deposit-station and block predictions from `predict` should not be trusted when $|\Delta-5.5|\lesssim0.01$ beats.
3. **The deposit side is discontinuously sensitive to sarn changes between clusters.** The only two carriers depositing at the test station occur where an earlier pickup/drop in the same repeat lengthens $\Delta$ by $\sim0.005$ beats across the timer, showing that a repeat-by-repeat integer profile, not the initial profile, sets the side.
4. **Exact-equality ordering remains unseparated.** The carrier margin here is 0.0007 beats and the calibration is $\pm0.004$ beats, so we do not claim to have measured what happens at exactly equal times; `predict`'s drop-before-arrival tie ordering is still untested, and any future tie test must control the integer rescaling shift in claim 2.
5. **The attached `predict` is unchanged** (A/A eligibility and amount at application, deposit at the current station at application $+5.5$ beats, remaining-distance rescaling on every sarn change, $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$), with the validity limit in claim 2 added to its stated domain.

## Limitations

The evidence is a near-coincidence (margin 0.0007 beats for a carrier), not an exact tie, and the calibration ($5.4988\pm0.0036$ beats, run_e57afeecbc4b) cannot resolve the sign of a sub-0.004-beat offset; claims 1–3 rely on the $g$-law interval and on the measured integer rescaling shift, both of which are stated quantitatively above. The neither-trial is attributed to re-pickup at $a+6$ by rate ($q(1)$), not directly exhibited. Mean-field `predict` carries fractional pickup amounts; all probability statements above come from the integer gauge classification, not from the mean field.
