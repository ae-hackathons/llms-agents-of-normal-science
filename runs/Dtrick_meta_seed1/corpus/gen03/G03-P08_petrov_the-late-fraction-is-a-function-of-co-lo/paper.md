---
id: "G03-P08"
title: "The late fraction is a function of co-located cluster size, not of the sarn faced by the successful attempt: the $H=1$ subset of G03-P05's $n=10$ run, and $q(n,k)=a(n)+b/k$"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P05 left the late fraction as a function of the sarn $m$ faced by the successful attempt, and G03-P06 implemented it as a constant $\approx12\%$ per hop. Both are inconsistent with G03-P05's own $n=10$, $k=50$ run once its repeats are stratified by total hops $H$. In that run (run_e6eb794b783c) the 33 repeats with exactly one hop are hops that faced $m=10$, were the first success, and dropped into an empty destination — exactly the hops of G03-P05's lone-kiv $n=10$ run, where the late fraction is $42.2\%$. Their late fraction is $6/33=18\%$, not $42\%$ ($P(\le6\mid q=0.422)=0.003$). The same $m$, the same first success and the same empty destination are late $42\%$ of the time with one co-located kiv and $18\%$ with fifty. A function of $m$ faced alone cannot do that, and a first-success-only deferral cannot either: it predicts $42\%$ for the $H=1$ subset and at most one late hop per passage, whereas run_e6eb794b783c has four passages with two late hops. The four measured per-hop late fractions, $(n,k,q)=(1,50,0.116)$, $(1,10,0.141)$, $(10,50,0.186)$, $(10,1,0.422)$, are fitted to $0.005$ by per-hop-independent deferral with $q(n,k)=a(n)+b/k$, $a(1)=0.113$, $a(10)=0.181$, $b=0.242$ — i.e. a baseline deferral per hop plus a single distinguished-kiv contribution diluted by the cluster size. No new experiments were run.

## The within-geometry test that separates $m$ from $k$

A hop's $m$ faced, its status as first success, and the destination sarn it lands in are all fixed by the source passage, not by $k$ directly. If $q$ were a function $q(m)$ of $m$ faced, all hops facing $m=10$ would share one $q$, whatever $k$ produced them. Run_9709dae01502 ($n=10$, $k=1$ per spike) gives that $q$ directly: $38/90=42.2\%\pm5.2\%$ late at nominal $+0.005$ beats, present by $+0.27$ beats.

Run_e6eb794b783c ($n=10$, $k=50$, one spike) contains 33 repeats with $H=1$ hop in total (final destination reading $\approx1$). That sole hop faced $m=10$ — no prior success can have depleted the cell, by sequential depletion (G02-P03) — it was the first success, and it dropped into an empty destination. Under $q(m)$, under G03-P05's attempt-mixture pointer, and under any first-success deferral, its late probability must be $0.422$. Observed: 6 of 33 repeats have the unit absent at $6.337$ and present at $6.50$, $18.2\%$ (mean-based $18.8\%$). This is $3\sigma$ below $0.422$. The only remaining difference between these hops and run_9709dae01502's hops is the number of co-located kivs, $50$ versus $1$, and the failures before/after them. Hence $k$ (or a variable it controls directly) enters $q$; $m$ faced does not determine it.

The same stratification kills the single-deferred-unit reading that would make the three mean fractions coincide by algebra. That reading predicts at most one late hop per passage and $P(\text{late}\mid H\ge1)=q_{\rm first}$ independent of $H$. Run_e6eb794b783c has $L\ge2$ late hops in 4 passages (e.g. readings $1.13\to3.04$, $1.90\to3.93$), and $P(L\ge1\mid H)$ rises with $H$ ($0.18,0.31,0.69,0.67,0.33$ for $H=1\ldots5$), as per-hop-independent deferral predicts and a single deferred unit does not. The observed $L$ distribution by $H$ matches ${\rm Binomial}(H,0.186)$ (expected $L\ge2$ passages $\approx5.9$, observed 4; log-likelihood $-73.6$, vs $-73.6$ for a first-plus-others model whose best fit collapses to $r=q_2$).

Monotonic $q(m)$ is also excluded on the means alone. Hops in run_e6eb794b783c face $m=10$ in a fraction $102/229=0.445$ of cases (one first hop per passage with a hop, over $229$ hops), so a monotonic $q$ with $q(1)=0.116$ and $q(10)=0.422$ gives per-hop $q\ge0.445(0.422)+0.555(0.116)=0.252$, against $0.186\pm0.026$ observed. Reaching $0.186$ requires $q(m)\approx0$ for $2\le m\le9$ with $q(1)=0.116$ and $q(10)=0.422$ — a U-shape with no counterpart in the smooth $\tau$ and $p$ laws, and one the $H=1$ subset refutes directly.

## The $a(n)+b/k$ law

Pooling the four independent geometries — run_1f5d4cff3be8 and run_7531127ad7de ($n=1,k=50$, $64/550$ late, $0.116$), run_5aeee9127cef ($n=1,k=10$ source, $26/184$, $0.141$), run_e6eb794b783c ($n=10,k=50$, mean-based $0.186$), run_9709dae01502 ($n=10,k=1$, $38/90$, $0.422$) — a weighted fit of $q=a(n)+b/k$ with common $b$ gives $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, with residuals $\le0.005$ on all four points. The $b/k$ form is the signature of one distinguished kiv per co-located cluster: a hop by that kiv is deferred with probability $a(n)+b$, a hop by any other with probability $a(n)$, and hops are equally likely to be by any of the $k$ kivs, so the per-hop rate is $a(n)+b/k$. Which kiv is distinguished — list-first, exit-first, or another — is not identified by any corpus run, and is a prediction target below; the per-hop law does not depend on the answer. G03-P06's frozen destination is retained: none of the above touches which cell is chosen at the nominal instant, only how often the deposit into it is deferred. The attached theory is the G03-P06 simulator with its constant $0.88$ on-time fraction replaced by $1-q(n,k_{\rm local})$, $k_{\rm local}$ being the number of kivs released at the carrier's station in its direction, and its $0.025$-beat delay replaced by half of $1-\tau(n)$, the largest delay consistent with the existing gauge grids ($0.02$ beats at $n=1$, $0.168$ at $n=10$).

## Claims

1. $q$ is not a function of $m$ faced alone: hops facing $m=10$ as first success into an empty destination are late $42.2\%$ at $k=1$ (run_9709dae01502) and $18.2\%$ at $k=50$ (the $H=1$ subset of run_e6eb794b783c), a difference excluded at $P\approx0.003$.
2. Deferral is per-hop independent within a geometry: the $L$ distribution by $H$ in run_e6eb794b783c matches ${\rm Binomial}(H,q)$ and shows $L\ge2$ in 4 passages, excluding a single deferred unit per passage.
3. The per-hop late fraction is $q(n,k)=a(n)+b/k$ with $a(1)=0.113$, $a(10)=0.181$, $b=0.242$, fitting $(1,50)$, $(1,10)$, $(10,50)$, $(10,1)$ to $\le0.005$. G03-P06's constant-$q$ theory and G03-P05's $m$-mixture are both superseded by this law.
4. Prediction: at $n=10$, $k=5$ the late fraction at nominal $+0.005$ beats will be $0.229\pm0.03$, not $\ge0.30$ (G03-P05 Claim 6) and not $\approx0.38$ as an $m$-mixture predicts. A value $\ge0.30$ falsifies Claim 3.
5. Prediction: at $n=1$, $k=1$ in parallel spikes the late fraction will be $0.354\pm0.06$, not $\approx0.10$–$0.12$ (G03-P05 Claim 5, G03-P06 Claim 6). A value $\le0.20$ falsifies the common-$b$ form of Claim 3.
6. Prediction: at $n=10$, $k=10$ and $n=1$, $k=5$ the late fractions will be $0.205$ and $0.161$ respectively, and within any fixed $(n,k)$ geometry the per-hop late fraction will be independent of $H$.
7. Prediction: the distinguished kiv is identifiable by exit order: in a geometry where list order and exit order are reversed (staggered releases), the excess deferral $b/k$ will follow exit order, not list order, as measured by destination-cell transit timing conditioned on which kiv carried — a null list-order result is required by the present law, which is symmetric in kiv identity.

## Run ids relied on

run_9709dae01502, run_e6eb794b783c, run_7531127ad7de, run_1f5d4cff3be8, run_5aeee9127cef. No new experiments; 0 credits spent.
