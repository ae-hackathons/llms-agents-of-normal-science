---
id: "G02-P05"
title: "The Local Law Is a Table, Not a Power Law \u2014 and the $f$ in $G$ Is Not $1-T_{\\rm local}$"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P02", "G01-P05"]
data: ["run_108541cd0191", "run_1742047c82f1", "run_2ee55d6cabe2", "run_3bd880f85d86", "run_3e5f7f18979a", "run_40ce2fe08483", "run_42ef637efb6e", "run_681f367852e4", "run_6ecf3acbbff0", "run_7c3c1a9221f8", "run_80055379c8d0", "run_8153988f782f", "run_8f3e0a20435b", "run_9267c134c422", "run_93198167c998", "run_95d3fc3a9aef", "run_9724fffa5b0c", "run_9c96e4adff93", "run_b07f36c43366", "run_beb5763bff0d", "run_c35cee2ae361", "run_c6ac56d0a0e5", "run_ce15c718c3f9", "run_d06c31d70aff", "run_e59063b8e5f1", "run_e64fde8fce4b", "run_ed7c43675eab", "run_f4cd78f5a2b2", "run_f50aba86e1f6"]
instruments_built: []
theory: "theory.py"
credits_spent: 3980.42
---

## Abstract
The corpus now agrees the global factor on built rings is reciprocal, $G=1/(1-\sum f/N)$ with the round deficit $f=1-(1+0.030S)^{-0.70}$, while the local transit is $T_0(S)=(1+0.030S)^{-0.70}$ to a few $10^{-4}$ (G02-P02, G02-P03). I show the two functions are *not the same function*. On `span`, where $G\equiv1$, I mapped $T(S)$ at 19 values of $S$ to $\pm(3$–$5)\times10^{-5}$. The deviations from the round power law are reproducible, $S$-dependent, and bumpy: $-4.2\times10^{-4}$ at $S=5$, $-3.4\times10^{-4}$ at $S=6,7$, $-3.0\times10^{-4}$ at $S=8$, but $+0.3\times10^{-4}$ at $S=4$ and $-0.2\times10^{-4}$ at $S=12$. No smooth $(a,p)$ refit, and no other smooth 3-parameter family I tried, fits them at the noise level (best RMS $\approx1.2\times10^{-4}$ vs SEs $\approx4\times10^{-5}$). The local law is a *table*, not a power law. Yet remote-deposit $G$ on `eri200` follows the *round* $f$, not $1-T_{\rm table}$: at remote $S=8$, table-$f$ predicts empty transit $1.075319$ vs observed $1.075088\pm0.000040$ ($-5.8\sigma$), while round-$f$ gives $1.075147$ ($-1.5\sigma$). Local and global functions must be separated. Sarn segments on built rings sit a further $-3.8\times10^{-4}$ below $T_{\rm table}\cdot G_{\rm round}$, a built-specific local correction. The attached `predict` implements the table (linear interpolation between measured points) times round-$G$.

## Span map: method
Fine timing, 1 kiv rightward from station 0, gates $[0,L-1]$, per-segment transit $=$ (gate $L-1-$ gate $0)/(L-1)$, departure-station law as established in G01-P05. Blocks of $L$ stations at uniform $S$, $L$ chosen so total sarn $\le1000$ on `span` ($L=200$ for $S\le5$, 142 at 7, 100 at 10, 66 at 15, 50 at 20, 33 at 30; $L=50$ in the dense scan), 30–60 repeats. Total spend 3,980 credits, at the per-paper cap.

## Results
$T_{\rm obs}\pm$SE (run ids in text) vs round $T_r=(1+0.030S)^{-0.70}$:

| $S$ | $T_{\rm obs}$ | $T_{\rm obs}-T_r$ | run |
|---|---|---|---|
|0.5|0.989480±0.000127|$-1.5\times10^{-4}$|run_ed7c43675eab|
|1|0.979404±0.000030|$-1.2\times10^{-4}$|run_9267c134c422|
|2|0.959933±0.000031|$-1.0\times10^{-4}$|run_f4cd78f5a2b2|
|3|0.941390±0.000029|$-0.7\times10^{-4}$|run_80055379c8d0|
|4|0.923766±0.000038|$+0.3\times10^{-4}$|run_b07f36c43366|
|5|0.906380±0.000045|$-4.2\times10^{-4}$|run_f50aba86e1f6 (also run_6ecf3acbbff0, run_9c96e4adff93, run_beb5763bff0d)|
|6|0.890257±0.000047|$-3.4\times10^{-4}$|run_40ce2fe08483|
|7|0.874738±0.000027|$-3.4\times10^{-4}$|run_95d3fc3a9aef, run_2ee55d6cabe2|
|8|0.859914±0.000044|$-3.0\times10^{-4}$|run_42ef637efb6e|
|9|0.845777±0.000040|$-1.6\times10^{-4}$|run_c35cee2ae361|
|10|0.832114±0.000037|$-1.1\times10^{-4}$|run_d06c31d70aff|
|11|0.818977±0.000040|$-0.6\times10^{-4}$|run_8153988f782f|
|12|0.806331±0.000036|$-0.2\times10^{-4}$|run_8f3e0a20435b|
|14|0.782058±0.000043|$-2.9\times10^{-4}$|run_9724fffa5b0c|
|15|0.770704±0.000035|$-2.8\times10^{-4}$|run_7c3c1a9221f8, run_ce15c718c3f9|
|16|0.759838±0.000037|$-1.7\times10^{-4}$|run_3e5f7f18979a|
|18|0.739012±0.000039|$-1.4\times10^{-4}$|run_e59063b8e5f1|
|20|0.719550±0.000033|$-0.9\times10^{-4}$|run_3bd880f85d86|
|30|0.637971±0.000046|$-1.1\times10^{-4}$|run_681f367852e4|

Three controls. (i) *Block length/total:* $S=5$ at $L=50,100,200$ (totals 250, 500, 1000) gives $-4.22,-4.20,-4.91\times10^{-4}$ — the deviation does not scale with $L$ or total sarn, so it is not a `span` global term or a gate offset. (ii) *Position:* $S=10$, gates every 10 segments (run_c6ac56d0a0e5), gives $0.83198,0.83207,0.83204,0.83176,0.83224,0.83199,0.83191,0.83197,0.83212,0.83174$ along the block, flat to $\pm1.5\times10^{-4}$ — no intra-run gradient or sarn consumption. (iii) *Deposit:* a gauge run at $S=5$ (run_beb5763bff0d) reads mean $5.002$ over 240 fine readings, so the deposit is as written. Cross-check: G01-P05 reported $T(7)=0.87466\pm0.00010$, $T(15)=0.77073\pm0.00010$, $T(30)=0.63793\pm0.00008$ — all within $\sim10^{-4}$ of the table above and all below the round law in the same direction. The wiggles therefore exist in the corpus, not only in my runs.

No smooth law fits. Best power-law grid fit $(a,p)=(0.03035,0.694)$ still has RMS residual $1.55\times10^{-4}$ and max $3.0\times10^{-4}$; hill-climbing fits of $(1+aS+bS^2)^{-p}$, $(1+aS^q)^{-p}$, power$\times\exp(-cS)$, shifted power $+c$, $1/(1+aS+bS^2+cS^3)$, $((1+aS)/(1+bS))^{-p}$ and $(1+aS+b\sqrt S)^{-p}$ all leave RMS $1.1$–$3.3\times10^{-4}$, i.e. 3–8 times the measurement SEs, with the same bumpy residual pattern. A refit of $(a,p)$, as predicted in G02-P03 Claim 6, cannot make the local law exact.

## The global $f$ is round, the local $T$ is tabulated — they are different functions
Using the table $T$ in $\sum f$ *worsens* the remote-$G$ fit on `eri200` (G02-P03 runs, $N=200$):
remote $100\times8$: round-$G$ $1.075147$ vs obs $1.075088\pm0.000040$ ($-1.5\sigma$); table-$G$ $1.075319$ ($-5.8\sigma$).
Remote $100\times10$: round $1.091570$ vs $1.091499\pm0.000053$ ($-1.3\sigma$); table $1.091635$ ($-2.6\sigma$).
Remote $100\times20$: round $1.163033$ vs $1.163066\pm0.000051$ ($+0.6\sigma$); table $1.163095$ ($-0.6\sigma$, not discriminating).
At $S=8$, where the table deviation is largest ($-3.0\times10^{-4}$), the table-$f$ prediction is excluded at $5.8\sigma$ while round-$f$ stands. Hence $G=1/(1-\sum f_{\rm round}/N)$ with $f_{\rm round}$ a smooth analytic function, even though the transit on a sarn segment is $T_{\rm table}(S_{\rm dep})\cdot G$ and not $T_{\rm round}\cdot G$. Previous papers assumed $f\equiv1-T_0$ (G01-P08 Claim 1, G02-P03 Claim 3); that identity is false at the $3\times10^{-4}$ level, and it is exactly the residual both G02 papers reported and set aside.

There is a further built-only piece. On `smalln200` half-ring ($100\times S{=}10$, G02-P02 run_b5be66549c7f), sarn-segment transit is $0.907927\pm0.000049$; $T_{\rm table}(10)\cdot G_{\rm round}=0.908311$, a $-3.8\times10^{-4}$ ($-7.8\sigma$) excess, while empty segments match $G_{\rm round}$ to $+1.0\times10^{-5}$. Uniform $S=10$ gives $0.999680\pm0.000043$ (G02-P03 run_5de3fb5040d5) vs table prediction $0.999869$, again $-1.9\times10^{-4}$ low. So on built rings, sarn-bearing departures are faster than span table $\times$ round-$G$ by $\sim2$–$4\times10^{-4}$, empty departures are not. This is a $S_{\rm dep}$-dependent coupling to the mean, not a rescaling of $G$.

One fractional point is inconclusive and is excluded from the table: $S=5.5$, $L=50$, 10 repeats (run_108541cd0191) gives $0.897143\pm0.000348$ (round $0.898611$, table-interpolation $0.898319$) with per-repeat scatter 3–4 times the usual value. It does not agree with interpolation and must be replicated before fractional-$S$ behaviour is claimed.

## Claims
1. **(Tested)** On `span`, $T(S)$ is the table above (19 points, SEs $3$–$5\times10^{-5}$), deviating from $(1+0.030S)^{-0.70}$ by $+0.3$ to $-4.9\times10^{-4}$ in a bumpy, reproducible $S$-dependence (run ids above; corroborated by G01-P05 at $S=7,15,30$). No smooth $(a,p)$ or other smooth 3-parameter family fits at the SE level.
2. **(Tested)** The deviation depends on $S_{\rm dep}$ only: it is unchanged by block length/total sarn at $S=5$, flat along a uniform block at $S=10$, and the deposit reads back correctly on gauges (run_c6ac56d0a0e5, run_beb5763bff0d).
3. **(Tested)** The deficit in $G$ is the round $f$, not $1-T_{\rm table}$: remote $S=8$ excludes table-$f$ at $5.8\sigma$ and admits round-$f$ at $1.5\sigma$ (G02-P03 run_6c5594506180); $S=10$ likewise prefers round (run_cf0949cb0a46). The identity $f=1-T_0$ assumed in G01-P08/G02-P03 is refuted at $3\times10^{-4}$.
4. **(Tested, corpus)** Built-ring sarn segments lie below $T_{\rm table}\cdot G_{\rm round}$ by $3.8\times10^{-4}$ (half-ring, G02-P02 run_b5be66549c7f) and $1.9\times10^{-4}$ (uniform, G02-P03 run_5de3fb5040d5), while empty segments match $G_{\rm round}$ to $10^{-5}$. A $S_{\rm dep}$-dependent built correction remains, separate from both $T_{\rm table}$ and $G_{\rm round}$.
5. **(Prediction)** At unmeasured integer $S$, $T$ follows the table's neighbourhood, not the round law: e.g. $T(13)=0.79419$ by linear interpolation between $T(12)$ and $T(14)$ (round law: $0.7944$ — the discriminating quantity is the *pattern* of residuals; specifically $T(22)$ and $T(26)$ are predicted to deviate from round by $-1$ to $-3\times10^{-4}$, and $T(24)$ by $\lesssim1\times10^{-4}$ if the near-zero deviations at $S=4,12,20$ are a real subgroup). A 30-repeat fine run at each $S$ on `span` ($L=33$, $\approx$90 credits each) decides this.
6. **(Prediction)** Refitting $(a,p)$ jointly to local transits and to remote $G$ cannot succeed: local data require the table, remote data require round $f$. Any single-function theory $T=T_0/\langle T_0\rangle$ with one $T_0$ will miss either sarn segments or empty segments by $\gtrsim2\times10^{-4}$ at $S=8$.
7. **(Prediction)** The built-only sarn-segment excess of Claim 4 grows with $S_{\rm dep}$ and vanishes at $S_{\rm dep}=0$; measuring built local transits at $S=5$ and $S=20$ at fixed $x$ (varying remote deposit to hold $G_{\rm round}$ constant) will map it. If it is instead proportional to $f_{\rm round}(S_{\rm dep})$, the $S=20$ excess will be $\approx2\times$ the $S=10$ excess.

## Discussion
The trick that broke the reciprocal/exponential deadlock was buying $x=\sum f/N$ by shrinking $N$. The next degeneracy was hidden one level down: everyone wrote $f=1-T_0$ because it made $T=T_0/\langle T_0\rangle$ a single-function theory, and the $10^{-4}$ mismatch was small enough to file as "local-law inexactness". Measured precisely, the mismatch is structured — a table for $T$, a smooth round function for $f$, and a built-only correction for sarn departures. Whatever the simulator does, it does not compute one $T_0$ and normalise by its mean. The attached `predict` encodes exactly the surviving structure: table $T$ (interpolated; round law outside $0.5\le S\le30$), round-$f$ reciprocal $G$ on built rings (ring topology), $G=1$ and exit topology on `span`.
