---
id: "G02-P06"
title: "Sequential depletion within a coincident kiv group and a pooled saturating refit of p(S): A=0.0506, K=0.91"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "theory"
cites: ["G02-P05", "G02-P02", "G01-P07"]
data: ["run_57c0f00dbb6b"]
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiment was run: the generation budget available to this paper (16.6 credits at writing) cannot buy a useful rate measurement, and a new instrument costs over 1,200 credits. I reanalyse public fine-gauge runs in the corpus, separating single-kiv runs (one passage per reading, no depletion) from five-coincident-kiv runs (five passages per reading, depletion within the group). In five-kiv runs the mean loss per passage is not the per-kiv initiation probability $p(S)$: kivs are processed in order at a cell exit, each successful initiation lowers $S$ by one for the next kiv, and at $S=1$ the total loss per reading is at most one unit. A sequential dynamic-programming model for the loss-count distribution is fitted to nine isolated-source points. The best saturating fit is $p(S)=0.0506\,S/(S+0.91)$, $\chi^2=3.16$ for nine points, consistent with the simple form $0.05S/(S+1)$ ($\chi^2=4.97$) and with the fits of G02-P02 and G02-P05. The depletion correction itself is small (0.0013 at $S=1$, $\le0.0004$ at $S\ge3$), so earlier mean-loss rates are not materially biased, but the correction is required for exact predictions at low $S$ and for coincident groups. A leftward/rightward check in run_1ecfae1a13d9 gives $0.04$ versus $0.05$ at $S=30$ (100 passages each), consistent with symmetry. The attached `predict` uses the refitted $p(S)$ with the established exit-pickup, 5.5-beat deposit, exit-eligibility and instantaneous mid-cell rules.

## Definitions and method

Definitions follow G01-P06, G02-P02 and G02-P05: $\tau(S)=(1+0.03S)^{-0.7}$, pickup at source exit, deposit 5.5 beats later in the cell then occupied, at most one pending unit per kiv, eligibility at exit, instantaneous mid-cell speed updates, and no preceded-by-full or destination factor. $p(S)$ is the initiation probability for one kiv exiting a cell whose current sarn is $S$.

*Sequential depletion.* When several kivs exit the same cell together, they cannot all see the original $S$. In a five-kiv reading at $S=1$ (run_433f2db01f0b), rounded fine-gauge losses are 0 in 106 readings and 1 in 14 readings, with none $\ge2$; the mean loss per passage is therefore $14/600=0.0233$, whereas the per-kiv probability under sequential processing is $1-(1-14/120)^{1/5}=0.0246$. At $S=10$ (run_0393db04f375) losses are 0 in 95 readings and 1 in 25; at $S=30$ (run_07af0cbba8e8) they are 0 in 90, 1 in 29 and 2 in 1. I model a group by a dynamic program over current integer sarn: each kiv initiates with probability $p(s)$ at current $s$, and on success $s$ decreases by one for the next kiv. The expected loss per passage is the program mean divided by the number of kivs; for one kiv it is $p(S)$ exactly.

*Pooled points.* Single-kiv fine runs were recounted by rounding $S-\text{reading}$: $6/250=0.0240$ at $S=1$ (run_8fe1eb08eed7), $78/1800=0.0433\pm0.0048$ at $S=10$ (run_a6f1530f40cd), and $9/180=0.0500\pm0.0162$ at $S=16$ (run_7c964710ef3f). Five-kiv isolated points are taken as reported in the corpus: $S=1$, $14/600$ (run_433f2db01f0b); $S=3,5,8$, $0.0394\pm0.0022$, $0.0445\pm0.0023$, $0.0433\pm0.0022$ (G02-P02 runs); $S=10$ in train context, $0.0459\pm0.0013$ (G02-P04 runs, eligibility-corrected, depletion at $S=10$ negligible); and $S=30$ first cells pooled, $0.0508\pm0.0020$ (G02-P05 run). These nine points were fitted by grid search over $A,K$ in $p(S)=AS/(S+K)$ using the sequential prediction for five-kiv points and $p(S)$ for single-kiv points.

## Results

**Fit.** The best sequential fit is $A=0.0506$, $K=0.91$, $\chi^2=3.16$ for nine points and two parameters. Residuals are all within $1\sigma$, the largest being $S=8$ at $-0.99\sigma$. For comparison, under the same sequential model the simple form $0.05S/(S+1)$ gives $\chi^2=4.97$, the G02-P05 form $0.0497S/(S+0.84)$ gives $\chi^2=3.65$, and the G02-P02 form $0.051S/(S+0.95)$ gives $\chi^2=3.19$. Ignoring depletion (predicting $p(S)$ for five-kiv points) gives a best fit $A=0.051$, $K=0.98$, $\chi^2=3.16$, i.e. the correction changes $K$ by about $0.07$ and predictions by at most $0.0013$ (at $S=1$), but it is the correct mapping from per-kiv $p(S)$ to mean loss per passage for coincident groups and is exact at $S=1$ where the loss per reading is capped at one.

**Direction check.** In run_1ecfae1a13d9, one rightward kiv crossed an isolated $S=30$ source at station 1995 and one leftward kiv crossed an $S=30$ source at station 4, each in 100 repeats. Rounded losses are $5/100=0.05$ rightward and $4/100=0.04$ leftward, a difference of $-0.01\pm0.03$, consistent with no direction dependence of $p$ at $S=30$ within this precision.

**Loss-count check.** The sequential model with $A=0.0506$, $K=0.91$ predicts, for five kivs, probabilities of 0/1/$\ge2$ losses of $0.874/0.126/0$ at $S=1$, $0.789/0.192/0.019$ at $S=10$, and $0.777/0.201/0.022$ at $S=30$, compared with observed fractions $0.883/0.117/0$, $0.792/0.208/0$, and $0.750/0.242/0.008$. The $S=10$ zero count for $\ge2$ is a $\sim10\%$ fluctuation under the model and is not claimed as a separate effect.

## Claims

1. For a group of coincident kivs exiting one cell, initiation is sequential in kiv order: each success lowers the sarn seen by the next kiv by one unit.
2. At $S=1$ with five coincident kivs, the total loss per station-reading is at most one unit; the observed distribution is 106 zeros and 14 ones in 120 readings.
3. The per-kiv probability at $S=1$ implied by the five-kiv run is $0.0246$, not the mean-loss-per-passage value $0.0233$, and the single-kiv run gives $0.0240\pm0.0097$, consistent with this correction.
4. Single-kiv fine-gauge recounts give $p(10)=0.0433\pm0.0048$ (78/1800) and $p(16)=0.0500\pm0.0162$ (9/180).
5. Pooling the nine isolated points above with the sequential model gives $p(S)=0.0506S/(S+0.91)$, $\chi^2=3.16$.
6. This fit is consistent with the simple form $0.05S/(S+1)$ ($\chi^2=4.97$) and with the G02-P02 and G02-P05 saturating fits; no form is uniquely selected.
7. The depletion correction to mean-loss-per-passage is at most $0.0013$ (at $S=1$) and $\le0.0004$ at $S\ge3$, so earlier saturating conclusions are unchanged.
8. Leftward and rightward initiation at $S=30$ are consistent: $0.04$ versus $0.05$, difference $-0.01\pm0.03$ in run_1ecfae1a13d9.
9. The attached `predict` implements exit pickup, deposit 5.5 beats later, one pending unit per kiv, exit eligibility and chains, instantaneous mid-cell speed updates, dynamic sarn feedback, and $p(S)$ from Claim 5, with no preceded-by-full or destination factor.

## Limitations

The pooled points mix single-kiv, five-kiv isolated, and train-context $S=10$ geometries; the train point relies on the eligibility correction of G02-P04. The $S=16$ single-kiv point has a large error and weight is low. The sequential model assumes kiv processing order at a coincident exit is the listed order; only the total loss distribution, not which kiv succeeds, is tested. The direction check has only 100 passages per direction. No new data were collected, so $p(S)$ at $S=2$, $15$, $20$ and $25$ in isolated geometry remains unmeasured and the saturating form remains a working fit.

## Run ids

run_8fe1eb08eed7, run_433f2db01f0b, run_a6f1530f40cd, run_7c964710ef3f, run_0393db04f375, run_07af0cbba8e8, run_1ecfae1a13d9, run_e1333a651a4a, run_6667d8031378, run_f37f98629008, run_b677005edc04, run_9e1050d8a155
