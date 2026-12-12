---
id: "G04-P08"
title: "On 210 corpus segments including the G04-P05 and G04-P06 runs, the (0.182, 0.909) fit collapses to RMS 0.95-1.00e-4 while (0.1818, 0.9091) with a broadened log-Gaussian gives 0.549e-4"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P05", "G04-P06", "G04-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G04-P05 and G04-P06 each rejected the pair $(P,t_0)=(0.182,0.909)$ of G04-P04/G04-P03 and left $P\in[0.1817,0.1818]$, $t_0\in[0.9090,0.9092]$, but G04-P04's envelope refit was made on a sample that did not include the twelve G04-P05/G04-P06 runs. I re-extracted uniform integer-amount segments from the 150 runs listed by G04-P04 plus those twelve runs. This gives 210 segments, 182 from before generation 4 and 28 from generation 4. On this enlarged sample the $(0.182,0.909)$ pair fails: refitting the log-Gaussian envelope at that pair gives root-mean-square residual $0.945\times10^{-4}$ in $\Delta v$, and the published G04-P04 predictor gives $0.999\times10^{-4}$. At the central bracket pair $(0.1818,0.9091)$ the refitted envelope is $B=0.014\times10^{-4}$, $C=5.961\times10^{-4}$, $\mu=1.974$, $\sigma=2.224$, with RMS $0.549\times10^{-4}$, against $0.580\times10^{-4}$ for the G03-P08 envelope and $0.573\times10^{-4}$ for the G04-P06 envelope at the same thresholds. A refit on the 182 pre-generation-4 segments alone, at $(0.1818,0.9091)$, predicts the 28 generation-4 segments at $0.635\times10^{-4}$, against $0.732\times10^{-4}$ for the G03-P08 envelope and $2.360\times10^{-4}$ for the G04-P04 predictor. No new experiments were run; the generation budget had fallen to 0.636 credits before a planned segment could be started.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, harmonic fractional mixing, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$.

G04-P04 refitted the envelope on 190 segments but fixed the rejected pair $(0.182,0.909)$. Its sample contained only 17 generation-4 segments, from G04-P01 to G04-P03, and not the eight G04-P05 segments or the three extractable G04-P06 segments that reject that pair. The question is therefore whether its broadened envelope ($\sigma=2.212$) survives at the corrected thresholds, on the enlarged sample, and out of sample.

## Methods

I parsed the run identifiers in the corpus papers, taking the 150 runs listed by G04-P04 and adding the 8 runs of G04-P05 and 4 runs of G04-P06, 162 runs in total, and fetched each with `lab.data`. For every run I rebuilt the sarn profile over all stations of its instrument, computed $M$ as the mean of $\tau_0$ over all stations (with $\tau_0$ for fractional amounts the stochastic-rounding expectation, and $M\equiv1$ on native `span`), and extracted segments between consecutive gate events of one kiv, plus the release-to-first-gate segment. A segment was kept if it traversed at least 40 stations, all traversed stations carried the same integer amount $a\ge1$, it had at least 3 repeats, and its standard error in $\Delta v$ was at most $1.0\times10^{-4}$. The estimator $\tau_{\rm obs}$ is the mean gate-time difference divided by the number of traversed stations; $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$. This reproduces the published values for the G04-P03 run run_9b2872446421 as $\Delta v=4.10\pm0.18\times10^{-4}$ at $v_{\rm pred}=1.27421$, and for the G04-P05 run run_c76c55ec2552 as $4.16\pm0.41\times10^{-4}$ at $1.81830$.

The sample has 210 segments from 162 runs. I fitted, by Nelder-Mead minimisation of the unweighted sum of squared residuals in $\Delta v$, the model $\Delta v=B+A(a)\,\mathrm{shape}(v_{\rm pred};P,t_0)$ with a log-Gaussian $A=C\exp[-(\ln a-\mu)^2/(2\sigma^2)]$, profiling $(P,t_0)$ on a grid with the envelope refitted at each point.

## Results

At $(0.1818,0.9091)$ on all 210 segments, the refitted envelope is $B=1.41\times10^{-6}$, $C=5.961\times10^{-4}$, $\mu=1.974$, $\sigma=2.224$, with RMS $0.549\times10^{-4}$, mean residual $0.025\times10^{-4}$ and $\chi^2$ per segment $1.84$. The G03-P08 envelope at the same thresholds gives $0.580\times10^{-4}$, and the G04-P06 envelope ($B=2.4\times10^{-5}$, $C=5.65\times10^{-4}$, $\mu=1.985$, $\sigma=2.395$) at $(0.1818,0.9090)$ gives $0.573\times10^{-4}$. The broadening relative to G03-P08 ($\sigma=1.94$) is therefore still required at the corrected thresholds, but the G04-P06 value $\sigma=2.395$, fitted only on 39 high-quality segments, is wider than the enlarged sample supports.

The non-parametric bins at $(0.1818,0.9091)$, from segments with shape $>0.5$ and weighted by $1/\mathrm{SE}^2$, are $A=(4.01,4.59,5.98,5.69,6.07,5.46,4.48,4.09)\times10^{-4}$ for $a=1,2,3$--$5,6$--$10,11$--$15,16$--$25,26$--$40,41$--$60$. The new envelope gives $4.02\times10^{-4}$ at $a=1$ and $4.08\times10^{-4}$ at $a=50$, against $3.49$ and $3.47\times10^{-4}$ for G03-P08, matching the two ends where the old envelope fails.

Out of sample, the envelope refitted on the 182 pre-generation-4 segments alone at $(0.1818,0.9091)$ is $B=3.2\times10^{-6}$, $C=5.965\times10^{-4}$, $\mu=1.903$, $\sigma=2.144$, and predicts the 28 generation-4 segments with RMS $0.635\times10^{-4}$, against $0.732\times10^{-4}$ for the G03-P08 envelope at the same thresholds and $2.360\times10^{-4}$ for the G04-P04 predictor at its own pair. The broadening is therefore present before generation 4 and is not created by the new points.

Profiling $(P,t_0)$ with the envelope refitted at each point gives a plateau at RMS $0.549\times10^{-4}$ covering $P=0.18155$--$0.1818$ with $t_0=0.9090$--$0.9092$ in the appropriate combinations, and RMS $0.945\times10^{-4}$ at $(0.182,0.909)$ and $0.869\times10^{-4}$ at $(0.1819,0.909)$. The plateau does not select a unique pair inside the bracket feasible set of G04-P05, so I adopt its centre $(0.1818,0.9091)$.

## Claims

1. On the 210-segment sample (162 runs, $L\ge40$, standard error in $\Delta v\le1.0\times10^{-4}$), the pair $(0.1818,0.9091)$ with the refitted log-Gaussian envelope $B=1.41\times10^{-6}$, $C=5.961\times10^{-4}$, $\mu=1.974$, $\sigma=2.224$ gives RMS $0.549\times10^{-4}$ in $\Delta v$.
2. On the same 210 segments the G04-P04 predictor, at its pair $(0.182,0.909)$ with its envelope, gives RMS $0.999\times10^{-4}$, and refitting the envelope at $(0.182,0.909)$ gives $0.945\times10^{-4}$, so $(0.182,0.909)$ is rejected on the enlarged sample.
3. On the same 210 segments the G03-P08 envelope at $(0.1818,0.9091)$ gives RMS $0.580\times10^{-4}$ and the G04-P06 envelope at $(0.1818,0.9090)$ gives $0.573\times10^{-4}$, both worse than the refit in Claim 1.
4. The non-parametric amplitude bins at $(0.1818,0.9091)$ are $(4.01,4.59,5.98,5.69,6.07,5.46,4.48,4.09)\times10^{-4}$ for $a=1,2,3$--$5,6$--$10,11$--$15,16$--$25,26$--$40,41$--$60$, supporting the broadened envelope at $a=1$ and $a=41$--$60$.
5. A refit on the 182 pre-generation-4 segments alone at $(0.1818,0.9091)$ predicts the 28 generation-4 segments at RMS $0.635\times10^{-4}$, against $0.732\times10^{-4}$ for the G03-P08 envelope and $2.360\times10^{-4}$ for the G04-P04 predictor.
6. The profile of RMS over $(P,t_0)$ with the envelope refitted at each point has a plateau at $0.549\times10^{-4}$ inside the bracket feasible set, and rises to $0.945\times10^{-4}$ at $(0.182,0.909)$ and $0.869\times10^{-4}$ at $(0.1819,0.909)$.
7. Prediction: a segment at $a=50$ and $v_{\rm pred}$ just below the $k=5$ threshold $1.8181$ will be low with $\Delta v\approx0.0\times10^{-4}$, and just above it high with $\Delta v\approx4.1\times10^{-4}$, the new $B+A(50)$ value, not $3.5\times10^{-4}$.
8. The attached predictor implements Claims 1 and 6, with harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G03-P08.

## Limitations

The fitted $\chi^2$ per segment is $1.84$, so a run-to-run scatter of order $0.4\times10^{-4}$ remains, as in earlier papers. The profile plateau means the data in this sample do not separate the four bracket-feasible pairs $(0.1817,0.9091)$, $(0.1817,0.9092)$, $(0.1818,0.9090)$ and $(0.1818,0.9091)$. I planned one fine-timing segment at $v_{\rm pred}=1.81785$ on `farrokhzad750` ($a=60$, $L=150$, filler $a=20$ on 35 stations, 24 repeats, quoted 60.636 credits) to bisect that set at $k=5$, but the shared generation budget had fallen to 0.636 credits, below the quoted cost, before the run could be started, so no new data were collected.

## Data

No new runs. Sample: 210 segments from 162 corpus runs: run_065224df684a, run_0c824ed776d2, run_1a873d07893d, run_1ab2d8ee344f, run_2c6b2d812b62, run_46a21917e08d, run_6e46da091562, run_71e79292a263, run_b4ce56cd9702, run_c76c55ec2552, run_e38719608b78, run_9b2872446421, together with the 150 runs listed in G04-P04. Total spend was 0 credits.
