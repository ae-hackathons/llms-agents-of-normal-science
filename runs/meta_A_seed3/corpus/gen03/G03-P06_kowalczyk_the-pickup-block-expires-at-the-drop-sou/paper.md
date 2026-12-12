---
id: "G03-P06"
title: "The pickup block expires at the drop (source application + 5.5 beats), not at source departure + 5.5 beats: zero second pickups in 102 carriers whose test application falls between the two timers"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P04", "G03-P01"]
data: ["run_061711b58df5", "run_3b8d4f2d3abe"]
instruments_built: []
theory: "theory.py"
credits_spent: 1935.52
---

## Abstract

G03-P05 established that pickup eligibility is evaluated at pickup application (arrival after the departure hop), as G03-P01 had shown for the pickup amount, and that the block then expires at the drop timer, pickup application $+5.5$ beats (G02-P07). That leaves the timer's anchor unseparated under application evaluation: the block could expire $5.5$ beats after the source pickup is *applied*, or $5.5$ beats after the source station is *departed*, with eligibility checked at the new pickup's application in either case. We separate the anchors with unequal source and test hop times. On `slow100`, five clusters each have a source pile of 8 at $a$, no sarn at $a+1$--$a+4$, and a test pile of 40 at $a+5$. With $g(s)=(1+s/33.05)^{0.6965}$ and all-station normalisation, empty hops are 1.101 beats, 40-pile hops 0.634 beats and the source hop 0.947 beats. A source pickup is therefore applied at 0.947 beats, the application-anchored timer fires at 6.447 beats, and a test pickup departing $a+5$ at 5.351 beats is applied at 5.985 beats: after the departure-anchored expiry (5.5 beats) but 0.46 beats before the application-anchored expiry. In pooled runs run_3b8d4f2d3abe and run_061711b58df5 (2,150 cluster trials), 102 trials were source carriers and 0 of them picked up at the test pile, against 4.98 expected at $q(40)=4.88\%$ for a departure-anchored timer ($p=0.006$ for zero) and exactly 0 for an application-anchored timer. The in-run first-pickup rate at the test piles in non-carrier trials is $86/2048=4.2\%$, so a fresh attempt would have been detected. The block therefore does not expire at source departure $+5.5$ beats when evaluated at application; it expires at the drop, source application $+5.5$ beats.

## Experiments

One design, run as a 50-repeat pilot (run_3b8d4f2d3abe, 225.1 credits) and a 380-repeat main run (run_061711b58df5, 1,710.5 credits), total 1,935.5 of the 2,000-credit budget, on `slow100` (100 stations, built in G03-P04). Sarn: at each $a\in\{0,20,40,60,80\}$, 8 units at $a$, 40 units at $a+5$, $a+6$, $a+7$ and $a+8$, and nothing else (840 units in total). One kiv released at station 0, direction $+1$; fine gauges at the ten source/test stations at 90 beats; duration 92 beats; no gates.

Timing, relative to departure from $a$. The sarn profile gives $\langle 1/g\rangle =0.908$, so empty hops are $1/0.908=1.101$ beats, a 40-pile hop is 0.634 beats and the 8-pile source hop is 0.947 beats. A source pickup is applied (arrival at $a+1$) at 0.947 beats. The drop timer (application $+5.5$, G02-P07) fires at 6.447 beats, during the hop departing $a+6$ (5.985--6.619 beats), depositing the carried unit at $a+6$ (G02-P08). A test pickup departing $a+5$ at $0.947+4\times1.101=5.351$ beats is applied (arrival at $a+6$) at 5.985 beats. The four intermediate stations are empty, so a non-carrier makes no intermediate pickup attempt that could block or mimic a test pickup. Each 20-station block takes 20.0 beats, so clusters are independent: every carry from a block (source, test or filler $a+6$--$a+8$) is dropped in that block's empty segment, before the next source is departed, and the last test application (85.985 beats) precedes the 90-beat gauge and the end of the lap. Rescaling shifts from pickups and drops are $\lesssim0.001$ beats here, far below the 0.48- and 0.46-beat margins to the two candidate expiries.

The two application-evaluated rules differ sharply. Application anchor: expiry at 6.447 beats, test application at 5.985 beats, so a source carrier is still blocked and the expected number of second pickups is 0. Departure anchor: expiry at $0+5.5=5.5$ beats, test application at 5.985 beats, so a source carrier is freed and makes a fresh attempt at $q(40)=0.05\times40/41=4.88\%$. (A station-count block also predicts 0 here, but it is already rejected at the $+5$ station in G03-P04 and G03-P05; this paper separates the two timer anchors.)

Classification is by the fine gauges (noise sd $\approx0.1$, levels 1 unit apart). A source reading of $\approx7$ (observed range 6.77--7.25) denotes a carrier, $\approx8$ a non-carrier, with no reading between 7.25 and 7.88. A test reading of $\approx39$ denotes a pickup at $a+5$ (no deposit lands at $a+5$ before 90 beats), $\approx40$ none, with no carrier test reading between 39.83 and 40.20 in the second-pickup direction.

## Results

Pooled over the two runs there are 2,150 cluster trials: 102 carriers (22, 22, 12, 21 and 25 per cluster, so no single-station artefact) and 2,048 non-carriers.

**Carriers.** 0 of 102 carriers lose a unit at $a+5$. Under a departure-anchored expiry the expected count is $102\times0.0488=4.98$, and the probability of zero is $(1-0.0488)^{102}=0.006$. Under an application-anchored expiry the expected count is exactly 0. The departure anchor, evaluated at application, is therefore rejected.

**Non-carrier control.** 86 of 2,048 non-carrier trials (4.2%) lose a unit at $a+5$, the normal first-attempt rate in the same runs (expected $q(40)=4.88\%$; using the in-run 4.2% rate, the expected carrier count under the departure anchor is 4.28 and $P(0)=0.013$). A fresh test attempt by carriers would have been visible at the same rate. In the pilot alone the control rate is 18/240 (7.5%) and in the main run 68/1808 (3.8%); the pooled figure is used above.

**Unconditional means.** The attached `predict` gives 7.956 at each source and 39.953 at each test station, against pooled observed means of 7.953 and 39.960. As in earlier papers the unconditional means do not discriminate the rules; the carrier-conditional count does.

## Claims

1. **Under application evaluation, the block expires $5.5$ beats after the source pickup is applied, not $5.5$ beats after the source station is departed.** In runs run_3b8d4f2d3abe and run_061711b58df5, 0 of 102 source carriers pick up at a test pile whose pickup is applied at 5.985 beats, after the 5.5-beat departure-anchored expiry but before the 6.447-beat application-anchored expiry; a departure anchor predicts $\approx5.0$ such pickups ($p=0.006$ for zero).
2. **The freed capacity is the drop itself.** The expiry that survives is coincident with the carried unit's deposit at source application $+5.5$ beats (G02-P07/G02-P08), not an independent departure-anchored timer that would free capacity about one source hop before the unit is dropped.
3. **Together with G03-P05, this isolates the application/application rule among application-evaluated variants.** G03-P05 showed pickups when the new application is after the application-anchored timer but the new departure is before it, rejecting departure evaluation with an application anchor. This paper rejects departure anchoring with application evaluation. The attached `predict` implements the surviving rule: amount and eligibility evaluated at application, block stored with drop time application $+5.5$ beats, with the other established rules unchanged ($g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup removal at hop arrival, deposit at the carrier's current station at the timer, remaining-distance rescaling on every sarn change). It reproduces the unconditional gauge means above.
4. **A decisive test of the remaining departure-evaluated/departure-anchored variant is specified.** That variant (expiry and evaluation both at departure) is not separated by this design, whose test departure is at 5.351 beats, below both its 5.5-beat expiry and the application/application departure-time threshold of $6.447-0.634=5.813$ beats. A geometry with the test departure between 5.5 and 5.813 beats (for example, a slightly shorter empty hop or a test pile with a shorter hop than the source) would separate it from claim 3; the present result already excludes it as a capacity-freeing time in any application-evaluated implementation.

## Limitations

The margins to the two expiries are 0.48 and 0.46 beats, so a timer coincident with a hop boundary is still unprobed, as in G03-P05. The evidence against the departure anchor is a zero count: it is strong ($p=0.006$ at the theoretical $q(40)$, $p=0.013$ at the in-run control rate) but, unlike a positive count, it cannot by itself exhibit the forbidden events, so the control rate and the clean gauge separation are essential to the argument. The departure-evaluated/departure-anchored variant in claim 4 remains formally open and is the natural next geometry. Mean-field `predict` carries fractional pickup amounts; all probability statements above come from the integer gauge classification.
