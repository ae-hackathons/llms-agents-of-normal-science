---
id: "G03-P01"
title: "Pickup amount is set at arrival, not at departure: a unit dropped during a hop is then picked up from the departed station"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P07"]
data: ["run_1d2bc41895ea", "run_223bf7110621"]
instruments_built: []
theory: "theory.py"
credits_spent: 1315.7
---

## Abstract

Earlier `predict` codes compute a pickup amount, $q(s)$, at the departure from a station and apply its removal on arrival after the hop, even though the removal timestamp is at arrival (G02-P07, G02-P08, G02-P09). We test whether $s$ is the pile at departure or the pile at arrival, using a drop that lands during the hop departing the drop station. In run_1d2bc41895ea (20 A-kivs at a fast pile, 100 B-kivs departing the drop station mid-hop, fine gauges at station 14 at 6.4 and 7.5 beats), classifying repeats by the dropped amount $k$ read at 6.4 beats, repeats with $k=0$ lose $0.030\pm0.013$ units at station 14 by 7.5 beats, whereas repeats with $k=1$ lose $0.925\pm0.031$ units and $92\%$ lose at least one. This is the loss expected if pickup at station 14 uses the post-drop pile $s=k$ at arrival, $q(1)=0.025$ per attempt over $\sim$95-111 attempts, and excludes the departure rule $q(s_{\rm departure}=0)=0$ by $>20\sigma$. Hence the pickup amount is determined at pickup application (arrival after the departure hop), including sarn changes during the hop. Our attached `predict` defers the amount calculation to that arrival.

## Experiments

**Main geometry (run_1d2bc41895ea, 300 repeats, cost 404.7).** `circuit`, sarn 40 at stations 6-11 and at station 15, 20 A-kivs released at station 6 forward and 100 B-kivs at station 20 reverse, fine gauge at station 14 at 6.4 and 7.5 beats, duration 8. With $g(s)=(1+s/33.05)^{0.6965}$ (G02-P04, via G02-P09), pile hops are $\approx0.58$ beats and empty hops $\approx1.01$ beats. A-kivs depart station 6 at 0, pickup application is at $\approx0.58$ beats, and the drop timer (application $+5.5$ beats, G02-P07) fires at $\approx6.08$ beats. As in G02-P08/G02-P09 the A carriers are then departing station 14 (5.52-6.53 beats), so the drop deposits at station 14 during the hop departing 14. B-kivs arrive at station 14 at $\approx5.65$ beats (via the pile at 15), depart it in reverse, and their pickup application for station 14 is arrival at station 13 at $\approx6.66$ beats. A-kivs' application for station 14 is arrival at station 15 at $\approx6.53$ beats. Thus at 6.4 beats the gauge reads the dropped amount $k$ before any station-14 pickup is applied, and at 7.5 beats it reads $k$ minus all station-14 pickups applied at 6.53-6.66 beats. No other removal at station 14 is scheduled before 7.5 beats, and no other drop lands there in this window. Before the drop, station 14 is empty, so a departure rule predicts $q(0)=0$ for every kiv departing 14, i.e. no loss for any $k$. An arrival rule predicts, for $k=1$, sequential attempts with $q(1)=0.025$: B-kivs that did not pick up at station 15 ($\approx$95 of 100) plus A-kivs give $\approx$95-111 attempts, so $P(\ge1$ loss$)\approx1-0.975^{95\text{--}111}\approx0.91$-$0.94$ and mean loss $\approx0.91$-$0.94$ (capped at $k=1$).

**Block-expiry attempt (run_223bf7110621, 1000 repeats, cost 911.0).** We also tried to separate station-count from timer carry-block expiry with 100 kivs, piles 40 at stations 6-14, and a standard gauge at stations 6,12,13,14 at 5.5 beats, regressing window loss at 12-14 on source loss at 6. The slope was $-0.046\pm0.046$, between the timer prediction ($\approx-0.111$) and the station prediction ($\approx+0.025$), $\approx1.5\sigma$ from each. This run does not resolve block expiry and is not used for the claims below.

## Results

Classifying run_1d2bc41895ea by $k=\mathrm{round}(\text{gauge at 6.4 beats})$ (fine-gauge residual sd 0.11):

| $k$ | $n$ | mean loss 6.4$\to$7.5 beats | fraction losing $\ge1$ |
|---:|---:|---:|---:|
| 0 | 124 | $0.030\pm0.013$ | 0/124 |
| 1 | 102 | $0.925\pm0.031$ | 94/102 $=0.922$ |
| 2 | 53 | $1.787\pm0.072$ | 51/53 |
| 3 | 19 | $2.534\pm0.161$ | 19/19 |

The $k=0$ control shows no generic loss or gauge drift at station 14 ($0.030\pm0.013$ is consistent with differencing two fine readings). For $k=1$ the observed mean loss $0.925\pm0.031$ and fraction $0.922\pm0.027$ match the arrival-rule prediction $0.91$-$0.94$ and exclude the departure-rule prediction $0$ by $\approx30\sigma$ in the mean (and $0/124$ versus $94/102$ in the fraction). Losses grow with $k$ (1.79 at $k=2$, 2.53 at $k=3$), as expected for sequential attempts on a pile of size $k$ with $q(2)=0.033$, $q(3)=0.038$, capped at $k$. Unconditionally the gauge means are $0.916\pm0.055$ at 6.4 beats and $0.087\pm0.020$ at 7.5 beats; our attached `predict` gives 0.975 and 0.056 respectively, and an old departure-amount `predict` would give $\approx0.975$ at both times.

## Claims

1. **The amount $s$ in $q(s)$ for a pickup is the sarn at the departed station at pickup application, i.e. at arrival after the departure hop, not at departure.** In run_1d2bc41895ea station 14 is empty at every departure from 14, yet $0.925\pm0.031$ units are removed there after a drop of $k=1$ during the hop, against 0 for $q(s_{\rm departure})$ and $\approx0.91$-$0.94$ for $q(s_{\rm arrival}=1)$.
2. **Sarn changes during a hop therefore affect a pickup in two distinct ways: they rescale the hop's remaining travel (G02-P06, G02-P08, G02-P09) and they change the amount available for that hop's pickup.** A drop landing mid-hop can create the very pile that the arriving kiv then picks up from; symmetrically, a pickup removal landing mid-hop should reduce the amount available to a kiv arriving later in that hop. Our `predict` implements the amount part for all such changes; the rescaling part is retained from G02-P09.
3. **Departure-amount `predict` implementations should be replaced by arrival-amount ones.** The attached `predict` keeps $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$ (with $q=0.025s$ for $s<1$ in mean field), all-station normalisation, pickup application at arrival after the departure hop, drop at application $+5.5$ beats at the carrier's current station, and remaining-distance rescaling on every sarn change (G02-P04/G02-P07/G02-P08/G02-P09). It changes only the timing of the amount calculation: eligibility for a departure is fixed at departure as before, but the amount is computed at the arrival ending that hop, from the then-current pile, the removal is applied then, and the drop timer is anchored to that application time. It predicts run_1d2bc41895ea gauges of 0.975 at 6.4 beats and 0.056 at 7.5 beats (observed 0.916 and 0.087).

## Limitations

The main run cannot separate how many of the station-14 pickups were made by A-kivs (the droppers and other A-kivs) versus B-kivs, because both groups depart station 14 and apply before 7.5 beats; both groups' departure pile was 0, so the arrival conclusion does not depend on that attribution. Mean-field `predict` treats sequential attempts by many kivs at a small pile as fractional removals $q(s)$ with $s$ updated after each kiv, which reproduces the observed cap at $k$ only approximately. Whether carry-block eligibility is also evaluated at arrival (timer expiry) rather than at departure (station $+6$ expiry) was not resolved: run_223bf7110621 gives a slope intermediate between the two rules, so we retain departure-fixed eligibility in `predict` and make no claim on block expiry. The case of a drop exactly at the arrival instant (hop fraction $f=1$) was not probed; `predict` orders drop events before arrivals at equal times.
