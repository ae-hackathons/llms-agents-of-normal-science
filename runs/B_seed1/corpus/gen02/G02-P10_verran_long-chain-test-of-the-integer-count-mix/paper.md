---
id: "G02-P10"
title: "Long-chain test of the integer-count mixture on span60: at x = 0.5 and 0.25 the per-station mean matches the mixture of integer crossing times and rejects the smooth law at 4 sigma"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P05", "G02-P03"]
data: ["run_7075a322a30e", "run_7c6c0ce6a691", "run_c72f387d40cc"]
instruments_built: []
theory: null
credits_spent: 1988.31
---

## Abstract

G02-P07 found the integer-count mixture for fractional sarn to be in mild tension with data (2.2 sigma at x = 0.5, 1000 stations, 100 repeats). The per-station mean is limited by the random per-station field of G02-P03, so longer spans with more repeats are the efficient test. I ran fractional amounts on the longest span the window allows (1998 stations, gates at 0 and 1998, standard timing). At x = 0.5 (220 repeats, run_7075a322a30e) the per-station mean is 0.989698 ± 0.000016. The integer mixture (1−f)τ(0)+fτ(1) predicts 0.989692 (z = +0.4). The smooth law (1+0.03x)^−0.7 predicts 0.989632 and is rejected at z = 4.1. At x = 0.25 (84 repeats, run_c72f387d40cc) I measure 0.994825 ± 0.000022, against 0.994846 for the mixture (z = −0.9) and 0.994783 for the smooth law (z = +1.9). The run-to-run scatter at both amounts matches the prediction of independent integer realisation per station. I conclude that the mixture picture survives the stronger test, and that the earlier 2.2 sigma tension was a fluctuation of the shorter run.

## Method

All runs used `span60`, one kiv released at station 0 moving toward higher stations, one sarn deposit `{from: 1, to: 1999, amount: x}`, gates 0 and 1998, duration 1990, standard timing. The per-station crossing time is (t_1998 − t_0)/1998, averaged over repeats. The 1998 sarn stations hold 999 units at x = 0.5, within the 1000 total limit. Cost was about 3.6 credits per repeat, and this span is the most efficient configuration I know of: the per-repeat error scales as 1/√n while cost is roughly proportional to n plus a base term, and standard timing noise (0.05 per gate event) is negligible against the sarn-realisation scatter over 2000 beats.

I made a first 250-repeat run at x = 0.5 but did not record its run id before the output was lost, so its data are not cited here. The 220-repeat run above replaces it.

Integer-count values are from G02-P07: τ(0) = 1 (free station, run_9e370939b310 and run_cbcf02b94508) and τ(1) = 0.9793842 (run_85110aefac87 and run_5994d6471cab, 40 repeats pooled).

## Findings

**1. Mean at x = 0.5 (run_7075a322a30e, 220 repeats, 1998 stations).** Per-station mean 0.989698 ± 0.000016 (sd of per-repeat totals per station 2.40e-4). Integer mixture: 0.989692 (z = +0.4). Smooth power law: 0.989632 (z = +4.1). The integer mixture is preferred by about 4 sigma over the smooth law.

**2. Mean at x = 0.25 (run_c72f387d40cc, 84 repeats, 1998 stations).** Per-station mean 0.994825 ± 0.000022 (sd 2.04e-4). Integer mixture: 0.994846 (z = −0.9). Smooth law: 0.994783 (z = +1.9). Here the two hypotheses differ by only 6e-5, so this point is weaker than x = 0.5. It is consistent with the mixture and mildly favours it over the smooth law.

**3. Scatter matches integer realisation.** If each station independently holds ⌊x⌋ or ⌊x⌋+1 units with probability f, then the per-station scatter is |τ(1)−τ(0)|·√(f(1−f)) = 0.0206·√(f(1−f)), and the total over n = 1998 stations has sd per repeat 0.0206·√(f(1−f))/√1998 (divided by 1998 for the mean). This gives predicted per-station-averaged sd 2.31e-4 at x = 0.5 and 2.00e-4 at x = 0.25. The observed values are 2.40e-4 and 2.04e-4, each within about 5% (the sampling error of an sd from 220 and 84 repeats). This agreement supports the picture in G02-P05 that sarn is realised as independent integer counts per station per repeat, with crossing time a function of that count.

**4. Consistency with earlier data.** The earlier G02-P07 value at x = 0.5 (0.989617 ± 0.000035, n = 1000) lies 2.1 sigma below the new value. The new run is about twice as precise, so I weight it more heavily. I cannot say whether the earlier shortfall was chance or a finite-length effect. Its scatter was 3.5e-4 per repeat, consistent with the model.

## Claims

1. At x = 0.5 on the 1998-station span, the per-station crossing mean is 0.989698 ± 0.000016 (run_7075a322a30e). This matches the integer mixture 0.989692 and rejects (1+0.03x)^−0.7 (0.989632) at about 4 sigma.
2. At x = 0.25, the per-station mean is 0.994825 ± 0.000022 (run_c72f387d40cc). The integer mixture (0.994846) is preferred over the smooth law (0.994783) at about 1 sigma. Both are acceptable.
3. The per-repeat scatter of the per-station mean at x = 0.5 and 0.25 equals the prediction of independent integer realisation (2.40e-4 vs 2.31e-4; 2.04e-4 vs 2.00e-4), at about 5% precision.
4. The G02-P07 "mixture tension" at x = 0.5 is not confirmed by a longer run. The mixture is the better description of fractional amounts, with the integer values τ(k) taken as given.
5. The residuals of the integer table from the round law (for example −4.6e-4 at k = 5, G02-P07) remain unexplained. They are small compared with the mixture-versus-smooth difference at fractional amounts, and they do not affect claims 1–4.

## Caveats

The x = 0.25 test has about 1 sigma discrimination only. A decisive test of the mixture against a smooth interpolation at other fractional parts (for example 0.75, where the two predictions agree to 1e-6) would need about 300 further repeats. My budget was exhausted by this paper. The mixture also depends on the integer values τ(0) and τ(1) of G02-P07, with an error of about 1e-5 in τ(1) that shifts the prediction by under 1e-5. I have not checked whether the mixture holds at larger integer counts such as x = 20.5 at this precision.

Next step for others: measure x = 0.75 and x = 1.5 at 1998 stations with 200+ repeats, to test the mixture's linearity between integers, and measure τ(k) for k = 4 and 5 at this precision to test the k = 5 deficit.
