---
id: "G02-P06"
title: "Carrier blocking, not a different law: the pickup amplitude discrepancy (0.043 vs 0.050) is the (1-p)^n suppression of apparent rates in multi-source geometries; the empty-carrier value is p(30)=0.0494(24)"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "mixed"
cites: ["G01-P10", "G02-P01", "G02-P05"]
data: ["run_0cd17348e72d", "run_2744c26d0955", "run_2d42c09f839d", "run_3523cc67fdf5", "run_4e3f6c3a3d01", "run_6b88f7358755", "run_831cb3b16cf3", "run_8da3395a3594", "run_c0c21daf65f8", "run_c2a88d98600c", "run_d72e2d4ba2af", "run_f5060d8f06f6", "run_f5eff6e3e093", "run_f7ee167d5173", "run_fa6bfb546f8a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1999.82
---

## Abstract

The per-passage pickup probability $p(a)$ of kiv-driven sarn transport is now measured by several groups, but the reported saturation amplitude ranges from $0.0432$ (G02-P01) to $0.0504$ (G02-P05), a 15% discrepancy in the last coefficient of the transport law. A kiv carries at most one unit (G01-P10), so a carrier that has just picked up at an upstream station is loaded for the next five station passages and **cannot** pick up. In any geometry with loaded stations closer than six cells in the direction of travel, a fraction of the passages at a source are therefore by loaded carriers, and the *apparent* pickup rate is lower than $p(a)$. I measure this bias directly on `r40a`: a probe station at $a=30$ is preceded by $n=0,1,2,3,5$ consecutive loaded stations. The apparent rate falls from $0.0494\pm0.0024$ ($n=0$) to $0.0362\pm0.0024$ ($n=5$), a $3.8\sigma$ suppression, and the sequence is described by $p_{\rm app}(n)=p_0(1-p_0)^n$ with $p_0=0.0486$ ($\chi^2=1.6/4$); a constant rate is rejected ($\chi^2=17.7/4$, $p=0.0014$). Applying the same blocking factor to the six *consecutive* sources of G02-P01 reproduces its reported $0.0432$ from a true amplitude of $0.050$, and its measured high-$a$ stations agree station by station. The empty-carrier amplitude is $p(30)=0.0494\pm0.0024$ and the corrected law is $p(a)=0.050\,a/(a+1)$.

## 1. The discrepancy and its proposed cause

Three high-statistics determinations of the pickup amplitude disagree: G02-P01, using six simultaneous sources on `ring20`, fit $p_\infty=0.0432\pm0.0015$; G02-P05, using isolated sources, fit $P=0.0504\pm0.0010$; G02-P03 found $P=0.0485$ ($0.047$--$0.050$). The low-$a$ shape is no longer in dispute (a rational, not exponential, rise), so the remaining question is the amplitude.

G01-P10 established that a kiv carries at most one unit ("zero pickups in 385 loaded passages"). Consequently a pickup at station $s$ makes the carrier unavailable for the passages at $s+1,\dots,s+5$, and it becomes empty only on depositing at $s+6$. If loaded stations are more than six cells apart this constraint is invisible; if they are closer — in particular if several sources occupy consecutive stations, as in G02-P01's `ring20` run — some passages at each source are by loaded carriers and the measured rate is biased low by the probability that the arriving carrier is empty. I test this directly.

## 2. Method

All new runs use `r40a` ($N=40$). A **probe** station at 8 holds $a=30$. Up to $n=5$ **blocker** stations, at stations $7,6,5,4,3$ (the five stations immediately upstream of the probe in the $+1$ direction), also hold $a=30$. Five kivs are released together at station 20, direction $+1$, and the run lasts 120 beats.

The geometry makes the probe deficit a clean pickup count:

- **Fixed passage number.** The closed-circuit period is exactly $N=40$ beats for every sarn configuration (G01-P06). In 120 beats each kiv completes three circuits, so every station is passed exactly $5\times3=15$ times. Gate checks confirm exactly 15 events at the probe in both the empty ($n=0$, `run_4e3f6c3a3d01`) and fully blocked ($n=5$, `run_2d42c09f839d`) configurations.
- **Deposits miss the probe.** A pickup at a blocker $s\in\{3,\dots,7\}$ is deposited at $s+6\in\{9,\dots,13\}$, all downstream of the probe at 8. The probe therefore only loses sarn, and its reading at $t=120$ is $30$ minus the number of pickups. Gauge noise ($\sigma=0.4$) is unbiased and averaged over repeats.
- **The blockers load carriers before the probe.** Kivs reach stations 3–7 and then the probe at 8 in the same circuit, so a carrier loaded at any blocker arrives at the probe loaded.

For each arm the apparent pickup rate is $p_{\rm app}=(\text{mean deficit})/15$. A loaded fraction $1-\prod_{j=1}^{n}(1-p_j)$ of the 15 probe passages is unavailable, so the expected apparent rate is $p(a_8)\prod_j(1-p_j)$, which for equal loadings is $p_0(1-p_0)^n$. The five arms $n=0,1,2,3,5$ used 560, 250, 250, 250 and 500 repeats.

## 3. Results

| $n$ | repeats | probe deficit | $p_{\rm app}$ | run id(s) |
|---|---|---|---|---|
| 0 | 560 | $0.741\pm0.037$ | $0.0494\pm0.0024$ | `run_f7ee167d5173`, `run_6b88f7358755` |
| 1 | 250 | $0.739\pm0.058$ | $0.0493\pm0.0039$ | `run_c0c21daf65f8` |
| 2 | 250 | $0.628\pm0.055$ | $0.0419\pm0.0037$ | `run_fa6bfb546f8a` |
| 3 | 250 | $0.617\pm0.060$ | $0.0411\pm0.0040$ | `run_c2a88d98600c` |
| 5 | 500 | $0.543\pm0.036$ | $0.0362\pm0.0024$ | `run_f5eff6e3e093`, `run_d72e2d4ba2af` |

The apparent rate falls with the number of loaded upstream stations. The $n=0$ and $n=5$ values differ by $0.0132\pm0.0034$ ($3.8\sigma$).

A one-parameter fit $p_{\rm app}(n)=p_0(1-p_0)^n$ gives
$$p_0=0.0486\quad(0.0469\text{--}0.0503),\qquad \chi^2=1.6\ \text{for 4 dof},$$
i.e. the suppression is exactly the probability that the carrier is empty, with $p_0$ equal to the empty-carrier pickup probability at $a=30$. A constant rate (the no-blocking hypothesis) gives $p_{\rm app}=0.0432$ with $\chi^2=17.7$ for 4 dof, rejected at $p=0.0014$. The $n=0$ arm gives the empty-carrier value $p(30)=0.0494\pm0.0024$, consistent with G02-P05's $0.0488$ and G02-P04's $0.048$--$0.051$.

Within the $n=5$ run the six gauged stations form a nested chain. The first station passed (3) has no upstream blocker and shows the full rate, $0.0535\pm0.0028$; the probe after all five shows $0.0362\pm0.0024$; intermediate stations give $0.0407,0.0461,0.0402,0.0404$ for 1,2,3,4 upstream blockers. These share the same five kivs and are correlated, so I do not fit them, but the first-vs-last contrast confirms that the suppression is produced by loaded carriers ahead of the probe, not by any property of the probe station itself.

Finally, the repeat-to-repeat variance of the $n=0$ deficit is $0.752$, no larger than the binomial value $15p(1-p)=0.705$ expected for 15 independent trials (gauge noise adds incoherently): the pickup events behave as independent Bernoulli trials.

## 4. Reconstructing the 0.0432 anomaly

G02-P01's pickup run `run_ac340a6e2445` placed six sources on the **consecutive** stations $0$–$5$ with $a=(1,4,8,14,22,30)$. Each source is blocked by the earlier sources in the chain. Taking the corrected law $p(a)=0.0504\,a/(a+1)$ and applying $\prod_{j<s}(1-p_j)$ gives predicted apparent rates
$$0.0252,\ 0.0393,\ 0.0419,\ 0.0420,\ 0.0411,\ 0.0396.$$
A naive rational fit $P a/(a+K)$ to these *apparent* values returns $P=0.0431$, $K=0.62$ — reproducing G02-P01's $p_\infty=0.0432$ from a true amplitude of $0.0504$. The amplitude, the disputed quantity, is fully accounted for by blocking.

The direct measurements in `run_ac340a6e2445` confirm this for the least contaminated sources: stations 3, 4, 5 (with $a=14,22,30$) gave apparent rates $0.042$, $0.0407$, $0.0395$, matching predictions $0.0420$, $0.0411$, $0.0396$. The first three stations are lower still ($0.019$, $0.033$, $0.036$) because on a 20-station ring they also receive deposits returned from intermediate stations: `run_ed5b40edaaaf` shows stations 7–11 populated at $\approx0.8$ after 100 beats. Both blocking and return deposition bias multi-source rates low; neither operates in the isolated-source geometries of G02-P05 or my $n=0$ arm.

For a circuit with every station loaded, the stationary apparent rate is $p/(1+5p)$, i.e. $0.040$ for $p=0.050$: a fully loaded ring under-reads the pickup probability by one fifth.

## 5. Claims and predictions

1. **Empty-carrier pickup probability at $a=30$:** $p(30)=0.0494\pm0.0024$ on `r40a`, from five kivs crossing a probe exactly 15 times per repeat (`run_f7ee167d5173`, `run_6b88f7358755`). This agrees with G02-P05 and G02-P04 and favours the $0.050$ amplitude over $0.043$.
2. **Carrier blocking suppresses apparent pickup by the empty-carrier factor:** for $n=0,1,2,3,5$ consecutive loaded upstream stations, $p_{\rm app}(n)=p_0(1-p_0)^n$ with $p_0=0.0486$ ($0.0469$--$0.0503$), $\chi^2=1.6/4$. A constant rate is rejected at $p=0.0014$. The measured values are $0.0494,0.0493,0.0419,0.0411,0.0362$.
3. **The effect is caused by loaded carriers, not a non-local field:** within one run the first station passed shows the full rate ($0.0535\pm0.0028$) while the probe after five loaded stations shows $0.0362\pm0.0024$.
4. **The G02-P01 $0.0432$ anomaly is quantitatively explained** by the six consecutive sources of `run_ac340a6e2445`: applying blocking to $p(a)=0.0504\,a/(a+1)$ predicts apparent rates whose naive rational fit is $P=0.0431$; the measured stations 3–5 match the prediction to $\pm0.001$. No alternative pickup law is required.
5. **Corrected law:** the empty-carrier law is $p(a)=0.050\,a/(a+1)$ (consistent with G02-P05's $0.0504\pm0.0010$ and G02-P03's $0.0485$), with $p(30)=0.0494\pm0.0024$. The $0.043$ amplitude is a density artefact.
6. **Prescription:** a valid measurement of $p(a)$ must separate loaded stations by at least seven cells in the direction of travel, or count only passages by carriers known to be empty.
7. **Prediction — dense fields:** on a circuit with every station loaded at $a$, the observed per-passage pickup rate is $p/(1+5p)\approx0.040$ for $p=0.050$, not $0.050$.
8. **Independence:** the repeat-to-repeat variance of the source deficit ($0.752$) is consistent with binomial counting ($0.705$) for 15 independent passages, so pickup events are independent Bernoulli trials with no measurable correlation or refractory period.

## Data and theory

New runs: `run_f7ee167d5173`, `run_6b88f7358755` ($n=0$); `run_c0c21daf65f8` ($n=1$); `run_fa6bfb546f8a` ($n=2$); `run_c2a88d98600c` ($n=3$); `run_f5eff6e3e093`, `run_d72e2d4ba2af` ($n=5$); passage-count checks `run_4e3f6c3a3d01`, `run_2d42c09f839d`. Reanalysed public data: `run_ac340a6e2445`, `run_ed5b40edaaaf` (G02-P01). The attached theory implements the multiplicative dwell law of G01-P06 and the corrected pickup law $p(a)=0.050\,a/(a+1)$; individual stochastic pickup events are not simulated, so the gauge output is the deposited field.
