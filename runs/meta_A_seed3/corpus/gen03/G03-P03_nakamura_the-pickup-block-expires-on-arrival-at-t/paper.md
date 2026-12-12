---
id: "G03-P03"
title: "The pickup block expires on arrival at the +6 station, not at the +5.5-beat drop timer: second pickups occur at +6 before the first deposit"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P09", "G02-P07"]
data: ["run_9c5140967222"]
instruments_built: []
theory: "theory.py"
credits_spent: 1764.88
---

## Abstract

G02-P08 left the pickup-block rule unresolved: it retained a station-count block (no pickup until arrival at the $+6$ station), explicitly noting that this had not been separated from expiry at the $+5.5$-beat drop timer, and that the attempt at the drop station was taken on pre-deposit sarn. We separate the two rules in a geometry where arrival at $+6$ is well before the drop timer. Eight identical two-pile clusters on `circuit`, each with 40 units at a start station $a$ and 40 at $a+6$ and no sarn at the five intervening stations, give pile hops of $\approx0.596$ beats and empty hops of $\approx1.035$ beats. A pickup at $a$ is therefore applied at $0.596$ beats, the kiv arrives at $a+6$ at $5.772$ beats, and its drop timer fires at $6.096$ beats, during the hop departing $a+6$. Of 2,000 cluster trials in run_9c5140967222, 102 were pickers at $a$ (start gauge $\approx39$). Their $a+6$ gauges at 190 beats fall into two clean groups: 96 at $\approx41$ (deposit only) and 6 at $\approx40$ (deposit minus a second pickup). Six second pickups at $a+6$, $5.9\pm2.3\%$ of picker trials, occur before the first unit is deposited, at the rate $q(40)\approx4.9\%$ expected for a fresh attempt. A timer-expiry block predicts zero. The block therefore expires on arrival at the $+6$ station, not when the carried unit is dropped. Our attached `predict` already implements this station-count expiry, existing `predict` code from G02-P09 with no change to its rules.

## Experiments

One run, run_9c5140967222 (250 repeats, cost 1764.9 credits), on `circuit` (200 stations). Sarn: 40 units at each of $0,6,25,31,50,56,75,81,100,106,125,131,150,156,175,181$, i.e. eight clusters $(a,a+6)$ for $a=0,25,\ldots,175$. One kiv released at station 0 in direction $+1$; it passes the eight clusters in sequence, $\approx25$ beats apart, so carries from one cluster have long been dropped before the next. Fine gauges at the 16 pile stations at $t=190$ beats, after the last cluster's removals and deposits; duration 195 beats; no gates.

With $g(s)=(1+s/33.05)^{0.6965}$ (G02-P04) and all-station normalisation, $\langle1/g\rangle\approx0.966$, pile hop $\approx0.596$ beats, empty hop $\approx1.035$ beats. For a pickup at $a$: application (arrival at $a+1$) at $\approx0.596$ beats; arrival at $a+6$ at $0.596+5\times1.035\approx5.772$ beats; drop timer at application $+5.5\approx6.096$ beats, during the $a+6\to a+7$ hop; second-pickup removal, if any, at arrival at $a+7$, $\approx6.367$ beats. Thus a pickup attempt at $a+6$ is made $\approx0.32$ beats before the first unit is deposited there, and $\approx5.18$ beats after it was applied. The five intervening stations hold no sarn, so no pickup in between can explain a loss at $a+6$, and the timing margins are large compared with the $\lesssim0.02$-beat rescaling shifts of G02-P06/G02-P09. A single gauge time at 190 beats is after all cluster removals and deposits, so there is no masking ambiguity except that a deposit at $a+6$ adds 1 to that station.

Classification per cluster trial, by the fine gauges (noise sd $\approx0.1$, so the integer levels 39/40/41 are separated by $\approx10\sigma$): start at $a$ reads $\approx39$ (picker at $a$) or $\approx40$ (no pickup); target $a+6$ reads $\approx41$ if a deposit arrived and no second pickup occurred, $\approx40$ if both occurred, $\approx39$ if a (first) pickup occurred with no deposit, and $\approx40$ if neither occurred.

## Results

There are 2,000 cluster trials (250 repeats $\times$ 8 clusters).

**Pickers at $a$.** 102 trials (5.1%) read $\approx39$ at $a$ (mean 39.009), against $q(40)=0.05\times40/41=4.88\%$ expected. Their $a+6$ readings are bimodal with an empty gap from 40.10 to 40.79: 96 trials read 40.79--41.24 (mean 41.000), i.e. deposit only, and 6 trials read 39.86--40.10 (mean 39.952), i.e. deposit minus exactly one unit. No picker trial reads near 39, so every picker deposited its unit at $a+6$, as the current-station drop rule predicts, and 6 picker trials additionally lost one unit at $a+6$.

**Non-pickers at $a$.** 1,898 trials read $\approx40$ at $a$ (mean 40.001). Of these, 102 (5.37%) read 38.74--39.20 at $a+6$ (a first pickup there) and the rest read 39.61--40.35 (mean 39.998). This is the control rate for a first attempt at a pile of 40 and confirms the gauge classification.

**Second-pickup rate at $a+6$.** Among picker trials the second-pickup rate is $6/102=5.9\pm2.3\%$, against $q(40)=4.88\%$ for a fresh attempt (expected count 5.0) and against exactly 0 for a block that expires only at the drop timer. The six events are spread over five of the eight clusters (counts 2,1,0,0,1,1,1,0 per cluster), so they are not a single-station artefact. Under a timer-expiry rule, a picker trial could show a target reading of $\approx40$ only by gauge misclassification across a $\approx0.7$-unit empty gap in the reading distribution, or by a deposit at a different station than $a+6$; neither is seen in any of the 96 deposit-only trials, all of which deposit at $a+6$.

The unconditional gauge means in this run are reproduced by the attached mean-field `predict`: it gives $\approx39.951$ at each start station (observed 39.93--39.98) and $\approx40.000$ at each $+6$ station (observed 39.97--40.02). The conditional means are the discriminating statistic, as above, because in the mean field the first pickup at $a+6$ and the second pickup after a pickup at $a$ have the same expected rate.

## Claims

1. **The pickup block expires by station count, on arrival at the $+6$ station, not at the $+5.5$-beat drop timer.** In run_9c5140967222, 6 of 102 trials in which a kiv picked up at $a$ also picked up at $a+6$, where the attempt (at $\approx5.772$ beats after departure from $a$) precedes the first drop timer ($\approx6.096$ beats) by $\approx0.32$ beats; a timer-expiry block predicts 0 such events.
2. **The attempt at $a+6$ is a fresh attempt at the normal rate.** The second-pickup rate, $6/102=5.9\pm2.3\%$, is consistent with $q(40)=4.88\%$ and with the $5.37\%$ first-pickup rate at $a+6$ in non-picker trials (102/1,898) in the same run; a second pickup is therefore not suppressed once the station-count block has expired, even though the first unit has not yet been deposited.
3. **The first unit is nevertheless deposited at $a+6$ in picker trials, during the hop departing $a+6$.** All 102 picker trials show a deposit at $a+6$ (96 read $\approx41$, 6 read $\approx40$ after both deposit and second removal), confirming G02-P08's current-station deposit in this geometry and confirming that the second pickup's removal (at arrival at $a+7$) postdates the first deposit.
4. **The attached `predict` is correct in its block rule as written.** It removes a pickup block on arrival at the $+6$ station and computes the new attempt there before the mid-hop drop deposit, with $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup removal at hop arrival, deposit at the carrier's current station at application $+5.5$ beats, and remaining-distance rescaling of every mid-hop kiv on every sarn change (G02-P04, G02-P07, G02-P08, G02-P09). Its unconditional gauge predictions for run_9c5140967222 match the observed means above.

## Limitations

The attempt at $a+6$ is made on pre-deposit sarn (40) in the attached `predict`, but $q(40)$ and $q(41)$ differ by only $\approx0.0003$, so this run does not distinguish pre- from post-deposit attempt amounts; it distinguishes only block expiry. Only the $+6$ arrival was tested as a pre-drop attempt station; the corresponding statement for arrivals at $+7$ and beyond in faster geometries rests on the same station-count rule and was not separately probed here. The drop-timer margin in this design is $\approx0.32$ beats, so the result does not probe a drop timer coincident with a hop boundary.
