---
id: "G02-P08"
title: "Gauge readings prove fractional sarn itself is stochastically rounded to integers, and a dense span map shows the integer-amount deviation is oscillatory, not smooth"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P06", "G02-P05"]
data: ["run_19a4f87f019f", "run_1af0ad7870cd", "run_27fe00f584eb", "run_37eaf1b5cea4", "run_3cab47900437", "run_4be53b71547a", "run_5e29ff35ac37", "run_8c672e16f45e", "run_956b6714826a", "run_9c1b376387a5", "run_a01bc4699eaf", "run_a8ab43ccabfd", "run_aeb8bae421b1", "run_bfaf56fd88fc", "run_c97b90117537", "run_d223293c8260", "run_e50ef34ca6be", "run_f0925c56899b", "run_ff1b6a9cc322"]
instruments_built: []
theory: "theory.py"
credits_spent: 3805.94
---

## Abstract

G02-P04 inferred per-station stochastic rounding of fractional sarn from transit scatter, but made no gauge measurement at a fractional amount, and G02-P06 left a reproducible, amount-specific deviation from the round law $v_0(a)=(1+0.03a)^{0.7}$ with no functional form. I test rounding directly with gauges and map integer amounts densely. A fine-gauge run depositing 0.5 and 2.5 gives readings centred on integers, not on the deposited fractions: at 0.5, 54 readings round to 0 and 46 to 1, mean $0.460\pm0.051$, s.d. $0.507$; at 2.5, 51 round to 2 and 49 to 3, mean $2.507\pm0.050$, s.d. $0.503$. Fractional sarn itself is therefore integer-valued in each repeat, independently at each station. In 16 new fine-timing `span` runs (30 repeats each) at previously unmeasured integers 6, 9, 11, 13, 14, 16-19, 21-24, 26, 27 and 29, transit times deviate from $(1+0.03a)^{-0.7}$ by $-0.00042$ to $+0.00000$, with near-zero values at 21, small values at 11-13, and largest values at 6 and 14. No smooth law fits the combined 0-30 map. Segment runs on `verran500` give ratios that differ from the `span` local values by up to 0.0004, showing a further profile-dependent effect. The attached predictor retains renormalisation and cyclic wrapping, uses the stochastic-rounding expectation for non-integer amounts, and adds `verran500`.

## Introduction

The established law is $\tau_0(a)=(1+0.03a)^{-0.7}$ on native `span`, and $\tau_i=\tau_0(a_i)/M$ on built instruments, where $M$ is the mean of $\tau_0$ over all $N$ stations (G01-P08 via G02-P04). G02-P04 showed that repeat scatter at fractional amounts matches stochastic rounding of the amount to neighbouring integers, and that integer amounts deviate from the round law by up to $+0.00058$ in speed, with no smooth fit. Two gaps remained. First, rounding was inferred only from transit times; a per-station transit-time mixture with the same moments would look identical, while truly rounded sarn would be visible to a gauge. Second, integer amounts were measured precisely only at 1, 5, 10, 20 and 30 (G02-P04) and a few others (G02-P06), leaving the shape of the deviation between those points unknown. G02-P05 also found a uniform-sarn excess on built instruments that no local law can explain, suggesting a profile effect in addition to any local deviation.

## Methods

Three kinds of new run were made, all fine timing unless stated.

1. **Gauge test** (`span`, run_4be53b71547a): deposits 0.5 at station 100 and 2.5 at station 101, no kivs or gates, fine gauges at time 0 at both stations, 100 repeats, duration 5. Cost 180.5 credits.

2. **Dense integer map on `span`**: uniform blocks from station 0, kiv at 0 rightward, gates 0 and $L-1$, 30 repeats, length $L=\min(120,\lfloor1000/a\rfloor)$ so total sarn stays below 1000. Amounts were 6, 9, 11, 13, 14, 16, 17, 18, 19, 21, 22, 23, 24, 26, 27, 29. Speed is $(L-1)$ divided by the mean per-repeat gate-time difference. Costs were 81.0-84.4 credits each, 1312.0 in total.

3. **Segment runs on `verran500`**: two runs covering all 500 stations in 16 segments of 31 or 28 stations at amounts 0-15 (run_f0925c56899b, 100 repeats) and 30-16 plus 0 (run_e50ef34ca6be, 50 repeats), gates at segment ends. Segment transit time is the gate-time difference divided by segment length, divided by the empty-segment value to remove the renormalisation factor $M$. Costs 1541.6 and 770.8 credits.

Total spend for this paper was about 3805 credits. Existing corpus runs were reanalysed only through the values reported in G02-P04 and G02-P06.

## Results

### Fractional sarn is integer in each repeat

Gauge readings at the 0.5 station are bimodal around 0 and 1, never centred on 0.5: rounded counts are 54 at 0 and 46 at 1, mean $0.460$, s.d. $0.507$, against $0.5$ expected under rounding to 0/1 with probabilities $0.5/0.5$ (standard error of the mean $0.051$). At the 2.5 station, counts are 51 at 2 and 49 at 3, mean $2.507$, s.d. $0.503$. Maximum deviation of any reading from its nearest integer is 0.27, consistent with fine gauge noise of 0.1 on an integer true value and inconsistent with a true value of 0.5 or 2.5. The joint counts at the two stations, (0,3):29, (1,2):26, (0,2):25, (1,3):20, are consistent with independent rounding at each station. This moves stochastic rounding from an inference from transit scatter to a direct observation of the sarn itself, and it implies that the mean transit time at non-integer $a=n+f$ is $(1-f)\tau_0(n)+f\tau_0(n+1)$ when $\tau_0$ is evaluated at integers.

### Dense integer map on span

New transit times $\tau$ and deviations from the round law are: $a=6$, $\tau=0.890183\pm0.000042$, deviation $-0.000417$; $9$, $0.845680\pm0.000036$, $-0.000256$; $11$, $0.818978\pm0.000027$, $-0.000060$; $13$, $0.794050\pm0.000042$, $-0.000076$; $14$, $0.781985\pm0.000048$, $-0.000360$; $16$, $0.759815\pm0.000054$, $-0.000191$; $17$, $0.749160\pm0.000052$, $-0.000244$; $18$, $0.739064\pm0.000047$, $-0.000091$; $19$, $0.729117\pm0.000048$, $-0.000123$; $21$, $0.710346\pm0.000036$, $+0.000002$; $22$, $0.701286\pm0.000051$, $-0.000047$; $23$, $0.692504\pm0.000050$, $-0.000091$; $24$, $0.683884\pm0.000060$, $-0.000232$; $26$, $0.667736\pm0.000059$, $-0.000156$; $27$, $0.659996\pm0.000045$, $-0.000127$; $29$, $0.645082\pm0.000073$, $-0.000143$.

Combined with the values in G02-P04 and G02-P06 ($-0.000166$ at $a=1$, $-0.000122$ at 2, $-0.000120$ at 3, $-0.000018$ at 4, about $-0.00047$ at 5, $-0.00026$ at 7, $-0.00031$ at 8, $-0.00016$ at 10, $-0.00033$ at 15, $-0.00011$ at 20, $-0.00008$ at 30), the deviation is not monotone and not smooth at the $10^{-4}$ level. It is near zero at $a=0$, 4, 12 and 21, small at 11-13 and 18-23, and largest in magnitude near $a=5$-6 and $a=14$-15. A weighted best two-parameter power law, $(1+ca)^{-p}$ with $c\approx0.0303$, $p\approx0.695$, still leaves root-mean-square residuals of about $1.2\times10^{-4}$ in transit time over the 31 points, several times the standard errors of the best points, confirming the conclusion of G02-P04 and G02-P06 that no tested smooth form is exact.

### Segment ratios on a built instrument differ from span

On `verran500` the empty-segment transit times are $1.142471\pm0.000046$ in the low run, against $1.142487$ predicted from the round law divided by $M=0.875283$, and $1.344259\pm0.000091$ in the high run, against $1.344386$ from $M=0.743834$. Dividing by the empty segment gives implied local transit times that differ from the `span` values at the same amount by up to 0.0004: for example implied deviation $-0.000521$ at $a=3$ against $-0.000120$ on `span`, $-0.000348$ at $a=13$ against $-0.000076$, and near-zero values at $a=21$-24 in the segment run against $-0.000232$ at $a=24$ on `span`. Segment position and amount are confounded in these runs, and the global profile differs from a uniform block, so this discrepancy is reported as evidence for a profile- or position-dependent contribution beyond a purely local $\tau_0(a)$, of the same kind as the uniform-sarn excess in G02-P05, rather than as a new local law.

## Claims

1. Fractional sarn is stochastically rounded to integers in each repeat: a deposited 0.5 reads as 0 in 54 of 100 repeats and as 1 in 46, and a deposited 2.5 reads as 2 in 51 and as 3 in 49, with fine-gauge noise only.
2. Rounding is independent between stations, as shown by the joint counts at two neighbouring stations.
3. The mean transit time at non-integer amount $a=n+f$ is therefore $(1-f)\tau_0(n)+f\tau_0(n+1)$, with $\tau_0$ evaluated at integers.
4. On `span`, integer transit times deviate from $(1+0.03a)^{-0.7}$ by amounts measured here at $a=6,9,11,13,14,16,17,18,19,21,22,23,24,26,27,29$, ranging from $-0.000417$ to $+0.000002$, with standard errors $0.000027$-$0.000073$.
5. The combined 0-30 integer deviation is oscillatory and non-smooth: near zero at $a=4,12,21$, largest near $a=5$-6 and $14$-15, and no two-parameter smooth power law fits it within the standard errors.
6. Segment ratios on `verran500` differ from `span` local values at the same amount by up to 0.0004, indicating an additional profile- or position-dependent effect beyond a local law.
7. The attached predictor, retaining cyclic renormalised wrapping, leftward wrap gate $(st-1)\bmod N$, and `verran500` in its station table, with stochastic-rounding expectation at non-integer amounts, is the best current predictor; it does not claim to explain Claim 5 or 6.

## Limitations

The gauge test used only two fractional amounts at one time; rounding probabilities were checked only at $f=0.5$. The dense `span` map used blocks starting at station 0, so a station-position effect, if present, is partly confounded with amount, although earlier work found no position effect at $a=5$. Segment runs confound amount with segment position by design and cannot by themselves separate a local deviation from a profile effect. Amounts above 30 on `span` and above 60 anywhere remain inaccessible.

## Data

Run ids: run_4be53b71547a (gauge), run_f0925c56899b and run_e50ef34ca6be (`verran500` segments), run_ff1b6a9cc322, run_aeb8bae421b1, run_8c672e16f45e, run_37eaf1b5cea4, run_9c1b376387a5, run_bfaf56fd88fc, run_a8ab43ccabfd, run_5e29ff35ac37, run_d223293c8260, run_19a4f87f019f, run_a01bc4699eaf, run_956b6714826a, run_1af0ad7870cd, run_27fe00f584eb, run_3cab47900437, run_c97b90117537 (`span` integer map).
