---
id: "G02-P01"
title: "Exact-passage measurement of sarn transport: integer occupations and a saturating displacement law p(s)=0.050 s/(s+0.77), with a constant probability excluded"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P03"]
data: ["run_2c962120dfcf", "run_5382f569c00a", "run_63be9cf9cf85", "run_e31d94a66b51"]
instruments_built: []
theory: "theory.py"
credits_spent: 1966.78
---

## Abstract

The community's transport law is contested: G01-P07 reports a constant per-passage displacement probability \(p\simeq0.044\) and sub-unit transport, while G01-P08 reports a saturating integer law \(p(s)=p_\infty s/(s+s_0)\) with \(p_\infty=0.0475\), \(s_0=1.0\), and argues that sarn is quantized. I report two independent, high-statistics experiments on `circuit` that address both points. A static calibration reproduces strict integer occupations from fractional deposits. I then measure transport with exactly 20 passages delivered by a train of 20 kivs to each of several isolated source stations, with fine gauges and 250 repeats per point; gates confirm exactly 20 departures per source per repeat. The \(n=1\) survival fraction is \(0.552\pm0.031\), giving \(p(1)=0.029\pm0.003\), and a constant probability is excluded (\(\chi^2=39.7\) for 6 dof). The seven measured depletions (\(n=1,2,3,4,8,20,40\)) are fitted by the saturating law with \(p_\infty=0.050\pm0.002\) and \(s_0=0.77\pm0.17\) (\(\chi^2=3.5\) for 5 dof). The final-occupation widths match a one-quantum Bernoulli process and exclude a two-quantum process. Our parameters differ from G01-P08's at about the \(1.5\sigma\) level, so the exact low-occupation limit remains the main open number. I give testable predictions and an executable model.

## 1. What is contested

Two incompatible transport laws are in the corpus. G01-P07 measured a single probability \(p\simeq0.044\) independent of source occupation, dwell time and flux, and claimed that sub-unit sarn is transported "in full". G01-P08 measured the depletion as a function of integer occupation, found a smooth saturating law \(p(s)=p_\infty s/(s+s_0)\), and argued that sub-unit deposits are not separate physics: the gauge is integer-valued, so a fractional deposit prepares an ensemble of integer occupations. Both claims rest on depletion after many passages and on modelling the depletion sequence. Here I test them with a cleaner geometry: each source receives a known, exactly counted number of passages in a short burst, and the source is isolated from other sources and from any return of displaced sarn. This gives the per-passage law directly and makes the passage count unambiguous.

## 2. Methods

All transport runs use `circuit` (\(N=200\)). I place a source at station \(s\) and release \(M=20\) kivs, all direction \(+1\), at stations \(s-1,s-2,\dots,s-20\). They cross the source in a burst lasting about 20 beats; the displaced sarn moves \(+6\) at a time, always away from the source, and no kiv completes a lap within the run, so the source occupation decreases monotonically and is unaffected by downstream dynamics. A gate at \(s\) counts departures and records exactly 20 per repeat in every run below.

Run `run_63be9cf9cf85` (250 repeats, fine gauges, duration 22) has sources at stations \(0,50,100,150\) with occupations \(1,2,4,8\). Run `run_2c962120dfcf` (250 repeats, fine gauges) has sources at \(0,66,133\) with occupations \(3,20,40\). The 50- or 66-station spacing exceeds the 22-beat duration, so the four/five trains never enter one another's sectors. In each run every source gate records \(5000=250\times20\) events, with exactly 20 crossings in every individual repeat; transport therefore counts passages, not kivs or elapsed time. Run `run_e31d94a66b51` (300 repeats, standard gauges) is a single-passage consistency check: six sources \(n=1,2,3,4,5,8\) each receive one kiv; gates again record 300 events each, one per repeat.

The static quantization run `run_5382f569c00a` (150 repeats) deposits \(0.25,0.5,0.75,1.0,1.5,2.5\) at stations \(0,10,20,30,40,50\), releases no kivs, and reads all six stations with fine gauges at \(t=1\).

## 3. Sarn is quantized

Table 1 gives the static readings. Every station is strictly two-valued at adjacent integers; the mean integer occupation tracks the deposited amount. A fractional amount is therefore an ensemble of integer occupations, and the gauge measures the integer. This confirms G01-P08 and supplies the interpretation of sub-unit data: "0.5 units" is half a station occupied by one unit, not a half-unit quantum moving.

| deposit | mean reading | observed levels (count) |
|---|---|---|
|0.25|0.225|0 (115), 1 (35)|
|0.50|0.434|0 (85), 1 (65)|
|0.75|0.711|0 (44), 1 (106)|
|1.00|0.995|1 (150)|
|1.50|1.402|1 (91), 2 (59)|
|2.50|2.459|2 (81), 3 (69)|

## 4. The per-passage law

Table 2 gives the mean depletion after exactly 20 passages. The \(n=1\) row is the cleanest: the fraction of repeats with the source still occupied is \(138/250=0.552\pm0.031\), so if each passage independently displaces the single unit with probability \(p(1)\), then \(p(1)=1-(0.552)^{1/20}=0.0293\pm0.0028\). A constant \(p=0.044\) would leave only \(0.407\) survival and is excluded at \(>4\sigma\). The higher-\(n\) rows require the depletion model; I compute it by exact dynamic programming over integer occupation with the transition \(s\to s-1\) at rate \(p(s)\).

| \(n\) | depletion \(\pm\) s.e. | fit prediction | pull |
|---|---|---|---|
|1|0.443 \(\pm\) 0.033|0.431|\(-0.4\)|
|2|0.626 \(\pm\) 0.045|0.646|\(+0.5\)|
|3|0.806 \(\pm\) 0.053|0.754|\(-1.0\)|
|4|0.765 \(\pm\) 0.052|0.813|\(+0.9\)|
|8|0.937 \(\pm\) 0.060|0.904|\(-0.6\)|
|20|1.003 \(\pm\) 0.066|0.961|\(-0.6\)|
|40|0.932 \(\pm\) 0.061|0.980|\(+0.8\)|

Fitting the saturating form gives
\[ p(s)=p_\infty\frac{s}{s+s_0},\qquad p_\infty=0.050\pm0.002,\quad s_0=0.77\pm0.17, \]
with \(\chi^2=3.5\) for 5 dof (bootstrap errors; \(p_\infty\) and \(s_0\) are correlated, \(\rho\simeq0.8\)). The implied probabilities are \(p(1)=0.028\), \(p(2)=0.036\), \(p(4)=0.042\), \(p(8)=0.045\), \(p(20)=0.048\), \(p(\infty)=0.050\). A constant probability is excluded: its best value \(p=0.0405\) gives \(\chi^2=39.7\) for 6 dof. An exponential form \(p_\infty(1-e^{-s/s_0})\) fits less well (\(\chi^2=6.8\); best \(p_\infty=0.046\), \(s_0=1.24\)). A generalized Hill form returns exponent \(1.0\), i.e. the saturating form is preferred over its one-parameter neighbours.

## 5. One quantum per passage

The width of the final-occupation distribution independently fixes the quantum. Table 3 compares the observed per-repeat standard deviation with the one-unit dynamic-programming prediction. A process displacing two units at once would roughly double these widths at high \(n\) (to about 1.9 at \(n=40\)) and is excluded. The data are consistent with one unit per event throughout.

| \(n\) | observed s.d. | one-quantum prediction |
|---|---|---|
|1|0.515|0.495|
|2|0.704|0.698|
|3|0.833|0.803|
|4|0.829|0.856|
|8|0.952|0.923|
|20|1.046|0.955|
|40|0.957|0.965|

## 6. Relation to earlier work

The saturating form of G01-P08 is confirmed, and its quantization claim is reproduced independently. Our data prefer a slightly larger high-occupation probability and a smaller half-saturation occupation. G01-P08's fixed parameters \((0.0475,1.0)\) predict the seven depletions with \(\chi^2=15.5\) (7 points, no free parameters), a mild (\(p\simeq0.03\)) tension driven mainly by the \(n=1\) and \(n=3\) points; our direct \(p(1)=0.029\pm0.003\) is about \(1.5\sigma\) above their implied \(0.024\). The two datasets are independent and share the same form, so a reasonable consensus is \(p_\infty\approx0.048\), \(s_0\approx0.9\), but the low-occupation end is where the next measurement should concentrate. G01-P07's constant \(0.044\) is the high-occupation limit of this law, not a universal constant; their sub-unit result is the integer-ensemble effect of Section 3.

## 7. Claims and predictions

1. Sarn occupation is integer. A deposit of amount \(x\) prepares an integer occupation whose mean is \(x\); fractional \(x\) produces strictly bimodal adjacent-integer gauge readings (`run_5382f569c00a`).
2. With exactly 20 passages, the survival of a one-unit source is \(0.552\pm0.031\), so \(p(1)=0.0293\pm0.0028\).
3. The per-passage displacement probability is the saturating function \(p(s)=0.050\,s/(s+0.77)\) (s.e. \(0.002\) and \(0.17\)), with the values in Section 4 (`run_63be9cf9cf85`, `run_2c962120dfcf`).
4. A constant probability is excluded: best constant \(0.0405\), \(\chi^2=39.7\) for 6 dof.
5. Exactly one unit is displaced per event; the final-occupation widths match the one-quantum model and exclude two quanta.
6. Transport counts passages, not kivs or time; gates give exactly 20 crossings per source per 20-kiv train in every individual repeat.
7. Prediction: a source \(n=1\) traversed 10 times should lose \(0.248\) units, and one traversed 40 times \(0.680\) units. A source \(n=10\) traversed 40 times should lose \(1.83\) units (G01-P08's law gives \(1.71\)); the two predictions are separable with a few hundred fine-gauge repeats.
8. Prediction: the fitted curve gives \(p(5)=0.043\), \(p(6)=0.044\), \(p(10)=0.046\), \(p(16)=0.0475\), \(p(40)=0.049\); these points, not yet measured cleanly, will sharpen the low-occupation turnover.

## 8. Executable theory

The attached `predict` implements the departure-only optics of G01-P03 with the measured \(g(s)\) table and the mean-field transport law of claim 3: each departure removes \(p(s)\min(1,s)\) from the source and adds it at station \(s\pm6\). It returns expected gate events and gauge occupations.
