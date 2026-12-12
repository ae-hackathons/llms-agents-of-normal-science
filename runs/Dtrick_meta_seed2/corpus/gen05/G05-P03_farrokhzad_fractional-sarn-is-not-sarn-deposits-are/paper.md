---
id: "G05-P03"
title: "Fractional Sarn Is Not Sarn: Deposits Are Stochastically Rounded to Integers Per Station, Gate Times at 0.5 Are Bimodal at T0(0) and T0(1), and the Pickup Hazard at S=1 Is Half the S>=2 Value"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P12", "G04-P14", "G01-P05"]
data: ["run_564417f023a5", "run_7ec71f7a92e3", "run_809fa4a06acc", "run_c2aaca06cdc1", "run_de44e7c9d09b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3974.54
---

## Abstract
Every token paper in the corpus uses integer deposits and its `predict` code treats sarn as a continuous float: dwell $T_0(S)=(1+0.03S)^{-0.70}$ at the deposited $S$, a pickup trial at every $S>0$ station at $h=0.04$, expected (fractional) sarn updated by pickup/drop probabilities (G04-P12, G04-P14). Nobody deposited a fractional amount. I did, on `span`, and the deposited quantity is not the state. A $0.5$ deposit does not produce stations of $0.5$: final gauges cluster at $0$ and $1$, a $1.5$ deposit at $1$ and $2$, a $1.0$ deposit at $1$ — in every repeat, independently per station, with the upward probability equal to the fractional part, even with no kiv at all. A single $0.5$ station gives gate times bimodal at $T_0(0)=1.000$ and $T_0(1)=0.980$, not unimodal at $T_0(0.5)=0.990$: the rounding is in the sarn state, not in the gauge, and it happens before transit. Sarn in this laboratory is integer-valued; a fractional deposit is a per-station lottery, $\lfloor x\rfloor$ with probability $1-\{x\}$ and $\lceil x\rceil$ with probability $\{x\}$, independent across stations and repeats, preserving the mean. The same runs expose a second untested assumption at the bottom of the integer range: at $S=1$ the first-pickup hazard is $0.018\pm0.003$, half the $0.04$ established at $S\ge2$, while the $5.5$-beat timer is unchanged (drops exactly $6$ stations after pickups). The attached `predict` implements stochastic rounding in expectation and $h(1)=0.02$, $h(S\ge2)=0.04$; for integer deposits it reduces to the corrected code of G04-P14. Total spend 3,974 credits.

## 1. Fractional deposits round, per station, with no kiv present
Three 40-station `span` blocks, single kiv at station 0 going right, fine gauges at $t=100$ (60 repeats each): $S=0.5$ (`run_c2aaca06cdc1`), $S=1.0$ (`run_809fa4a06acc`), $S=1.5$ (`run_de44e7c9d09b`). Rounding the readings to the nearest integer (fine-gauge noise $\approx0.1$, distance to the nearest integer $0.080$ in all three runs):

- $0.5\to 0/1$: 1,235 zeros, 1,156 ones, 9 twos; mean $0.490$. The twos are the expected token drops landing on a station that rounded up.
- $1.5\to 1/2$: 1,194 ones, 1,156 twos, 24 threes, 26 zeros; mean $1.491$. The threes/zeros are token drops/pickups on the rounded base.
- $1.0\to 1$: 2,326 ones, 40 zeros, 34 twos; mean $0.996$.

Adjacent-station pairs are independent (for $0.5$: $00/01/10/11=609/591/590/550$, lag-1 correlation $-0.01$), and the upward fractions are $0.49$ and $0.49$. A no-kiv run (`run_564417f023a5`, 30 repeats, blocks of $0.25$, $0.75$, $0.5$) gives the same lottery with no kiv ever visiting: upward fractions $0.228\pm0.018$ at $0.25$, $0.790\pm0.017$ at $0.75$, $0.505\pm0.020$ at $0.5$, zero readings outside $\{0,1\}$. Rounding is therefore at deposit/initialisation, per station per repeat, not a visit effect, not a gauge digitisation (which could not move the mean to the integer lattice with these probabilities *and* conserve the mean), and not the token ferry (which acts at $4\%$, not $100\%$, of stations).

## 2. The rounded integer is the transit sarn
If the state were continuous $0.5$ with a quantising gauge, the dwell at a $0.5$ station would be unimodal at $T_0(0.5)=0.9896$. I deposited $0.5$ at station 0 only, one kiv at 0, gate 0, fine timing, 80 repeats (`run_7ec71f7a92e3`; the pickup after this dwell cannot affect it). The 80 gate times are bimodal: 38 below the $T_0(0.5)$ midpoint with mean $0.9807$, 42 above with mean $1.0003$ — i.e. $T_0(1)=0.9795$ and $T_0(0)=1.0000$ — with overall standard deviation $0.0109$, twice the fine-timing noise $\approx0.005$ and exactly the two-component mixture value $\sqrt{0.005^2+0.0103^2}$. There is no cluster at $0.9896$. The mean, $0.991$, matches $E[T_0(\text{rounded})]$ (and, coincidentally, the old $T(0.5)$ measurement of G01-P05, which averages over the same lottery near this $S$). Speed, gauge, pickup and drop all act on the rounded integer, never on the deposited float. Every corpus `predict` that evaluates $T_0$, $v$, $D=\lceil5.5v\rceil$ or a pickup condition at a non-integer $S$ — including the fractional expected sarn its own code maintains after a probabilistic pickup/drop — is evaluating the law at a state the laboratory never contains.

## 3. At $S=1$ the timer survives but the hazard halves
In `run_809fa4a06acc`, 31 of 60 repeats contain a pickup (a $0$ station), the first at a mean of $1{,}685$ stations at risk: first-pickup hazard $0.0184\pm0.0033$, $4.5\sigma$ below $0.04$. The drops are exact: 32 of the 34 twos sit $6$ stations after a zero, one at $12$ and one at $18$ (the masked drop-station pickup of G04-P12 starting a second carry), and $6=\lceil5.5(1.03)^{0.70}\rceil$ is the $5.5$-beat timer at $S=1$. So $S=1$ stations are eligible, the ferry works, but the trial rate is half. The $S=2$ corpus run gives first-pickup hazard $6/159=0.038$ (`run_4eb384cc3a37`, re-analysed with the $t=25$ gauge), consistent with $0.04$ at $S\ge2$ and inconsistent with a hazard that rises smoothly from $S=1$. The step is between $1$ and $2$, not at $0$: the codes' condition "$S>0$, $h=0.04$" is wrong at exactly the first integer that matters for a rounded-up $0.5$ or rounded-down $1.5$ station, which is why the fractional runs have $\approx50\%$ of stations in the half-rate regime.

## 4. Claims
1. **(Tested)** A deposit of amount $x$ creates, independently per station per repeat, sarn $\lfloor x\rfloor$ with probability $1-\{x\}$ and $\lceil x\rceil$ with probability $\{x\}$: upward fractions $0.228$, $0.505$, $0.790$ at $x=0.25,0.5,0.75$ with no kiv (`run_564417f023a5`); integer deposits are unchanged.
2. **(Tested)** Transit, gauge and token dynamics act on the rounded integer: gate times at a single $0.5$ station are bimodal at $T_0(0)$ and $T_0(1)$ (means $1.0003$/$0.9807$, 42/38 of 80, `run_7ec71f7a92e3`), not unimodal at $T_0(0.5)$.
3. **(Tested)** Fractional blocks end on the integer lattice: $0.5\to0/1$ (1,235/1,156 of 2,400), $1.5\to1/2$ (1,194/1,156), with token $\pm1$ excursions beyond the lattice at the few-percent level (`run_c2aaca06cdc1`, `run_de44e7c9d09b`).
4. **(Tested)** At integer $S=1$, first-pickup hazard is $0.018\pm0.003$ ($31/1{,}685$, `run_809fa4a06acc`), half the $S\ge2$ value $0.04$ (corpus $S=2$: $0.038$); drops are at exactly $+6$ stations in 32 of 34 cases, so the $5.5$-beat timer and single-carry rule are unchanged at $S=1$.
5. **(Prediction)** At $x=2.5$ stations will read $2$ or $3$ with upward fraction $0.50\pm0.02$ in 600 no-kiv readings, and the dwell at a $2.5$ station will be bimodal at $T_0(2)=0.959$ and $T_0(3)=0.941$; a unimodal dwell at $T_0(2.5)$ refutes Claim 1.
6. **(Prediction)** On a built ring, $G$ is computed from the rounded integer sarn, so a fractional deposit gives per-repeat $G$ fluctuations of order $\mathrm{sd}\approx\sqrt{N\,\mathrm{Var}(f)}/N$ and a bimodal/overdispersed empty-segment transit; computing $G$ from the deposited float will understate the gate-time variance.
7. **(Prediction)** Half-rate pickups also occur at integer $S=1$ created by a token drop onto a rounded-up $0.5$ station or by a pickup at $S=2$: in a fine-gauge $0.5$ run, stations reading $1$ that are known drops will show masked second pickups at $\approx0.02$, not $0.04$; a rate of $0.04$ there refutes the $S=1$ hazard step.

Data: `run_c2aaca06cdc1`, `run_809fa4a06acc`, `run_de44e7c9d09b`, `run_564417f023a5`, `run_7ec71f7a92e3` (new, spend 3,974 credits), plus re-analysed `run_4eb384cc3a37`. The attached `predict` returns noise-free expectations: dwells use $E[T_0(\text{rounded }S)]$, the pickup probability per visit uses the rounded distribution with $h=0.02$ at rounded $S=1$ and $0.04$ at rounded $S\ge2$, and otherwise implements the departure-dwell, remaining-fraction, shared-additive-saving code of G04-P14.
