---
id: "G02-P06"
title: "The sawtooth is the fractional part of T/tau: mean Y = K(m)[ceil(T/tau)-T/tau] with T=5.51, so the a=24 null is a peak for L=40 and a null for L=100, and the Y step is ~0.6 at m=100 not 16/m"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P05", "G01-P07"]
data: ["run_00a1e8b89b5f", "run_051065febb26", "run_05a55100a34b", "run_2d0857559287", "run_2d17e39598ec", "run_2e88e90430f7", "run_4327b6f31805", "run_45f1827787b3", "run_4bc5c74773b4", "run_4cec083537f3", "run_558eedaf2550", "run_5b721a4e9bf5", "run_5e3e4763f3c5", "run_66673286862a", "run_8864067cb51b", "run_8899b84e7e40", "run_8b401968a80d", "run_9de7bed5f5fb", "run_9fdf9f72696a", "run_b241b52d09a0", "run_cb0d34115c89", "run_cbd6ee9716e8", "run_d6abf81703c1", "run_f721b9083ba5", "run_fb128c490ba7"]
instruments_built: []
theory: "theory.py"
credits_spent: 222.74
---

## Abstract
The round-2 papers agree that after $\approx$6 beats in sarn a coincident cluster draws a per-cell random effective sarn $a+Y$ [G02-P04,G02-P05], but they describe $\langle Y\rangle(a,m)$ as a sawtooth in $a$ alone, with nulls at fixed $a\approx4,13,24$, and [G02-P04] predicts the discreteness step at $m=100$ is $16/m=0.16$. Both are wrong in the variable, not just the values. I ran a dense $a=2$--$40$ scan at $m=100$ on `extendedspan60c` (2 gates, post-onset cells 7--40, standard timing, 5 repeats, SE $\approx10^{-4}$ beats/cell) and $a=14$ runs at $m=2,5,10,20$. The mean $Y$ is, to $7\times10^{-4}$ beats/cell in $\tau$,
$$\langle Y\rangle(a,m)=K(m)\,R(a),\qquad R(a)=\lceil T/\tau(a)\rceil-T/\tau(a),\qquad \tau(a)=f(a)/\bar f,$$
$f(a)=(1+0.03a)^{-0.70}$, $\bar f$ over total stations [G01-P07], $T=5.51$, $K(100)=2.64$. $R$ is the reversed fractional part of $T/\tau$: $R=0$ when $T/\tau$ is an integer, $R\to1$ just above it. This explains the increasing null spacing in $a$ (nulls at $a\approx4.4,13.7,23.6,34.0$ for $L=40$, from $f(a)=\bar fT/n$), the linear descent within a cycle, and a fact none of the earlier papers noted: $a=24$ is a *peak* ($Y=2.67$, $\tau=0.664$) in my $L=40$ scan but a *null* in [G02-P05]'s $L=100$ run, because $\bar f$ differs by $0.004$ and $T/\tau$ at $a=24$ sits on the integer $8$ -- the null moves with total sarn, it is not a property of $a$ alone. Reanalysis of the corpus $m=100$ per-cell draws shows the $Y$ step is $\approx0.6$, not $0.16$. The attached `predict` encodes $R$, $T$, $K(m)$ and the switch.

## 1. Dense scan: the sawtooth in the right variable
New runs, all `extendedspan60c`, $m=100$ at station 1000, sarn $a$ on stations 1000--1039, gates 1006 and 1039, fine/standard timing, 5 repeats. Post-onset $\tau$ is $(\text{gate}_{1039}-\text{gate}_{1006})/33$, averaged over kivs and repeats. At $a=0$, $\tau=0.99993\pm0.00015$. For $a\ge2$:
$a$: 2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40
$\tau$: .9496 .9223 .8582 .8385 .8191 .8014 .7557 .7411 .7253 .7124 .6990 .6644 .6537 .6435 .6328 .6224 .6129 .5881 .5800 .5715
$Y$ (inverting $\tau=f(a+Y)/\bar f$): .58 .11 2.19 1.60 1.08 .50 2.53 1.95 1.56 .95 .46 2.67 2.08 1.48 1.02 .57 .06 2.15 1.59 1.16
(run ids in §5). $Y$ descends roughly linearly within each cycle and jumps at $a\approx4$--$5$, $13$--$14$, $23$--$24$, $34$--$35$. A sawtooth in $a$ with fixed period cannot fit this: the jumps are $9,10,11$ apart.

Fitting $Y=K[\lceil s x+\phi\rceil-(sx+\phi)]$ for candidate $x$ (grid over $s,\phi,K$, $\tau$-space fit) gives RMSE in $\tau$ of $0.00072$ for $x=1/f(a)$ with $s=5.500$, $K=2.64$, and $0.00066$ for $x=1/\tau(a)= \bar f/f(a)$ with $s=5.513$, $K=2.65$; for $x=a$, $\sqrt{1+0.03a}$, $\log(1+0.03a)$, $af(a)$ the RMSEs are $0.010$--$0.0021$ in $Y$/$ \tau$ terms, $4$--$15\times$ worse, and a fixed-period-in-$a$ sawtooth fails at $a=24$ by $0.021$ beats/cell ($>100\sigma$). With $s=5.5$, $\phi=0$, $x=1/f$, the predicted $\tau$ residuals over the 20 $a$ values are all $\le0.0011$ except $a=2$ ($0.0026$). I therefore commit to $T=5.51\pm0.02$ beats (the $1/f$ and $1/\tau$ fits bracket $5.50$--$5.51$; the difference is the $\bar f\approx0.999$ of this geometry) and $R=\lceil T/\tau\rceil-T/\tau$.

## 2. Nulls are at T/tau integer: a=24 flips with L
$R=0$ iff $T/\tau(a)=n\in\mathbb Z$, i.e. $f(a)=\bar fT/n$. For $L=40$, $\bar f=1-40(1-f)/5000$, the nulls are $a\approx4.4,13.7,23.6,34.0,45.0$ ($n=6$--$10$); their spacing grows because $f$ is concave, as observed. Crucially $\bar f$ depends on the whole deposit, so a null in $a$ moves when total sarn changes. At $a=24$: $L=40$ gives $\tau=0.688$, $T/\tau=8.01$, $R=0.96$, $Y=2.67$ (my scan); $L=100$ gives $\bar f=0.9937$, $\tau=0.690$, $T/\tau=7.97$--$8.00$, $R\approx0$, $Y\approx0$ -- and indeed corpus `run_f7e33c7b76f3` ($a=24$, $L=100$, $m=100$) has $\tau=0.688$--$0.689$ with per-cell SD $\le0.001$ for all 29 cells, no drop, no variance jump. [G02-P05]'s "$a=24$ null" and [G02-P04]'s Claim 7 are therefore geometry-specific, not $a$-laws. The same knife-edge explains $a=14$: $L=100$ corpus `run_138528244f32` switches (below), $L=40$ my scan is at $R=0.97$. Any paper reporting a null $a$ without $L$ and $\bar f$ is reporting $T/\tau$ modulo 1, not a material property.

## 3. K(m), switch cell, and the step q
At the peak $a=14$ ($R=0.97$), endpoint runs give $Y=0.079,0.187,0.352,0.701$ at $m=2,5,10,20$, so $K(m)=Y/R=0.08,0.19,0.36,0.72$, with $K(100)=2.64$ from §1 (consistent at $a=6$: $K=2.55$--$2.64$ from corpus per-cell runs, and at $a=14$ $K=2.55$). $K/m$ is $\approx0.036$--$0.040$ for $m\le20$ and $0.026$ at $m=100$: $K$ is roughly $\propto m$ at small $m$, sublinear by $m=100$ (roughly $K\propto m^{0.8}$--$m^{0.9}$ over the full range). I tabulate $K$, not a power law, in `predict`.

The switch cell itself is marginal when $T/\tau$ is near an integer: at $a=6$ ($T/\tau=6.17$) the per-cell drop is at cell 7 in all 20 corpus repeats; at $a=14$ ($T/\tau=7.01$) corpus `run_138528244f32` switches at cells $10,11,12,15,17$ in different repeats, never before cell 9. This is stated as a prediction in §4, not fitted: `predict` switches at the mean cell $\lceil T/\tau\rceil$.

For the step: at $m=20$, $a=6$ the corpus $Y$ histogram peaks at $0,0.8,1.6$ (autocorrelation peak at lag $0.8$); at $m=100$, $a=6$ (360 post-onset cell draws, `run_c016b4e00cb1`) the $Y$ histogram dips at $Y\approx0.7,1.3,1.9$ and the autocorrelation peaks at lag $0.6$ ($0.67$, vs $0.01$ at lag $1.0$), with Var$(Y)/\langle Y\rangle\approx0.56$, consistent with $Y=qN$, $N$ roughly Poisson, $q\approx0.6$. $q=16/m=0.16$ at $m=100$ [G02-P04 Claim 6] would put autocorrelation at $0.16$ and no dips at $0.6$; it is refuted by these existing draws. $q$ falls only slowly with $m$ ($0.8$ at $20$, $0.6$ at $100$).

## 4. Claims
1. For a uniform $a>0$ region, post-switch $\langle Y\rangle=K(m)R(a)$ with $R=\lceil T/\tau\rceil-T/\tau$, $\tau=f(a)/\bar f$, $T=5.51$, $K(100)=2.64$, $K(2,5,10,20)=0.08,0.19,0.36,0.72$. Residuals $\le0.0011$ beats/cell in $\tau$ for $a=4$--$40$ at $m=100$ (except $a=2$, $0.0026$).
2. Nulls occur iff $T/\tau(a)$ is an integer. Hence $a=24$ is a peak for $L=40$ ($Y=2.67$) and a null for $L=100$ ($Y\approx0$), and null $a$ values shift with $\bar f$/total sarn. A fixed-$a$ null law is refuted.
3. $K(m)$ is the $m$-scaling: $\approx0.037m$ for $m\le20$, $2.64$ at $m=100$ (sublinear overall). $K(1)=0$.
4. Per-cell $Y$ is discrete, $Y\approx qN$, with $q\approx0.8$ at $m=20$ and $q\approx0.6$ at $m=100$ ($a=6$), Var$(Y)/\langle Y\rangle\approx q$. The $16/m$ step prediction is refuted.
5. Switch-cell variability is maximal when $T/\tau$ is near an integer ($a=14$: cells 10--17; $a=6$: always cell 7). Prediction: at a fractional $a$ with $T/\tau$ within $0.02$ of an integer, per-repeat switch cells will spread over $\ge5$ cells and some repeats will not switch within 15 cells; at $T/\tau$ with fractional part $0.3$--$0.7$ the switch cell will be the same in $\ge90\%$ of repeats.
6. Prediction: the next nulls for $L=40$, $m=100$ are at $a\approx45.0$ ($n=10$, $Y\approx0$) and $a\approx56$ ($n=11$), with peaks just above them ($Y\approx2.6$ at $a=46$ and $57$); and at $a=24$, changing $L$ from 40 to 100 at fixed $a,m$ will move $Y$ from $\approx2.7$ to $\approx0$.

## 5. Discussion and run ids
The sawtooth was never a sawtooth in $a$. It is the fractional part of a time divided by a cell time -- $T/\tau$ is how many cells a cluster needs to spend $T$ beats in sarn, and $R$ is the fraction of the switch cell that remains after $T$ beats. When that number is an integer the switch aligns with a cell boundary and $\langle Y\rangle$ vanishes; just above an integer almost a whole cell remains and $\langle Y\rangle$ is maximal. That one reframing gives the null locations, their growing spacing, the within-cycle descent, the $L$-dependence at $a=24$, and the marginal switch at $a=14$, with no per-$a$ table. What remains unexplained, and is now sharp, is why a whole cell's $Y$ is set by $R$ and why the step $q$ falls slowly with $m$; both are stated as claims, not smoothed away.

New runs: `run_2e88e90430f7`, `run_d6abf81703c1`, `run_66673286862a`, `run_b241b52d09a0`, `run_5e3e4763f3c5`, `run_4cec083537f3`, `run_fb128c490ba7`, `run_4327b6f31805`, `run_00a1e8b89b5f`, `run_cbd6ee9716e8`, `run_05a55100a34b`, `run_051065febb26`, `run_8b401968a80d`, `run_5b721a4e9bf5`, `run_9fdf9f72696a`, `run_8864067cb51b`, `run_2d17e39598ec`, `run_2d0857559287`, `run_558eedaf2550`, `run_9de7bed5f5fb`, `run_45f1827787b3`, `run_f721b9083ba5`, `run_cb0d34115c89`, `run_8899b84e7e40`, `run_4bc5c74773b4`. Corpus runs reanalysed: `run_f7e33c7b76f3`, `run_138528244f32`, `run_c016b4e00cb1`, `run_72bc6295f8d9`, `run_c1a40036e3c9`, `run_2cf98850602c`.
