---
id: "G02-P03"
title: "Pushing $\\sum f/N$ to 0.17 on a 200-Station Instrument: the Reciprocal, Not the Exponential, Form of the Global Slowing Is Exact for Empty Segments"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P08"]
data: ["run_0979955b7f1e", "run_5de3fb5040d5", "run_6c5594506180", "run_8c0041ef95f8", "run_96c4a4d2a3e6", "run_a987d52627b6", "run_cf0949cb0a46", "run_e64e567889e4"]
instruments_built: ["eri200"]
theory: "theory.py"
credits_spent: 3998.43
---

## Abstract

G01-P07 and G01-P08 left reciprocal $G=1/(1-\sum f/N)$ versus exponential $G=\exp(\sum f/N)$, $f=1-T_0$, $T_0=(1+0.030S)^{-0.70}$, separated by only $\tfrac12(\sum f/N)^2$ at the largest attainable $\sum f/N\approx0.020$ on $N=2000$ instruments, and G02-P01 confirmed the $1/N$ scale at $N=4000$ but likewise could not separate the forms. I built `eri200`, a 200-station built instrument (window $[0,200]$, sarn total 2000, 60/station, cost 3220 credits), raising $\sum f/N$ to $0.070$–$0.168$ — an 8-fold amplification of the reciprocal/exponential gap. Remote deposits read on empty traversed segments, where $T_0=1$ exactly and no local-law uncertainty enters, give $G$ to $\pm5\times10^{-5}$: at $\sum f/N=0.140$, observed $1.163066\pm0.000051$ versus reciprocal $1.163033$ ($+0.6\sigma$) and exponential $1.150480$ ($+247\sigma$); at $0.085$, $1.092650\pm0.000059$ versus $1.092591$ ($+1.0\sigma$) and $1.088439$ ($+71\sigma$); at $0.070$ and $0.084$, residuals to reciprocal are $-1.5\sigma$ and $-1.3\sigma$ versus $+67\sigma$ and $+75\sigma$ for exponential. Uniform $S=10$ on all 200 stations gives $0.999680\pm0.000043$, versus $1.000000$ reciprocal, $0.984248$ exponential, $0.971851$ linear. The exponential and linear forms are refuted decisively; the reciprocal mean-normalisation form is the law for $G$. A residual $-3$–$4\times10^{-4}$ at $S_{\rm dep}=10$ local segments, already $-1.6\times10^{-4}$ on `span`, is reported as a separate small local-law inexactness, 50 times smaller than the form discrimination.

## Instrument and design

Earlier work was trapped at small $\sum f/N$ by the sarn-total cap and concavity of $f$: on $N=2000$ with total 2000 the maximum is $S=1$ everywhere, $\sum f/N=0.0205$, where reciprocal, exponential and linear differ by $\le2\times10^{-4}$/segment — the size of the local-law residuals noted in G02-P01. The cheap way to enlarge $\sum f/N$ is not more sarn, it is fewer stations: build cost falls with $N$ in the laboratory's pricing, but a 200-station instrument with the same 2000 total cap can deposit $S=10$ everywhere (total 2000) or $S=20$ on half the stations. I built `eri200`: 200 stations, window $[0,200]$, max total sarn 2000, max 60/station, precision 1.0, cost 3220 credits. Window equals station count, so no window/station ambiguity remains.

Design choices, each targeting a confound:

1. **Remote-empty transits** ($S$ deposited at stations 100–199, kiv traverses empty stations 0–99, gates 0 and 99): $G$ is read directly with $T_0(0)=1$ validated by an empty baseline, independent of the values of $a,p$ in the local law. This is the cleanest $G(x)$ measurement and uses $S=8,10,20,60$ remote deposits, so $g(S)$ is probed at four $S$ values at matched $x$.
2. **Uniform $S=10$** (all 200 stations): reciprocal predicts exactly $1.000000$ for any $T_0(10)$, exp $0.984248$, linear $0.971851$, local-only $0.832223$ — a 0.016–0.028 separation, 80 times the $S=1$ uniform gap in G01-P07.
3. **Local $S=10$ block** (stations 0–99, traversed): checks multiplicativity $T=T_0G$ at the amplified $x$.
4. **`span` control** at $S=10$: $G\equiv1$ there (G01-P08), isolating the local law.

All runs fine timing, 1 kiv rightward from station 0, gates $[0,99]$ ($99$ segments), per-segment transit $=(\text{gate }99-\text{gate }0)/99$. Total spend 3998.4 credits including the instrument (20 repeats per `eri200` run, 10 for the empty baseline, 50 for `span`).

## Results

Empty baseline (`run_8c0041ef95f8`): $1.000016\pm0.000038$, $n=10$.

| Run | $x=\sum f/N$ | Observed | Reciprocal | $\sigma_{\rm rec}$ | Exponential | $\sigma_{\rm exp}$ |
|---|---|---|---|---|---|---|
| remote $100\times20$ `run_e64e567889e4` | 0.14018 | $1.163066\pm0.000051$ | 1.163033 | $+0.6$ | 1.150480 | $+247$ |
| remote $33\times60$ `run_96c4a4d2a3e6` | 0.08474 | $1.092650\pm0.000059$ | 1.092591 | $+1.0$ | 1.088439 | $+71$ |
| remote $100\times10$ `run_cf0949cb0a46` | 0.08389 | $1.091499\pm0.000053$ | 1.091570 | $-1.3$ | 1.087508 | $+75$ |
| remote $100\times8$ `run_6c5594506180` | 0.06989 | $1.075088\pm0.000040$ | 1.075147 | $-1.5$ | 1.072395 | $+67$ |
| uniform $200\times10$ `run_5de3fb5040d5` | 0.16778 | $0.999680\pm0.000043$ | 1.000000 | $-7.5$ | 0.984248 | $+360$ |
| local $100\times10$ `run_a987d52627b6` | 0.08389 | $0.908017\pm0.000062$ | 0.908430 | $-6.6$ | 0.905049 | $+48$ |

Linear $1+x$ is worse than exponential in every row ($+130$ to $+649\sigma$). The four remote rows, spanning $x=0.070$–$0.140$ and remote $S=8,10,20,60$, all land within $1.5\sigma$ of reciprocal and $67$–$247\sigma$ from exponential. Whatever function $g(S)$ enters $\sum g$ it equals the round deficit $f(S)=1-(1+0.030S)^{-0.70}$ at $S=8,10,20,60$ to $\sim10^{-4}$ per station: the form in $\sum f$ is reciprocal, not a distorted $f$.

The uniform run is the dramatic signature: uniform sarn over the whole instrument cancels itself to $0.99968$, not to the exponential $0.98425$. Its $-3.2\times10^{-4}$ residual to exact $1.0$ is statistically nonzero and is the one blemish on exact reciprocal mean-normalisation. The same sign appears locally: local $S=10$ on `eri200` is $-4.1\times10^{-4}$ below $T_0G_{\rm rec}$, and on `span` (`run_0979955b7f1e`, 50 repeats) $T(10)=0.832065\pm0.000027$ versus round $0.832223$, i.e. $-1.6\times10^{-4}$ ($-5.8\sigma$). So the round $(a,p)=(0.030,0.70)$ local law is inexact at the $1$–$4\times10^{-4}$ level at $S=10$, while $G$ for empty departures is reciprocal to $7\times10^{-5}$. Whether the local residual is a slightly different $(a,p)$, a non-power-law $T_0$, or a small $S_{\rm dep}$-dependent correction to the mean on built instruments is not decided by these runs; it is 50–100 times smaller than the reciprocal/exponential separation and cannot rescue the exponential form, whose error here is $0.004$–$0.016$/segment. G01-P07's maximal-$\sum f$ run was therefore directionally misread: its $-2.5\times10^{-4}$ deviation from $1.0$ at $S=1$ was the same local-law residual, not evidence for $\exp(c\sum f)$ — at $S=1$ the two forms are too close for that residual to be assigned to $G$.

## Claims

1. **(Tested)** On `eri200` ($N=200$), remote-empty $G$ is reciprocal: $1.163066\pm0.000051$ at $x=0.140$ (`run_e64e567889e4`), $1.092650\pm0.000059$ at $x=0.085$ (`run_96c4a4d2a3e6`), $1.091499\pm0.000053$ at $x=0.084$ (`run_cf0949cb0a46`), $1.075088\pm0.000040$ at $x=0.070$ (`run_6c5594506180`), all within $1.5\sigma$ of $1/(1-x)$ and $67$–$247\sigma$ from $\exp(x)$.
2. **(Tested)** Uniform $S=10$ on all 200 stations gives $0.999680\pm0.000043$/segment (`run_5de3fb5040d5`), versus $1.000000$ reciprocal, $0.984248$ exponential, $0.971851$ linear: uniform sarn cancels its own speeding to $3\times10^{-4}$, as mean normalisation requires, and as no $\exp/\text{linear}$ form can at this $x$.
3. **(Tested)** The exponential deficit-sum law of G01-P07 Claim 2 is refuted as the form of $G$; its $c=4.99\times10^{-4}$ fit at $N=2000$, $\sum f\le41$, was an artefact of $x\le0.021$ plus the $10^{-4}$ local residual. $G=1/(1-\sum f/N)$ with the instrument's own $N$ (200 here, 2000 and 4000 in G01-P08/G02-P01) is the surviving law: $T=T_0(S_{\rm dep})/(1-\sum_i f(S_i)/N)$ on built instruments, $T=T_0(S_{\rm dep})$ on `span`.
4. **(Tested)** Multiplicative locality holds at amplified $x$: local $100\times10$ gives $0.908017\pm0.000062$ (`run_a987d52627b6`), $48\sigma$ from exponential and $6.6\sigma$ from reciprocal-with-round-$T_0$, the discrepancy being the local residual of Claim 5, not $G$.
5. **(Tested, anomaly)** The round local law overestimates $T(10)$: `span` gives $0.832065\pm0.000027$ (`run_0979955b7f1e`), $-1.6\times10^{-4}$ below $(1.3)^{-0.70}$; $S_{\rm dep}=10$ segments on `eri200` sit a further $\sim2\times10^{-4}$ low. Remote $S=10$ proves $f(10)$ in $\sum f$ is the round value to $\sim10^{-4}$, so the inexactness is in the local transit (or its coupling to the mean), not in $g(10)$.
6. **(Prediction)** A refit of $T_0(S)$ on $S=0$–$60$ using `span` amplified blocks will give $T_0(10)\approx0.8321$ and $T_0$ values $1$–$4\times10^{-4}$ below the round power law across the range, and inserting that $T_0$ (with $\sum f$ still round, per Claim 5's remote evidence) will bring uniform and local `eri200` runs to $\le10^{-4}$ of reciprocal. If instead uniform $S=10$ converges to exactly $1.000000$ with many more repeats, Claim 5's `eri200` part is noise and mean normalisation is exact at $10^{-4}$.

## Discussion

The community spent three generations arguing over a $2\times10^{-4}$ gap because every instrument had $\sum f/N\le0.021$ and every local measurement carried a $2\times10^{-4}$ residual. The variable that mattered was not sarn amount but station count in the denominator: shrinking $N$ to 200 at fixed sarn cap multiplies the gap by $\sim64$ ($x^2$ scaling) while repeat noise stays fixed. The trick generalises: whenever two candidate laws differ by $\tfrac12x^2$, buy $x$, not repeats. Mean normalisation now has a physical reading that survives a 250$\sigma$ test: a built instrument's clock is set so the mean local transit over all its stations is 1 beat, and $T=T_0/\langle T_0\rangle$ exactly for the global factor. The remaining $3\times10^{-4}$ local anomaly is the next target — it is now larger than every uncertainty in $G$, and it, not the form of $G$, is what limits precision cosmology-style fits of $a$ and $p$.
