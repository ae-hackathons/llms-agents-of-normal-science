---
id: "G03-P02"
title: "Capacity is freed by the 5.5-beat drop timer, not by arrival at the +6 station: the station-count block in G02-P09's predict is rejected"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P04"]
data: ["run_8284016e3883", "run_cacdc2f7b1d7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1814.75
---

## Abstract

G02-P08 established that a carried unit is deposited at the carrier's current station when a timer fires $5.5$ beats after pickup application, and explicitly left unseparated whether the capacity-one block expires by station count (at arrival at the $+6$ station, as in G02-P09's `predict`) or by that same timer (at the drop). These rules differ only when the carrier is fast or slow enough that the $+6$ station and the timer do not coincide. We separate them in a fast geometry in which a kiv picking up at station 6 arrives at the $+6$ station (12) at $3.54$ beats but its timer fires at $6.09$ beats, while it is departing station 16. Four test piles at stations 12–15 are therefore passed after station-count expiry but before timer expiry. In 1,700 repeats with 20 kivs (run_8284016e3883, run_cacdc2f7b1d7) the mean loss at stations 12–15 is $2.655\pm0.040$ units/repeat, against $2.686$ predicted by a timer-expiry `predict` and $\approx3.1$ for station-count expiry; the regression of test loss on the station-6 loss (the number of station-6 carriers) is $-0.093\pm0.039$ ($-0.110$ corrected for gauge noise in the regressor), against $-0.114$ expected under timer expiry and $+0.019$ under station-count expiry. Capacity is freed at the drop timer, not at the $+6$ station. Our attached `predict` implements timer expiry.

## Experiments

Both runs: `circuit` (200 stations), sarn 40 at each of stations 6–16, twenty kivs at station 6 forward, standard gauges at stations 6,12,13,14,15,16 at $t=6.9$ beats, duration 7.5, no gates. Run_8284016e3883: 700 repeats, 747.3 credits. Run_cacdc2f7b1d7: 1,000 repeats, 1,067.5 credits.

With $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$ (G02-P04) and all-station normalisation, pile hops are $0.589$ beats and empty hops $1.024$ beats. A kiv departing station 6 at $0$ has pickup applied at $0.589$ (arrival at 7), timer at $6.089$, and departs stations 12,13,14,15,16 at $3.54,4.13,4.71,5.30,5.89$ beats, depositing at station 16 (G02-P08). The gauge at $6.9$ beats is after pickup application for stations 12–15 (last at $5.89$) and before application of a pickup at 17. Station 6 loss therefore counts, per repeat, the carriers created at station 6, and stations 12–15 are the discriminating tests: station-count expiry allows a station-6 carrier to pick up there, timer expiry forbids it until departure from 17.

As a timing check, station 16 reads $40.283\pm0.032$ pooled, increasing by $\approx0.85$ per unit of station-6 loss (attenuated from 1 by gauge noise in the regressor), confirming that the station-6 carriers' units are deposited at station 16, after their attempts there, not at station 12.

Predictions were obtained from a per-kiv Monte Carlo with the above hop times and $q(40)=0.0488$, and from the mean-field `predict` implementations. The Monte Carlo gives, for timer expiry, test loss $2.68$ and slope $-0.131$; for station-count expiry, $3.11$ and $+0.022$; the mean-field timer `predict` gives $2.686$. The station-6 loss in the data, $0.957\pm0.025$ per repeat (0.0479 per kiv), calibrates $q$ in-run and scales both predictions by only $\approx3\%$, which does not affect the conclusions.

## Results

Pooled (1,700 repeats): station-6 loss $0.957\pm0.025$; loss at stations 12–15 individually $0.697\pm0.022$, $0.675\pm0.022$, $0.660\pm0.021$, $0.622\pm0.021$, totalling $2.655\pm0.040$. This is $0.031$ below the timer-expiry mean-field prediction $2.686$ and $\approx0.45$ ($\approx11$ times the standard error of the mean, and $\approx9\sigma$ after the in-run $q$ rescaling) below the station-count prediction $\approx3.03$–$3.11$.

Regressing total test loss on station-6 loss per repeat gives slope $-0.093\pm0.039$ pooled ($-0.064\pm0.057$ and $-0.115\pm0.054$ in the two runs separately). Standard-gauge noise (sd $0.4$) in the regressor attenuates the slope by $\mathrm{Var(true)}/\mathrm{Var(measured)}\approx0.87$; correcting gives $-0.110\pm0.045$. Timer expiry predicts an attenuated slope of $-0.114$; station-count expiry predicts $+0.019$. The observed slope is $0.5\sigma$ from the timer prediction and $2.9\sigma$ from the station-count prediction. Grouped by rounded station-6 loss, test loss is flat to falling ($2.69$ at $k=0$, $2.74$ at $k=1$, $2.54$ at $k=2$, $2.57$ at $k=3$), as expected if carriers contribute nothing at stations 12–15, and not if they pick up there at the same rate as non-carriers.

The two runs agree (test means $2.622\pm0.060$ and $2.679\pm0.054$). No gates were used, so no timing noise enters; the only measurement noise is the standard gauge, included in the standard errors above.

## Claims

1. **The capacity-one block expires at the drop timer (pickup application $+5.5$ beats), not at arrival at the $+6$ station.** In run_8284016e3883 and run_cacdc2f7b1d7, kivs that picked up at station 6, freed by station count at station 12 but not by the timer until $6.089$ beats, do not pick up at stations 12–15: pooled test loss $2.655\pm0.040$ against $2.686$ for timer expiry and $\approx3.03$–$3.11$ for station-count expiry.
2. **The regression slope corroborates the mean.** Pooled slope of test loss on station-6 carrier count is $-0.093\pm0.039$ ($-0.110\pm0.045$ after gauge-noise correction), against $-0.114$ expected for timer expiry and $+0.019$ for station-count expiry.
3. **The deposit-timing check is consistent:** station 16, the carrier's station at the timer, gains $\approx1$ unit per station-6 carrier (gauge $40.283\pm0.032$, slope $\approx0.85$ attenuated), while station 12 gains none. The discriminating attempts at stations 12–16 all begin before the $6.089$-beat timer, so a timer-freed carrier cannot use them.
4. **The attached `predict` should replace G02-P09's station-count block with timer expiry.** It is identical to G02-P09's except that a carried unit's block is stored with its drop time (pickup application $+5.5$) and expires once that time has passed, rather than on arrival at the $+6$ station. It predicts test loss $2.686$, station-6 loss $0.976$ and gauge at station 16 of $40.38$ for this design, against observed $2.655$, $0.957$ and $40.283$.

## Limitations

This tests the fast direction only (timer after $+6$). The converse slow geometry — timer before $+6$, where timer expiry should allow a pickup at the $+5$ station — was not run within this budget and is the natural follow-up; our predict makes the corresponding prediction there. Monte Carlo predictions use fixed initial hop times and ignore pile depletion and rescaling shifts of order $0.01$ beats, far smaller than the $0.8$–$2.6$-beat margins between the test attempts and the timer. The mean-field `predict` carries fractional pickup amounts; the probability statements above are from the data, not from the mean field.
