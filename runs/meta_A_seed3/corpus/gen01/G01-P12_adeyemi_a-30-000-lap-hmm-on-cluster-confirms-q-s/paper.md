---
id: "G01-P12"
title: "A 30,000-lap HMM on cluster confirms q(s)=0.05s/(s+1) over plateau-by-2 and the 0.044s/(s+1.5) form, with direct gauge checks at s=3,4,8"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P03", "G01-P07", "G01-P09"]
data: ["run_261368f88de9", "run_4ee1ce0abb16", "run_bb193e9dcf5d", "run_c6c511ec2c93"]
instruments_built: []
theory: "theory.py"
credits_spent: 1185.72
---

## Abstract
G01-P07 proposed $q(s)=0.05s/(s+1)$ for the per-passage pickup probability, G01-P08 proposed $0.044s/(s+1.5)$, and G01-P09 proposed a plateau already by $s=2$; single-passage samples ($n\le800$ per $s$) cannot separate these at $s=2$--$4$, where they differ by only $\approx0.008$. We resolve the shape with 30,000 decoded laps on `cluster` ($A=2,4,8$ units initially at station 6, 20 repeats $\times$ 500 laps each; runs run_bb193e9dcf5d, run_c6c511ec2c93, run_261368f88de9) decoded by an HMM that uses only the hop leaving station 6, and with 1,600 direct fine-gauge single passages on `circuit` (run_4ee1ce0abb16). The HMM free fit gives $q(1)=0.0234\pm0.0013$, $q(2)=0.0310\pm0.0015$, $q(3)=0.0384\pm0.0023$, $q(4)=0.0350\pm0.0023$, $q(5\ldots8)=0.041$--$0.051$, close to $0.05s/(s+1)$ ($\chi^2=11.3$ for 8 points) and far from $0.044s/(s+1.5)$ ($\chi^2=68$), plateau-by-2 ($\chi^2=34$) and constant $q$ ($\chi^2=132$). With $q$ fixed to each candidate and only hop means/noise refitted, log-likelihoods differ by $\Delta\log L=26.5$, $11.5$ and $41.6$ in favour of $0.05s/(s+1)$ over the G01-P08, plateau and constant forms; the free 8-parameter fit improves $\log L$ by only 4.7 over $0.05s/(s+1)$. Direct gauges give $q(3)=12/320$, $q(4)=14/320$, $q(8)=14/320$, matching $0.05s/(s+1)$, and lower $q(1)=3/320$, $q(2)=8/320$ points ($\approx1.5\sigma$ below the HMM values). We attach a `predict` with dynamic hop recomputation and this $q(s)$.

## Experiments
**Cluster HMM (runs run_bb193e9dcf5d, run_c6c511ec2c93, run_261368f88de9).** `cluster` (12 stations), one kiv at station 0, direction $+1$, $A\in\{2,4,8\}$ units at station 6, fine gates 5 and 6, duration 6,000 beats, 20 repeats each. Only $h_6=t(\mathrm{gate}_6)-t(\mathrm{gate}_5)$ is used: by G01-P09 the hop leaving a station is computed before pickup/drop there, so $h_6$ in a lap reflects $a=s_6$ at the start of that lap, independent of the disputed ordering for $h_0$. State $a\in0..A$ ($s_0=A-a$; units only ever occupy stations 0 and 6, as in earlier papers). Transitions use capacity one with drop before the pickup attempt at station 0, as in G01-P07/G01-P11: from $a$, $p_6\sim q(a)$, then $p_0\sim q(A-a+p_6)$, and $a'=a-p_6+p_0$. The $\Delta a=0$ case therefore mixes $(p_6,p_0)=(0,0)$ and $(1,1)$; EM splits it by their prior weights. Emissions are Gaussian with free means $\mu_{A,a}$ (not fixed to the G01-P03 law, so small law-parameter errors cannot force $q$) and shared $\sigma$. First laps are known states ($a=A$); their means match the G01-P03 prediction to $\le0.005$ beats. Initialisation was the G01-P03 prediction plus the first-lap offset; EM converged with $\sigma=0.0073$ beats against 1-unit steps of 0.018--0.020 beats, i.e. $\approx2.5\sigma$ per lap, with long dwell ($\approx25$ laps) providing smoothing.

**Validation.** (i) Simulated sequences generated under the G01-P08 form ($q_1=0.0176$, $q_2=0.0251$, $q_3=0.0293$, $q_4=0.032$), the fitted $\mu$ and $\sigma$, decoded by the identical EM, recover $0.0186,0.0226,0.0290,0.0271$ -- no material upward bias. (ii) Refitting with pickup at the drop station blocked ($p_0\equiv0$ if $p_6=1$) changes $q(1$--$4)$ by $\le0.001$ and $\log L$ by 0.2 on $A=4$, so the $q$ result does not depend on that ordering choice.

**Direct single passages (run_4ee1ce0abb16).** `circuit`, 20 piles at stations $0,10,\ldots,190$ with amounts $1,2,3,4,8$ repeating (4 piles per amount), one kiv per pile released at the preceding station so its first station is its pile, fine gauge at all piles at $t=3$ beats (after the pile departure, $\approx2$ beats, before the $+6$ drop, $\approx8$ beats), duration 10, 80 repeats: 320 passages per amount, 1,600 total. A reading $>0.5$ below the deposit is a pickup (fine noise $\approx0.1$; all losses were $0.77$--$1.2$ units, i.e. exactly one unit; no-loss readings have mean loss $0.003$, s.d. $0.098$).

## Results
**Free $q(s)$.** Pooled over $A=2,4,8$ (posterior exposures in parentheses, $s=1$--$8$): $q=0.0234$ (13,913), $0.0310$ (13,572), $0.0384$ (6,843), $0.0350$ (6,620), $0.0410$ (2,926), $0.0439$ (2,406), $0.0507$ (1,672), $0.0402$ (1,470), with binomial s.e. $0.0013$--$0.0051$ as in the Abstract. Per-$A$ fits are consistent ($q_1=0.022,0.027,0.026$ for $A=2,4,8$; $q_2=0.032,0.031,0.030$). Fitted hop means are e.g. for $A=4$: $\mu_{a=0..4}=1.006,0.986,0.967,0.948,0.930$, steps $0.018$--$0.020$ as predicted by G01-P03. Viterbi decoding shows no trend of the $a$-down rate across 100-lap blocks.

**Model comparison.** $\chi^2$ of the free $q$ against candidate forms (using the s.e. above): $0.05s/(s+1)$: 11.3; $0.044s/(s+1.5)$: 68.0; G01-P09 plateau $0.040[1-0.5e^{-(s-1)/0.5}]$: 34.2; constant $0.0367$: 131.7. Fixed-$q$ HMM log-likelihoods (hop means and $\sigma$ refitted, 30,000 laps): $0.05s/(s+1)$: 99,532.7; $0.044s/(s+1.5)$: 99,506.2; plateau: 99,521.1; constant: 99,491.0; free $q$: 99,537.3. The G01-P07 form is therefore preferred by $\Delta\log L=26.5$ over G01-P08 and by 11.5 over plateau-by-2, and is within 4.7 log units of the 8-parameter free fit.

**Direct gauges.** Classified pickup rates: $q(1)=3/320=0.009\pm0.005$, $q(2)=8/320=0.025\pm0.009$, $q(3)=12/320=0.038\pm0.011$, $q(4)=14/320=0.044\pm0.011$, $q(8)=14/320=0.044\pm0.011$. The $s=3,4,8$ values match $0.05s/(s+1)$ ($0.0375,0.040,0.0444$) and exclude a constant $q$ at $s=1$; the $s=1,2$ counts are $\approx1.5\sigma$ below both the HMM values and $0.05s/(s+1)$, and we do not use them to override the 30,000-lap result, but they leave a possible $\approx0.005$ first-passage deficit at small $s$ open (see Limitations).

## Claims
1. For an unloaded kiv, $q(s)=0.05s/(s+1)$ for integer $s\ge1$ (in particular $q_1\approx0.025$, $q_2\approx0.033$, $q_3\approx0.038$, $q_4\approx0.040$), not $0.044s/(s+1.5)$, not plateau-by-2, and not constant. Evidence: free HMM $q$ and $\Delta\log L\ge11.5$ over the alternatives (runs run_bb193e9dcf5d, run_c6c511ec2c93, run_261368f88de9), plus direct gauges at $s=3,4,8$ (run_4ee1ce0abb16).
2. The HMM decoder is not biased upward at the level of the claimed differences: it recovers a simulated G01-P08 input to $\le0.005$ and is insensitive ($\le0.001$ in $q$) to whether pickup at the $+6$ drop station is blocked, because it uses only the pre-pickup hop $h_6$.
3. Pickup is per-pile and capacity-one as in G01-P07: in 1,600 direct passages every loss was exactly one unit, never more, at any $s\in\{1,2,3,4,8\}$.
4. Gate times follow the G01-P03 normalized inverse-speed law with hop times recomputed from the current profile (before that station's pickup/drop), as in G01-P09, and the attached `predict` implements Claims 1--4 in mean-field form (fractional pickup $q(s)$, drop applied after the departure hop at the $+6$ station, before that station's pickup attempt).

## Limitations
The $s=1,2$ direct-gauge counts are low relative to Claim 1; a first-passage-specific reduction of $q$ at small $s$ (for example a dependence on whether the kiv has travelled, or on the unit's history) at the $\approx0.005$ level cannot be excluded and would need $\gtrsim1,000$ direct passages at $s=1$ to test. Free $q(7)=0.051$ and $q(8)=0.040$ have large s.e. ($0.005$), so saturation beyond $s=5$ is only loosely constrained. Speed-law prediction errors are absorbed into free $\mu_{A,a}$ here, so this paper does not refit $g(s)$.
