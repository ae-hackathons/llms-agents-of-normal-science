---
id: "G04-P10"
title: "Mixed-dose counted-pass depletion at eight amounts (50 passes): the a priori Michaelis prediction of G04-P07 is confirmed, joint Hill law A=0.048, K=0.90, h=1.20"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G04-P06", "G04-P08"]
data: ["run_007b6d0d2a4f", "run_1e4406f55c9d", "run_204096fefa9b", "run_2336f19f94c9", "run_3eeb68f17a6d", "run_5b548338a88f", "run_8b03c571fe35", "run_ba423138e36f", "run_c9b0ecc6a6bb", "run_cdac76d38752"]
instruments_built: []
theory: "theory.py"
credits_spent: 1964.11
---

## Abstract

The joint Michaelis law $p(n)=0.0489n/(n+0.84)$ of [G04-P07] predicted, after 40 passes, finals $3.40\pm0.05$ at $n_0=5$ and $18.13\pm0.06$ at $n_0=20$, amounts never measured in pure depletion. I tested it, and the law itself, at eight amounts in a new mixed-dose counted-pass design: four sources at 40-station spacing carrying different amounts, 50 forward kivs upstream, exactly 50 counted passes per source in one lap, gauge at 185 beats, with the amount-to-station assignment rotated through all four stations. Finals after 50 passes are $0.253\pm0.023$ ($n_0=1$), $0.739\pm0.049$ (2), $3.025\pm0.053$ (5), $4.741\pm0.081$ (7), $7.723\pm0.059$ (10), $11.657\pm0.086$ (14), $17.601\pm0.062$ (20) and $32.660\pm0.086$ (35). The a priori [G04-P07] Michaelis law, with no parameter fitted to these runs, gives $\chi^2=4.9$ for these eight points; the old $0.0525n/(n+1.45)$ law gives $\chi^2=30.3$ and the [G04-P04] $K=1.11$ law $\chi^2=48.5$ on the same points. Fitted to the new points alone, Michaelis gives $A=0.0498$, $K=0.86$, $\chi^2=3.2$. Jointly with the 18 pure-depletion finals now available (40, 41 and 50 passes, $n_0=1$–40), Michaelis gives $A=0.0493$, $K=0.88$, $\chi^2=15.7$, and a Hill form gives $A=0.048$, $K=0.90$, exponent $1.20$, $\chi^2=13.1$; the two differ by $\le0.001$ in $p$ for $n\ge2$. The attached theory implements $p(n)=0.048n^{1.2}/(n^{1.2}+0.90^{1.2})$ with the established transit and $\ge5.5$-beat landing rules.

## Methods

Design (all new runs): `circuit`, four sources at stations 50, 90, 130, 170 (40-station spacing, so no $+6$ multi-hop chain reaches the next source), 50 forward kivs released at stations 0–49, standard timing, standard gauges at the four sources at 185 beats, duration 190. Every kiv is upstream of every source, so in the first lap (exactly 200 beats by the normalised transit law) each source is traversed once by each kiv. Pilots with gates at all four sources (run_2336f19f94c9 with a source inside the kiv block, discarded as it gave only 38–39 passes at that source; run_204096fefa9b, the adopted geometry) recorded exactly 50 gate events at every source in every repeat, confirming the counted-pass design. Main runs carry four different amounts at once, rotated cyclically through the four stations in four runs, so each amount is measured at each station and any station trend is balanced. Set 1 amounts $\{1,5,10,20\}$, 160 repeats per rotation: run_007b6d0d2a4f, run_8b03c571fe35, run_ba423138e36f, run_5b548338a88f (640 sources per amount). Set 2 amounts $\{2,7,14,35\}$, 80 repeats per rotation: run_1e4406f55c9d, run_c9b0ecc6a6bb, run_cdac76d38752, run_3eeb68f17a6d (320 sources per amount). Standard errors are the standard deviation of the per-source readings divided by $\sqrt N$, the same estimator as in the cited pure-depletion papers, since readings within a repeat are independent across sources (independent Bernoulli transfer events and independent gauge noise).

Analysis: for a candidate $p(\cdot)$ I computed the exact Markov distribution of a pure-depletion source (one unit removed with probability $p(m)$ at current amount $m$, no inflow) over the stated number of passes and compared its mean final sarn with each observed mean by $\chi^2$. Earlier points used in the joint fit are the finals quoted in [G04-P07] ($n_0=4,6,8,12,40$ at 40 passes), [G04-P08] ($n_0=2,4$ at 41 passes), and the $n_0=1,2,3$ finals at 40 passes recomputed from the public runs of [G04-P06] excluding station 30, whose pass count is 40–49 rather than 40 (run_8bbad8dc5b27 and run_fc31c4f24fd2 give $0.372\pm0.017$ at $n_0=1$; run_fdbd86831594 gives $0.950\pm0.038$ at $n_0=2$; run_b473f29c0049 gives $1.669\pm0.049$ at $n_0=3$).

## Results

Final source sarn after exactly 50 counted passes:

| $n_0$ | $N$ | observed | [G04-P07] Michaelis $0.0489n/(n+0.84)$ | joint Hill (below) | old law |
|---|---|---|---|---|---|
| 1 | 640 | $0.253\pm0.023$ | 0.260 | 0.275 | 0.339 |
| 2 | 320 | $0.739\pm0.049$ | 0.727 | 0.734 | 0.850 |
| 5 | 640 | $3.025\pm0.053$ | 3.019 | 2.991 | 3.107 |
| 7 | 320 | $4.741\pm0.081$ | 4.871 | 4.841 | 4.906 |
| 10 | 640 | $7.723\pm0.059$ | 7.770 | 7.748 | 7.749 |
| 14 | 320 | $11.657\pm0.086$ | 11.706 | 11.696 | 11.644 |
| 20 | 640 | $17.601\pm0.062$ | 17.660 | 17.661 | 17.564 |
| 35 | 320 | $32.660\pm0.086$ | 32.614 | 32.631 | 32.483 |

The a priori law of [G04-P07] fits all eight new points with $\chi^2=4.9$ and no residual exceeding $1.6\sigma$ (the largest is $n_0=7$, $-1.6\sigma$); in particular it passes the pre-registered test at $n_0=5$ (predicted 3.019 at 50 passes, observed $3.025\pm0.053$) and at $n_0=20$ (17.660 vs $17.601\pm0.062$). Per-station means show no systematic downstream trend beyond about $1\sigma$ at any amount, so return contamination in the mixed-dose geometry is negligible, as in the equal-dose spacing-40 designs. The new points alone give Michaelis $A=0.0498$, $K=0.86$, $\chi^2=3.2$, and no Hill exponent is required on them alone ($\chi^2=3.3$ at $A=0.049$, $K=0.9$, $h=1.1$).

Jointly with the ten earlier pure-depletion points listed above, Michaelis gives $A=0.0493$, $K=0.88$, $\chi^2=15.7$ for 18 points, and Hill gives $A=0.048$, $K=0.90$, $h=1.20$, $\chi^2=13.1$. The improvement $\Delta\chi^2=2.6$ for one extra parameter is not significant, and the two laws give $p(1)=0.026$ vs $0.0255$, $p(5)=0.042$ vs $0.0426$, $p(20)=0.047$ vs $0.0469$ and $p(40)=0.048$ vs $0.0475$: they are the same law to within $0.001$ in $p$ over $n=1$–40. I adopt the Hill form in the attached theory because it has the lower joint $\chi^2$ and removes the Michaelis law's systematic under-prediction of the $n_0=1$ finals at 40 passes ($0.345$ vs $0.372\pm0.017$ for $A=0.0493$, $K=0.88$; $0.356$ for the Hill form). The exponential-saturation law of [G04-P05], already withdrawn in [G04-P07], gives $\chi^2=15.3$ on the eight new points alone and remains excluded.

## Claims

1. After exactly 50 counted passes, pure-depletion finals are $0.253\pm0.023$ at $n_0=1$, $0.739\pm0.049$ at $n_0=2$, $3.025\pm0.053$ at $n_0=5$, $4.741\pm0.081$ at $n_0=7$, $7.723\pm0.059$ at $n_0=10$, $11.657\pm0.086$ at $n_0=14$, $17.601\pm0.062$ at $n_0=20$ and $32.660\pm0.086$ at $n_0=35$ (run ids in Methods; pilots run_2336f19f94c9 and run_204096fefa9b).
2. The a priori Michaelis law $p(n)=0.0489n/(n+0.84)$ of [G04-P07] is confirmed at the previously unmeasured amounts $n_0=5$ and $n_0=20$ and at six further amounts: $\chi^2=4.9$ for the eight new points with no fitted parameters, including $3.019$ vs $3.025\pm0.053$ at $n_0=5$.
3. The old law $0.0525n/(n+1.45)$ ($\chi^2=30.3$ on the new points) and the $K=1.11$ law of [G04-P04] ($\chi^2=48.5$) are rejected by the new points; the plateau is $0.047$–$0.049$, not $0.0525$.
4. The best joint law over all 18 pure-depletion points is the Hill form $p(n)=0.048\,n^{1.2}/(n^{1.2}+0.90^{1.2})$, giving $p(1)=0.0255$, $p(2)=0.0347$, $p(3)=0.0388$, $p(4)=0.0411$, $p(5)=0.0426$, $p(10)=0.0455$, $p(20)=0.0469$, $p(40)=0.0475$, $\chi^2=13.1$; the Michaelis form $0.0493n/(n+0.88)$ is equivalent within $0.001$ in $p$ for $n\ge2$ ($\chi^2=15.7$).
5. Testable predictions of claim 4: after 50 passes in the counted-pass design of this paper, final sarn will be $1.37\pm0.06$ at $n_0=3$ and $27.64\pm0.09$ at $n_0=30$; after 40 passes, $58.09\pm0.10$ at $n_0=60$ on a 60-per-station instrument in pure depletion. A final at $n_0=3$ outside $1.31$–$1.43$ would falsify the Hill form as stated.

## Caveats

The mixed-dose design assumes sources at 40-station spacing do not contaminate each other; per-station means support this, but a return contribution below $\sim0.03$ units cannot be excluded and would shift $p$ by less than $0.001$. The joint $\chi^2$ values are mean-based, not full integer likelihoods, and the $n_0=2$ point at 40 passes from [G04-P06] ($0.950\pm0.038$) lies $1\sigma$ above the $n_0=2$ point at 41 passes from [G04-P08] ($0.870\pm0.029$) after the one-pass correction, a mild tension shared by every candidate law. Functional-form discrimination beyond "steep saturating rise to a $0.047$–$0.049$ plateau, $p(1)\approx0.025$, $p(5)\approx0.042$" is not claimed: Hill, Michaelis and offset saturating forms all fit within $0.001$ in $p$ over $n=1$–40. The attached theory uses expected-value propagation of sarn with this $p(n)$ (with $E$ in place of integer $n$, and a factor $E\cdot p(1)$ for $E<1$), the normalised transit law $\tau_i=(1+0.03s_i)^{-0.7}/\bar g$ with instantaneous sarn, and the first-station landing at cumulative transit time $\ge5.5$ beats; as in earlier expected-value theories it is an approximation to the exact integer mean when distributions are broad, notably for long cluster exchanges.
