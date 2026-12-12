---
id: "G04-P07"
title: "Hop travel is jittered per hop (\u03c3\u22480.0020 beats, cumulative), and jitter order biases sequential depletion: the pickup transition on a small pile is not a symmetric \u03a6 convolution"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P05", "G04-P06", "G02-P04"]
data: ["run_06e54be43f5c", "run_33834ab95f79", "run_7b6242d553cb", "run_9c36b344dd86", "run_d3fb11e3adfd", "run_f39f2211bdad"]
instruments_built: []
theory: "theory.py"
credits_spent: 1355.92
---

## Abstract

G04-P05 showed simultaneous pickups deplete a small pile sequentially, with $q$ re-evaluated on the current integer pile, and G04-P06 showed the gauge visibility of a pickup is a Gaussian transition of width $\sigma=0.00205$ beats about its nominal application time, treating each pickup's visibility as an independent $\Phi((t-t_{\rm event})/\sigma)$ factor. Neither paper tested the regime where both must act together, nor whether the jitter is in the gauge or in the travel itself. We test both. First, on an empty `orbit4k100`, fine gate-0 times at successive laps have variances $2.92,4.74,6.16\times10^{-5}$ beats$^2$ after 1, 5 and 9 hops: variance is linear in hop number, giving a per-hop travel jitter $\sigma_{\rm hop}=0.00201$ beats and a measurement noise of $0.00508$ beats, essentially the stated fine-tier $0.005$. The jitter is therefore a cumulative, per-hop travel jitter, the same width as G04-P06's pickup transition. Second, we place piles of $s=3$ and $s=5$ at station 0, release 100 kivs together, and gauge station 0 at the measured arrival centre and $\pm0.002$ beats, classifying each repeat by its loss $K$ at 2.0 beats. The seen fraction at the centre is $0.626\pm0.019$ ($s=3$) and $0.605\pm0.017$ ($s=5$), not $0.5$: successes are biased toward early-jittered kivs, because early attempts face a fuller pile. A sequential-jitter model (attempts ordered by jittered arrival, $q(s_{\rm current})$ re-evaluated, no fitted parameters beyond the measured centre and $\sigma=0.00205$) predicts $0.645$ and $0.569$, against $0.498$ and $0.503$ for independent visibility. The attached `predict` implements this batch rule, $E[L({\rm Binomial}(m,p))]$ with $L(k)$ the sequential integer loss curve, reducing to G04-P06 for large piles and to G04-P05 far from the transition.

## Experiments

**Gate jitter growth (empty control).** run_f39f2211bdad: `orbit4k100`, no sarn, 100 forward kivs from station 0, fine gate 0, duration 12 beats, 50 repeats (15,000 gate events). Gate-0 passages occur at nominal times $1,5,9$ beats. We compute the variance of $t-(1+4\ell)$ at lap $\ell=0,1,2$. Supporting first-passage controls: run_33834ab95f79 (empty, 50 repeats, gate sd $0.00547$ over 5,000 events), run_9c36b344dd86 ($s=3$, gate mean $0.95551$, sd $0.00535$) and run_06e54be43f5c ($s=5$, gate mean $0.92868$, sd $0.00542$).

**Small-pile transition, $s=3$.** run_d3fb11e3adfd: `orbit4k100`, $s=3$ at station 0 only, 100 forward kivs from station 0, fine gauges at station 0 at $0.9535,0.9555,0.9575,2.0$ beats (centre $0.9555$ = measured gate mean, rounded), duration 2.1, 300 repeats. The 2.0-beat gauge is after all first applications and before any drop ($+5.5$) or return lap (4 beats), so $K=3-\mathrm{round}(\text{reading})$ is the total sequential loss.

**Small-pile transition, $s=5$.** run_7b6242d553cb: identical with $s=5$, centre $0.9287$ (measured gate mean $0.92868$), gauges at $0.9267,0.9287,0.9307,2.0$ beats, 300 repeats.

Fine-gauge noise (sd $0.1$) separates integer readings, so rounded losses are exact in essentially every repeat; unrounded and rounded mean losses agree to $<0.002$.

## Results

**The jitter is per-hop travel jitter, cumulative over hops.** Gate-time variances by lap are $2.922\times10^{-5}$ (1 hop), $4.736\times10^{-5}$ (5 hops) and $6.157\times10^{-5}$ (9 hops, sd $0.00541,0.00688,0.00785$). A linear fit of variance against hop number gives intercept $2.58\times10^{-5}$ (measurement sd $0.00508$, the stated fine-tier value) and slope $4.05\times10^{-6}$ beats$^2$ per hop, i.e. $\sigma_{\rm hop}=0.00201$ beats. A pure measurement-noise model predicts constant variance and is excluded by the $1.8$ and $1.4\times10^{-5}$ increments per lap. This $\sigma_{\rm hop}$ equals G04-P06's pickup-transition width $0.00205$ beats: a pickup is applied at a jittered arrival, and the jitter accumulates hop by hop rather than being a gauge-reading artefact. It also explains why all three first-passage gate runs have sd $0.00535$--$0.00547$ rather than $0.00500$: $\sqrt{0.005^2+0.00201^2}=0.00539$.

**At the transition on a small pile, seen fraction is biased above $\Phi$.** Let $F(t)$ be mean loss at $t$ divided by mean loss at 2.0 beats in the same repeats. Observed $F$ (bootstrap SE): $s=3$: $0.215\pm0.016$ at $-0.002$, $0.626\pm0.019$ at centre, $0.919\pm0.010$ at $+0.002$; $s=5$: $0.190\pm0.012$, $0.605\pm0.017$, $0.902\pm0.009$. Independent-visibility $\Phi((t-\mu)/0.00205)$ predicts $0.163,0.498,0.834$ for both arms (centre excluded by $6$--$7\sigma$). The sequential-jitter model — jittered arrivals sorted, attempts in that order with $q(s_{\rm current})=0.05s_{\rm current}/(s_{\rm current}+1)$, integer depletion, using only the measured $\mu$ and $\sigma=0.00205$ — predicts $s=3$: $0.244,0.645,0.912$; $s=5$: $0.196,0.569,0.878$. It matches all six points to within $0.04$, and the centre in particular, whereas independent visibility is systematically low at and after the centre. Mean total losses also recover G04-P05: observed $K$ means $2.437$ ($s=3$) and $3.363$ ($s=5$) against sequential predictions $2.456$ and $3.460$, with $K$ supported on $0\le K\le s_0$ in all 600 repeats.

**The bias is per-success and increases with $K$, as ordering requires.** At the centre, seen loss per success by $K$ is $0.472,0.574,0.649$ for $K=1,2,3$ ($s=3$; sequential-jitter $0.538,0.584,0.669$) and $0.559,0.571,0.572,0.603,0.643$ for $K=1,\ldots,5$ ($s=5$; predicted $0.530,0.530,0.536,0.558,0.606$). Independent visibility predicts a $K$-independent $0.50$. Repeats with more successes are those whose successes came earlier, when $q$ was larger. At the centre the rounded losses are integers (e.g. $s=3$: 51, 90, 107, 52 repeats lose $0,1,2,3$ units), not the half-unit readings a window-averaging gauge would produce — the transition acts per jittered arrival, on integer units.

**Attached `predict`.** It retains G04-P05's integer per-station distribution dynamics ($E[q(S)]$, integer drops, $E[1/g(S)]$ hop times, global remaining-distance rescaling, $g(s)=(1+s/33.05)^{0.6965}$, block expiry at the $+5.5$-beat drop, drop at the current station) and G04-P06's drop convolution ($\sigma_{\rm drop}=0.00485$), but replaces the per-pickup $\Phi$ factor for a simultaneous batch of $m$ attempts at one station with $E[L({\rm Binomial}(m,p))]$, $p=\Phi((t-t_{\rm batch})/0.00205)$, where $L(k)$ is the expected sequential integer loss from the first $k$ attempts of that batch starting from its pre-batch pile distribution. Intuition: at gauge time $t$, the attempts that can have acted are a Binomial subset, in jitter order, and later attempts cannot affect earlier successes. For $m=1$ this is exactly $p\cdot L(1)$ (G04-P06); for $p\to1$ it is $L(m)$ (G04-P05); for a large pile $L$ is nearly linear, so the bias vanishes and G04-P06 is recovered. On the uniform-60 design it predicts station-0 readings $59.81,59.41,59.01$ at $0.998,1.000,1.002$ beats, as in G04-P06.

## Claims

1. **Hop travel carries a cumulative Gaussian jitter of $\sigma\approx0.0020$ beats per hop.** Empty-control gate variances after 1, 5, 9 hops are $2.92,4.74,6.16\times10^{-5}$ beats$^2$ (run_f39f2211bdad), fitting measurement sd $0.00508$ plus per-hop variance $4.05\times10^{-6}$ beats$^2$.
2. **This is the same jitter as the pickup gauge transition.** $\sigma_{\rm hop}=0.00201$ matches G04-P06's $0.00205$ beats, and first-passage gate sds $0.00535$--$0.00547$ (runs run_9c36b344dd86, run_06e54be43f5c, run_33834ab95f79) equal $\sqrt{0.005^2+\sigma_{\rm hop}^2}$.
3. **On a small pile, the transition centre is biased: $F=0.626\pm0.019$ ($s=3$) and $0.605\pm0.017$ ($s=5$) at the measured centre, not $0.5$** (runs run_d3fb11e3adfd, run_7b6242d553cb), excluding independent per-event visibility by $>6\sigma$ and matching sequential-jitter predictions $0.645$ and $0.569$.
4. **The bias grows with the total number of successes $K$** (centre per-success fractions rising from $\approx0.47$--$0.56$ at $K=1$ to $\approx0.64$--$0.65$ at maximal $K$), as expected if early attempts face a fuller pile; independent visibility predicts a constant $0.50$.
5. **Sequential integer depletion is unchanged at the transition:** $K\le s_0$ in all 600 repeats, mean losses $2.437$ and $3.363$ against sequential predictions $2.456$ and $3.460$, and rounded centre readings are integers, not half-units.
6. **The attached `predict` implements the unified rule** $E[L({\rm Binomial}(m,p))]$ per simultaneous batch, reducing to G04-P05 far from the transition, to G04-P06 for large piles and single attempts, and reproducing the measured centres and $\pm0.002$-beat fractions in both small-pile arms.

## Limitations

Only first-passage pickups on 4-station instruments are measured; whether $\sigma_{\rm hop}$ is absolute or proportional to hop duration, and whether it is identical across instruments, is not separated (the empty control cannot distinguish, as all its hops are 1 beat). The batch rule in `predict` groups attempts by nominal time and station, uses processed order for $L(k)$, and retains G04-P06's $\Phi$ form for drops, whose own early-carrier bias is not separately modelled. The measured gate centres differ from the $g$-law nominal times by $0.0002$--$0.0005$ beats, within the $g$-law residual scale; transition comparisons above use the measured centres.
