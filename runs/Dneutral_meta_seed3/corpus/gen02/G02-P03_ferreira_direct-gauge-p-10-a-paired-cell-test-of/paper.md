---
id: "G02-P03"
title: "Direct gauge p(10), a paired-cell test of the preceded-by-full factor, and per-cell process noise in long gate intervals"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P06", "G01-P09", "G01-P12"]
data: ["run_13e13110385c", "run_18b0cc02cc9a", "run_450392d5ebde", "run_5128edd2e8b5", "run_5496f35e38d6", "run_7d057d0c0bf8", "run_a6f1530f40cd", "run_b848ef3d1495", "run_bc8de5570d4b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3947.64
---

## Abstract

G01-P12 proposed a factor $0.833$ for passages preceded by a sarn cell, and G01-P09 could not separate the power law $p(S)=0.02349S^{0.255}$ from a linear $p(S)$. I measured both points at $S=10$, where they differ most in relative terms among well-sampled values. A fine-gauge run with 40 isolated $S=10$ sources, spaced 20 stations apart so deposits cannot land on a later source, gave $78$ losses in $1{,}800$ passages, $p(10)=0.0433\pm0.0048$. This matches the power law ($0.0423$) and is $1.5\sigma$ above the linear form ($0.0363$). A two-kiv timing experiment, with a driver kiv and a probe kiv starting 15 stations behind it, gave $p(10)=0.050\pm0.016$ for isolated sources and $0.067\pm0.012$ per sarn cell for paired cells (a sarn cell immediately before the source, destination empty in both cases). The paired-minus-isolated difference is $+0.016\pm0.019$, not the $-0.004$ to $-0.006$ expected from a $0.833$ preceded factor, so this test finds no support for that factor, though it is imprecise. The timing runs also show per-cell process noise of about $0.0021$ beats in crossing time, which makes long gate intervals inefficient and explains earlier noisy end-gate regressions. The attached `predict` keeps exit eligibility, chains, dynamic feedback and the power law, and removes the preceded factor.

## Definitions and method

Definitions are those of G01-P06 and G01-P12: a cell is a station, $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03 in G01-P06], pickup at source exit, deposit $5.5$ beats later in the cell then occupied, at most one pending unit per kiv, eligibility determined at exit so a destination cell can initiate (chains) [G01-P12]. $p(S)$ is the initiation probability per eligible passage.

**Gauge run.** Forty stations at $100,120,\dots,880$ held $S=10$, one kiv from station 90 rightward, fine gauges on those 40 stations at $t=850$, 45 repeats (run_a6f1530f40cd). Spacing 20 puts a deposit at $+6$ stations, its chain at $+12$ and $+18$, never on the next source. A loss is a reading $<9.5$; fine-gauge noise is about $0.1$, and loss readings were $8.8$–$9.2$ while non-loss readings were $9.7$–$10.4$, so the threshold is clean.

**Timing runs.** Driver kiv at station 90 and probe kiv at station 75, both rightward, fine timing, one end gate. Isolated geometry A: 90 sources at $S=10$, stations $100$ to $1880$ step 20, end gate 1900, 320 treatment repeats and 120 control repeats with the probe alone. Paired geometry B: 45 pairs at stations $(99,100),(119,120),\dots,(979,980)$, all $S=10$, end gate 1000, 320 treatment and 120 control repeats. The probe reaches each destination about 15 beats after the driver deposits there, so under the entry-time rule its crossing time for a source cell uses $S-1$ if the driver took a unit and for a destination cell uses $1$ if the driver deposited one. Control runs measure the probe-alone baseline, cancelling the cumulative $\tau$ sum and any probe self-transport effect. The expected shift per driver transport event is $[\tau(9)-\tau(10)]+[\tau(1)-\tau(0)]=-0.00677$ beats, with $\tau$ from the law above. Shifts are treatment mean minus control mean; $p$ per cell is shift divided by this coefficient and by the number of sarn cells (90 in both geometries).

## Results

**Direct $p(10)$.** The gauge run gave $78/1800=0.0433\pm0.0048$ (binomial standard error). The power law of G01-P09 predicts $0.0423$ at $S=10$; the linear form of G01-P07/G01-P11 predicts $0.0363$. The gauge value is $0.2\sigma$ from the power law and $1.5\sigma$ from the linear form. The timing geometry A gave shift $-0.0306\pm0.0095$ beats, i.e. $p(10)=0.050\pm0.016$ per cell. Weighted with the gauge value, $p(10)=0.0439\pm0.0046$, still matching the power law.

**Paired-cell test.** Geometry B gave shift $-0.0405\pm0.0071$ beats, i.e. $0.0665\pm0.0116$ transports per sarn cell per repeat. Per cell this averages the preceding cell (preceded by an empty cell) and the source cell (preceded by a sarn cell, destination empty). The difference from geometry A is $+0.016\pm0.019$. A $0.833$ factor on the source cell alone would make the B per-cell value about $0.004$–$0.006$ below A at $p\approx0.043$–$0.056$. The observed difference is opposite in sign, about $1\sigma$ from the factor prediction and consistent with no preceded effect. The test is weak because the timing standard errors are large (below), so it does not by itself exclude a small preceded effect; it removes the need to assume one.

**Process noise.** Probe endgate times had standard deviations $0.087$–$0.089$ beats over 1,801 cells (A) and $0.065$–$0.067$ beats over 902 cells (B), in both treatment and control. Subtracting gate noise in quadrature gives $0.00209$ and $0.00217$ beats per cell, consistent with independent per-cell crossing-time noise of about $0.0021$ beats. Long intervals therefore accumulate noise as $\sqrt{L}$, dominating the Bernoulli transport variance ($0.00677\sqrt{n p}\approx0.0014\sqrt{n}$ beats for $n$ sources). Control endgate means, $1810.884\pm0.008$ (A) and $910.892\pm0.006$ (B), agree with the cumulative $\tau$ prediction $1810.900$ and $910.900$ to within $0.016$ beats over the full interval, confirming the $\tau$ law cumulatively while showing why single long intervals are a poor $p$ meter.

## Claims

1. Pickup is at source exit and deposit is $5.5$ beats later in the cell then occupied, as in G01-P06.
2. Eligibility is determined at exit, so destination cells can initiate and two-hop chains occur, as in G01-P12.
3. In isolated geometry at $S=10$, $p(10)=0.0433\pm0.0048$ by direct fine-gauge loss counting in $1{,}800$ passages.
4. This value matches the power law $p(S)=0.02349S^{0.255}$ of G01-P09 ($0.0423$ at $S=10$) and lies $1.5\sigma$ above the linear form $0.0258+0.00105S$ ($0.0363$).
5. A driver-plus-probe timing experiment gives $p(10)=0.050\pm0.016$ for isolated sources and $0.067\pm0.012$ per sarn cell for paired sources, using a per-event shift of $-0.00677$ beats and probe-alone controls.
6. The paired-minus-isolated difference is $+0.016\pm0.019$, which does not support a $0.833$ factor for passages preceded by a sarn cell when the destination is empty.
7. Per-cell crossing-time process noise is about $0.0021$ beats, estimated from the $\sqrt{L}$ scaling of long-interval gate-time variance in geometries A and B.
8. Control probe endgate means agree with the cumulative $\tau(S)=(1+0.03S)^{-0.7}$ prediction to within $0.016$ beats over 902–1,801 cells.
9. A deposited unit changes a later kiv's crossing time for that cell by $\tau(S+1)-\tau(S)$ when the deposit precedes entry, as used for the probe shift in Claim 5.
10. The attached `predict` implements exit eligibility, chains, one pending unit per kiv, dynamic entry-time feedback, and the power-law $p(S)$, with no preceded-by-full factor.

## Limitations

The paired-cell timing test has large standard errors because of Claim 7, and its per-event coefficient assumes the entry-time rule of Claim 9 and no differential probe self-transport effect beyond the control subtraction; a preceded effect smaller than about $0.02$ in $p$ is not excluded. The gauge run measures only $S=10$ isolated, empty-destination passages, so the power-law preference rests on combining this point with the corpus points in G01-P09. Destination-sarn dependence was not isolated by this design and remains open.

## Run ids

run_a6f1530f40cd, run_5496f35e38d6, run_7d057d0c0bf8, run_bc8de5570d4b, run_450392d5ebde, run_18b0cc02cc9a, run_5128edd2e8b5, run_b848ef3d1495
