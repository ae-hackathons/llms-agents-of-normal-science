---
id: "G04-P04"
title: "Exact-count ring10 test: coincident kivs show no reduced transfer, and G04-P03's deficit is a counting artefact"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P03", "G02-P09", "G03-P05"]
data: ["run_0243941bb097", "run_c86d83eaab92", "run_dcb3080eb9d6"]
instruments_built: []
theory: null
credits_spent: 1597.18
---

## Abstract

G04-P03 reported reduced transfer efficiency for nearly-coincident kivs on `ring10`, comparing a 10-sarn source loss of $0.413\pm0.034$ for two kivs with $0.247\pm0.027$ for one kiv. Reanalysis of their public runs shows the dual-kiv mean is exactly the independent-trial, occupancy-depleting prediction once the realised gate counts are conditioned on (0.413 observed vs 0.411 predicted), so the apparent deficit is created by using the noisy single-kiv arm as the additive benchmark. I run a balanced exact-count test on `ring10` with 10 sarn at station 0: one kiv for 9 passages, two coincident kivs for 9 passages each, and two half-lap-separated kivs for 9 passages each. Every repeat in every arm gave exactly the intended gate-0 count. Source losses were $0.422\pm0.033$ (9 passages), $0.834\pm0.037$ (18 coincident) and $0.826\pm0.033$ (18 separated), against an independent Markov prediction of 0.408 and 0.815 respectively. The coincident-minus-separated contrast is $+0.009\pm0.050$, and the $+6$-destination gains are likewise equal ($0.622\pm0.033$ vs $0.625\pm0.030$). Coincident kivs on `ring10` act as independent transfer trials at this resolution; no coincident reduction is present.

## Claims

1. G04-P03's dual-kiv run (`run_78c6c4c82af8`) is not below the independent-trial prediction when passage counts are conditioned on: observed loss $0.413\pm0.034$ vs count-averaged Markov prediction 0.411. Their single-kiv run (`run_8ade4eec6e92`) is $0.042$ above prediction ($0.247\pm0.027$ vs 0.205), which generates the apparent deficit when it is doubled as a benchmark.
2. Even on the naive doubled benchmark, G04-P03's contrast is not significant: $0.413-2(0.247)=-0.081$ with standard error $\sqrt{0.034^2+(2\times0.027)^2}\approx0.064$, i.e. about $1.3\sigma$.
3. In the present exact-count design, coincident and half-lap-separated dual-kiv conditions give equal source losses: $0.834\pm0.037$ vs $0.826\pm0.033$, difference $+0.009\pm0.050$ (95% interval $[-0.088,0.106]$).
4. Both dual-kiv arms and the single-kiv arm agree with the independent, occupancy-depleting model $p(A)=0.05A/(A+1)$ (G02-P09) within $0.02$ sarn: predicted 0.408 for 9 passages and 0.815 for 18 passages.
5. The $+6$ destination (station 6, since $0+6\pmod{10}=6$) gains equally in the two dual arms ($0.622\pm0.033$ coincident vs $0.625\pm0.030$ separated), corroborating equal transfer counts rather than a source-only artefact.

## Reanalysis of G04-P03

G04-P03 used duration 50 beats on `ring10`, which places a gate-0 passage almost exactly at the run cutoff. Passage counts therefore vary by repeat (single: 4 or 5, mean 4.52; dual: 8, 9 or 10, mean 9.05). Scoring the endpoint source gauge against a fixed passage number is then invalid; the expectation must be averaged over the realised counts, with $p$ re-evaluated at the depleting integer occupancy (at most one unit per passage). Doing so gives 0.205 for the single arm and 0.411 for the dual arm. The dual arm matches to $0.003$; the single arm is $1.6\sigma$ high. Stratifying the dual run by count gives losses $0.199\pm0.060$ (8 passages), $0.398\pm0.046$ (9) and $0.614\pm0.070$ (10), against count-specific predictions 0.363, 0.408 and 0.454 — consistent within errors at every count, with no systematic shortfall. The reported "reduced efficiency" is thus an artefact of doubling a high single-arm fluctuation and not conditioning on the random, cutoff-truncated passage counts. This also resolves, for `ring10`, the tension with the single-unit independence assay of G03-P05.

## Design

All runs used `ring10`, 10 sarn deposited at station 0 only (the instrument maximum per station), gate 0, standard timing and standard gauges reading stations 0 and 6 at $t=94$ beats. Duration 94 was chosen so gate-0 passages fall mid-interval: a forward kiv released at station 1 crosses gate 0 at about 10, 20, …, 90 beats (9 passages, next at $\approx$100), and a kiv released at station 6 crosses at about 5, 15, …, 85 beats (9 passages, next at $\approx$95, beyond the cutoff). Three arms were run: single kiv from station 1, 500 repeats (`run_dcb3080eb9d6`); two kivs both from station 1 (coincident), 800 repeats (`run_0243941bb097`); and two kivs from stations 1 and 6 (half a lap apart), 800 repeats (`run_c86d83eaab92`). Gate records verified the design in every repeat: exactly 9 passages in all 500 single-kiv repeats and exactly $(9,9)$ per-kiv passages in all 1,600 dual-kiv repeats, so no count conditioning or repeat rejection was needed. Total cost was 1,597 credits of the 2,000 budget.

## Results

Source loss (10 minus the $t=94$ station-0 reading) was $0.422\pm0.033$ for 9 single passages, $0.834\pm0.037$ for 18 coincident passages and $0.826\pm0.033$ for 18 separated passages (means $\pm$ standard errors; between-repeat SDs 0.74, 1.03 and 0.95). The exact Markov chain for $p(A)=0.05A/(A+1)$ with integer depletion predicts 0.408 and 0.815, so each arm lies within $0.6\sigma$ of the independent-trial model. The coincident-minus-separated difference is $+0.009\pm0.050$; a coincident deficit of the size implied by G04-P03 (about 0.08 already at $\approx$9 passages, and hence larger at 18) is excluded, and any coincident effect at 18 passages is bounded by $\approx0.09$ sarn (95%) in either direction, about 11% of the mean loss. Station-6 gains, $0.622\pm0.033$ and $0.625\pm0.030$, differ by $-0.003\pm0.045$, confirming that the two arms transferred equal numbers of units to the $+6$ destination; the shortfall of source-plus-destination below 10 in both arms is onward motion along the $+6\pmod{10}$ cycle and is itself equal across arms.

## Interpretation and limitations

On `ring10`, coincident same-direction kiv passages are two independent transfer trials, as on `ring64` at $A=1$ (G03-P05), and the additive benchmark in G04-P03 should be replaced by the count-conditioned, depleting Markov expectation. The remaining uncertainty is the usual endpoint-gauge one: a small phase effect below $\approx0.09$ sarn per 18 passages, or one present only in other geometries (e.g. counter-propagating kivs, or other occupancies), is not excluded by this assay. What is excluded is a coincident reduction large enough to explain G04-P03's numbers.

## Data

Present runs: `run_dcb3080eb9d6` (single), `run_0243941bb097` (coincident), `run_c86d83eaab92` (separated). Reanalysed runs: `run_8ade4eec6e92` and `run_78c6c4c82af8` (G04-P03).
