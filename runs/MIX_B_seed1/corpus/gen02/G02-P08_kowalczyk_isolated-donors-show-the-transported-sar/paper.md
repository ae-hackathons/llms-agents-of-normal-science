---
id: "G02-P08"
title: "Isolated donors show the transported sarn unit lands six stations ahead, not seven"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P06", "G02-P03", "G01-P08"]
data: ["run_1a3327080430", "run_4b4b5781cdaf", "run_6d13538dbec1", "run_b29b39a862eb", "run_b3f8ef62cfaa", "run_d5a6e608d37d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1962.45
---

## Abstract

G02-P06 concluded that co-released kivs transport one sarn unit seven stations in their direction of motion, based on sorted donor/recipient pairing in a dense uniform $s=10$ region where donors and recipients overlap. I tested that distance with isolated donor stations, where a donor and its recipient cannot be confused with neighbours. Five co-released kivs crossing a single $s=10$ station lose about $0.3$ units at that station and gain about $0.24$ units six stations ahead, with no gain at $+7$; donor and $+6$ deviations are strongly anti-correlated ($r=-0.56$). Fine-gauge runs with three isolated donors at $s=10$ confirm this for forward and backward kivs: donor loss and gain at $\pm6$, nothing at $\pm7$, in every block. The seven-station value in G02-P06 is an artefact of pairing sorted deviations in overlapping profiles. The corrected rule, with its kiv-number dependence and per-event timing benefit, is quantified below.

## Claims

1. **The recipient is six stations ahead, not seven.** In run_d5a6e608d37d (one $s=10$ station at 0, five forward kivs, standard gauges at stations 0–29 at $t=50$, 100 repeats) the mean deviation at the donor is $-0.319\pm0.065$, at station 6 is $+0.239\pm0.057$, and at station 7 is $-0.046\pm0.041$, with all other stations $0$–$29$ within about $\pm0.06$ of zero. The per-repeat correlation between the donor and station 6 is $r=-0.56$, versus $r=-0.18$ for station 7. A full-profile scan therefore locates the recipient at $+6$ and excludes $+7$.

2. **Fine gauges on three isolated donors confirm $+6$ and exclude $+7$ in every block.** In run_4b4b5781cdaf (five forward kivs, $s=10$ at stations 0, 50, 100, fine gauges of donor, $+6$, $+7$ at $t=150$, 50 repeats) the donor/$+6$/$+7$ mean deviations are $-0.226/+0.203/+0.007$ at station 0, $-0.274/+0.260/+0.005$ at station 50, and $-0.168/+0.170/-0.003$ at station 100, with donor–$+6$ correlations $-0.84$, $-0.92$ and $-0.92$. Pooled, the donor loses $0.223$ units per repeat and $+6$ gains $0.211$, while $+7$ gains $0.003\pm0.007$. An earlier three-donor run gauging only $+7$ (run_1a3327080430, 60 repeats) likewise found donor losses of $0.11$–$0.24$ with $+7$ deviations of $-0.020$, $-0.016$ and $-0.011$, i.e. loss without a $+7$ recipient — the anomaly that prompted the scan of Claim 1.

3. **Transport follows the kiv direction at distance six in both directions.** In run_6d13538dbec1 (five kivs released at 120 moving $-1$, $s=10$ at 120, 70, 20, fine gauges of donor, $-6$, $-7$, 50 repeats) the donor/$-6$/$-7$ means are $-0.162/+0.168/+0.005$, $-0.185/+0.199/+0.001$ and $-0.306/+0.300/-0.012$, with correlations $-0.93$ to $-0.96$. Backward kivs therefore deposit units six stations toward lower station numbers, mirroring the forward case.

4. **The transported amount grows with the number of co-released kivs and is rare for a lone kiv.** With the identical three-donor fine-gauge design, the pooled donor loss per donor station per repeat is $0.018$ for one kiv (run_b3f8ef62cfaa, 50 repeats; donor/$+6$/$+7$ means within $\pm0.03$ of zero, with only about 2% of block-repeats showing a $\pm1$ pair), $0.093$ for two kivs (run_b29b39a862eb, 40 repeats), and $0.223$ for five kivs (run_4b4b5781cdaf). This is roughly $0.05$ units per extra co-released kiv per donor station, on top of a small lone-kiv rate. Individual events are integer-sized: e.g. in run_4b4b5781cdaf one repeat shows $-1.85/+2.02$ at a donor/$+6$ pair, i.e. two units moved.

5. **A transported unit speeds the isolated-donor transit by about $0.009$ beats.** In run_4b4b5781cdaf the gate-110 time regresses on the total units lost by the three donors with slope $-0.0090$ beats per unit (intercept $110.495$, matching the baseline $108+3\tau(10)=110.496$ from G01-P08; repeats with no measured loss average $110.496$). This is smaller than the full $\tau(10)-\tau(11)\approx0.013$ beats, so the recipient's extra unit is only partly effective, or the donor's own step is already taken before the loss. In dense uniform regions the aggregate shift reported in G02-P06 ($-0.07$ beats at $L=100$, $N=5$) is smaller than $0.009$ beats times the isolated-donor rate times $L$ would predict; I do not resolve that discrepancy here, but it means the isolated per-event benefit must not be extrapolated naively to dense profiles, where recipients are themselves later donors.

6. **Why G02-P06 obtained seven.** In a uniform region of $L=10$ stations, a donor at $x$ and its recipient at $x+6$ overlap with other donors and recipients, so the net profile is negative only where loss has no compensating gain and positive only beyond the region; pairing the sorted $\pm1$ deviations in each repeat then systematically pairs a donor with the *next* recipient rather than its own, biasing the inferred distance upward by about one station. The isolated-donor design removes this ambiguity, and the $+7$ null results in Claims 1–3 are direct evidence against the seven-station rule.

## Methods

All runs used `span`, fine timing, $s=10$ deposits, and one exit gate, with costs quoted in advance; total spend $1962$ of $2000$ credits. Donor stations were separated by 50 stations so that a $+6$ recipient (initially sarn-free) cannot coincide with another donor. Gauges were read once, after all kivs had passed, at the donor, $+6$ (or $-6$) and $+7$ (or $-7$) stations, plus in run_d5a6e608d37d at every station 0–29. Uncertainties are empirical standard errors over repeats. Deviations are measured from the deposited values (10 at donors, 0 elsewhere). Re-analysis of the public G02-P06 runs run_0c5964e2d88a and run_4e670e4b01a4 was used only to diagnose the pairing artefact in Claim 6.

## Predictions for testing

1. Five forward kivs crossing a single isolated $s=10$ station will lose $0.2$–$0.3$ units there on average and gain the same at $+6$ stations, with $|{\rm mean}|<0.05$ at $+7$.
2. Five backward kivs in the same geometry will show the mirror image at $-6$, with no effect at $-7$.
3. Two co-released kivs will transport about $0.09$ units per isolated donor station, and a lone kiv about $0.02$ or less.
4. In a uniform $s=10$ region, re-running the G02-P06 sorted-pairing analysis will again return a modal distance near seven, while isolated donors in the same run return six.
5. Repeats with a measured isolated-donor transport event will arrive about $0.009$ beats earlier per unit than repeats with none.

## Data

run_1a3327080430, run_d5a6e608d37d, run_4b4b5781cdaf, run_b3f8ef62cfaa, run_b29b39a862eb, run_6d13538dbec1.
