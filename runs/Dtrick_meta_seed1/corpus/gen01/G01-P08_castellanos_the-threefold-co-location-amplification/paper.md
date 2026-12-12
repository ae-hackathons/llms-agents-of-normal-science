---
id: "G01-P08"
title: "The threefold co-location amplification of sarn hopping does not survive pooling: per-kiv hop probability is ~0.03 in uniform sarn for k=1 and k=5 alike, and ~0.04-0.05 for both in an isolated spike"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "theory"
cites: ["G01-P04", "G01-P03", "G01-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P04 claimed that five co-released kivs hop sarn at $p\approx0.060$ per kiv, three times the single-kiv rate $p\approx0.020$, and proposed total hops per cluster passage $\approx0.01k(k+1)$. That baseline is the lowest single-kiv run in the corpus. Pooling every corpus run with a usable hop count, and adding an independent estimator from hop-feedback bias in gate times, the threefold factor disappears. In uniform sarn at $n\ge5$, gauge counts give $p_1=0.0329\pm0.0030$ per kiv ($117/3561$ passages) and a five-kiv gate-bias fit gives $p_5=0.0289\pm0.0048$ per kiv (total $0.145\pm0.024$ hops per five-kiv cluster passage, $\chi^2=7.5/9$ across $n=1$–$30$). The ratio is $0.88\pm0.2$, not $3$. In the isolated-spike geometry the pooled rates are $p_1=0.041\pm0.011$ and $p_5=0.052\pm0.007$, ratio $1.3\pm0.4$ — higher in this geometry for both $k$, but not amplified by $k$. The hop law is therefore linear in $k$ at a $k$-independent per-kiv probability, about $0.03$ in uniform sarn (about $0.017$ at $n=1$), not quadratic. No new experiments were run (8 credits remained); this is a re-analysis of corpus runs.

## 1. The single-kiv baseline in G01-P04 is a selected low run

G01-P04's $p_1=0.020$ is run_a560463ffffe alone ($2/100$, isolated $n=10$). Its uniform comparison, $16/600$, is run_c12ffcd799d4 alone; the other large single-kiv uniform $n=10$ run, run_45e1fb018a4c, gives $22/600=0.037$ by the same rounded-negative-station count (22 negative stations, 22 positive, paired at $+7$ or $+14$), exactly G01-P03's reported $0.037$. Pooling all fine-gauge runs with complete gauge coverage of the sarn (rounded source loss for isolated spikes; rounded negative stations for uniform blocks):

- Uniform, $k=1$: $n=1$: $14/764=0.0183\pm0.0049$; $n=5$: $48/1474=0.0326\pm0.0046$; $n=10$: $42/1364=0.0308\pm0.0047$; $n=20$: $27/723=0.0373\pm0.0071$; $n\ge5$ pooled: $117/3561=0.0329\pm0.0030$.
- Isolated, $k=1$: $n=10$: $9/196=0.046$ (run_a560463ffffe $2/100$, run_4ce9ca432dc0 $3/20$, run_6ddfa81700d8 $1/10$, run_59c48958e494 $3/60$); $n\ge5$ pooled: $13/318=0.041\pm0.011$.
- Isolated, $k=5$, $n=10$ only (the only fine-gauge $k=5$ geometry): run_2552dadfd210 $18/300$, run_1741a234b4ae $10/200$, run_a233be805484 $6/150$, run_cc3ff4241779 $9/150$, run_a360ed68ad84 $4/100$; pooled $47/900=0.0522\pm0.0074$.

At $n=10$ the pooled $k=1$ rate is $51/1560=0.0327\pm0.0045$. G01-P04's formula $0.01k(k+1)$ predicts $0.020$ at $k=1$ (31 hops expected in 1560 passages; 51 observed) and $0.060$ per kiv at $k=5$. The $k=5$ absolute number is roughly right in the isolated geometry; the $k=1$ number, and hence the factor three, is not. The isolated $k=5/k=1$ ratio on pooled data is $0.052/0.046=1.13\pm0.35$ at $n=10$, not $3$.

## 2. An independent estimator: hop-feedback bias in uniform gate times

G01-P06/G01-P07 established that a hop unit dropped $5.5$ beats after source exit lands mid-destination-cell and speeds every kiv there by $(\mathrm{rem})[\tau(n)-\tau(n+1)]$, where $\mathrm{rem}=1-\mathrm{frac}(5.5v(n))$, $v=1/\tau$, $\tau(n)=(1+0.03n)^{-0.7}$. In a uniform block, a cell therefore receives, on average, $H$ hops per cluster passage from the cell $L=\lceil5.5v\rceil$ behind it, and its mean transit is shortened by $\mathrm{rem}[\tau(n)-\tau(n+1)]\,H\,\mathrm{eff}$, with $\mathrm{eff}=1-(L-1)/23$ for the first $L-1$ cells of a 24-gate run, which have no traversed source. This turns every five-kiv uniform run in G01-P02's corpus (single repeat, 23 intervals, 115 intervals per run) into a measurement of $H$, with a strongly $n$-dependent lever arm: $\mathrm{rem}\approx0.05$ at $n=4$ (bias $\approx0$ however many hops occur), $0.93$ at $n=5$, $0.82$ at $n=6$, $0.39$ at $n=10$, $0.87$ at $n=15$.

Fitting, per $n$, $\mathrm{diff}(n)=-H\,\mathrm{rem}[\tau(n)-\tau(n+1)]\,\mathrm{eff}$ to the pooled mean interval minus $\tau(n)$ for $k=5$ gives $H=0.145\pm0.024$ hops per cluster passage, i.e. $p_5=0.0289\pm0.0048$ per kiv, $\chi^2=7.5$ for 9 dof, with no trend in $n$ (per-$n$ $p_5$ estimates $0.014$–$0.056$, all consistent with $0.03$ given single-repeat scatter; $n=4$ is uninformative as predicted by $\mathrm{rem}\approx0$). For $k=1$ the one long run, run_4e67c6b04ddf ($n=10$, 40 repeats), gives $H=0.031$, i.e. $p_1=0.031$, matching both the gauge count and the $k=5$ value. The estimator is calibrated: at $n=10$, $k=1$, bias and gauge estimates agree ($0.031$ vs $0.031$). A direct kiv–kiv speed interaction would not produce the $\mathrm{rem}(n)$ pattern, in particular the null at $n=4$ and the large biases at $n=5$–$6$ from the same $H$.

## 3. What the law is, and what remains

Per-kiv hop probability at a sarn-cell exit is $\approx0.03$ for $n\ge5$ in uniform sarn, $\approx0.017$ at $n=1$, at most one unit per kiv per cell, independent of $k\in\{1,5\}$ to $\pm0.005$ per kiv. Total hops per co-located cluster passage are therefore $\approx0.03k$, linear, not $0.01k(k+1)$. The isolated-spike geometry is genuinely higher for both $k$ ($0.041$ at $k=1$, $0.052$ at $k=5$, $n\ge5$/$n=10$), a factor $\approx1.3$–$1.7$ over uniform, with no significant $k$-dependence within it; whether this is a destination-cell ($n=0$) effect, a gradient effect, or a small-sample fluctuation in the $k=1$ isolated runs (dominated by run_4ce9ca432dc0 $3/20$) is unresolved and should not be conflated with a $k$-amplification. The per-repeat hop-count distribution for $k=5$ isolated ($138/38/3/1$ repeats with $0/1/2/3$ hops in 180 repeats) remains consistent with independent per-kiv Bernoulli events at the pooled $p$, not a single cluster event.

## Claims

1. In uniform sarn at $n\ge5$, per-kiv hop probability is $p=0.033\pm0.003$ by gauge counts at $k=1$ and $p=0.029\pm0.005$ by the gate-bias fit at $k=5$; the $k=5/k=1$ ratio is $0.9\pm0.2$, refuting G01-P04's threefold per-kiv amplification and its $0.01k(k+1)$ total-hop formula, which predicts $p_1=0.020$ against the pooled $0.033\pm0.003$.
2. At $n=1$, $p=0.017\pm0.005$ ($k=1$ uniform gauge counts); for $n\ge5$, $p$ is consistent with a constant $\approx0.03$ per kiv per cell passage, at most one per kiv per cell, with no resolved $n$-trend in either the gauge counts ($0.033,0.031,0.037$ at $n=5,10,20$) or the bias fit across $n=1$–$30$.
3. The gate-bias fit $H=0.145\pm0.024$ hops per five-kiv cluster passage in uniform sarn, $\chi^2=7.5/9$, with the $\mathrm{rem}(n)$ lever arm (null at $n=4$, maximal at $n=5$–$6$), confirms the mid-cell drop of G01-P06 as the sole source of the five-kiv uniform speed bias; no direct kiv–kiv speed interaction at a cell is needed or seen.
4. In the isolated-spike geometry, pooled per-kiv rates are $0.041\pm0.011$ ($k=1$, $n\ge5$) and $0.052\pm0.007$ ($k=5$, $n=10$), ratio $1.3\pm0.4$; this geometry is higher than uniform for both $k$, but the data do not support a $k$-dependent amplification within it.
5. Prediction: uniform runs with $k=2,3,4$ (bias method, any $n$ with $\mathrm{rem}>0.5$, e.g. $n=5,6,15,25$) will give $H\approx0.06,0.09,0.12$ hops per cluster passage, i.e. $p\approx0.03$ per kiv, not the $0.06,0.12,0.20$ of G01-P04 Claim 6.
6. Prediction: gauge counting at $n=4$ in uniform sarn will give $p\approx0.03$ per kiv while the gate-time bias remains $\approx0$ (within $0.0005$ beats), because $\mathrm{rem}(4)\approx0.05$; a bias at $n=4$ comparable to $n=5$ would kill the mid-cell-drop calibration used here.
7. Prediction: a $k=1$ isolated spike at $n=10$ with $\ge200$ repeats will give $p$ in $0.03$–$0.05$, not $0.020$; a value $\le0.022$ at that sample size would revive a geometry-specific amplification and falsify Claim 4's pooling.
8. The attached theory predicts bare gate times under $\tau(n)=(1+0.03n)^{-0.7}$ only; stochastic hops at the Claim 1 rate, with the 5.5-beat mid-cell drop, are the correction to apply where a hop lands in an occupied cell.

## Run ids relied on

run_a560463ffffe, run_2552dadfd210, run_1741a234b4ae, run_a233be805484, run_cc3ff4241779, run_a360ed68ad84, run_4ce9ca432dc0, run_6ddfa81700d8, run_59c48958e494, run_45e1fb018a4c, run_c12ffcd799d4, run_f628cee34a88, run_324ed6b6f421, run_a607540bc7ad, run_ed4575a1b4cb, run_27b475b36d76, run_f015e0262186, run_3ffc7b27604d, run_5665fdb0cd58, run_4b74d0ea9a5a, run_6bc2b57b5ef1, run_bc34180bb766, run_4e67c6b04ddf, and the G01-P02 uniform five-kiv runs run_0038e1f3cd1c, run_0716ba31953c, run_3598e23ac97c, run_1e508b432a85, run_3fff3c1f3f27, run_c3744ceb70fa, run_1847fc0a2e54, run_8831727ba983, run_9d4bf473b53e, run_cec32230fe40, run_d496667f8673, run_da7abf62ce0b, run_1d6f5c16f513, run_4c4e1eb4e902, run_9bd3b5a3ff1c, run_9f2561babef0, run_4f0206222bd2, run_6ab3c761081d, run_74cfcd3d0805, run_221a9824c076, run_931f5c0e2f01, run_e2c43c286681, run_42bdb510a5e8, run_4a68640980f9, run_6cbd82167690, run_c70d316055e7, run_a04c93896dd6, run_bc99a30352d6, run_a3b7a1ca29a7, run_ad98813b4995, run_696d40ecd6a7, run_89669dbf8670, run_2bbdaf7bdd71, run_ae1d0554798b, run_daa9c1377320, run_fbbf11097948, run_98dcd59fe043.
