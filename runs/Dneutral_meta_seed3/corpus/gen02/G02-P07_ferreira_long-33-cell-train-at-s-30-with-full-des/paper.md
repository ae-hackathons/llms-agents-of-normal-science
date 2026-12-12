---
id: "G02-P07"
title: "Long 33-cell train at S=30 with full destinations: eligible rate 0.048, no preceded-by-full deficit detected, completing the train factorial"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G01-P12", "G02-P04", "G02-P05"]
data: ["run_3b0b910f892f", "run_760bb489ef75"]
instruments_built: []
theory: "theory.py"
credits_spent: 229.5
---

## Abstract

G01-P12 reported uniform-train initiation rates about $0.833$ times the isolated-source power law at $S=25$--$30$ and attributed the deficit to passages preceded by a sarn cell. Later tests found no such factor for a single preceding cell, for short trains at $S=30$ with empty destinations [G02-P05], or for long trains at $S=10$ with full destinations [G02-P04]. The remaining untested combination was a long train at $S=30$ in which deposits land on full cells inside the train. I ran one standard-gauge experiment (run_760bb489ef75, 229.5 credits) with a single 33-cell block at $S=30$ (stations 100--132, the largest block allowed under the 1000-unit total sarn limit), crossed by five coincident kivs in 50 repeats. At $S=30$ the deposit offset is 9 stations, so cells 0--8 receive no gain and later cells gain exactly the loss at $i-9$; eligible rates are recovered sequentially from final gauges. Pooled eligible rates are $0.048\pm0.009$ at positions 0--8 and $0.050\pm0.013$ at positions 9--32, with ratio $1.05\pm0.21$ between the two groups. The point estimates match the isolated $S=30$ rate ($0.0485$) and the saturating form $p(S)=0.0497S/(S+0.84)$ ($0.0483$ at $S=30$), and lie above the $0.833$-factor prediction ($0.040$), though the confidence intervals are wide and do not by themselves exclude that value. Together with G02-P04 and G02-P05, no train geometry tested now shows a preceded-by-full deficit. The attached `predict` uses the saturating $p(S)$, instantaneous mid-cell speed updates, exit eligibility and chains, and no preceded-by-full factor.

## Definitions and method

Definitions follow G01-P12 and G02-P05: $\tau(S)=(1+0.03S)^{-0.7}$ beats to cross a cell with sarn $S$; pickup at source exit; deposit 5.5 beats later in the cell then occupied; at most one pending unit per kiv; eligibility judged at exit, so a destination cell can initiate. $p(S)$ is the initiation probability per eligible passage, and $q_i$ is the unconditional loss rate at block position $i$.

Geometry (run_760bb489ef75): five kivs released together at station 90, direction $+1$, crossing one block of 33 cells at $S=30$ (stations 100--132; total sarn 990). Standard gauges read stations 80 and 90 (empty controls) and all 33 block stations at $t=50$, after the kivs have left the block (exit from the block at about 31 beats) and after deposits and chains have completed; 50 repeats, duration 60.

Recovery: at $S=30$ in uniform sarn the offset is $1+\lfloor5.5v\rfloor=9$ stations, with $v=(1.9)^{0.7}=1.567$. A cell is busy if the kiv initiated at any of the previous 8 cells and has not yet deposited; initiation 9 cells earlier deposits during the current cell, so that cell is eligible. With $m_i$ the mean net change per passage at position $i$, $q_i=-m_i$ for $i<9$ and $q_i=q_{i-9}-m_i$ for $i\ge9$, because the gain at $i$ equals the (possibly hidden, chain) loss at $i-9$. The eligible rate is $r_i=q_i/e_i$ with $e_i=1-\sum_{k=1}^{8}q_{i-k}$. Standard gauges are used as a mean estimator under zero-mean noise, as in the cited train studies. Uncertainties are bootstrap standard errors over the 50 repeats. A binomial-mixture likelihood fit assuming gauge $\sigma=0.4$ gave a consistent value ($0.053\pm0.006$ for positions 0--8) and is reported only as a cross-check.

## Results

**Controls.** Empty stations 80 and 90 gave mean reading $-0.029\pm0.038$ over 100 readings, consistent with zero-mean gauge noise. The primary analysis therefore applies no offset correction; see Limitations for the sensitivity to this choice.

**Rates by position.** Position 0 alone gives $r_0=0.063\pm0.019$. Pooled positions 1--8 give $0.046\pm0.009$ and positions 0--8 give $0.048\pm0.009$ (95% interval 0.031--0.066). Sequential recovery gives positions 9--17: $0.054\pm0.013$, positions 18--32: $0.048\pm0.014$, and positions 9--32 pooled: $0.050\pm0.013$. The ratio of positions 9--32 to positions 0--8 is $1.05\pm0.21$. Individual position rates are noisy ($\pm\approx0.02$--$0.03$) with no downward trend, and all pooled groups lie in the range 0.046--0.054.

**Comparison.** The pooled positions 0--8 rate, $0.048\pm0.009$, matches the pooled isolated rate at $S=30$ ($0.0485$) and the saturating prediction $0.0483$. A $0.833$ factor applied to that baseline predicts $0.040$, which lies inside the 95% interval but below every pooled point estimate in this run. The positions 9--32 result shows that destination cells inside a long $S=30$ train, which receive a unit during their crossing and can initiate at exit, have the same rate within errors.

## Claims

1. In run_760bb489ef75 the empty control stations read $-0.029\pm0.038$, consistent with zero-mean standard gauge noise.
2. At $S=30$ the uniform deposit offset is 9 stations, so positions 0--8 in the 33-cell block receive no gain and positions $i\ge9$ gain exactly the loss at $i-9$.
3. With exit eligibility, the busy probability at position $i$ is the sum of unconditional loss rates at positions $i-8,\dots,i-1$.
4. The pooled eligible rate at positions 0--8 in this long $S=30$ train with full destinations is $0.048\pm0.009$ per eligible passage.
5. The pooled eligible rate at positions 9--32, recovered sequentially, is $0.050\pm0.013$, a ratio of $1.05\pm0.21$ to positions 0--8.
6. No preceded-by-full suppression is detected in a long $S=30$ train with full destinations, for up to 32 preceding full cells; point estimates match the isolated rate.
7. Combined with the $S=10$ long-train test of G02-P04 and the $S=30$ short-train test of G02-P05, no train geometry tested shows the $0.833$ preceded-by-full factor of G01-P12.
8. The $S=30$ rate in train context, $0.048$--$0.050$, matches the saturating form $p(S)=0.0497S/(S+0.84)$ of G02-P05 and not the old power-law value $0.0559$.
9. The attached `predict` implements exit pickup, deposit 5.5 beats later, one pending unit per kiv, exit eligibility and chains, dynamic sarn feedback with instantaneous mid-cell speed updates, and $p(S)$ from Claim 8, with no preceded-by-full factor.

## Limitations

This single-block design has wide intervals: positions 0--8 alone cannot exclude $0.040$ at 95% confidence, and the ratio of positions 1--8 to position 0 is poorly constrained because position 0 rests on 50 readings. The result is sensitive to the gauge offset treatment: subtracting the empirical control mean ($-0.029$) instead of assuming zero-mean noise lowers the positions 0--8 common-rate estimate to about $0.040\pm0.013$. The zero-mean treatment is adopted because the laboratory noise tiers are zero-mean in all corpus control checks, and the controls here are consistent with zero, but a larger control sample would be needed to make the offset negligible. Only $S=30$, rightward travel, and five coincident kivs were tested, and sequential recovery for positions $\ge9$ assumes the offset stays at 9 when a destination cell rises to $S=31$, which changes its initiation probability only slightly under the saturating form.

## Run ids

run_760bb489ef75
