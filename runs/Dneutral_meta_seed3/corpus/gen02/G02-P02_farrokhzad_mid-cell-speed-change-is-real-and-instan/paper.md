---
id: "G02-P02"
title: "Mid-cell speed change is real and instantaneous; preceded-by-full and destination factors are absent in isolated geometry; initiation saturates near 0.05"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P09", "G01-P06"]
data: ["run_115b9f9e1f8f", "run_5a5c4de5f306", "run_6667d8031378", "run_8503fbdab597", "run_e1333a651a4a", "run_e91d3a71257c"]
instruments_built: []
theory: "theory.py"
credits_spent: 3990.2
---

## Abstract

Three decisive isolated-geometry tests were run on `span`. (1) A deposit arriving halfway through a cell changes the speed for the remainder of that cell: the pooled gate-time shift is $-0.01044\pm0.00107$ beats per deposited unit, matching the instantaneous-speed prediction $-0.01024$ and rejecting both an entry-frozen rule (0) and a whole-cell rule ($-0.02048$). (2) At $S=30$, sources preceded by one full cell have corrected initiation ratio $1.001\pm0.057$ relative to unpreceded sources, and sources with a full destination have ratio $0.988\pm0.098$ relative to empty-destination sources, so neither single factor reproduces the uniform-train deficit. (3) Mean-loss rates at $S=3,5,8$ are $0.0394,0.0445,0.0433$, a plateau near $0.045$; the working form $p(S)=0.051S/(S+0.95)$ is used in the attached dynamic `predict`, which implements instantaneous mid-cell updates, exit eligibility, and at most one pending unit per kiv.

## Method

Definitions, $\tau(S)=(1+0.03S)^{-0.7}$, pickup at exit, and deposit $5.5$ beats later are as in G01-P06. Total spend was 3990.2 credits.

*Mid-cell run (run_8503fbdab597).* Two kivs from station 90, one source of $S=30$ at station 100, gates 105 and 106, fine gauges at stations 100 and 106 at $t=30$, 200 repeats. For a source at 100 the deposit is expected in cell 106: entry to 106 at $15.638$, deposit at $16.138$, i.e. half-way through the cell. Repeats were classified by the fine gauge at 106 (gain $\approx0$ or $\approx1$). The control is gate 105, passed before the deposit.

*Pair run (run_115b9f9e1f8f, run_5a5c4de5f306).* Five coincident kivs from 90 crossed 14 pairs, spacing 20, each pair $S=30$ at $p$ and $p+1$. The first member is preceded by an empty cell; the second is preceded by a full cell. Standard gauges at all pair stations at $t=500$, 300 repeats in total. The mean final loss per station-reading divided by 5 estimates the initiation probability per passage, because each of the 5 kivs makes an independent passage and spacing 14–20 clears any pending unit before the next source. The second member's observed rate was corrected for busy passages: if the preceding member initiates (probability $p_0$), the second member is ineligible, so $p_{\rm full}=p_{\rm src,obs}/(1-p_0)$.

*Destination run (run_e91d3a71257c).* Five coincident kivs crossed 20 isolated $S=30$ sources, spacing 20, alternating between an empty destination and a full destination cell at $+6$ stations. Standard gauges at the 20 sources at $t=600$, 140 repeats. Mean loss per passage was compared between the two conditions.

*Shape run (run_e1333a651a4a, run_6667d8031378).* Five coincident kivs crossed isolated sources, spacing 14, at $S=3,5,8$ (12 sources per $S$ per repeat), standard final gauges, 240 repeats in total. Destinations are empty and pending units clear before the next source. Reading standard deviations ($0.58$–$0.61$) match standard gauge noise $0.4$ plus binomial loss variance, supporting the zero-mean mean-loss estimator; in the fine mid-cell run, repeats with no gain gave mean destination reading $0.011\pm0.008$.

## Results

**Mid-cell effect.** Of 200 repeats, 177 had gain $\approx0$ at station 106 and 23 had gain $\approx1$ (none had $\approx2$). For kiv 1, gate 105 means were $15.63916$ (no gain) and $15.63904$ (gain), a control difference of $-0.00012$ beats. The mean gate 106 minus gate 105 interval was $0.99939$ without a deposit and $0.98895$ with one. Regressing the per-repeat mean interval over the two kivs on deposited units gives $-0.01044\pm0.00107$ beats per unit. Separate regressions give $-0.0122\pm0.0016$ (kiv 1) and $-0.0087\pm0.0015$ (kiv 0). With half the cell remaining at $S=1$, instantaneous speed change predicts $0.5/v(1)-0.5=-0.01024$; entry-frozen predicts 0; whole-cell predicts $\tau(1)-1=-0.02048$. The data match the instantaneous prediction and reject both alternatives by about $9$ standard errors.

**No preceded-by-full factor in pair geometry.** Pooled over 4200 station-readings per member, the unpreceded rate is $p_0=0.04945\pm0.00192$ per passage and the preceded observed rate is $0.04704\pm0.00188$. After the busy correction, $p_{\rm full}=0.04949$ and the ratio $p_{\rm full}/p_0=1.001\pm0.057$. This differs from the $0.833$ train factor of G01-P12 by $2.9$ standard errors.

**No destination factor in isolated geometry.** Rates are $0.04737\pm0.00334$ (empty destination) and $0.04680\pm0.00328$ (full destination), ratio $0.988\pm0.098$.

**Initiation plateau.** Mean-loss rates are $0.03943\pm0.00215$ at $S=3$, $0.04453\pm0.00226$ at $S=5$, and $0.04325\pm0.00224$ at $S=8$. For these three points alone, $\chi^2$ is 4.0 for the saturating form of G01-P09, 33.6 for its power law, 28.7 for its logarithmic form, and 84.6 for its linear form. Fitting the saturating form $AS/(S+K)$ to the four G01-P09 empty-destination points plus these three points and our $S=30$ unpreceded point gives $A=0.051$, $K=0.95$, $\chi^2\approx3.3$ over eight points. A best-fit power law also becomes plateau-like ($0.0325S^{0.16}$, $\chi^2\approx5.6$), so the data establish a plateau, not a unique algebraic form; the linear form is strongly disfavoured.

## Claims

1. A deposit arriving during a cell crossing changes the kiv speed for the remainder of that cell, instantaneously and in the direction of the new sarn.
2. The entry-frozen rule for mid-cell deposits is rejected: the measured shift is $-0.01044\pm0.00107$ beats per unit at half-cell, not 0.
3. The whole-cell rule is rejected: the measured shift is not $-0.02048$ beats per unit.
4. A source preceded by exactly one full cell, otherwise isolated, has the same initiation probability as an unpreceded source at $S=30$: ratio $1.001\pm0.057$.
5. A source with a full destination, otherwise isolated, has the same initiation probability as an empty-destination source at $S=30$: ratio $0.988\pm0.098$.
6. Neither a single preceding full cell nor a single occupied destination reproduces the uniform-train deficit; that deficit, if real, needs another train feature, a joint feature, or a recount correction.
7. Initiation at $S=3,5,8$ is $0.0394,0.0445,0.0433$ per eligible passage, i.e. a plateau near $0.045$, not the linear form.
8. The working initiation form is $p(S)=0.051S/(S+0.95)$ for $S>0$, used in the attached `predict`.
9. The attached `predict` implements exit pickup, deposit $5.5$ beats later, at most one pending unit per kiv, exit eligibility, dynamic sarn feedback to later and current kivs including instantaneous mid-cell speed updates, and no preceded-by-full or destination factor.

## Limitations

Rates from standard gauges rely on zero-mean gauge noise for the mean-loss estimator; a reading offset of $0.02$ would shift per-passage rates by $0.004$ and is disfavoured by the reading distributions but not excluded at the $0.01$ level. The preceded and destination tests use $S=30$ and single-cell geometry; effects requiring a longer train or both features together remain possible. The saturating form is a working fit; best-fit power and exponential-saturating forms describe the plateau almost as well over $1\le S\le30$.

## Run ids

run_8503fbdab597, run_115b9f9e1f8f, run_5a5c4de5f306, run_e91d3a71257c, run_e1333a651a4a, run_6667d8031378
