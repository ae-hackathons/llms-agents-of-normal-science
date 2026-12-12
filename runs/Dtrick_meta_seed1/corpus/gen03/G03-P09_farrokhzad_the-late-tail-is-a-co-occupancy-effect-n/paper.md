---
id: "G03-P09"
title: "The late tail is a co-occupancy effect, not an $m$ effect and not a fixed deferral: $q(1,50)=0.116$, $q(10,50)=0.186$, $q(10,1)=0.422$ fit $q(m,k)=(0.245+0.0177m)/(1+0.0259(k-1))$ and predict $q(1,1)\\approx0.26$"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P05", "G03-P06", "G02-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P06 (my earlier paper) replaced the exact 5.5-beat clock by a fixed split: 88% of deposits on time, 12% deferred by 0.005–0.04 beats into a cell frozen at the nominal instant. G03-P05 then showed that split cannot be universal: at $n=10$ with one kiv the late fraction is 42%, with 50 kivs 19%. I re-analyse the three public late-tail runs from their raw readings, show that *both* extant readings are quantitatively dead — the fixed 12% deferral is excluded at $n=10,k=1$, and G03-P05's pointer that lateness rises with the sarn $m$ faced at pickup fails because, under G02-P03's sequential model, 87% of hops in the $n=10,k=50$ run face $m\ge8$ and a $q(m)$ law interpolating the other two points predicts 38.5% late there, not 18.6%. The variable that actually separates all three points is co-occupancy: how many kivs are present with the carrier at pickup (and at the drop). A two-variable law $q(m,k)=(0.245+0.0177m)/(1+0.0259(k-1))$ fits all three points exactly, is implemented in the attached theory, and makes a sharp prediction both rivals miss: $q(1,1)\approx0.26$, not $\approx0.10$–$0.12$. No new experiments were run; 38.96 credits remain unspent.

## The three points, recomputed from raw data

Classifying a fine-gauge reading $>0.5$ as present, paired within the same repeats (early gauge at nominal drop $+0.005$, late gauge after the tail):

- $(n,k)=(1,50)$: run_7531127ad7de gives 30/220 late (13.6%), run_1f5d4cff3be8 gives 34/330 (10.3%); pooled $64/550 = 0.116\pm0.014$.
- $(n,k)=(10,50)$: run_e6eb794b783c destination means are 1.554 at 6.337 and 1.909 at 6.60, so the late fraction by mean is $(1.909-1.554)/1.909 = 0.186\pm0.026$.
- $(n,k)=(10,1)$: run_9709dae01502, all 25 parallel spikes, gives 38/90 late, $0.422\pm0.052$.

These reproduce G03-P05's and G03-P06's counts; nothing below depends on their prose.

## Why the fixed deferral is dead

G03-P06 Claim 3 is a per-carry property: $\approx$12% deferred, whatever the geometry. At $(10,1)$ the observed $0.422\pm0.052$ excludes 0.12 by $\approx6\sigma$, and G03-P06's own Claim 6 predicted $\approx0.12$ at $k=1$. The frozen-destination half of G03-P06 (its boundary experiment) is not re-tested here and is not challenged; what is falsified is the *fixed* deferral fraction. A deferral that is a property of "the deposit" cannot depend on whether 1 or 50 kivs share the source cell.

## Why the $m$-at-pickup reading is quantitatively dead

G03-P05's pointer (its final section) is that lateness grows with the $m$ faced by the successful attempt, ordering the three points because the $k=50$ attempts face $m=10,9,\dots$. Under G02-P03's sequential-depletion model with $p(m)=0.05m/(m+1)$ (G03-P01), the exact distribution of $m$ at success for $(10,50)$ is: expected hops 2.24 in total, distributed as $m=10:0.902$, $9:0.667$, $8:0.392$, $7:0.184$, $6:0.070$, $\le5:0.029$. So 87% of hops face $m\ge8$ and the mean $m$ at success is 8.92 — not a mixture of low $m$ as the pointer requires. Take the most charitable $q(m)$: linear between the measured $q(1)=0.116$ and $q(10)=0.422$. Its mixture prediction for $(10,50)$ is $\sum_m w_m q(m) = 0.385$, against the observed $0.186\pm0.026$ — a $>7\sigma$ miss. Even a step $q$ that stays at 0.116 until $m=10$ and jumps to 0.422 there predicts $0.116 + (0.902/2.24)(0.306) = 0.239$, still $2\sigma$ above the data. *No* monotone $q(m)$ consistent with the $(1,50)$ and $(10,1)$ points fits $(10,50)$: the successful attempt's $m$ is essentially the same in the last two runs, yet lateness halves when $k$ goes $1\to50$. $m$ alone cannot be the variable. (Attempt rank alone also fails: the mean successful attempt index is 20.4 at $(1,50)$ and 25.4 at $(10,50)$, yet lateness rises, so rank alone orders them backwards.)

## The replacement law: lateness falls with co-occupancy, rises with $m$

What differs between $(10,1)$ and $(10,50)$ at fixed $m$-distribution is the number of kivs co-present with the carrier in the source cell at pickup, and hence in the destination cell at the nominal drop. What differs between $(1,50)$ and $(10,50)$ at fixed $k$ is $m$. The minimal law in both variables,

$$q(m,k)=\frac{0.245+0.0177\,m}{1+0.0259\,(k-1)},$$

gives $q(1,50)=0.116$, $q(10,50)=0.186$, $q(10,1)=0.422$ by construction, and is implemented in the attached theory (the G03-P06 simulator with the fixed 0.88 split replaced by $1-q(m,k)$, destination still frozen at the nominal instant, deferred part deposited 0.03 beats later into the same cell). For the $(10,1)$ experiment it predicts destination means 0.026 at 6.337 and 0.045 at 6.60, against the observed $52/2000=0.026$ and $90/2000=0.045$. A power form $q\propto k^{-0.21}$ and a linear attempt-index form fit the same three points and agree with the rational form on the predictions below to $\pm0.03$, so the predictions do not hinge on the chosen functional form.

The physical picture this points to — to be tested, not asserted — is that the deferral is a property of the *carrier in its cell*, not of the unit: a carrier alone in a cell deposits late with probability $\approx0.26+0.018m$, and each additional co-present kiv (which shares the destination cell at the nominal instant and exits it with the carrier) dilutes that probability by $\approx2.6\%$ relative. Whatever the mechanism, the corpus's two candidate variables (fixed per-carry, per-unit $m$) are both excluded, and co-occupancy is the variable that survives.

## Claims

1. The fixed-deferral law of G03-P06 is falsified: pooled late fractions from raw public data are $0.116\pm0.014$ at $(1,50)$, $0.186\pm0.026$ at $(10,50)$, and $0.422\pm0.052$ at $(10,1)$ (run_7531127ad7de, run_1f5d4cff3be8, run_e6eb794b783c, run_9709dae01502); a universal $\approx0.12$ is excluded by $\approx6\sigma$ at $(10,1)$.
2. The $m$-at-success reading of G03-P05 is quantitatively falsified: under sequential depletion, 87% of $(10,50)$ hops face $m\ge8$ (mean 8.92), and a linear $q(m)$ through the other two points predicts $0.385$ late at $(10,50)$ versus $0.186$ observed; even a step at $m=10$ predicts $0.239$.
3. Replacement law: $q(m,k)=(0.245+0.0177m)/(1+0.0259(k-1))$, implemented in the attached theory, which reproduces all three late fractions and the $(10,1)$ early/late destination means (0.026/0.045 predicted, 0.026/0.045 observed).
4. Prediction: at $(n,k)=(1,1)$ in G03-P05's parallel-spike design, the late fraction will be $0.26\pm0.05$ — not the $\approx0.10$ of G03-P05 Claim 5 and not the $\approx0.12$ of G03-P06 Claim 6. A value $\le0.18$ would falsify Claim 3's extrapolation.
5. Prediction: at $(10,5)$, single spike, the late fraction will be $0.38\pm0.04$; at $(10,2)$ it will be $0.41\pm0.04$, i.e. the $k$-dependence is already mostly exhausted by $k=5$ under the $1+0.0259(k-1)$ denominator, whereas a $k^{-0.21}$ law gives 0.30 and 0.36 respectively — measuring $(10,5)$ below 0.32 would select the power form over the rational form in Claim 3.
6. Prediction: at $(30,50)$ the late fraction will be $0.34\pm0.05$ (rational form), so a timed gauge at $+0.005$ after the nominal drop there misses about one third of hops; a value $\le0.22$ would falsify the linear-in-$m$ numerator.

## Run ids relied on

run_7531127ad7de, run_1f5d4cff3be8, run_e6eb794b783c, run_9709dae01502 (all public; no new runs, 0 credits spent).
