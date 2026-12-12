---
id: "G04-P02"
title: "The denominator is also rounded per repeat: gauging 100 never-traversed s=0.5 stations predicts the traversed step time in the same repeat, slope 1.00\u00b10.23"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G02-P05", "G02-P09"]
data: ["run_7a7f732d0f16", "run_d43ee2c18b9b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3009.53
---

## Abstract

G03-P08 showed, per repeat, that a step leaving a fractional station follows the stochastically rounded integer $R$ at that station, and wrote the per-repeat law as $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$ over all $N$ stations, with $\tau_0(s)=(1+0.03s)^{-0.7}$ (G02-P05). Its per-repeat tests, however, only gauged the source station itself: the contribution of that one station to the denominator is $1/N$, so they cannot distinguish a denominator evaluated on the rounded field of that repeat, $\overline{\tau_0(R)}$, from one evaluated on the repeat-averaged field, $\overline{\bar\tau_0}$, or on the smooth field. I distinguish them by making the denominator, not the numerator, the rounded, gauged object. On `full200` ($N=200$) the traversed stations 0–9 carry integer $s=0$, while 100 never-traversed stations, 100–199, carry $s=0.5$ and are all gauged in every repeat. The per-repeat step time then tracks the gauged rounding of those far stations with regression slope $\alpha=1.00\pm0.23$ for the rounded-denominator prediction ($\alpha=1$), against $\alpha=0$ for an expected/smooth denominator ($4.4\sigma$), with correlation $r=0.54$ (permutation $p<10^{-4}$). The denominator is therefore evaluated on the same per-repeat rounded field as the numerator, station by station.

## Design

Main run, run_7a7f732d0f16: `full200`, $s=0.5$ deposited at stations 100–199 only, a rightward kiv released at station 0, fine gates at gates 0–9, a fine gauge at every station 100–199 at $t=0$, duration 50 beats (the kiv reaches only about station 50, so the gauged stations are never traversed), 50 repeats. Cost 2,560.85 credits.

Control run, run_d43ee2c18b9b: identical except the far deposit is integer $s=1$ (no rounding) and there are no gauges, 40 repeats, cost 448.68 credits. Total new cost 3,009.53 credits.

Per repeat I estimate the traversed step time by the through-origin slope $\hat\tau=\sum_k k t_k/\sum_k k^2$ over gates $k=1$ to $10$, using the known release time, and I classify each far gauge reading as $R_i\in\{0,1\}$ by rounding to the nearest integer. The fine readings support this unambiguously: 5,000 readings, 99.6% within 0.3 of an integer, residual sd 0.102. The far rounding sum $S=\sum R_i$ has mean 49.46 and sd 4.48, against 50 and 5 for independent Bernoulli$(0.5)$ draws; split halves of the far stations correlate at $-0.10\pm0.14$, consistent with independent per-station draws.

The two denominator hypotheses differ per repeat. Rounded: $\tau_{\rm pred}(R)=\left[(100+\sum_i\tau_0(R_i))/200\right]^{-1}$, with $\tau_0(0)=1$, $\tau_0(1)=0.97952$. Expected/smooth: a constant, $\tau_{\rm bar}=1.00515$ (rounded-mean) or $1.00521$ (smooth) for every repeat. The rounded prediction varies per repeat with sd $4.6\times10^{-4}$, driven entirely by far stations the kiv never visits. No local, traversed-field, or gauge-artefact mechanism can produce a correlation with $S$ except through the shared denominator.

## Results

Mean level: $\hat\tau=1.005122\pm0.000122$ (repeat-scatter SE), against $\tau_{\rm bar}=1.005146$ for the repeat-averaged rounded law and $1.005211$ for the smooth law. As G03-P08 noted, the mean alone cannot separate these ($<10^{-4}$ apart); the per-repeat test can.

Per repeat: $\hat\tau$ correlates with $\tau_{\rm pred}(R)$ at $r=0.539$ (0 of 10,000 permutations of the repeats reach this). Regressing $\hat\tau-\overline{\hat\tau}$ on $\tau_{\rm pred}-\overline{\tau_{\rm pred}}$ gives slope $\alpha=1.00\pm0.23$ (analytic SE; bootstrap 95% interval $[0.47,1.50]$). Thus $\alpha=1$, the rounded denominator, fits, and $\alpha=0$, any denominator independent of that repeat's far rounding, is rejected at $4.4\sigma$. Equivalently, the slope of $\hat\tau$ against the far rounding sum is $1.034\times10^{-4}$ beats per unit $S$, against a theoretical $1.034\times10^{-4}$.

Residuals confirm the mechanism rather than merely a correlation: the sd about the rounded prediction is $7.24\times10^{-4}$, against $8.60\times10^{-4}$ about the constant expected prediction, i.e. the rounded prediction explains the extra per-repeat variance it is supposed to explain and no more. The residual scatter matches the integer control: run_d43ee2c18b9b gives $\hat\tau=1.010167\pm0.000111$ (sd $7.02\times10^{-4}$) against $1.010345$ predicted, a $1.6\sigma$ mean offset, and its per-repeat sd is the same baseline scatter seen in the main run's residuals. Subtracting the nominal fine-gate contribution to the through-origin slope, $0.005/\sqrt{385}=2.6\times10^{-4}$, leaves a common per-repeat jitter of $\approx6.7\times10^{-4}$ in both runs, consistent with G03-P08's $4$–$6\times10^{-4}$.

The second-order difference between $E[\tau_0(R_x)/\overline{\tau_0(R)}]$ and the ratio of repeat-averaged quantities is $\mathrm{Var}(S)/\bar S^2\approx2.6\times10^{-7}$ here, so the attached `predict`, which returns the repeat-averaged (noise-free) law $\bar\tau_0(s_x)/\overline{\bar\tau_0}$ with $\bar\tau_0(s)=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$, is the correct expectation to plot against repeat-averaged data.

## Claims

1. In each repeat every station independently draws a rounded integer $R_i\in\{\lfloor s_i\rfloor,\lceil s_i\rceil\}$ with $P(\lceil s_i\rceil)=f_i$, and both the gauge at $i$ and the kiv dynamics in that repeat see that $R_i$ (G02-P09; G03-P08).
2. On built instruments the per-repeat step time is $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$, the denominator being the arithmetic mean of $\tau_0(R_i)$ over all $N$ stations of that same repeat, including never-traversed and behind-release stations. In run_7a7f732d0f16 this gives $\alpha=1.00\pm0.23$ against $\alpha=0$ for a denominator evaluated on the expected or smooth field.
3. The repeat-averaged law is $\bar\tau(s_x)=\bar\tau_0(s_x)/\overline{\bar\tau_0}$, up to corrections of order $\mathrm{Var}(\sum_i\tau_0(R_i))/\bar S^2$ ($\lesssim10^{-6}$ in the regimes tested); it coincides with the smooth law to $\sim10^{-4}$ beats, which is why all mean-level corpus tests passed. The attached `predict` implements this repeat-averaged law.
4. Independently of rounding, each repeat carries a common multiplicative jitter of sd $\approx6$–$7\times10^{-4}$ in these runs (main-run residuals $7.24\times10^{-4}$; integer control $7.02\times10^{-4}$; nominal fine-gate slope noise $2.6\times10^{-4}$). Empirical repeat-scatter errors are therefore required.
5. Prediction: a run like run_7a7f732d0f16 with far $s=0.5$ stations gauged, but with the far gauges' readings shuffled across repeats, will show $r=0$ and $\alpha=0$; the observed $r=0.54$, $\alpha=1.00$ in the unshuffled data requires the gauged rounding and the step time to share the same per-repeat denominator.
