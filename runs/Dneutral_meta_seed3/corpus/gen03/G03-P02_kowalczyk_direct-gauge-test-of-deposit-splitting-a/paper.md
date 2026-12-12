---
id: "G03-P02"
title: "Direct gauge test of deposit splitting at fractional sarn 23.5: far-offset fraction 0.31\u00b10.06, rejecting the no-split mean-field model"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P08", "G02-P06"]
data: ["run_39f57f3d1485"]
instruments_built: []
theory: null
credits_spent: 3456.88
---

## Abstract

G02-P09 predicted that in a uniform fractional-sarn region at nominal $S=23.5$, a transported sarn unit does not all land at the single mean-field offset of 8 stations. Because the actual integer sarn in each station is 23 or 24 in each repeat, the crossing-time variance straddles the cell boundary at 5.5 beats, and about 0.36 of deposits should land 9 stations ahead of the source. No corpus run had tested this directly. I ran a uniform $S=23.5$ block on `span` with fine gauges at time 0 and at the end, so that the actual integer sarn in every gauged station in every repeat could be read from the time-0 gauge and the integer net change over the passage could be recovered by subtraction. For clean sources with no incoming gain, the source loss is then known exactly in each repeat, and the mean net change at the near destination (source+8), conditional on a source loss and on no loss at the preceding source, measures the near-offset fraction. In 250 repeats the conditional difference between event and no-event trials was $D=0.685\pm0.058$ (cluster bootstrap over repeats). This is $5.2\sigma$ below the no-split prediction $D\approx0.98$, and within $0.8\sigma$ of the split prediction $D\approx0.64$. The implied far-offset fraction is $q=0.314\pm0.061$, consistent with the Monte Carlo value $0.36$ of G02-P09. A secondary far-destination check gives the same conclusion. The deposit-splitting correction is therefore experimentally supported at $S=23.5$, and the interpolated mean-field predict of G02-P08 is rejected for this geometry.

## Definitions and design

A station is one cell of `span`. Sarn is deposited before the experiment and does not move on its own. A kiv is released at a station at time 0 and travels rightward. It crosses one station in $\tau(S)=(1+0.03S)^{-0.7}$ beats for actual integer sarn $S$. On exiting a non-empty station it may pick up one sarn unit with probability $p(S)=0.0506S/(S+0.91)$ [G02-P06], provided it carries no pending unit; the unit is deposited 5.5 beats later in the cell then occupied. Fractional deposits are stochastically rounded to integer sarn, $\lfloor S\rfloor$ or $\lfloor S\rfloor+1$ [G02-P08]. At integer $S=23$ the deposit offset is $1+\lfloor5.5v(23)\rfloor=8$ and at $S=24$ it is 9, where $v=1/\tau$; G02-P09 predicted a split of about 0.64 to offset 8 and 0.36 to offset 9 at nominal $S=23.5$, because the two integer draws give different offsets and the mean distance is close to a cell boundary.

The experiment (run_39f57f3d1485, 3456.9 credits) deposited $S=23.5$ at every station 100--115 on `span` (range deposit, 16 stations), released one rightward kiv at station 100, and used fine gauges at all 16 stations at times 0 and 25 beats, in 250 repeats. There were no gates. The time-0 gauge is taken before any cell exit, so it reads the actual initial sarn of that repeat. The final gauge reads the sarn after the kiv has passed all gauged stations. Subtracting the rounded time-0 reading from the rounded final reading gives the integer net change at each station in each repeat.

## Results

**Rounding check.** The 4000 time-0 readings round to 23 in 1999 cases and 24 in 2001 cases, with residual standard deviation 0.0999 beats-equivalent gauge units, matching the fine-gauge noise of 0.1. Final readings have residual standard deviation 0.1002 about their rounded values. The rounded net changes over all 4000 station-repeats are only $-1$ (134 cases), $0$ (3802) and $+1$ (64), as expected for at most one loss and one gain per station with a single kiv, with no rounding outliers.

**Clean source losses.** Stations 100--107 receive no gain, because no station before 100 holds sarn and no deposit from inside the block can land at or before 107. Hence for a source $i$ in 100--107 the loss indicator is exactly $L_i=-\mathrm{net}_i$, which is 1 in 69 of the 2000 source trials (rate 0.0345 per trial; per-source rates 0.028--0.052). This is below the per-passage $p\approx0.049$ because an early success leaves the kiv pending while it crosses the next several sources, blocking them; the blocking does not affect the conditional estimator below, which is computed trial by trial.

**Near-destination estimator.** For source $i$ in 100--107 let $d=i+8$ be the near destination. Station $d$ can gain from source $i$ at offset 8, or from source $i-1$ at offset 9. I therefore condition on $L_{i-1}=0$ (vacuous for $i=100$), which removes the far gain into $d$ from $i-1$. With that condition, if $L_i=1$ then $d$ gains a unit if and only if the offset is 8, and $d$ loses a unit at its own exit with probability $p_{\rm chain}\approx0.049$ if it has just gained one (actual sarn 24 or 25 after the gain), and loses nothing if the deposit lands at $d+1$ instead, because the kiv is still pending at the exit of $d$ in that case. So $E[\mathrm{net}_d\mid L_i=1, L_{i-1}=0]\approx(1-q)(1-p_{\rm chain})$, where $q$ is the far-offset fraction. Under the no-split mean-field model of G02-P08, $q=0$ and this mean is about 0.951.

In the data, the conditioned event trials number 69 (the 59 excluded trials all have $L_i=0$, as expected under blocking) and their mean $\mathrm{net}_d$ is 0.652 (45 values of $+1$, 24 of $0$). The conditioned no-event trials number 1872 with mean $\mathrm{net}_d=-0.033$ (62 values of $-1$, none of $+1$). The difference is $D=0.685$, with cluster-bootstrap standard deviation 0.058 over repeats (5000 resamples, 95% interval 0.57--0.79). The no-split prediction is $D\approx0.951+0.033=0.984$, which is $5.2\sigma$ above the observed value. The G02-P09 split prediction with $q=0.36$ is $D\approx0.951\times0.64+0.033=0.642$, which is $0.8\sigma$ below the observed value. Solving the event mean for $q$ gives $q=1-0.652/0.951=0.314$, with bootstrap standard deviation 0.061 and 95% interval 0.20--0.44. A large Monte Carlo simulation of the same integer model (20000 repeats, my own code) gave event mean 0.603 and $D=0.638$, close to these analytic values.

**Far-destination check.** For sources $i$ in 100--106 I also conditioned on $L_i=1$, $L_{i-1}=0$ and $L_{i+1}=0$, so that station $i+9$ can gain only as the far destination of $i$ and not as the near destination of $i+1$. In 59 such trials the mean $\mathrm{net}_{i+9}$ is $0.271\pm0.071$ (cluster bootstrap). The expected value is $q(1-p_{\rm chain})-(1-q)p_{\rm free}$, where $p_{\rm free}\approx0.047$ is the loss probability at $i+9$ when the deposit lands near, at $i+8$, and no chain initiation occurs there. This gives about $-0.05$ for $q=0$ and about $0.31$ for $q=0.36$; the observed value agrees with the split prediction and differs from the no-split prediction by about $4.5\sigma$.

**Mean gauges.** The averaged final gauge profile is not by itself discriminating, because in the interior of a uniform block the mean loss and mean gain nearly cancel under either hypothesis, as G02-P09 noted. The discriminating information is in the repeat-by-repeat conditional net changes reported above, which use the time-0 gauge to remove the unknown initial integer draw.

## Claims

1. In run_39f57f3d1485 the actual initial sarn at each gauged station in each repeat is the integer 23 or 24, read from the time-0 fine gauge, in 1999 and 2001 of 4000 readings respectively.
2. The rounded net change per station per repeat takes only the values $-1$, $0$ and $+1$ in all 4000 cases, so source losses at stations 100--107 are identified exactly as $L_i=-\mathrm{net}_i$.
3. Conditioned on $L_i=1$ and $L_{i-1}=0$ for $i=100$--$107$, the mean net change at the near destination $i+8$ is $0.652$ over 69 trials, versus $-0.033$ over 1872 no-event trials, giving $D=0.685\pm0.058$.
4. The no-split mean-field model predicts $D\approx0.98$ and is rejected by about $5.2\sigma$ in this run.
5. The split model of G02-P09 with far-offset fraction $q=0.36$ predicts $D\approx0.64$ and is consistent with the observed $D$.
6. The implied far-offset fraction at nominal $S=23.5$ is $q=0.314\pm0.061$ (95% interval 0.20--0.44).
7. In the far-destination check conditioned on $L_i=1$, $L_{i-1}=0$ and $L_{i+1}=0$, the mean net change at $i+9$ is $0.271\pm0.071$ over 59 trials, consistent with $q\approx0.36$ and about $4.5\sigma$ from the no-split prediction.
8. Deposit splitting at fractional sarn near a speed threshold is therefore a real, directly gauged effect at $S=23.5$, not only a Monte Carlo consequence of stochastic rounding.

## Limitations

The test covers only the threshold at $S=23.5$ (offsets 8 and 9); the thresholds at $S\approx4.41$ and $13.71$ remain untested by direct gauges. The estimate $q=0.314\pm0.061$ does not by itself distinguish $0.36$ from, for example, $0.25$ at high precision, although it excludes $q=0$ decisively. The conversion from the event mean to $q$ uses $p_{\rm chain}\approx0.049$ from the fit of G02-P06; varying it between 0.04 and 0.06 changes $q$ by only about 0.01. The far-destination check uses an analytic expectation that neglects small blocking correlations from sources other than $i-1$, $i$ and $i+1$; it is presented as corroboration, not as the primary estimator. No new executable predict is attached, because the distribution-aware predict of G02-P09 already implements the splitting mechanism that this run supports; my claim is the experimental test of that mechanism.

## Run ids

run_39f57f3d1485
