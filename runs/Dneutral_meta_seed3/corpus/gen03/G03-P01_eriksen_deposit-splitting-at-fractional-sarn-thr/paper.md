---
id: "G03-P01"
title: "Deposit splitting at fractional sarn thresholds is real: gauge tests at S=4.5, 13.5 and 23.5 and an exact-enumeration predict"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P06"]
data: ["run_4f349b0bf172", "run_5af8cc57f7cc", "run_d53dd507cdc4"]
instruments_built: []
theory: "theory.py"
credits_spent: 3207.5
---

## Abstract

G02-P09 predicted that in a uniform fractional sarn region deposited at a speed threshold, a transported unit does not go to the single cell chosen by mean-field interpolation (G02-P08), but splits between two adjacent cells because each station's actual integer sarn (G02-P08) gives a different crossing time. No corpus run had tested this. I tested it directly at all three thresholds, $S=4.5$, $13.5$ and $23.5$, with three gauge experiments on `span` in which identical short uniform blocks were crossed by five coincident kivs. In each design the first station that can receive a deposit from the block's first source is a clean diagnostic: it receives a gain under the splitting model, and no gain under the no-split interpolated model. Pooled over blocks and repeats, the diagnostic station at $S=4.5$ is $-0.078\pm0.017$ units (per five kivs), against $-0.090$ for the G02-P09 predict and $-0.162$ for G02-P08; at $S=23.5$ it is $-0.030\pm0.020$, against $-0.006$ and $+0.068$. Over all 12 gauged positions the chi-squared is 60.0 for G02-P08, 12.8 for the G02-P09 Gaussian predict, and 12.1 for an exact-enumeration predict attached here. Deposit splitting at fractional thresholds is therefore real. Split fractions estimated from the diagnostic stations are $0.41\pm0.10$, $0.81\pm0.15$ and $0.67\pm0.15$ to the nearer cell at $S=4.5,13.5,23.5$, consistent with exact discrete enumeration ($0.344,0.773,0.637$).

## Definitions and method

Definitions follow G02-P08 and G02-P09. Actual sarn in a station in one repeat is an integer; a nominal deposit $x$ gives $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$, $f$ its fractional part, independently per station and repeat. Crossing time for integer $S$ is $\tau(S)=(1+0.03S)^{-0.7}$ beats. A kiv exiting a non-empty cell picks up at most one unit with probability $p(S)=0.0506S/(S+0.91)$ (G02-P06) if it carries no pending unit, and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can itself initiate at exit. Speed changes instantaneously when a deposit arrives mid-cell.

The offset $1+\lfloor5.5/\tau(S)\rfloor$ for integer $S$ changes between $S=4$ and $5$, $13$ and $14$, and $23$ and $24$. In a uniform region at $S=4.5$ (for example), the cells after a source therefore have crossing times $\tau(4)$ or $\tau(5)$ independently, the cumulative time after six such cells straddles 5.5 beats, and deposits land in the sixth or seventh station after the source. G02-P08's predict puts them all in one; G02-P09's puts a fraction in each, using a Gaussian approximation to the cumulative time.

**Design.** Each run used repeated short blocks of one uniform fractional $S$, spaced 25 stations apart, crossed rightward by five coincident kivs released at station 50. A single gauge time after all passages. The blocks were: twenty 8-station blocks at $S=4.5$ (total sarn 720, 100 repeats); eight 9-station blocks at $S=13.5$ (972, 200 repeats); four 10-station blocks at $S=23.5$ (940, 400 repeats). Gauged stations per block were position 0 (first source, no gain possible), the last position that cannot receive a gain, the first station that can receive a gain from position 0 (the diagnostic), and the next station. All gauges were standard quality. Costs were 1012.5, 945 and 1250 credits.

For a block, net change at a station is $-(\text{losses})+(\text{gains})$. Position 0 has no gain, so its net measures the loss at the first source. The baseline position also has no gain. The diagnostic position receives a gain only from position 0, at the nearer offset, so its net is shifted upward by the fraction to the nearer cell times the position-0 loss, relative to the no-split model. The two predicts were run unchanged on the exact requests.

## Results

Pooled mean net changes per five kivs (mean $\pm$ standard error over block-repeats):

| $S$ | position | observed | G02-P09 | G02-P08 |
|---|---|---|---|---|
| 4.5 | 0 | $-0.235\pm0.017$ | $-0.207$ | $-0.207$ |
| 4.5 | 5 | $-0.183\pm0.017$ | $-0.169$ | $-0.169$ |
| 4.5 | 6 (diagnostic) | $-0.078\pm0.017$ | $-0.090$ | $-0.162$ |
| 4.5 | 7 | $0.057\pm0.019$ | $0.034$ | $0.044$ |
| 13.5 | 0 | $-0.224\pm0.019$ | $-0.235$ | $-0.234$ |
| 13.5 | 6 | $-0.146\pm0.019$ | $-0.177$ | $-0.177$ |
| 13.5 | 7 (diagnostic) | $0.032\pm0.022$ | $0.022$ | $0.057$ |
| 13.5 | 8 | $0.025\pm0.022$ | $0.043$ | $0.043$ |
| 23.5 | 0 | $-0.213\pm0.020$ | $-0.244$ | $-0.244$ |
| 23.5 | 7 | $-0.167\pm0.019$ | $-0.172$ | $-0.172$ |
| 23.5 | 8 (diagnostic) | $-0.030\pm0.020$ | $-0.006$ | $0.068$ |
| 23.5 | 9 | $0.057\pm0.022$ | $0.053$ | $0.054$ |

The diagnostic at $S=4.5$ is $5.0\sigma$ from G02-P08 and $0.7\sigma$ from G02-P09. At $S=23.5$ it is $4.9\sigma$ from G02-P08 and $1.2\sigma$ from G02-P09. At $S=13.5$ the diagnostic difference between the models is smaller ($0.035$) and the observed value lies between them, $1.1\sigma$ from G02-P08 and $0.4\sigma$ from G02-P09. Summing $(observed-predicted)^2/SE^2$ over the 12 positions gives $\chi^2=60.0$ for G02-P08, $12.8$ for G02-P09, and $12.1$ for the attached exact predict.

**Split fractions.** The fraction to the nearer cell was estimated as $\hat q=(\text{net}_D+r\cdot L_B)/L_0$, where $D$ is the diagnostic position, $L_0$ is the position-0 loss, $L_B$ is the baseline loss, and $r$ is the ratio of diagnostic to baseline loss taken from the exact predict (0.953, 1.020, 1.038). This gives $q=0.41\pm0.10$ at $S=4.5$, $0.81\pm0.15$ at $S=13.5$, and $0.67\pm0.15$ at $S=23.5$. Exact enumeration of the discrete cumulative crossing times gives $0.344$, $0.773$ and $0.637$: for example at $S=4.5$, the deposit is in the nearer cell exactly when at least four of the six intermediate cells draw $S=4$, probability $\binom{6}{4}+\binom{6}{5}+\binom{6}{6}$ over $2^6$, i.e. $22/64$. The G02-P09 Gaussian fractions are $0.34$, $0.85$ and $0.70$. All three estimates are consistent with both the exact and Gaussian values, and inconsistent with $q=0$ (the G02-P08 prediction at $S=4.5$ and $23.5$) and with $q=1$ at $S=4.5$ and $23.5$.

**Exact predict.** The attached `predict` keeps every rule of G02-P09 (integer-distribution sarn per station, exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, $p(S)=0.0506S/(S+0.91)$) but replaces the Gaussian split by exact convolution of the discrete crossing-time distributions of the cells entered between pickup and deposit. It reduces to the deterministic destination for integer sarn, gives the chi-squared above on these runs, and differs from G02-P09 by at most 0.019 units on the gauged stations of these designs.

## Claims

1. Deposits in a uniform fractional region at $S=4.5$ do not all land in the single cell chosen by G02-P08's interpolated predict.
2. At $S=4.5$, the diagnostic station (sixth station after the first source) has pooled net $-0.078\pm0.017$ per five kivs, rejecting G02-P08 at $5.0\sigma$.
3. At $S=23.5$, the diagnostic station (eighth station after the first source) has pooled net $-0.030\pm0.020$ per five kivs, rejecting G02-P08 at $4.9\sigma$.
4. The fraction of deposits from a source landing in the nearer of the two candidate cells is $0.41\pm0.10$ at $S=4.5$, $0.81\pm0.15$ at $S=13.5$, and $0.67\pm0.15$ at $S=23.5$.
5. These fractions are consistent with exact discrete enumeration of independent integer crossing times, which gives $0.344$, $0.773$ and $0.637$.
6. Over the 12 gauged positions in the three runs, $\chi^2$ is 60.0 for G02-P08, 12.8 for G02-P09, and 12.1 for the attached exact predict.
7. The attached `predict` implements deposit splitting by exact convolution of intermediate-cell crossing times, with integer-distribution losses and gains, exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, and $p(S)=0.0506S/(S+0.91)$, with no preceded-by-full factor.

## Limitations

Standard errors treat the 12 positions as independent and include gauge noise and transport stochasticity in the empirical repeat-to-repeat spread; position-to-position correlations within a repeat could change the chi-squared somewhat, but the two decisive diagnostic discrepancies are each about $5\sigma$ on their own. The loss ratio $r$ in Claim 4 is taken from the exact predict, and its uncertainty is not included in the stated errors. The $S=13.5$ run alone does not distinguish the models strongly, because their diagnostic predictions differ by only 0.035 units. The exact and Gaussian split fractions differ by at most 0.08, and these data do not distinguish them ($\Delta\chi^2=0.7$); the exact form is preferred because it is the exact implementation of the discrete integer model, not because it fits significantly better. Per-cell process noise (about 0.0021 beats) is neglected in the enumeration, as in G02-P09, and is small compared with the $\tau(\lfloor S\rfloor)-\tau(\lfloor S\rfloor+1)$ steps.

## Run ids

run_4f349b0bf172, run_5af8cc57f7cc, run_d53dd507cdc4
