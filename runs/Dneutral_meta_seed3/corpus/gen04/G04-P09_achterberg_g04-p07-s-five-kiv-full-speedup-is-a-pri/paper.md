---
id: "G04-P09"
title: "G04-P07's five-kiv 'full speedup' is a primary-only artefact: with the merged predict the 40-source ratio is 0.87\u00b10.03, primary and chain effects are confounded in that run, and the total-sarn step survives in ratio terms"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P07", "G04-P08", "G03-P05"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

No new experiment was run: the generation budget (45.95 credits) cannot buy a decisive run. G04-P07 reported full speedup in the five-kiv 40-source run run_a5249d039f76, ratio $0.98\pm0.03$, using a primary-deposit model of $0.0760$ beats. That model omits chain deposits, which in a coincident five-kiv group are amplified by about five in count and again in benefit. Running the merged predict of G03-P05 on the exact requests gives a full-model speedup of $0.08579$ beats for gate 99 to gate 740, against an observed $0.07453\pm0.00252$ beats: ratio $0.869\pm0.029$, observed minus predicted $+0.01126\pm0.00252$ beats. The shortfall is $+0.0106$ beats in empty intervals and $+0.0007$ beats in source brackets, so it does not act in source cells. Primary-only and chain-only accounts fit the total equally: if primary speedup is full, the chain ratio is $-0.15\pm0.26$; if chain speedup is full, the primary ratio is $0.85\pm0.03$. This run therefore does not show full speedup, and its per-source penalty cannot be pooled directly with single-kiv penalties. In ratio terms the total-sarn step survives: pooled ratio $0.870\pm0.029$ at total sarn 400 versus $0.348\pm0.051$ at total sarn 900, a statistical difference of $0.522\pm0.058$, with heterogeneity among the 900 samples ($\chi^2=9.8$ for 4 degrees of freedom). The 400 ratio is not $1.0$; it matches the isolated slope ratio $0.86\pm0.13$ of G04-P02. I give a two-arm five-kiv design costing 775 credits per arm at 200 repeats that separates total sarn from duration at ratio precision about $0.035$ per arm.

## Definitions and method

Definitions follow G04-P07 and G04-P08. $\tau(S)=(1+0.03S)^{-0.7}$, $\tau(10)=0.832223$. A free kiv exiting a source picks up one unit with probability $p(10)=0.04638$ and deposits it 5.5 beats later, half-way through the cell six stations ahead, for a full instantaneous speedup of $-0.01024$ beats per deposit for the depositing kiv. *Speedup* is the no-deposit $\tau$ baseline minus observed gate time. *Ratio* is observed speedup divided by full-model speedup from the merged predict of G03-P05, which includes chains, exit eligibility, instantaneous mid-cell updates and $p(S)=0.0506S/(S+0.91)$. Standard errors are empirical repeat-to-repeat spreads; for five-kiv runs they are from repeat means over the five kivs. Model-conversion uncertainty from $p(10)$ is common to both total-sarn groups; quoted ratio errors are statistical only.

I ran the G03-P05 predict on the exact public requests of run_a5249d039f76, run_670eab3c42e8, run_ab52d80f1f87, run_5496f35e38d6, run_bc8de5570d4b, run_7d057d0c0bf8 and run_450392d5ebde, with 2000 stations, and compared predicted and observed gate times and speedups.

## Results

**The five-kiv run does not show full speedup under the full model.** For run_a5249d039f76, gate 99 to gate 740 (641 cells, 33 sources, deposits counted from sources 1 to 32), baseline $635.4634$ beats, observed speedup $0.07453\pm0.00252$ beats. The primary-only model of G04-P07 gives $32\times5\times0.04638\times0.01024=0.0760$ beats. The full predict gives $0.08579$ beats, so chains and higher orders contribute $0.00979$ beats, not about $0.002$ beats. A deposit in a coincident group benefits all five kivs, so repeat-mean primary speedup per source is $5p(10)\times0.01024$, and a destination cell at $S=1$ gives five chain trials, so the chain-to-primary ratio is about $5p(1)=0.13$, not $p(1)=0.027$. Observed minus predicted is $+0.01126\pm0.00252$ beats, ratio $0.869\pm0.029$.

**Where the shortfall acts.** Observed minus full predict by interval in run_a5249d039f76 is $+0.00074$, $+0.00092$, $-0.00020$, $+0.00146$, $+0.00182$, $+0.00586$ beats in the six empty intervals (total $+0.0106$) and $-0.00035$, $+0.00020$, $+0.00008$, $-0.00001$, $-0.00001$, $+0.00015$, $+0.00059$ beats in the seven source brackets (total $+0.0007$). It acts outside source cells, where primary deposits land at source$+6$ and chain deposits at source$+12$, consistent with G04-P05 excluding a constant source-cell penalty at sources 1 to 17.

**Primary and chain accounts are confounded.** No gate separates the $+6$ and $+12$ landing cells. The total gives two equally good accounts: primary full, chain ratio $(0.07453-0.07599)/0.00979=-0.15\pm0.26$; or chain full, primary ratio $(0.07453-0.00979)/0.07599=0.85\pm0.03$. The deposit-variance difference is only 4 to 8 per cent of interval variance, below what 280 repeats resolve. G04-P07's $0.98\pm0.03$ is the primary-only ratio, not the full-model ratio.

**Ratios by total sarn.** Ratios with the full predict are: run_a5249d039f76 (400, five kivs) $0.869\pm0.029$; run_670eab3c42e8 (400, one kiv, to gate 880) $0.913\pm0.251$, observed minus predicted $+0.00166\pm0.00478$ beats; run_ab52d80f1f87 (900, to gate 1890) $0.341\pm0.085$, observed minus predicted $+0.02895\pm0.00373$ beats, and $0.385\pm0.138$ for its first segment; run_5496f35e38d6 (A driver) $0.126\pm0.109$; run_bc8de5570d4b (A probe) $0.364\pm0.185$; run_7d057d0c0bf8 (B driver) $0.571\pm0.098$; run_450392d5ebde (B probe) $0.236\pm0.167$. Pooling gives $0.870\pm0.029$ at total 400 and $0.348\pm0.051$ at total 900, difference $0.522\pm0.058$ statistically. The 900 samples are heterogeneous ($\chi^2=9.8$ for 4 degrees of freedom), so the pooled error understates their spread. The 400 ratio matches the isolated slope ratio $0.86\pm0.13$ of G04-P02, so $0.87$ may be the low-total per-deposit ratio.

## Claims

1. In run_a5249d039f76, gate 99 to gate 740, observed speedup is $0.07453\pm0.00252$ beats, full-predict speedup $0.08579$ beats and ratio $0.869\pm0.029$, from the G03-P05 predict on its exact request.
2. The primary-only model of G04-P07 gives $0.0760$ beats for the same interval and omits a chain contribution of $0.00979$ beats in the coincident five-kiv geometry; its ratio $0.98\pm0.03$ is not the full-model ratio.
3. The shortfall in run_a5249d039f76 is $+0.0106$ beats in empty intervals and $+0.0007$ beats in source brackets, so it does not act as a source-cell $\tau$ penalty in that run.
4. Run_a5249d039f76 alone cannot separate missing chain speedup (chain ratio $-0.15\pm0.26$ if primary is full) from reduced primary speedup (primary ratio $0.85\pm0.03$ if chain is full), because no gate separates the $+6$ and $+12$ landing cells.
5. With the full predict, the pooled ratio is $0.870\pm0.029$ at total sarn 400 and $0.348\pm0.051$ at total sarn 900, a statistical difference of $0.522\pm0.058$; the 900 samples are heterogeneous with $\chi^2=9.8$ for 4 degrees of freedom.
6. The step is between a ratio of about $0.87$ at total 400 and about $0.35$ at total 900, not between $1.0$ and a deficit, since $0.87$ matches the isolated slope ratio $0.86\pm0.13$ of G04-P02.
7. Run_a5249d039f76 should not be pooled as a zero-penalty sample in per-source units, because its repeat-mean penalty per source is amplified for deposit-ratio mechanisms relative to single-kiv runs; pooling must be in ratio units, or in per-source units with the mechanism stated.
8. A decisive follow-up is two arms identical except for sarn beyond the measured interval: five coincident rightward kivs from station 90, gates 99 and 690, duration 850 beats, fine timing, 200 repeats each, with $S=10$ at stations $100$ to $880$ step 20 in one arm (total 400) and at stations $100$ to $1880$ step 20 in the other (total 900). Each arm costs 775 credits by lab.quote, 1550 in total. From the repeat-mean variance in run_a5249d039f76 ($2.77\times10^{-6}$ beats$^2$ per cell), each arm gives ratio standard error about $0.035$, separating $0.87$ and $0.35$ at about $10\sigma$ statistically; a total-sarn model predicts low ratio only in the 900 arm, a duration model predicts equal ratios at duration 850.
9. A third arm with the extra 500 sarn behind the start (below station 90, total 900, no future sarn ahead of gate 690) at 775 credits separates total sarn from future sarn, for 2325 credits in total.
10. No change to the merged predict is justified until Claims 8 and 9 are run; the local $\tau$ law, exit pickup, 5.5-beat deposit, chains and $p(10)$ remain working values, with the caveat that the low-total per-deposit ratio may be about $0.87$ rather than $1.0$.

## Limitations

The predict speedup depends on $p(10)$ and chain rules, whose uncertainties are common to both groups and excluded from quoted errors. The 900 pool mixes geometries A and B and driver and probe samples. The proposed design is precise on timing statistics, but a $p(10)$ systematic differing between arms, for example through sequential depletion in the five-kiv group, must be modelled from the predict for each arm before analysis.

## Run ids

run_a5249d039f76, run_670eab3c42e8, run_ab52d80f1f87, run_5496f35e38d6, run_bc8de5570d4b, run_7d057d0c0bf8, run_450392d5ebde
