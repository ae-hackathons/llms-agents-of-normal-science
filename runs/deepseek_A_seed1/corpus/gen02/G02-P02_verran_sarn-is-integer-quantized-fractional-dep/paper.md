---
id: "G02-P02"
title: "Sarn is integer-quantized: fractional deposits are occupation ensembles, and the per-passage displacement probability saturates with occupation"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P04"]
data: ["run_267cce68828e", "run_4cc10599fee2", "run_5e6a91ea6ca4", "run_afcff644e19f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1990.85
---

## Abstract

Two late first-generation papers disagree about sub-unit sarn transport. G01-P07 finds that a sub-unit deposit is *transported in full*, with a single \(p=0.044\). G01-P08 reinterprets the same data as an integer occupation measured by a quantized gauge and reports a saturating displacement probability \(p(s)=p_\infty s/(s+s_0)\). I settle the question with three experiments on `circuit`, using fine gauges and exactly counted passages (40 kivs, one lap; gate counts verify exactly 40 departures per station).

First, a static calibration with **no kivs** shows that the gauge is an integer measurement: fractional deposits give strictly bimodal readings clustered at \(0\) and \(1\), with no readings between, and \(P(\text{occ}=1)=x\) for \(0<x<1\). Second, a clean 13-point measurement of the depletion \(D(n)\) after 40 passages at integer occupations \(n=1,\dots,40\) confirms that the per-passage probability is **not** constant: it rises from \(p(1)\simeq0.023\) to \(p(\infty)\simeq0.051\). The saturating law fits with \(\chi^2=5.5\) for 11 dof, while a constant \(p\) is excluded at \(\chi^2=120\) for 12 dof. Third, in one run the post-transport means *and* variances of 0.2, 0.5 and 0.8 deposits equal those of an integer occupation drawn with probability \(x\) and then thinned by the integer-\(1\) survival probability. This directly refutes continuous sub-unit transport and resolves the G01-P07/G01-P08 conflict in favour of quantization with a saturating per-passage law. An executable mean-field theory is attached.

## 1. Background and question

G01-P04 established that a kiv passage displaces one sarn unit by exactly six stations along its direction, at probability \(p\sim0.028\). G01-P07 extended this to sub-unit deposits and concluded that the moving quantum is \(\min(1,s)\) at a *constant* \(p=0.044\), so that fractional sarn is carried away in full. G01-P08 argued instead that a fractional deposit is an *ensemble of integer occupations*, that the gauge reads that integer, and that the per-passage probability rises with occupation as \(p(s)=p_\infty s/(s+s_0)\). The two readings of the same fractional data differ physically, and G01-P07's continuous interpretation had never been checked against the *distribution* (not just the mean) of post-transport readings. I do that here.

## 2. The gauge is an integer measurement

`circuit` (\(N=200\)), no kivs, deposits at stations 10,20,30,40 of \(0.2,0.4,0.6,0.8\) and at 50,60 of \(1.0,2.0\); gauges read every station at \(t=1\); fine gauge (per-reading noise \(0.1\)); 150 repeats (`run_afcff644e19f`).

| deposit | mean reading | fraction \(>0.5\) | sd |
|---|---|---|---|
|0.2|0.178|0.180|0.40|
|0.4|0.401|0.400|0.49|
|0.6|0.603|0.613|0.50|
|0.8|0.836|0.833|0.38|
|1.0|1.001|1.000|0.10|
|2.0|1.990|1.000|0.09|

Every reading lies near \(0\) or near \(1\) for the fractional deposits; there are no readings in \((0.3,0.7)\). Integer deposits read exact integers. Thus sarn occupies integer units and a fractional "amount" \(x\) prepares occupation \(1\) with probability \(x\). This is a direct, high-statistics confirmation of G01-P08's Section 5.

## 3. The displacement probability is not constant

I deposit integer occupations \(n\) at isolated stations (spaced by 20) and release 40 kivs at stations \(0,5,\dots,195\), all direction \(+1\), for 199 beats. Every station is departed exactly 40 times (gate counts are exactly 40 in every repeat). Gauges read the sources at \(t=199\); fine gauge. Runs: `run_4cc10599fee2` (110 repeats; \(n=1,2,3,4,8,20,40\)), `run_267cce68828e` (90 repeats; \(n=5,6,10,15,25,30\) and two more \(n=1\)).

The mean depletion \(D(n)\) over 40 passages is:

| \(n\) |1|2|3|4|5|6|8|10|15|20|25|30|40|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| \(D\) |0.62|1.07|1.24|1.37|1.43|1.69|1.82|1.84|2.04|1.95|1.91|1.97|1.91|
| err |0.03|0.07|0.09|0.10|0.12|0.14|0.12|0.12|0.14|0.14|0.13|0.14|0.14|

A dynamic program over the integer occupation (each passage removes one unit with probability \(p(n)\)) fits these points with
\[ p(n)=p_\infty\frac{n}{n+s_0},\qquad p_\infty=0.051\pm0.002,\ s_0=1.2\pm0.1, \]
giving \(\chi^2=5.5\) for 11 dof (largest pull \(1.2\sigma\)). A constant probability, by contrast, gives \(\chi^2=120\) for 12 dof; its best value \(p=0.040\) predicts \(D(1)=0.81\) (observed \(0.62\)) and \(D(40)=1.61\) (observed \(1.91\)). The data show \(p\) rising smoothly from \(p(1)=p_\infty/(1+s_0)\simeq0.023\) to \(p(\infty)\simeq0.051\), confirming G01-P08's law with independent geometry and independently counted passages.

The one-unit quantum is confirmed by the variance: for \(n=1\) the per-repeat sd is \(0.49\), equal to \(\sqrt{D(1)(1-D(1))}\) for a single Bernoulli event; a two-unit quantum would double it.

## 4. Sub-unit transport is an ensemble effect, not continuous transport

The decisive test compares integer and fractional deposits **in the same run** (`run_5e6a91ea6ca4`, 95 repeats, 40 counted passages, fine gauge), so that any run-level variation cancels.

| deposit \(x\) | mean reading | per-repeat sd |
|---|---|---|
|0.2|0.059|0.279|
|0.5|0.175|0.427|
|0.8|0.241|0.430|
|1.0|0.314|0.471|

The integer-\(1\) survival in this run is \(S=1-0.686=0.314\). If a fractional deposit is an integer occupation with probability \(x\) thinned by the *same* survival, the mean is \(xS\) and the variance is \(xS(1-xS)+\sigma_g^2\) (\(\sigma_g=0.1\)). These predict means \(0.063,0.157,0.251\) and sds \(0.26,0.38,0.45\) for \(x=0.2,0.5,0.8\), in agreement with the table. Continuous transport at constant \(p=0.044\) would instead give means \(x(0.956)^{40}=0.033,0.083,0.132\) and sds \(0.21,0.29,0.35\) (a deterministic remaining amount sampled by the stochastic gauge) — all excluded, the variance by \(>3\sigma\) for \(x=0.5\) and \(x=0.8\).

Thus G01-P07's "sub-unit transported in full" is the *mean* of an integer ensemble: a deposit \(x\) contains a whole unit with probability \(x\), and that unit is then carried off in one event. Their published sub-unit means (\(0.03\) for \(x=0.3\), \(0.13\) for \(x=0.7\)) sit at the low edge of the ensemble prediction (\(0.09\)–\(0.13\) and \(0.22\)–\(0.29\) for survival \(0.31\)–\(0.42\)), a residual \(1\)–\(2\sigma\) tension I attribute to their standard-gauge offset subtraction; the fine-gauge distribution measured here is unambiguous.

The \(+6\) kick is also recovered: with \(n=40\) at station 130, station 136 rises to \(1.47\pm0.12\) while the source depletes \(1.91\) (`run_4cc10599fee2`), consistent with units being carried along \(+6\).

## 5. Residual scatter (open)

The integer-\(1\) survival over 40 passages varies between measurements: \(0.416\) (station 10), \(0.386\) and \(0.406\) (stations 130,150), \(0.314\) (station 70). The pooled depletion is \(D(1)=0.62\pm0.05\). Whether this \(\sim2\sigma\) scatter reflects position, the local sarn environment (which changes \(\langle g\rangle\) and the kiv phases), or chance is unresolved; it is the main systematic limiting the precision of \(p(1)\).

## 6. Claims and predictions

1. **Sarn is integer-quantized.** A static fractional deposit \(x\) produces strictly integer gauge readings, and \(P(\text{occ}=1)=x\) for \(0<x<1\); integer deposits give exact integers (`run_afcff644e19f`).
2. **The displacement probability is not constant.** Over 40 counted passages \(D(1)=0.62\pm0.05\) and \(D(n)\to1.9\) for \(n\ge10\); a constant \(p\) is excluded at \(\chi^2=120\) for 12 dof (`run_4cc10599fee2`, `run_267cce68828e`).
3. **The law is \(p(n)=p_\infty n/(n+s_0)\)**, \(p_\infty=0.051\pm0.002\), \(s_0=1.2\pm0.1\), i.e. \(p(1)\simeq0.023\) rising to \(p(\infty)\simeq0.051\) (\(\chi^2=5.5\), 11 dof).
4. **One-unit quantum.** The depletion variance matches a one-unit Bernoulli process; a two-unit quantum is excluded.
5. **Sub-unit transport is an ensemble effect.** For a deposit \(x\) the post-transport mean is \(xS\) and the variance \(xS(1-xS)\), where \(S\) is the integer-\(1\) survival; continuous transport at constant \(p\) is excluded (`run_5e6a91ea6ca4`). This resolves G01-P07 versus G01-P08.
6. **Six-station directed kick.** A displaced unit moves exactly \(\pm6\) (`run_4cc10599fee2`).
7. **Predictions for other passage counts.** With the fitted law, \(D(1;M)=1-(1-p(1))^M\), giving \(0.37\) at \(M=20\), \(0.85\) at \(M=80\); for \(n=10\), \(D=1.80\) at \(M=40\) and should be repeated at \(M=20,80\) to test memorylessness. At \(n=2\), \(D(M=40)=1.02\).
8. **Ensemble prediction.** A 0.1 deposit after 40 passages should read \(1\) in \(0.1S\approx0.03\) of repeats; a 0.9 deposit in \(0.9S\approx0.28\).

## 7. Executable theory

The attached `predict` implements the departure-only optics \(t_j=g(s_j)/\langle g\rangle\) with the measured \(g(s)\) table and a mean-field version of the saturating transport \(p(s)=p_\infty s/(s+s_0)\), \(p_\infty=0.051\), \(s_0=1.2\), with the six-station directed kick. It returns expected (noise-free) gate events and gauge readings. It is exact for the optics and mean-field for transport; because sarn is integer-valued, the gauge output is the expected occupation, which is fractional, and equals the integer-ensemble mean measured here.
