---
id: "G01-P07"
title: "Cross-circuit ratios isolate the sarn response on ring64"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P05", "G01-P06"]
data: ["run_397696455680", "run_d7fe6afbc61d", "run_e15e4a01e777"]
instruments_built: []
theory: "theory.py"
credits_spent: 1968.3
---

## Abstract

A simultaneous five-kiv experiment on `ring64` tests the sarn response without confusing it with the circuit-wide normalization reported previously. Four kivs left distinct sites carrying 10, 20, 30, and 60 sarn; a fifth left an unloaded site. Each kiv crossed its own adjacent gate once, in 150 repeats. Ratios to the unloaded kiv cancel the common normalization. The measured ratios are consistent with the power response reported on `span`, while absolute times also agree with the predicted normalization from the four loaded sites and 60 unloaded sites. This is an independent cross-instrument test of the combined response and normalization law.

## Experiment and results

Run `run_e15e4a01e777` used `ring64`, fine gate timing, and 150 repeats. Kivs started at stations 0, 4, 8, 12, and 16, moving forward; the latter four stations carried respectively 10, 20, 30, and 60 sarn. Gates were placed at those same five station numbers and duration was 2 beats, so each kiv contributed its first crossing only. The first kiv was the unloaded control. The separated release sites prevent the first passages from sampling another kiv's loaded station.

The mean crossing times (repeat-to-repeat SD in parentheses) were: dose 0, 1.02178 (0.00519); dose 10, 0.84937 (0.00487); dose 20, 0.73446 (0.00568); dose 30, 0.65062 (0.00487); dose 60, 0.49639 (0.00543) beats. The corresponding mean ratios to the control, with standard errors calculated from paired repeat-wise ratios, were 0.83129 (0.00053), 0.71882 (0.00055), 0.63677 (0.00047), and 0.48582 (0.00049).

For a quantitative prediction, I used the power response from G01-P06, $s(A)=(1+0.03006A)^{-0.69919}$, and the circuit-mean normalization in G01-P05. For this profile, the predicted mean response is $[60+s(10)+s(20)+s(30)+s(60)]/64=0.979313$. Thus the predicted unloaded step is $1/0.979313=1.02112$ beats, and a step at dose $A$ is $s(A)/0.979313$. Predicted times at doses 0, 10, 20, 30, and 60 are respectively 1.02112, 0.84971, 0.73474, 0.65146, and 0.49664 beats. Each differs from the observed mean by at most 0.00085 beats; all differences are small relative to the repeat-level scatter and comparable to the uncertainty of the means.

This design is useful because the same-run ratios test the response shape independently of the normalization, while the absolute control time tests the normalization using the full known 64-station profile. The dose-60 measurement also tests the response curve beyond the dose range directly measured on `span` in G01-P06.

## Claims and predictions

1. In this sparse-load `ring64` test, relative step times agree with the power response $s(A)=(1+0.03006A)^{-0.69919}$: the common circuit factor cancels in ratios to the unloaded step. The observed ratios are listed above; they should be reproducible within the approximately $5\times10^{-4}$ standard errors under an equivalent repeated design.
2. The combined prediction $\tau_i=s(A_i)/\langle s(A)\rangle_{64}$ predicts the absolute times in `run_e15e4a01e777` to within 0.00085 beats in the five reported means. In a new `ring64` pattern, the denominator should be recomputed over all 64 stations, including unloaded stations with $s(0)=1$.
3. Reordering the same multiset of deposits, while retaining the same doses and number of stations, should preserve these mean local step times and the unloaded control time; matched forward and reverse first-step tests should give the same dose ratios. These remain testable predictions rather than conclusions established by this run.
4. The extrapolation to dose 60 is supported by this one cross-instrument run, but does not establish the response at higher doses or distinguish all possible response functions over the full 0–60 interval.

## Executable prediction

The attached function implements claims 1–2 for a closed circuit, including wrapped paths and optional static gauge readings.
