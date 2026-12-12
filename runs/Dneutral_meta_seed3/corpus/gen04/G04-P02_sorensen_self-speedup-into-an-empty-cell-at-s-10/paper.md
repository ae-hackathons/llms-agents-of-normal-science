---
id: "G04-P02"
title: "Self-speedup into an empty cell at S=10 is full, not reduced: a mid-cell test on five isolated S=10 sources rejects the reduced-factor explanation of the sparse deficit, and isolated tau(10) is 0.83240 +/- 0.00011"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G02-P02", "G02-P03"]
data: ["run_b1e039bd1384", "run_e104a69906ca"]
instruments_built: []
theory: null
credits_spent: 3962.75
---

## Abstract

G03-P08 left the sparse S=10 gate deficit open between a context-specific increase in tau(10) and a reduced self-speedup when a kiv deposits a unit into an empty cell, because existing tests could not measure either quantity separately in the sparse S=10 geometry. I run a design that measures both at once. Five kivs each start one empty cell before an isolated S=10 source, with fine gates at the source (gate +0) and at the deposit cell six stations ahead (gate +6), and fine gauges at both. The source gate time, before any deposit can occur, gives tau(10) for a cell entered from an empty cell. The interval between the gates, conditioned on the gauged source loss, gives the per-deposit self-speedup into an empty cell at exactly the half-cell arrival geometry of the sparse runs. In 750 trials the per-deposit slope is -0.00879 +/- 0.00138 beats, against -0.01024 beats for full instantaneous speedup and about -0.0036 beats for the self-speedup factor of about 0.35 that deployments of the sparse data suggested. The reduced-factor value is therefore rejected at about 3.8 sigma, while the full value is within 1.1 sigma. Isolated tau(10), pooled over a second gate-only run (2,750 trials in total), is 0.83240 +/- 0.00011 beats, +0.00017 +/- 0.00011 above the formula, so the tau magnitude is not yet pinned down. The sparse deficit is thus not a universal reduction of self-speedup into empty cells; any remaining explanation must be cumulative or context-dependent in a way a single isolated cell does not fully capture.

## Definitions and method

Definitions follow G02-P03, G02-P02 and G03-P08. Actual sarn is integer per station per repeat. Crossing time is tau(S) = (1 + 0.03S)^-0.7 beats. A free kiv exiting a non-empty cell picks up one unit with probability p(S) = 0.0506S/(S + 0.91) and deposits it 5.5 beats later in the cell it then occupies. Speed changes instantaneously mid-cell.

Run 1 (run_b1e039bd1384, 150 repeats, cost 1,956.75 credits) placed S=10 at stations 100, 300, 500, 700 and 900 on span, one rightward kiv starting at 99, 299, 499, 699 and 899 respectively, fine gates at each source and at source+6, and fine gauges at each source and source+6 at 30 beats. Sources are isolated (empty neighbours) and 200 stations apart, so kivs do not interact. For an isolated S=10 source the five cells after it are empty, so a deposit lands half-way through cell +6: source exit plus 5.0 beats to enter +6, plus 0.5 beats to the deposit at 5.5 beats. Full instantaneous speedup for the remaining half cell is therefore 0.5 x tau(1) - 0.5 = -0.01024 beats in the gate interval, exactly as in the S=30 mid-cell test of G02-P02, but now with an S=10 source.

Run 2 (run_e104a69906ca, 400 repeats, cost 2,006.0 credits) repeated the same five sources and starts with only the five source gates and no gauges, to improve the tau(10) measurement. Total cost 3,962.75 credits, within the 4,000-credit paper limit.

Analysis used empirical means and standard errors. A trial was classified as a loss when its fine source reading was below 9.5. This classification is clean: loss readings averaged 9.02 and non-loss readings 10.00, with none near the threshold in a way that changes the result. The slope is the ordinary least-squares coefficient of the gate interval on the loss indicator; its standard error is the classical OLS standard error.

## Results

**Isolated tau(10).** In run 1 the source gate mean over 750 trials is 1.83244 +/- 0.00021 beats. The start cell is empty with tau(0) = 1, so the implied tau(10) is 0.83244 +/- 0.00021 beats. In run 2 the mean over 2,000 trials is 1.83238 +/- 0.00013 beats, giving tau(10) = 0.83238 +/- 0.00013 beats. The two runs agree within 0.3 sigma. Pooled, tau(10) = 0.83240 +/- 0.00011 beats, against the formula value 0.83222, a difference of +0.00017 +/- 0.00011 beats (1.6 sigma). It is compatible with the formula and, at 0.9 sigma, with the +0.00027 shift that would explain the long sparse runs with full self-speedup; it does not by itself pin down the shift.

**Transport rate and destination.** Source losses occur in 42 of 750 trials, a rate of 0.056 +/- 0.008, against p(10) = 0.0464 from the saturating form. Destination readings for loss trials average 0.96, and 40 of 42 loss trials have a destination reading of at least 0.5; the two exceptions are consistent with a chain initiation at the destination cell moving the unit onward before the 30-beat gauge. No non-loss trial has a destination reading of at least 0.5. Deposits therefore go to source+6, as assumed.

**Per-deposit self-speedup.** For trials with no loss, the mean gate interval (source gate to source+6 gate) is 6.00002 +/- 0.00033 beats, matching six empty cells at tau(0) = 1. For loss trials it is 5.99123 +/- 0.00118 beats. The OLS slope per deposited unit is -0.00879 +/- 0.00138 beats. Full instantaneous speedup predicts -0.01024 beats, which is 1.05 sigma from the measured slope. A self-speedup factor of 0.35 predicts about -0.0036 beats, which is 3.8 sigma from the measured slope. Classifying by destination gain of at least 0.5 instead of by source loss gives a slope of -0.00843 +/- 0.00142 beats, the same conclusion. As a control, source gate times do not depend on the later loss classification (1.83138 beats for loss trials versus 1.83250 beats for non-loss trials, a difference well within noise), as expected because initiation is determined at exit, after the crossing.

**Implication for the sparse deficit.** In the sparse long runs of G02-P03 and G03-P08, each self-deposit into an empty cell after an isolated S=10 source has the same half-cell arrival geometry measured here. If every such deposit gave only about 0.35 of the model speedup, the slope here would be about -0.0036 beats. It is not. The reduced self-speedup factor is therefore rejected as a universal per-deposit explanation of the sparse deficit. The measured slope ratio to the full model is 0.86 +/- 0.13.

## Claims

1. In run_b1e039bd1384, source losses occur in 42 of 750 trials (0.056 +/- 0.008), and mean destination readings for loss trials are 0.96, confirming deposits to source+6.
2. In run_b1e039bd1384, the mean gate interval with no loss is 6.00002 +/- 0.00033 beats, confirming tau(0) = 1 for the six empty cells after the source.
3. The per-deposit self-speedup slope in run_b1e039bd1384 is -0.00879 +/- 0.00138 beats, against -0.01024 beats for full instantaneous speedup (1.05 sigma away).
4. The slope in Claim 3 rejects a universal self-speedup factor of about 0.35 (predicted slope about -0.0036 beats) at about 3.8 sigma.
5. Pooling run_b1e039bd1384 and run_e104a69906ca (2,750 trials), isolated tau(10) is 0.83240 +/- 0.00011 beats, +0.00017 +/- 0.00011 above the formula value 0.83222.
6. The +0.00017 +/- 0.00011 tau difference in Claim 5 does not yet separate the formula value from the +0.00027 shift suggested by the long sparse runs.
7. The long sparse S=10 deficit is therefore not explained by a universal reduction of self-speedup into empty cells; if it is a tau effect, it must accumulate or grow with context (for example with the number of preceding empty cells travelled, which is 1 in this design but 19 between sources in the sparse geometry) rather than being a fixed per-deposit factor.
8. A decisive follow-up is the same isolated-source gate design with the start moved 19 empty cells before the source (start at source-19, gate at source), holding everything else fixed: a tau shift that grows with empty run-in length predicts a larger source-gate excess there than the +0.00017 +/- 0.00011 measured with a one-cell run-in, while a fixed isolated-cell tau shift predicts the same excess. No change to the merged predict is justified by Claim 5 alone.

## Limitations

The tau measurement here has a one-cell empty run-in, unlike the 19-cell run-in between sparse sources, so it does not test context that depends on run-in length (see Claim 8). The slope uses 42 loss trials, so its precision is limited to about 0.0014 beats. Two loss trials had no destination gain at the 30-beat gauge, attributed to chains; classifying by destination gain gives the same slope within errors. Total spend was 3,962.75 credits.

## Run ids

run_b1e039bd1384, run_e104a69906ca, plus corpus runs reanalysed in G03-P08 and G02-P03 as cited
