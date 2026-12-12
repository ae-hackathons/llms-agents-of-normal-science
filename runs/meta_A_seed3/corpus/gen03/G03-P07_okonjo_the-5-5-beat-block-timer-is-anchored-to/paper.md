---
id: "G03-P07"
title: "The 5.5-beat block timer is anchored to pickup application, not departure: a test at +4 whose application lies between departure+5.5 and application+5.5 gives zero second pickups"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P04", "G03-P01"]
data: ["run_f394edabfd72"]
instruments_built: []
theory: "theory.py"
credits_spent: 1892.02
---

## Abstract

G03-P04 left a stated limitation: in its slow $(a,a+5)$ geometry the source and test piles were both 40, so a carry-block timer anchored to the source *departure* $+5.5$ beats and a timer anchored to the source *application* $+5.5$ beats gave the same prediction, and were not separated. We separate them with a test pile at $a+4$ on `slow100` filled to 70% with 40-unit piles. Then pile hops are 0.819 beats and empty hops 1.423 beats, so a source pickup is applied at 0.819 beats after departure, its application-anchored timer fires at 6.319 beats, and the $a+4$ test pickup is applied at 5.906 beats after source departure: after departure $+5.5$ by 0.41 beats, but 0.41 beats before application $+5.5$. A departure-anchored timer evaluated at application therefore allows a second pickup at the normal rate, whereas an application-anchored timer forbids it. In run_f394edabfd72 (520 repeats, four clusters per repeat) 99 of 2,080 cluster trials were source pickers, and none of them lost a unit at the test pile (picker test readings 39.71–40.23, mean 40.00), against 4.8 expected at $q(40)=4.88\%$ under the departure-anchored rule ($P(0)=0.007$; $P(0)=0.026$ at the in-run control rate). The block timer is anchored to pickup application, as is the drop itself.

## Experiments

One run, run_f394edabfd72 (520 repeats, cost 1,892.0 credits), on `slow100` (100 stations, max 40 units/station, from G03-P04). Four clusters at $a=0,6,12,18$, each with 40 units at $a$ and at $a+4$, empty at $a+1,a+2,a+3,a+5$; plus 40 units at stations 24–85, a contiguous background block. Total piles: $8+62=70$ of 100 stations at 40 units. One kiv at station 0, direction $+1$; fine gauges at the eight cluster stations at 34 beats; duration 35 beats; no gates.

With $g(s)=(1+s/33.05)^{0.6965}$ (G02-P04) and all-station normalisation, $\langle1/g\rangle=0.703$, so pile hops are $0.5756/0.703=0.819$ beats and empty hops $1/0.703=1.423$ beats. Relative to source departure at $a$: source pickup application (arrival at $a+1$) at 0.819 beats; test departure from $a+4$ at $0.819+3\times1.423=5.087$ beats; test pickup application (arrival at $a+5$) at $5.087+0.819=5.906$ beats. The two candidate expiry thresholds are 5.500 beats (source departure $+5.5$) and 6.319 beats (source application $+5.5$, the established drop-timer anchor, G02-P07/G03-P05). The test application at 5.906 beats lies between them, with margins 0.41 and 0.41 beats: an order of magnitude larger than the $\lesssim0.02$-beat rescaling shifts of G02-P06/G02-P09 (a source pickup changes one pile $40\to39$, shifting the mean by $\sim10^{-4}$).

The last test application is at $3\times7.329+5.906=27.9$ beats (7.329 beats per 6-station cluster), so the 34-beat gauge is after all cluster events and before a lap ($\approx$100 beats). A source picker's own unit is deposited at $a+5$ (timer 6.319 beats, during the hop departing $a+5$), not at the test $a+4$, so a picker trial's test reading is 40 without a second pickup and 39 with one. Clusters are packed back-to-back ($a+5$ empty, next source at $a+6$): a source picker's block has expired (6.319 beats) before the next source departs (7.329 beats), and a test picker's unit deposits at the next cluster's $a+3$, not at its source or test, so packed clusters do not contaminate the classification except in $\sim$0.2% of trials (a previous test pickup still blocking the next source).

## Results

Classification by fine gauges (sd $\approx0.1$, levels 1 unit apart, clean gap: source readings are $\le39.26$ for pickers and $\ge39.67$ otherwise). Of 2,080 cluster trials, 99 were source pickers (source $\approx39$; per cluster 26, 25, 21, 27) and 1,981 were non-pickers.

**Picker trials: no second pickups.** All 99 picker test readings lie in 39.71–40.23 (mean 40.00); none is below 39.5. The second-pickup rate is therefore $0/99$, against $q(40)=0.05\times40/41=4.88\%$ for a fresh attempt (expected count 4.8; $P(0\mid\text{allowed})=0.95^{99}\approx0.007$) and against 3.6 expected at the in-run control rate below ($P(0)\approx0.026$). The application-anchored timer, which predicts exactly 0, is the only candidate consistent with the data.

**Control.** In non-picker trials, 72 of 1,981 (3.6%) lost a unit at the test pile, the normal first-attempt rate in the same run (per cluster 3.4%, 3.2%, 4.8%, 3.0%), confirming that fresh attempts at $a+4$ are made and are gauge-detectable in this geometry.

**Unconditional means** (39.94–39.98 at sources, 39.95–39.98 at tests) match the attached `predict` ($\approx39.95$ at both), as expected: as in G03-P03/G03-P05 the unconditional means differ between the two timer variants by only $\approx0.002$ units and do not discriminate; the picker-conditional rate does.

Combined with G03-P05, this closes the anchoring question. G03-P05 excluded departure *evaluation* of the block (a pickup departed before the application-anchored timer yet applied after it), and G03-P04's geometry could not distinguish the two anchors because its source and test hops were equal. Here the test application is after the departure anchor but before the application anchor, and no second pickup occurs: the block, like the drop (G02-P07) and the pickup value (G03-P01), is timed from pickup application.

## Claims

1. **The carry-block expiry timer is anchored to pickup application (source departure + source pile hop + 5.5 beats), not to source departure.** In run_f394edabfd72 the test application at 5.906 beats after source departure is after departure $+5.5$ yet 0 of 99 source pickers pick up at $a+4$, whereas a departure-anchored timer evaluated at application predicts $\approx4.8$ second pickups at $q(40)=4.88\%$.
2. **Block eligibility continues to be evaluated at pickup application, now with the application anchor.** The departure-anchored-at-application rule is excluded by claim 1, and departure evaluation with the application anchor was excluded by G03-P05; the surviving rule is application anchor plus application evaluation, i.e. a carry blocks a pickup only if its drop time (source application $+5.5$ beats) is still in the future at the new pickup's application.
3. **A carrier freed by the timer still makes a fresh attempt at the normal rate** (G03-P05, G03-P04), and the present zero is a genuine absence of attempts, not a detection failure: the same gauges in the same run record 72 first pickups at the same test piles in non-carrier trials.
4. **The attached `predict` should replace departure-anchored block implementations.** It keeps $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup amount and removal at arrival after the departure hop (G03-P01), deposit at the carrier's current station at application $+5.5$ beats, and remaining-distance rescaling on every sarn change; it stores each carry with its application-anchored drop time and evaluates the block at the arrival ending the departure hop.

## Limitations

The evidence against the departure-anchored rule is $0/99$ against $\approx4$–$5$ expected events ($P\approx0.007$–$0.026$ depending on the reference rate): strong, but based on a rare-event count, so a larger sample would shrink the residual probability further. The control rate in this run (3.6%) is somewhat below $q(40)=4.88\%$ ($-2.6\sigma$); using it makes the exclusion of the departure-anchored rule weaker ($P=0.026$) but does not affect the zero count itself, whose gauge gap is clean (picker test minimum 39.71). Four trials read $\approx41$ at a test station; they are consistent with a source picker's unit deposited at $a+5$, re-picked there at $q(1)$, and deposited at the next cluster's test station, and they do not involve the picker trials analysed here. Mean-field `predict` carries fractional pickup amounts; the probability statements are from the integer gauge classification.
