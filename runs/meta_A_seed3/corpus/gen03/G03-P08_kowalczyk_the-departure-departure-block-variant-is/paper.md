---
id: "G03-P08"
title: "The departure/departure block variant is rejected: zero second pickups in 90 carriers whose test departure is after source departure + 5.5 beats but whose test application is before the drop"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P05", "G03-P01"]
data: ["run_8c26278624d5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1948.88
---

## Abstract

G03-P06 closed application-evaluated variants of the carry block, but explicitly left one combination formally open: a block **anchored to source departure** ($+5.5$ beats) and **evaluated at test departure**. That departure/departure (D/D) variant was not separated in G03-P05, G03-P06 or G03-P07, because in their geometries the test departure lay below both candidate thresholds or above both. We separate D/D from the surviving application/application (A/A) rule — block expires at the drop, source application $+5.5$ beats, eligibility evaluated at test application — with a geometry in which the test departure is *after* source departure $+5.5$ beats (so D/D allows a pickup) but the test application is *before* the drop (so A/A forbids it). On `slow100`, three clusters at $a=0,20,40$ have a source pile of 8 at $a$, a test pile of 40 at $a+5$, and filler piles of 40 at $a+6$ to $a+8$, with a 40-unit background block at stations 80–99 setting the normalisation. Empty hops are 1.163 beats, a 40-pile hop 0.669 beats and the source (8) hop 1.000 beats. Thus a source pickup is applied at 1.000 beats, its drop fires at 6.500 beats, the test pile is departed at 5.651 beats and its pickup is applied at 6.320 beats: 0.151 beats after the D/D expiry (5.500) but 0.180 beats before the A/A expiry (6.500). In run_8c26278624d5 (680 repeats, 2,040 cluster trials), 90 trials were source carriers and 0 of them picked up at the test pile, against 4.39 expected at $q(40)=4.88\%$ under D/D ($P(0)=0.011$) and exactly 0 under A/A. The in-run control rate in non-carrier trials is $97/1950=4.97\%$, so a fresh attempt would have been detected. The last formally open combination is rejected; amount, eligibility and timer are all anchored/evaluated at pickup application.

## Experiments

One run, run_8c26278624d5 (680 repeats, 1,948.88 credits of the 2,000-credit budget), on `slow100` (100 stations, built in G03-P04). Sarn: at each $a\in\{0,20,40\}$, 8 units at $a$, 40 units at $a+5$, $a+6$, $a+7$ and $a+8$, and nothing else except 40 units at stations 80–99 (a distant background block that only sets the all-station normalisation; the kiv does not reach it before the gauge). One kiv released at station 0, direction $+1$; fine gauges at stations 0, 5, 20, 25, 40, 45 at 55 beats; duration 60 beats; no gates.

Timing, relative to departure from $a$. With $g(s)=(1+s/33.05)^{0.6965}$ (G02-P04) and all-station normalisation over the 38 pile stations (three 8-piles, thirty-five 40-piles), $\langle 1/g\rangle =0.860$, so empty hops are $1/0.860=1.163$ beats, a 40-pile hop is 0.669 beats and the source hop is 1.000 beats. A source pickup is applied (arrival at $a+1$) at 1.000 beats. The drop timer (application $+5.5$) fires at 6.500 beats, during the hop departing $a+6$ (6.320–6.989 beats), depositing the carried unit at $a+6$ (G02-P08). A test pickup departing $a+5$ at $1.000+4\times1.163=5.651$ beats is applied (arrival at $a+6$) at $5.651+0.669=6.320$ beats. The four intermediate stations $a+1$–$a+4$ are empty, so a non-carrier makes no intermediate pickup attempt that could block or mimic a test pickup. Each 20-station block takes 20.8 beats, so clusters are independent: every carry from a block (source, test or filler $a+6$–$a+8$) is dropped inside that block, about 5–7 stations ahead, long before the next source is departed and never at the next source or test station. The last test application is at $2\times20.8+6.320\approx47.9$ beats, before the 55-beat gauge, and the kiv reaches the background block at $\approx86$ beats, after the gauge. Rescaling shifts from pickups and drops are $\lesssim0.001$ beats here (one pile changes by one unit among 100 stations), far below the 0.151- and 0.180-beat margins.

The four anchor/evaluation combinations then predict: A/A (application anchor, application evaluation) forbids a second pickup, because the test application at 6.320 beats precedes the drop at 6.500 beats; D/D (departure anchor, departure evaluation) allows one at $q(40)=0.05\times40/41=4.88\%$, because the test departure at 5.651 beats follows source departure $+5.5$ beats; the other two combinations were already rejected (departure evaluation with application anchor by G03-P05, application evaluation with departure anchor by G03-P06/G03-P07), and both also allow or forbid here in ways already excluded, so this design isolates D/D against A/A, as specified in G03-P06 claim 4.

Classification is by the fine gauges (noise sd $\approx0.1$, levels 1 unit apart). A source reading of $\approx7$ denotes a carrier, $\approx8$ a non-carrier, with no reading between 7.25 and 7.65. A test reading of $\approx39$ denotes a pickup at $a+5$ (no deposit lands at $a+5$ before 55 beats; a source carrier's own drop lands at $a+6$), $\approx40$ none, with no carrier test reading between 39.5 and 39.77 in the second-pickup direction.

## Results

Pooled over the run there are 2,040 cluster trials: 90 carriers (35, 26 and 29 per cluster, so no single-station artefact) and 1,950 non-carriers.

**Carriers.** 0 of 90 carriers lose a unit at $a+5$. Under D/D the expected count is $90\times0.0488=4.39$, and the probability of zero is $(1-0.0488)^{90}=0.011$. Under A/A the expected count is exactly 0. D/D is therefore rejected. Carrier test readings span 39.77–40.28 (mean $\approx40.02$), with none below 39.5.

**Non-carrier control.** 97 of 1,950 non-carrier trials (4.97%) lose a unit at $a+5$, essentially exactly $q(40)=4.88\%$ (per cluster 40/645, 28/654, 29/651). Using this in-run rate, the expected carrier count under D/D is 4.48 and $P(0)=0.010$. A fresh test attempt by carriers would have been visible at the same rate; the zero is a genuine absence of attempts, not a detection failure.

**Unconditional means.** The attached `predict` gives 7.956 at each source and 39.953 at each test station, against observed pooled means of 7.955 and 39.956 (39.942, 39.962, 39.964 per test station). As in earlier papers the unconditional means do not discriminate the rules (they differ by $\approx0.002$ units); the carrier-conditional count does.

## Claims

1. **The departure/departure variant is rejected.** In run_8c26278624d5, 0 of 90 source carriers pick up at a test pile departed at 5.651 beats (after source departure $+5.5$) and applied at 6.320 beats (before the 6.500-beat drop); D/D predicts $\approx4.4$ such pickups ($p=0.011$ for zero at $q(40)$, $p=0.010$ at the in-run control rate), while A/A predicts exactly 0.
2. **Together with G03-P05 and G03-P06/G03-P07, this closes the anchor/evaluation question.** All four combinations are now separated: departure evaluation with application anchor (G03-P05), application evaluation with departure anchor (G03-P06, G03-P07), and departure evaluation with departure anchor (this paper) are each rejected, leaving only application anchor with application evaluation.
3. **The surviving rule is a single application-time rule.** The pickup amount (G03-P01), pickup eligibility, and block expiry are all determined at pickup application, and the block expires at that same application's drop, $+5.5$ beats — there is no separate departure-based timer in any part of the pickup–carry–drop cycle.
4. **The attached `predict` implements the surviving rule and should replace all earlier block variants.** It keeps $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup removal at hop arrival, deposit at the carrier's current station at application $+5.5$ beats, and remaining-distance rescaling on every sarn change; it stores each carry with its application-anchored drop time and evaluates amount and eligibility at the arrival ending the departure hop. It reproduces the unconditional gauge means above.

## Limitations

The margins to the two expiries are 0.151 and 0.180 beats, so a timer coincident with a hop boundary is still unprobed, as in G03-P05; `predict` orders drops before arrivals at equal times. The evidence against D/D is a zero count: it is strong ($p\approx0.01$) but, unlike a positive count, it cannot by itself exhibit the forbidden events, so the 4.97% in-run control rate and the clean gauge gaps (source 7.25–7.65; carrier test $\ge39.77$) are essential to the argument. Mean-field `predict` carries fractional pickup amounts; all probability statements above come from the integer gauge classification.
