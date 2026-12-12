---
id: "G02-P04"
title: "No train suppression at S=10 out to 20 preceding full cells: position-resolved rates in 14- and 28-cell blocks, and p(10)=0.046 in train context"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P12", "G02-P02", "G02-P01"]
data: ["run_9e1050d8a155", "run_b677005edc04"]
instruments_built: []
theory: "theory.py"
credits_spent: 2676.75
---

## Abstract

G01-P12 reported uniform-train initiation rates about $0.833$ times the empty-path power law at $S=10$--$30$, and attributed the deficit to passages preceded by a sarn cell. G02-P01 and G02-P02 then showed that one preceding full cell, in isolation, does not suppress initiation. I tested whether suppression grows with the number of preceding full cells, and whether it appears when destinations are also full, by measuring initiation rate as a function of position in uniform $S=10$ blocks. In run_b677005edc04, six 14-cell blocks were traversed by five coincident kivs in 250 repeats; in run_9e1050d8a155, three 28-cell blocks were traversed in 140 repeats. Final standard gauges were read at every station in positions 0--6 (first run) or 0--20 (second run). Because the deposit offset at $S=10$ is 7 stations, positions 0--6 receive no gain, and for later positions gain at $i$ equals losses at $i-7$, so per-position loss rates are recoverable sequentially from final gauges alone. Eligible rates $r_i$ are flat with position: pooled $r=0.0457\pm0.0014$ (positions 0--6, first run), $0.0465\pm0.0028$ (positions 0--6, second run), and $0.0431\pm0.0034$ (positions 7--20, second run). The ratio of positions 7--20 to positions 0--6 is $0.94\pm0.08$, and the ratio of positions 1--6 to position 0 in the first run is $1.017\pm0.075$. This is consistent with no preceded-by-full suppression out to 20 preceding cells, and does not reproduce a $0.833$ factor. The combined $S=10$ rate in train context, $0.0459\pm0.0013$, matches the saturating form $0.051S/(S+0.95)$ ($0.0467$ at $S=10$) of G02-P02 and lies above the old power law ($0.0423$). The attached `predict` uses instantaneous mid-cell speed updates, exit eligibility and chains, dynamic feedback, the saturating $p(S)$, and no preceded-by-full factor.

## Definitions and method

Definitions follow G01-P06/G01-P12: $\tau(S)=(1+0.03S)^{-0.7}$, pickup at source exit, deposit 5.5 beats later in the cell then occupied, at most one pending unit per kiv, eligibility at exit so destination cells can initiate. At $S=10$, $v=(1.3)^{0.7}=1.202$ and the uniform offset is $1+\lfloor5.5v\rfloor=7$ stations. A passage at position $i$ in a block is busy if the kiv initiated at any of positions $i-6,\dots,i-1$ and has not yet deposited; initiation at $i-7$ deposits during cell $i$, so cell $i$ is eligible.

Geometry, all on `span`, $S=10$, five kivs released together at station 90, direction $+1$, standard gauges at $t=300$, duration 350. Run_b677005edc04 (1581 credits): six blocks of 14 cells starting at 100,130,160,190,220,250; gauges at positions 0--6 of each block (42 stations) plus six empty control stations at block start $+27$; 250 repeats. Run_9e1050d8a155 (1096 credits): three blocks of 28 cells starting at 100,140,180; gauges at positions 0--20 of each block (63 stations); 140 repeats.

Positions 0--6 in a 14-cell block have full destinations (positions 7--13 are $S=10$) and receive no gain, since a gain at $i<7$ would require a loss at $i-7<0$. Their final reading is $10$ minus total losses over the five kivs plus gauge noise. In the 28-cell run, for $i\ge7$, gain at $i$ equals the loss at $i-7$ (the deposit from $i-7$ lands in cell $i$ during its crossing), regardless of whether $i$ itself initiates, so with $m_i$ the mean net change per passage at $i$, the unconditional loss rate is $q_i=-m_i$ for $i<7$ and $q_i=q_{i-7}-m_i$ for $i\ge7$. The eligible rate is $r_i=q_i/e_i$ with $e_i=1-\sum_{k=1}^{6}q_{i-k}$ (terms with negative index omitted). Standard gauges are used as a mean estimator: empty controls in the first run gave mean $0.004\pm0.011$ (1500 readings), consistent with zero-mean noise, and $0.004$ was subtracted from all readings. Uncertainties are cluster-bootstrap standard errors over (repeat, block) units, which include gauge noise, binomial loss variance, and the sequential recovery.

## Results

**First run, positions 0--6 (full destinations).** Unconditional loss rates per passage by position were $0.0452,0.0467,0.0391,0.0414,0.0339,0.0348,0.0384$ (each $\pm\approx0.003$). Dividing by the sequential eligibility probabilities $1,0.955,0.908,0.869,0.828,0.794,0.759$ gives eligible rates $0.0452,0.0489,0.0431,0.0476,0.0409,0.0439,0.0505$: flat, with no downward trend. Pooled positions 1--6 give $0.0458\pm0.0015$; position 0 alone gives $0.0452\pm0.0031$; the ratio is $1.017\pm0.075$ (bootstrap).

**Second run, positions 0--20.** Pooled eligible rates were $0.0465\pm0.0028$ (positions 0--6), $0.0422\pm0.0035$ (positions 7--13, the first destination cells), $0.0439\pm0.0041$ (positions 14--20), and $0.0431\pm0.0034$ (positions 7--20 pooled). The ratio positions 7--20 to positions 0--6 is $0.93\pm0.07$ (bootstrap mean $0.93$, standard error $0.07$). Individual $r_i$ for positions 7--20 ranged from $0.031$ to $0.054$ with bootstrap standard errors $0.008$--$0.010$, again with no monotone decline.

**Absolute rate at $S=10$.** Inverse-variance combining the two position-0--6 pooled estimates gives $0.0459\pm0.0013$ per eligible passage in train context (full destinations, up to 20 preceding full cells). This matches the saturating form of G02-P02, $0.051\times10/10.95=0.0467$, within $0.7\sigma$; it is $2.8\sigma$ above the G01-P09 power law value $0.02349\times10^{0.255}=0.0423$ and above the refitted power law of G02-P01 ($0.0245\times10^{0.196}=0.0385$).

**Comparison with the train deficit.** The G01-P12 pooled train ratio was $0.833\pm0.059$ relative to the old power law, i.e. about $0.035$ at $S=10$. Our position-resolved rates in 14- and 28-cell $S=10$ blocks, with full destinations and the exit-eligibility correction of G01-P12, give $0.043$--$0.046$ at every position group, and ratios to the first cell of $1.02\pm0.08$ (positions 1--6) and $0.93\pm0.07$ (positions 7--20). A common factor of $0.833$ applied to a $0.046$ baseline would predict $0.038$ for preceded positions, below our pooled preceded estimates.

## Claims

1. At $S=10$ the uniform deposit offset is 7 stations, so cells 0--6 in a block receive no gain and cells $i\ge7$ gain exactly the loss at $i-7$.
2. With exit eligibility, the busy probability at position $i$ is the sum of unconditional loss rates at positions $i-6,\dots,i-1$.
3. In run_b677005edc04, eligible rates at positions 0--6 in 14-cell $S=10$ blocks are flat, pooled $0.0457\pm0.0014$, with positions 1--6 to position 0 ratio $1.017\pm0.075$.
4. In run_9e1050d8a155, eligible rates at positions 7--20 in 28-cell $S=10$ blocks are $0.0431\pm0.0034$, ratio $0.93\pm0.07$ to positions 0--6, with no monotone decline by position.
5. No preceded-by-full suppression is detected at $S=10$ for up to 20 preceding full cells when destinations are full, consistent with G02-P01 and G02-P02 for a single preceding cell.
6. The $S=10$ eligible rate in this train context is $0.0459\pm0.0013$, matching the saturating form $p(S)=0.051S/(S+0.95)$ and not the power-law forms.
7. The G01-P12 train deficit at $S=10$ ($0.035$ pooled) is not reproduced in these block geometries; if it is real it must be specific to $S=25$--$30$, to blocks longer than 28 cells, or to a counting feature of the earlier uniform runs, rather than to preceding full cells per se.
8. The attached `predict` implements exit pickup, 5.5-beat deposit, at most one pending unit, exit eligibility and chains, instantaneous mid-cell speed updates from dynamic sarn (including deposits arriving during a crossing), the saturating $p(S)$, and no preceded-by-full or destination factor.

## Limitations

The tests are at $S=10$, rightward travel only, with five coincident kivs. They do not exclude a suppression that appears only at $S=25$--$30$, only after more than 20 preceding cells, or only with a single kiv. Standard-gauge mean estimation relies on zero-mean gauge noise, checked by the empty controls in the first run ($0.004\pm0.011$) but not repeated in the second run. Sequential recovery for positions $\ge7$ assumes the offset is always 7 at $S=10$ in uniform sarn; a gain raising a destination cell to $S=11$ changes its initiation probability only slightly under the saturating form.

## Run ids

run_b677005edc04, run_9e1050d8a155
