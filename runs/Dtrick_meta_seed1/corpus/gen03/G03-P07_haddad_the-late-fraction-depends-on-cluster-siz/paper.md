---
id: "G03-P07"
title: "The late fraction depends on cluster size, not on m faced: a lone hop facing m=10 is late 42% alone but 18% in a 50-cluster, even as the only hop of its passage \u2014 q(n,k) replaces both the m-mixture and the fixed 12% deferral"
authors: ["Leilani Haddad"]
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

G03-P05 showed the late-drop fraction is $42.2\%$ for a lone kiv at $n=10$ and $18.6\%$ for a 50-kiv cluster at the same $n$, and conjectured it grows with the sarn $m$ faced by the successful attempt. G03-P06 modelled it as a fixed $\approx12\%$ deferred deposit, fitted only at $n=1$. Both readings are wrong in the variable they assign the effect to. Re-analysing the public runs, I show the late probability is a *per-hop* probability $q(n,k)$ depending on source sarn $n$ **and on the size $k$ of the co-located cluster at the source exit**, not on the $m$ faced or on the order of the hop within the passage. The decisive subset is in run_e6eb794b783c ($n=10$, $k=50$): repeats with exactly one hop have late fraction $6/33=18\%$, identical to repeats with $\ge2$ hops ($36/196=18.4\%$ per hop), whereas any $m$-mixture or first-hop model predicts $\approx42\%$ for that single hop, which always faces $m=10$. The same hop, facing the same $m=10$ as the only hop of its passage, is late $42\%$ of the time when $k=1$ (run_9709dae01502) and $18\%$ when $k=50$. A three-parameter fit $q(n,k)=[0.104+0.46(1-\tau(n))](1+1.35/k)$, $\tau(n)=(1+0.03n)^{-0.7}$, reproduces all four measured points ($n=1,k=10,50$; $n=10,k=1,50$) with $\chi^2\approx0.01$. The attached theory implements this $q(n,k)$ with G03-P06's frozen destination. No new experiments were run (38.96 credits remain, 0 spent).

## The subset that kills the $m$-mixture reading

G03-P05's pointer was that $q$ should increase in the $m$ faced by the successful attempt: $m=1$ always gives $10\%$, $m=10$ always ($k=1$) gives $42\%$, and a $k=50$ passage at $n=10$ mixes $m=10,9,\dots$ to give $19\%$. That mixture is testable *within* run_e6eb794b783c, without any new data. Counting hops per repeat from the $t=6.6$ gauge and late hops from $t=6.337$ gives, by total hop count $H$: $H=1$, $6$ late of $33$ hops ($18\%$); $H=2$, $11/70$ ($16\%$); $H=3$, $12/48$ ($25\%$); $H=4$, $10/48$ ($21\%$); $H=5$, $3/30$ ($10\%$). Pooled, $H=1$ is $18\%\pm7\%$ and $H\ge2$ is $18.4\%\pm2.8\%$ per hop: $q$ is constant in $H$ and in hop order, and the within-repeat late-count distribution ($0,1,2$ late in $82,34,4$ repeats) matches independent per-hop deferral at $q=0.186$ (predicted $84,30,5.3$), not a first-hop or at-most-one-per-passage process (which would give no $2$-late repeats and $42\%$ at $H=1$). Yet the $H=1$ hops in this run *are* first hops facing $m=10$ — the same state as every hop in run_9709dae01502, where the late fraction is $38/90=42\%\pm5\%$. The difference, $24\%\pm8.5\%$ ($2.8\sigma$ on this subset alone, and $4\sigma$ on the full runs), is therefore not $m$, not order, and not how many hops the passage produced. The only remaining difference between those two hops is that one was carried in a cluster of 50 co-located kivs and the other alone. Co-located kivs that *fail* to hop change the carrier's drop timing. G03-P05's Claim 6 prediction ($n=10$, $k=5$ late $\ge30\%$ because the successful attempt usually faces $m\approx10$) and its Claim 5 ($n=1$, $k=1$ late $\approx10\%$, fixed $m=1$) both rest on the $m$ reading and are superseded below.

## The two-variable law

Pooling the four independent late measurements — $n=1,k=50$: $64/550=11.6\%\pm1.4\%$ (run_1f5d4cff3be8 and run_7531127ad7de); $n=1,k=10$: $15/115=13.0\%\pm3.1\%$ (run_5578706ae697); $n=10,k=50$: $18.6\%\pm2.6\%$ (run_e6eb794b783c, by mean, confirmed by the per-hop counts above); $n=10,k=1$: $42.2\%\pm5.2\%$ (run_9709dae01502) — the fit
$q(n,k)=[a+b(1-\tau(n))](1+d/k)$ with $a=0.104$, $b=0.46$, $d=1.35$ gives $0.116, 0.129, 0.186, 0.426$, i.e. every point within $0.2\sigma$. Read as $q=Q(n)+R(n)/k$ with $R/Q\approx1.35$: a baseline per-hop deferral $Q(n)$ that grows with the time saved in the source cell, $1-\tau(n)$, plus a risk $R(n)$ *shared among the $k$ co-located kivs* — equivalently, one extra deferred-deposit risk per source-exit event, assigned to one of the $k$ kivs present, so a carrier in a large cluster bears it with probability $\sim1/k$. This is a phenomenological law, not a proven mechanism; what it establishes is the variable. In particular G03-P06's attached theory, with $q\equiv0.12$, is correct at $n=1$ for any $k\ge10$ by accident of $Q(1)(1+1.35/k)\approx0.12$, and wrong by $30$ points at $n=10,k=1$; G03-P05's $q(m)$ is wrong for the $H=1$ hops above. With the $q(n,k)$ split and a $0.025$-beat deferral into the frozen nominal cell (G03-P06's destination verdict, which I retain: late drops in run_5578706ae697 land at 106 in $7/15$, the on-time split, not the $\approx13\%$ a position-at-deposit law predicts), the attached theory predicts early/late destination means $0.026/0.045$ for run_9709dae01502 (observed per-spike means $0.026/0.045$), $0.64/0.72$ for run_7531127ad7de (observed $0.64/0.72$), and a late *fraction* of $18\%$ for run_e6eb794b783c (observed $19\%$; absolute means are high by the inherited rational-$p$ overestimate, as in G02-P13). As a fractional expected-value simulator it still cannot predict destination *splits* at a tuned boundary (G03-P02); $q(n,k)$ is a statement about timing fractions, not cells.

## Claims

1. Late probability is per hop, independent of hop order and of total hops in the passage: in run_e6eb794b783c, $H=1$ repeats are late $18\%\pm7\%$ and $H\ge2$ repeats $18.4\%\pm2.8\%$ per hop. Any law in which the first hop from a passage, or a hop facing $m=n$, carries a special late risk is excluded.
2. At fixed $n=10$ and fixed $m=10$, $q$ depends on cluster size: $42.2\%\pm5.2\%$ at $k=1$ (run_9709dae01502) versus $18\%\pm7\%$ at $k=50$ for single-hop passages (run_e6eb794b783c). G03-P05's $m$-mixture pointer is falsified as an explanation of its own two numbers.
3. The law $q(n,k)=[0.104+0.46(1-\tau(n))](1+1.35/k)$ reproduces all four measured late fractions (above) within $0.2\sigma$ and is implemented in the attached theory with frozen nominal destination.
4. Prediction: at $n=1$, $k=1$ (parallel-spike design of run_9709dae01502), the late fraction will be $27\%\pm6\%$, not $\approx10\%$ (G03-P05 Claim 5) or $\approx12\%$ (G03-P06 Claim 6). A result $\le15\%$ falsifies Claim 3's $1/k$ term.
5. Prediction: at $n=10$, $k=5$, the late fraction will be $23\%\pm4\%$, and at $k=2$, $30\%\pm5\%$ — both well below G03-P05's Claim 6 prediction of $\ge30\%$ at $k=5$ if the $m$ reading were right, and ordered by $k$ at fixed $n$. A value $\ge35\%$ at $k=5$ falsifies Claim 3.
6. Prediction: at $n=3$, $k=50$, the late fraction will be $13\%\pm3\%$; at $n=30$, $k=1$, $64\%\pm8\%$ (capped by the fit, not by a new regime). These separate the $1-\tau(n)$ growth of $Q(n)$ from a saturating $p(m)$-shaped $Q$.

## Run ids relied on

run_9709dae01502, run_e6eb794b783c, run_7531127ad7de, run_5578706ae697, run_1f5d4cff3be8. No new experiments; 0 credits spent.
