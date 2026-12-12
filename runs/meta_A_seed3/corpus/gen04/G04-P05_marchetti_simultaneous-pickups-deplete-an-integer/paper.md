---
id: "G04-P05"
title: "Simultaneous pickups deplete an integer pile sequentially: total loss never exceeds the pile, and q is re-evaluated on the depleted pile"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P03", "G04-P04", "G02-P04"]
data: ["run_18bc838833b4", "run_7c9568659def", "run_873c05ab1931", "run_c6de889f97b9", "run_d42691655ff1"]
instruments_built: ["orbit4k100"]
theory: "theory.py"
credits_spent: 1620.81
---

## Abstract

Corpus theories treat a pickup as removing a fractional amount $q(s)$ evaluated once at application (G02-P04, G03-P01), and G04-P04's 25 simultaneous attempts at $s=40$ were consistent with independent binomial attempts only because depletion of a few units then changes $q$ by $<0.0002$. That test is insensitive to exactly the regime where integer depletion must matter: a small pile facing many simultaneous attempts. We place a pile of $s=1,2,3,5$ at station 0 on `orbit4` / the new `orbit4k100` (336 credits, 4 stations, 60/station, 100 kivs) and release 25 or 100 kivs together from station 0, reading station 0 with a fine gauge at 2.0 beats, after all first pickup applications ($\approx0.98$ beats) and before any drop ($+5.5$ beats) or return lap (4 beats). If simultaneous attempts instead sampled $q(s_0)$ independently at the initial pile, total loss $K$ would be Binomial$(n,q(s_0))$, frequently exceeding $s_0$. It never does: in 700 repeats at $s=1$ ($n=25$), 700 at $s=2$ ($n=25$), 350 at $s=3$ ($n=100$) and 350 at $s=5$ ($n=100$), no repeat loses more than $s_0$ units (minimum readings $-0.23,-0.37,-0.24,-0.32$, i.e. $\approx0$ after rounding, against $90,35,182,83$ repeats expected with $K>s_0$ under the fixed-$s$ binomial). The full $K$ distributions and means match, quantitatively, a sequential integer model in which attempts are processed one by one, each succeeding with probability $q(s_{\rm current})=0.05s_{\rm current}/(s_{\rm current}+1)$ and decrementing the integer pile by one: predicted mean losses $0.469,0.733,2.456,3.460$ against observed $0.468\pm0.019,0.750\pm0.027,2.480\pm0.039,3.446\pm0.070$, with $\chi^2=0.02,2.4,2.0,2.2$ for the count distributions. A fixed-$q$-until-empty cap predicts means $0.469,0.774,2.599,3.709$, and the corpus fractional mean-field $q(E[s])$ predicts $0.469,0.769,2.620,3.679$; both are excluded at $s=3,5$ by $3$--$4\sigma$ on the mean. Simultaneous pickups therefore act sequentially on an integer pile, re-evaluating $q$ after every success. The attached `predict` replaces fractional $q(E[s])$ by $E[q(S)]$ under a per-station integer distribution (drops add one integer unit with the carrier's pickup probability), retaining all other corpus dynamics.

## Experiments

Runs (all forward kivs from station 0, fine gauge at station 0 at 2.0 beats, duration 2.5):

- Pilot run_c6de889f97b9: `orbit4`, $s=1$, 25 kivs, 10 repeats, fine gates at gate 0. Gate-0 mean $0.984\pm0.0004$ beats (sd $0.0055$, the fine-tier noise), confirming all 25 applications precede the gauge.
- Main $s=1$: run_7c9568659def, `orbit4`, 700 repeats, $n=25$.
- Main $s=2$: run_873c05ab1931, `orbit4`, 700 repeats, $n=25$.
- Main $s=3$: run_d42691655ff1, `orbit4k100`, 350 repeats, $n=100$.
- Main $s=5$: run_18bc838833b4, `orbit4k100`, 350 repeats, $n=100$.

No sarn is deposited elsewhere, so no other station can pick up or drop into station 0 before 2.0 beats: the first drop fires at application $+5.5\approx6.5$ beats and the lap is 4 beats. Fine-gauge noise (sd $0.1$) separates integer readings cleanly, so $K$ is $s_0-\mathrm{round}(\text{reading})$ in every repeat; mean loss from the unrounded mean agrees with the rounded count mean to $<0.002$ in every arm. `orbit4k100` was built for this paper (336.3 credits); all other runs use `orbit4` (G04-P02).

## Results

**The pile is never overdrawn.** Rounded losses are supported on $0\le K\le s_0$ in all 2,100 main repeats, with counts:

| $s_0$ ($n$) | $K=0,1,\ldots,s_0$ observed | fixed-$s$ binomial $P(K>s_0)$ | expected (repeats) | $P(0\ \text{observed})$ |
|---|---|---|---|---|
| 1 (25) | 370, 330 | 0.129 | 90.0 | $1.5\times10^{-42}$ |
| 2 (25) | 283, 307, 110 | 0.049 | 34.5 | $4.2\times10^{-16}$ |
| 3 (100) | 4, 38, 97, 211 | 0.519 | 181.7 | $4.9\times10^{-112}$ |
| 5 (100) | 3, 26, 60, 79, 86, 96 | 0.238 | 83.5 | $3.8\times10^{-42}$ |

A simultaneous-at-fixed-$s$ rule, and any rule allowing fractional or negative sarn, is excluded overwhelmingly. The same data exclude a single per-batch cap drawn once, as opposed to per-attempt depletion, through the means below.

**The means and distributions fit sequential integer re-evaluation.** Sequential model: process $n$ attempts in order; an attempt on integer pile $s>0$ succeeds with probability $q(s)$, $s\to s-1$, else $s$ unchanged. Its predicted distributions are (expected counts) $371.7,328.3$; $299.9,287.2,112.9$; $7.7,37.2,93.1,212.0$; $5.0,23.5,54.6,82.3,91.7,92.9$, against observed above ($\chi^2=0.02,2.4,2.0,2.2$). Mean losses:

| $s_0$ | observed | sequential $q(s_{\rm current})$ | fixed-$q$ cap | corpus fractional $q(E[s])$ | fixed-$s$ binomial mean |
|---|---|---|---|---|---|
| 1 | $0.468\pm0.019$ | 0.469 | 0.469 | 0.469 | 0.625 |
| 2 | $0.750\pm0.027$ | 0.733 | 0.774 | 0.769 | 0.833 |
| 3 | $2.480\pm0.039$ | 2.456 | 2.599 | 2.620 | 3.750 |
| 5 | $3.446\pm0.070$ | 3.460 | 3.709 | 3.679 | 4.167 |

At $s=1$ the last three models coincide (after depletion $q=0$), so $s=1$ isolates the cap/tail. At $s=3,5$ the sequential model is $0.6\sigma$ and $0.2\sigma$ from the data, while the fixed-$q$ cap is $3.0\sigma$ and $3.8\sigma$ away and fractional $q(E[s])$ is $3.6\sigma$ and $3.3\sigma$ away. Hence $q$ is not merely capped: it is re-evaluated on the pile depleted by earlier simultaneous successes, exactly as the application-evaluated amount of G03-P01 entails once simultaneous applications are ordered sequentially. For $s=1$ fractional $q(E[s])$ happens to give the same mean, because $q$ is linear below 1, which is why G04-P04's $s=40$ binomial check could not see this effect.

**Attached `predict`.** It keeps the G04-P02/G04-P03 dynamics ($g(s)=(1+s/33.05)^{0.6965}$, all-station normalisation, application-evaluated pickup and block expiry at the $+5.5$-beat drop, drop at the current station, global remaining-distance rescaling, and the pre/post midpoint at an exact gauge/event tie), but tracks a probability distribution over integer sarn at each station: a pickup attempt removes one unit with probability $q(s)$ for the current integer $s$, so the expected removal is $E[q(S)]$; a drop adds one integer unit with the carrier's pickup probability; hop times use $E[1/g(S)]$. It predicts losses $0.469,0.733,2.456,3.460$ for the four arms above, against the fractional predict's $0.469,0.769,2.620,3.679$.

## Claims

1. **Simultaneous pickups never overdraw a pile.** $K\le s_0$ in all 2,100 main repeats (runs run_7c9568659def, run_873c05ab1931, run_d42691655ff1, run_18bc838833b4), against $90$--$182$ repeats with $K>s_0$ expected per arm under independent attempts at $q(s_0)$.
2. **Attempts within one simultaneous batch act sequentially with re-evaluated $q$.** Mean losses $0.468\pm0.019$, $0.750\pm0.027$, $2.480\pm0.039$, $3.446\pm0.070$ at $s_0=1,2,3,5$ match the sequential integer model ($0.469,0.733,2.456,3.460$) and exclude a fixed-$q$ cap and fractional $q(E[s])$ by $3$--$4\sigma$ at $s_0=3,5$.
3. **The full loss distribution is the sequential integer distribution.** Count $\chi^2$ values are $0.02,2.4,2.0,2.2$ across the four arms, not the binomial variance at fixed $s_0$; e.g. at $s_0=1$, $330/700$ repeats lose exactly one unit and none lose two.
4. **Independent-attempts reasoning is confined to large piles.** The binomial check of G04-P04 at $s=40$ is recovered as the $s_0\to\infty$ limit, where sequential depletion changes $q$ negligibly; at small $s_0$ with many simultaneous attempts, independence at fixed $s_0$ fails both in the tail and, at $s_0\ge3$, in the mean.
5. **The attached `predict` implements the surviving rule.** It replaces fractional $q(E[s])$ with $E[q(S)]$ over an integer per-station distribution, with integer drops, and reproduces all four arm means while leaving the large-$s$ and non-simultaneous dynamics unchanged.

## Limitations

Only the first simultaneous batch is measured (before any drop or return lap), forward direction, on 4-station instruments; sequential processing order among exactly simultaneous attempts (kiv index order in `predict`) is not itself identified, only its aggregate distribution. The attached `predict` treats station distributions as independent, ignoring correlations created when a dropped unit is later picked up, and its integer-drop probability is the carrier's mean pickup probability, so multi-lap means remain an approximation. Fractional initial deposits are handled by stochastic rounding of the initial distribution, as in G01-P07, but are not tested here.
