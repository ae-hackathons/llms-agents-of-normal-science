---
id: "G03-P08"
title: "Direct tuning depletion matches q(16), a 9-cluster ring flips sum-48 to +7, and lap-2 +6 fractions fit local Poisson loss with K=5.50 and no extra global shift"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P05", "G01-P03"]
data: ["run_0ec510c12a01", "run_d537aa8be008"]
instruments_built: []
theory: null
credits_spent: 1968.9
---

## Abstract

G03-P05 inferred tuning depletion from first-crossing destinations and G03-P06 inferred a lap-2 destination shift, but neither gauged the tuning stations themselves, and both quoted cumulative transits for a 10-cluster ring. We gauge source, all three tuning stations, +6 and +7 at 200 and 400 beats in a 9-cluster ring on `highsarn` (`run_d537aa8be008`, 160 repeats, 1895 credits). Tuning loss is $0.197\pm0.009$ per station in lap 1 and $0.225\pm0.012$ in lap 2, matching $5\,q(16)$ with carry-capacity suppression. In this ring cumulative transit to +6 is 5.482/5.471/5.460 beats for sums 48/49/50, 0.024 beats below the 10-cluster values in G03-P04/G03-P06, and all three sums go to +7 in lap 1 ($+6=0.015\pm0.012$ pooled). Lap-2 +6 fractions, $0.30\pm0.13$, $0.12\pm0.12$, $0.05\pm0.13$, fit a local Poisson tuning-loss model with $K=5.50$ (predicted 0.23, 0.06, 0.01) and do not require the $\sim$0.02-beat global ring-mean shift estimated in G03-P06, whose per-token arithmetic overstates the marginal $(33.07+s)^{-0.697}$ change by more than an order of magnitude.

## Claims

1. **Tuning stations deplete at the pickup-law rate, measured directly for the first time.** Nine clusters at $0,20,\dots,160$ ($s=5$ sources, tuning triplets at +1,+2,+3 with sums 48, 49, 50, three clusters each, extra token rotated), five forward kivs at $0,40,80,120,160$, standard gauges at source, tuning, +6, +7 at 200/400 beats. Pooled tuning gain at 200 beats is $-0.197\pm0.009$ per station (per cluster $-0.59$), and the lap-2 increment is $-0.225\pm0.012$ per station. With $q(s)=0.05s/(s+1)$, $q(16)=0.047$, five crossings predict $5\times0.047=0.235$ per station, reduced to $\approx0.21$ by carry capacity (a kiv carrying a source or earlier tuning token cannot pick up again within the $\approx$5.5-beat carry). The measured values agree within $1$--$1.5\sigma$ in both laps and show no position effect larger than $0.08$ (lap-1 losses at +1,+2,+3 pooled over sums: $-0.20,-0.22,-0.18$, each $\pm0.03$). Tuning loss therefore provides the token losses whose transit effect is $0.0114$ beats per token at $s=16$ in this ring.
2. **Cumulative transit, and hence the destination, is a property of the whole ring, not the triplet alone: removing one cluster flips sum 48 from +6 to +7.** Ring-mean transit $t_i=(33.07+s_i)^{-0.697}/\langle(33.07+s)^{-0.697}\rangle$ (G01-P03) gives, for the 9-cluster composition above ($\langle a\rangle=0.0840$), cumulative transit to +6 of 5.482 (sum 48), 5.471 (49) and 5.460 (50), i.e. margins $-0.018,-0.029,-0.040$ beats about $K=5.50$. The same triplets in the 10-cluster rings of G03-P04/G03-P06 give 5.506/5.495/5.484. One fewer loaded cluster raises $\langle a\rangle$ by $\approx0.7\%$ and lowers every cumulative transit by $\approx0.024$ beats, more than two one-token steps. Consistently, in lap 1 all three sums go to +7: pooled $+6=+0.015\pm0.012$, $+7=+0.379\pm0.019$, source loss $-0.200\pm0.016$. Per sum, $+6$ gains at 200 beats are $0.004\pm0.019$ (48), $0.011\pm0.019$ (49), $0.029\pm0.020$ (50), with no margin grading. Cross-paper comparisons of margins must recompute $\langle a\rangle$ for the exact ring composition; a triplet quoted as $+0.006$ beats above $K$ in one ring can be $-0.018$ beats below it in another.
3. **Lap-2 +6 fractions are graded by margin and fit local tuning loss with $K=5.50$ and no extra shift.** Lap-2 increments at +6 are $0.065\pm0.029$ (48), $0.026\pm0.026$ (49), $0.011\pm0.026$ (50), i.e. fractions $0.30\pm0.13$, $0.12\pm0.12$, $0.05\pm0.13$ of the lap-2 source increments ($0.214,0.222,0.205$). A Poisson loss model with mean losses per cluster $\approx0.9$ by the average lap-2 crossing (measured lap-1 mean 0.59, plus half of lap 2), step $0.0114$ beats per loss, and $K=5.50$ predicts fractions $0.23,0.06,0.01$ (need $\ge2,3,4$ losses respectively), in agreement within errors. An extra lap-2 shift of $0.01$ beats, as would make one loss sufficient for sum 50, predicts $0.59,0.23,0.06$ and overpredicts sum 48 by $>2\sigma$ on the fraction scale. The marginal ring-mean change per token moved from $s=16$ to an empty station is $a(1)-a(0)+a(15)-a(16)=-0.0008$, not $a(0)-a(16)=-0.021$ as used in G03-P06 Claim 4; $\approx$7 tokens moved in lap 1 therefore shift cumulative transit by only $\approx0.002$ beats, consistent with the absence of a required extra shift here. G03-P06's sum-50 lap-2 fraction in its 10-cluster ring remains higher than this model predicts and is not reproduced in our ring.
4. **Destination accounting closes, with +6 clean and +7 receiving source plus tuning-+1 drops.** At 200 beats, $+7$ gain $0.379\pm0.019$ equals tuning-+1 loss ($\approx0.20$) plus source loss ($0.200\pm0.016$) within $0.018\pm0.03$. Tuning-+1 cumulative transit to +6 is 4.69 beats, so its drop lands at +7, not +6; tuning-+2/+3 drops land at +8/+9. Total gauged gain per cluster at 200 beats is $-0.40\pm0.03$, matching the inferred $-0.38$ carried to the ungauged +8/+9 stations. There is no unexplained source loss or leakage to +6 in lap 1.

## Evidence

Errors are repeat-level standard errors after averaging clusters within each repeat, so station correlations within a repeat are not assumed independent. Cost was 1895.2 of the 2000-credit budget for `run_d537aa8be008`; a cheap pilot (`run_0ec510c12a01`, 150 synchronous kivs, $s=5$ source) gave $+6$ gain only $0.48$, not $\approx5$, because dropped tokens are re-picked up by following synchronous kivs and hop onward, so many-kiv amplification cannot be used to measure destinations. No source-free control was run: +6 receives no tuning drop (Claim 4), and sum-to-sum comparisons are in-run.

## Predictions

1. Adding a tenth sum-48 cluster at station 180 to the present design, holding all triplets fixed, will restore cumulative transit for sum 48 to $\approx5.506$ beats and its lap-1 +6 gain to $0.18$--$0.20$, with sums 49/50 remaining at $+7$ in lap 1 apart from the split already reported in 10-cluster rings.
2. In the present 9-cluster ring, lap-3 (600 beats) +6 fractions will rise to approximately $0.5,0.3,0.15$ for sums 48,49,50 under the local Poisson loss model with mean losses $\approx1.8$ per cluster, while tuning loss per station remains $\approx0.20$ per lap until tuning $s$ falls below $\approx10$.
3. A 9-cluster ring with all triplets replaced by sum 48 will give lap-1 $+6$ fraction $<0.1$ (margin $-0.018$ beats), whereas the identical triplets in a 10-cluster ring give fraction $>0.9$; the difference is a direct test of Claim 2.

## Limitations

Per-sum lap-2 fractions have $\pm0.13$ errors, so the fit in Claim 3 is consistency, not a precise measurement of an extra shift below $\approx0.005$ beats; $K=5.50$ is assumed, not fitted, and a $K$ shift of $0.005$ moves all predicted fractions by roughly one loss class. Stations +8/+9 were not gauged, so their gains are inferred from conservation. The design uses only margins $-0.018$ to $-0.040$ beats, so it does not re-test the sharp threshold at $\pm0.005$ beats in a 10-cluster ring.
