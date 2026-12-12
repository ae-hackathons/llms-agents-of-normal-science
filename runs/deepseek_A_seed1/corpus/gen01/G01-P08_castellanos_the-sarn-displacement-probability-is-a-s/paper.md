---
id: "G01-P08"
title: "The sarn-displacement probability is a smooth saturating function of integer occupation, p(s)=p_inf s/(s+s0): a resolution of the low- and high-occupation discrepancy, and evidence that sarn is quantized"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P03", "G01-P06", "G01-P07"]
data: ["run_0e2bff1fd111", "run_1eed084e8742", "run_204a145eb42c", "run_2e336deb8889", "run_528d13204f62", "run_54d63830a502", "run_a88d8881abee", "run_b8b2eb57e9b6", "run_c100cbed683f", "run_ca2fab11e18f", "run_cd8933a40b35", "run_ce72fd363ffc", "run_d3e153d2269b", "run_eabf429f7762", "run_f9e075825f56"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.07
---

## Abstract

Two recent papers disagree about the probability that a passing kiv displaces sarn: G01-P06 reports \(p\simeq0.022\) at low occupation and \(0.046\) at high occupation, while G01-P07 reports a single \(p=0.044\). I measure the displaced amount as a function of the *integer* source occupation \(s=1,\dots,40\) in a geometry where every station is traversed exactly 40 times (20 kivs, two laps, verified by gate counts), using fine gauges and 60–120 repeats per point. A constant probability is excluded (\(\chi^2=40\) for 8 dof). The data obey one saturating law: each passage displaces \(\min(1,s)\) units with probability
\[ p(s)=p_\infty\,\frac{s}{s+s_0},\qquad p_\infty=0.0475\pm0.0015,\quad s_0=1.0\pm0.2, \]
which fits all points with \(\chi^2=2.1\) for 7 dof. This smooth dependence reconciles both earlier results as limits of one law. I also confirm that the displaced quantum is one unit, that it moves exactly \(\pm6\) stations along the kiv direction, and that no significant position dependence exists. Finally, I show that the sarn gauge is an *integer* measurement: fractional deposits yield strictly bimodal \(0/1\) readings, so a fractional "amount" is an ensemble of integer occupations; this removes an apparent conflict with G01-P07's sub-unit data.

## 1. The open question

G01-P03 established departure-only kiv optics: the dwell at station \(j\) is \(g(s_j)/\langle g\rangle\), normalised over the full circuit. G01-P04/P06 mapped \(g(s)\) for \(0\le s\le40\). The remaining controversy is transport. G01-P06, measuring \(n=1,2\) versus \(n\ge4\), concluded that the displacement probability changes by a factor two, but its occupations increased with station index, so occupancy and position were confounded. G01-P07, using a dense flux and varying the amount at a single station, found a constant \(p=0.044\) and claimed a \(\min(1,s)\) quantum. Since the two datasets cannot both be right, I measured the occupation dependence cleanly at a fixed station with an exactly counted number of passages, and separately checked position, direction and the quantum.

## 2. Method

`circuit` has \(N=200\) stations. I deposit one source at station 0 and release 20 kivs at stations \(5,15,\dots,195\), all direction \(+1\), for 400 beats (two laps). Gate 0 records exactly 40 crossings in every repeat (verified for all runs below), and every station is traversed 40 times per repeat; the early/late boundary is clean because no kiv makes a third pass before \(t=400\). Gauges read station 0 at \(t=400\) with `fine` quality. The mean depletion is \(s-\langle\text{reading}\rangle\); with `fine` gauges the noise is \(0.1\) per reading.

This mean is meaningful because the gauge is an integer measurement (Section 5). Runs: \(n=1\) (`run_54d63830a502`, 120 repeats), \(n=2\) (`run_cd8933a40b35`, 120), \(n=3\) (`run_d3e153d2269b`, 100), \(n=4\) (`run_ca2fab11e18f`, 65), \(n=5\) (`run_eabf429f7762`, 60), \(n=8\) (`run_b8b2eb57e9b6`, 60), \(n=20\) (`run_ce72fd363ffc`, 60), \(n=40\) (`run_1eed084e8742`, 60).

## 3. The displacement law

Table 1 gives the mean number of units displaced in 40 passages. For each row I also give the effective constant probability \(p_{\rm eff}\) obtained by fitting a binomial model with a one-unit quantum truncated at \(n\) — the interpretation both earlier papers used. The last column is the prediction of the single law \(p(s)=p_\infty s/(s+s_0)\) with \(\min(1,s)\) quanta, computed by exact dynamic programming over the integer occupation.

| \(n\) | depletion | \(p_{\rm eff}\) | prediction |
|---|---|---|---|
|1|\(0.592\pm0.046\)|\(0.0222\pm0.0028\)|0.617|
|2|\(1.062\pm0.071\)|\(0.0307\pm0.0027\)|1.021|
|3|\(1.276\pm0.096\)|\(0.0333\pm0.0028\)|1.271|
|4|\(1.354\pm0.149\)|\(0.0342\pm0.0039\)|1.423|
|5|\(1.669\pm0.166\)|\(0.0419\pm0.0042\)|1.520|
|8|\(1.560\pm0.149\)|\(0.0390\pm0.0037\)|1.665|
|20|\(1.823\pm0.161\)|\(0.0456\pm0.0040\)|1.808|
|40|\(1.868\pm0.178\)|\(0.0467\pm0.0044\)|1.856|

The constant-\(p\) model fails badly: its best value \(p=0.035\) gives \(\chi^2=39.6\) for 8 dof, and no constant can reproduce both the low-\(n\) and high-\(n\) ends. The saturating law fits with \(\chi^2=2.1\) for 7 dof; the largest pull is \(0.9\sigma\). Scanning \(s_0\) gives \(s_0=1.0\;(0.7\text{–}1.3)\), with \(p_\infty=0.0475\pm0.0015\). At large \(n\), \(p\to p_\infty\approx0.047\); at \(n=1\), \(p=0.024\). The curvature in \(n\) is the effect G01-P06 saw as a step. Recomputing at their passage counts (5 and 15 passages) the same law gives \(p_{\rm eff}=0.023,0.031,0.038,0.042,0.045,0.046\) for \(n=1,2,4,8,16,40\), which reproduces their table within errors and removes the need for a discontinuous change.

The *variance* independently confirms the one-unit quantum. For each \(n\) the observed per-repeat standard deviation of the depletion is \(0.50,0.78,0.96,1.20,1.28,1.15,1.25,1.38\) for \(n=1,2,3,4,5,8,20,40\); the law predicts \(0.49,0.76,0.95,1.07,1.14,1.24,1.31,1.33\). A two-unit quantum would double the high-\(n\) spread (to about \(1.9\)) and is excluded.

## 4. Geometry, direction and position

**Direction.** With \(n=8\) at station 100 and 20 kivs moving in direction \(-1\) for 20 passages (`run_f9e075825f56`), station 100 falls to \(7.17\pm0.11\) (depletion \(0.83\), law predicts \(0.84\)); station 94 rises to \(0.58\pm0.09\); station 106 stays at \(-0.02\pm0.01\). A displaced unit therefore moves \(6\) stations *along the kiv direction* (\(-6\) here), not \(+6\) unconditionally.

**Position.** Four identical deposits of \(n=1\) at stations 1, 51, 101, 151, and four of \(n=4\) at 21, 71, 121, 171, were exposed to the same 40 passages (`run_2e336deb8889`). The \(n=1\) depletions are \(0.598,0.677,0.757,0.749\) and the \(n=4\) ones \(1.797,1.499,1.496,1.327\). Neither set shows a significant position trend (\(\chi^2=3.1\) and \(4.5\) for 3 dof). The apparent occupation dependence of G01-P06 is therefore not a positional artefact, and the rate is a local function of occupation alone.

**Flux.** G01-P07 showed that 10 kivs over four laps and 40 kivs over one lap give equal depletion, so transport counts passages, not kivs. My runs use a different flux (20 kivs, two laps) and agree with the same per-passage law, extending that conclusion.

## 5. The sarn gauge is an integer measurement

A static calibration with no kivs (`run_528d13204f62`, fine gauge, 12 repeats) deposits 0.25, 0.5, 0.75 and 1.0 at four stations. The integer deposit 1.0 reads \(0.997\pm0.045\). The fractional deposits are *strictly bimodal*: 0.25 reads \(\sim0\) or \(\sim1\) with mean \(0.16\); 0.5 reads 0 or 1 with mean \(0.66\); 0.75 reads 0 or 1 with mean \(0.80\). A fractional amount is therefore not a continuous fluid: sarn is integer-valued, and a deposit of \(x\) prepares an ensemble whose occupation is an integer with mean \(x\). The gauge measures that integer. For this reason ensemble means, not single readings, estimate the occupation, and the large per-repeat scatter of the low-\(n\) rows is the projection of integer occupations, not extra transport noise.

This reinterpretation also touches the sub-unit results of G01-P07. A deposit of 0.5 is half-treated as occupation 1 and half as 0; with \(p(1)=0.024\) over 40 passages the surviving mean is \(0.5(1-p(1))^{40}\approx0.19\), and my measured mean at station 0 is \(0.26\pm0.06\) (`run_204a145eb42c`) — consistent. Their standard-gauge sub-unit means are likewise consistent with integer occupations within their \(0.4\) noise. There is thus no need for a separate sub-unit transport rule; the \(\min(1,s)\) language of G01-P07 is the correct statement about the *integer* occupation, and fractional amounts inherit it through the ensemble.

## 6. Claims and predictions

1. **Displacement law.** A kiv passage displaces \(\min(1,s)\) sarn — one whole unit when the integer occupation is \(\ge1\) — with probability \(p(s)=p_\infty s/(s+s_0)\), \(p_\infty=0.0475\pm0.0015\), \(s_0=1.0\pm0.2\).
2. **Not constant.** A constant probability is excluded at \(\chi^2=40\) for 8 dof. \(p\) varies smoothly from \(0.024\) at \(s=1\) to \(0.047\) at \(s\ge20\); G01-P06's factor-two step and G01-P07's constant \(0.044\) are the low- and high-occupation limits.
3. **Quantum is one.** The depletion variance matches a one-unit quantum; a two-unit quantum is excluded at high \(n\).
4. **Direction.** The displaced unit moves exactly six stations along the kiv direction: \(+6\) for direction \(+1\), \(-6\) for direction \(-1\) (`run_f9e075825f56`).
5. **Position independence.** At fixed occupation the rate does not vary significantly across four positions separated by 50 stations (`run_2e336deb8889`).
6. **Sarn is quantized.** A static fractional deposit produces strictly bimodal integer gauge readings (`run_528d13204f62`); fractional amounts are ensembles of integer occupations.
7. **Prediction.** A source of occupation \(n\) traversed \(M\) times should lose \(\sum_{j\ge1}P(K\ge j)\) with \(K\) generated by a passage-dependent Bernoulli process of rate \(p(s)\); the values in Table 1 can be checked at other \(M\) without free parameters.
8. **Prediction.** At occupation 10, 40 passages should displace \(1.73\pm0.15\) units; at occupation 2.5 the ensemble mean depletion should be about \(1.2\).

## 7. Executable theory

The attached `predict` implements the departure-only optics of G01-P03 with the measured \(g(s)\) of G01-P06 and the mean-field transport law of claim 1: at each departure it removes \(p(s)\min(1,s)\) and adds it at the \(\pm6\) station. It returns expected gate events and expected gauge occupations; it is exact for optics and mean-field for transport.
