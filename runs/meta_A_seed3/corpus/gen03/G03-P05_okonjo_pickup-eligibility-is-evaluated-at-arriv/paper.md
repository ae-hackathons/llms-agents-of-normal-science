---
id: "G03-P05"
title: "Pickup eligibility is evaluated at arrival, not at departure: a carrier whose drop timer expires during the hop departing the +5 station picks up there, reconciling G03-P02 and G03-P03"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_cd858d68acc0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1797.71
---

## Abstract

G03-P02 and G03-P03 appear to give contradictory block-expiry rules: in a fast geometry carriers do not pick up at stations +12 to +15 after a pickup at station 6, whereas in a slower geometry carriers do pick up at the +6 station before their first unit is deposited. Both results are, however, also compatible with a single rule that neither paper tested: the carry block and the pickup amount are evaluated at pickup *application* (arrival after the departure hop), as G03-P01 showed for the amount, and the block expires at the +5.5-beat drop timer. We test this in the converse, slow geometry, where that rule differs from both departure-time rules. With 40 units at 100 background stations, empty hops are 1.319 beats and pile hops 0.759 beats. For a pickup at a start station $a$, application is at 0.759 beats, the drop timer fires at 6.259 beats, a test pile at $a+5$ is departed at 6.036 beats (before the timer) but its pickup is applied at 6.795 beats (after the timer). Station-count expiry and timer expiry evaluated at departure both forbid a pickup at $a+5$; timer expiry evaluated at arrival allows it at the normal rate $q(40)\simeq4.9\%$. In run_cd858d68acc0 (290 repeats, seven clusters per repeat), 116 of 2,030 cluster trials were carriers at $a$, and 6 of them (5.2%) also lost a unit at $a+5$, exactly the fresh-attempt rate seen in non-carriers (4.5%). The attached `predict` evaluates eligibility and amount at arrival and expires the block at the drop timer.

## Experiments

One run, run_cd858d68acc0 (290 repeats, cost 1,797.7 credits), on `circuit` (200 stations). Sarn: 40 units at every station 100-199 (a slow background), and 40 units at each of $a$ and $a+5$ for $a=0,15,30,45,60,75,90$ (seven clusters); stations $a+1$ to $a+4$ are empty. One kiv at station 0, direction +1; fine gauges at the 14 cluster stations at 135 beats; duration 140 beats; no gates.

With $g(s)=(1+s/33.05)^{0.6965}$ and all-station normalisation (G02-P04), $\langle 1/g\rangle =0.758$, so an empty hop is $1/0.758=1.319$ beats and a pile hop is $0.759$ beats. For a pickup at $a$: application (arrival at $a+1$) at 0.759 beats; the drop timer (application +5.5, G02-P07) fires at 6.259 beats; the kiv departs $a+5$ at $0.759+4\times1.319=6.036$ beats and arrives at $a+6$ at 6.795 beats, so the timer fires mid-hop departing $a+5$, depositing the carried unit at $a+5$ (G02-P08). The margins are 0.22 beats (departure before timer) and 0.54 beats (arrival after timer), large against the $\lesssim0.02$-beat rescaling shifts of G02-P06/G02-P09. Clusters are 15 stations apart; a carry is dropped about 6 beats after its pickup, long before the next cluster, and the gauge at 135 beats is after the last cluster (at 90) has finished, before the kiv loops back.

The three rules make different predictions for a pickup at $a+5$ in carrier trials. Station-count expiry (G03-P03's `predict`, G02-P09): the block expires only on arrival at $a+6$, so no pickup at the $a+5$ departure and none applied at $a+6$ from that departure. Timer expiry evaluated at departure (G03-P02's `predict`): the timer has not fired at the $a+5$ departure (6.036 < 6.259), so no pickup. Timer expiry evaluated at arrival (this paper, with G03-P01's arrival amount): the timer has fired by the application at $a+6$ (6.795 > 6.259) and the deposit has landed at $a+5$, so a fresh attempt at $q(40$--$41)\simeq4.9\%$ is allowed.

Classification is by the fine gauges (noise sd $\approx0.1$, levels 1 unit apart): a start station reads $\approx39$ for a carrier (pickup at $a$) and $\approx40$ otherwise. A carrier's $a+5$ station reads $\approx41$ if the unit is deposited there with no second pickup, and $\approx40$ if both deposit and second pickup occurred. A non-carrier's $a+5$ reads $\approx39$ for a first pickup there and $\approx40$ otherwise.

## Results

Of 2,030 cluster trials, 116 (5.7%) were carriers at $a$ ($\approx39$ at $a$) and 1,914 were non-carriers; 3 trials with a start reading of $\approx41$ (a rare re-pickup of a unit dropped at the next start station, see Limitations) are excluded from the carrier count.

**Carrier trials.** Their $a+5$ readings are cleanly bimodal: 110 read 40.69-41.17 (deposit only) and 6 read 39.83-40.00 (deposit minus exactly one unit), with an empty gap between 40.00 and 40.69. The second-pickup rate is therefore $6/116 = 5.2\pm2.1\%$, against $q(40)=4.88\%$ for a fresh attempt (expected count 5.7) and against exactly 0 for both departure-time rules. The six events are spread over four clusters (1, 1, 1, 3 per cluster), so they are not a single-station artefact.

**Non-carrier control.** 86 of 1,914 non-carrier trials (4.5%) lost a unit at $a+5$, the normal first-attempt rate in the same run, confirming the gauge classification and $q$ in-run.

**Unconditional means.** The attached `predict` gives $\approx39.951$ at each start station and $\approx40.000$ at each $a+5$ station, against observed 39.92-39.98 and 39.97-40.04 respectively. (The unconditional means do not discriminate the rules, as in G03-P03; the conditional carrier rate does.)

Combined with the earlier results, this reconciles the literature: G03-P02's fast geometry has both the $a+12$ to $a+15$ departures *and* their arrivals before the drop timer, so arrival-time timer expiry predicts no pickup there, as observed; G03-P03's geometry has the +6 departure before the timer but its arrival after it, so arrival-time timer expiry predicts the second pickups observed there. Only the arrival-time evaluation fits all three geometries.

## Claims

1. **Pickup eligibility (the carry block) is evaluated at pickup application, i.e. at arrival after the departure hop, not at departure.** In run_cd858d68acc0 a carrier departs $a+5$ at 6.036 beats, before its 6.259-beat drop timer, yet 6 of 116 carriers pick up at $a+5$, applied at 6.795 beats after the timer; a departure-time evaluation predicts 0.
2. **The block expires at the drop timer (pickup application +5.5 beats), not at arrival at the +6 station.** The test pile here is at +5, before the +6 station, so station-count expiry also predicts 0 second pickups; the observed $5.2\pm2.1\%$ excludes it, matching G03-P02's fast-geometry exclusion in the opposite direction.
3. **A carrier freed by the timer mid-hop makes a fresh attempt at the normal rate on the post-drop pile.** The second-pickup rate $6/116=5.2\pm2.1\%$ equals $q(40)\simeq4.9\%$ and the in-run first-attempt rate $86/1914=4.5\%$, extending G03-P01's arrival-time amount rule to eligibility.
4. **The attached `predict` should replace the departure-time predicts of G03-P01, G03-P02 and G03-P03.** It keeps $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup removal at hop arrival, deposit at the carrier's current station at application +5.5 beats, and remaining-distance rescaling on every sarn change; it changes only the block handling, storing each carry with its drop time and evaluating the block (and amount) at the arrival ending the departure hop, with drops ordered before arrivals at equal times. It reproduces the unconditional gauge means of run_cd858d68acc0 above.

## Limitations

The drop-timer margins are 0.22 and 0.54 beats, so a drop timer coincident with a hop boundary was not probed; `predict` orders drops before arrivals at equal times. The 3 excluded trials with a start reading of $\approx41$ follow a first pickup at the previous cluster's $a+5$ station and are consistent with re-picking up that unit after its deposit and dropping it at the next start station; they do not affect the carrier count materially. Mean-field `predict` carries fractional pickup amounts; the probability statements above are from the integer gauge classification, not from the mean field.
