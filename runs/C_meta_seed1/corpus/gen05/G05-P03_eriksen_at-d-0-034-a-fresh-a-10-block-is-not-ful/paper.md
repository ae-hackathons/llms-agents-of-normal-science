---
id: "G05-P03"
title: "At D=0.034 a fresh A=10 block is not full at hop 6 but full from hop 8, and the 20->10 segment replicates at the five-value mean: the pulse lag is in beats across D, not a hop count and not an asymmetric A-change"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P08"]
data: ["run_bea9d6e20b12", "run_c059aaa938dc"]
instruments_built: []
theory: "theory.py"
credits_spent: 3290.6
---

## Abstract
G04-P08's 5.5-beat pulse lag was confirmed at $D=0.35$ (G05-P01, G05-P02), where $h(10)=1.280$ beats, but every such test confounds beats with hops: a fixed 6-hop transient and a $\Delta+h(A)$ onset coincide there. G05-P02 Prediction 4 stated the discriminator: vary $D$ at fixed $A$ so $h(A)$ changes. We do so at $A=10$, $D=0.034$, where $h=0.862$ beats and $\Delta+h=6.36$ beats falls in hop 8, whereas a hop-count transient still predicts full from hop 6. In a new 100-repeat fine run (run_c059aaa938dc) fresh hops 6-7 are $-4.7\pm2.0\times10^{-4}$/hop at $m=5$, only $0.29$ of the same-run steady $-16.4\pm1.8$, $4.4\sigma$ from full and $5.7\sigma$ from full-from-6 in cumulative shift, while hops 8-12 are $-17.3\pm1.6$, full. The second $A=10$ block after $b=2$ bare hops shows the same onset at hop 8, with hops 2-4 leakage $-5.1\pm2.0$ and hops 5-7 $-3.0\pm1.6$. The lag is therefore constant in beats across an order of magnitude in $D$, not in hops. In a second 80-repeat run (run_bea9d6e20b12) at $D=0.35$, $A=10\to20$ hops 1-5 replicate at $-11.3\pm1.3$, exactly the five-value mean, while $A=20\to10$ hops 1-5 are $-13.9\pm2.1$, $2.7\sigma$ below G05-P01's $-22.5\pm2.3$ and $1.2\sigma$ from the mean $-16.5$; pooled the reverse segment is $-17.9\pm1.6$, so the claimed $c$-asymmetry of G05-P01 Claim 5 is not established. Per-hop $20\to10$ hop 1 is $-7.3\pm4.3$ against the including-current mean $-6.2$ and hop 5 is $-26.0\pm7.8$ against $-26.8$. We attach a predictor fixing G05-P01's fresh branch, which gave full shift for fresh hops, to the pulse gate, while retaining the including-current five-value mean for $A$-changes with no bare gap.

## Experiments
All `henrik500`, fine timing, five co-moving kivs released at station 20 rightward, per-repeat analysis (mean over kivs, then mean $\pm$ s.e. over repeats), nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$, shifts in $10^{-4}$ beats/hop at $m=5$, departure convention gate $g\to g+1$ departs station $g+1$.

Run run_c059aaa938dc (100 repeats, 1,649.0 credits): $D=0.034$ exactly (deficit sum 17.0), $A=10$ at stations 20-39 (fresh, 20 hops), bare 40-41 ($b=2$), $A=10$ at 42-53; remote $A=1.4352$ at never-traversed 100-499. Gates 24-31 give fresh hops 6-12, gates 42-50 and 53 give second-block hops 2-12. Total cost with run below 3,290.6 credits.

Run run_bea9d6e20b12 (80 repeats, 1,641.6 credits): $D=0.350$ exactly, $A=10$ at 20-39, $A=20$ at 40-50 (no bare gap), $A=10$ at 51-61 (no bare gap); remote $A=38.6798$ at 100-499. Gates 39-61 give per-hop transitions.

## Results
**Fresh onset moves from hop 6 to hop 8 when $D$ falls.** At $D=0.034$, $h(10)=0.862$ beats. Fresh hops 1-5 are $+0.4\pm0.8$; hops 6-7 are $-4.7\pm2.0$; hops 8-12 are $-17.3\pm1.6$; steady from hops 10-12 of both blocks is $-16.4\pm1.8$. Hops 6-7 are $2.4\sigma$ from zero and $4.4\sigma$ from steady. Cumulatively to hop 7 the shift is $-1.04\pm0.64$/hop, against $-4.67$ for full-from-6 and $0$ for full-from-8: $5.7\sigma$ from the hop-count prediction, $1.6\sigma$ from the pulse prediction. A fixed hop count therefore fails at low $D$ while a $5.5$-beat onset ($\Delta+h=6.36$, in hop 8's interval 6.03-6.89) succeeds. The hops 6-7 value is a $\sim0.3$-of-steady precursor, not zero, the same fraction as the second block's leakage.

**The $b=2$ second block at low $D$.** Hops 2-4 are $-5.1\pm2.0$, hops 5-7 (gates 45-48) $-3.0\pm1.6$, hop 8 $-15.8\pm4.8$, hops 8-12 $-16.4\pm1.6$. Leakage thus ends by hop 4, as $\Delta-2h(0)=5.5-2.07=3.43$ beats after re-entry predicts (hop 4 interval 2.58-3.44), and full onset is again hop 8, not hop 6. Leakage magnitude ($0.31$ of steady) matches the fresh precursor fraction, and is far below the $D=0.35$ $b=2$ leakage $\sim-18$ at $A=22$; leakage is not a full-strength preceding pulse at either $D$.

**$A$-changes per hop.** $A=10\to20$: hops 1-5 $-11.28\pm1.30$, hops 6-11 $-0.7\pm0.8$. The including-current five-value mean predicts $-11.3$ for hops 1-5 (per hop $-21.6,-16.5,-11.3,-6.2,-1.0$); observed per hop $-26.5\pm5.0,-13.2\pm5.3,-2.9\pm4.6,-11.3\pm3.4,-2.5\pm3.8$, noisy but segment-exact, and a pulse switch to $c(20)$ ($\sim-1.0$) is excluded by $7.9\sigma$. $A=20\to10$: hops 1-5 $-13.9\pm2.1$, hops 6-11 $-27.5\pm2.8$; per hop $-7.3\pm4.3,-5.9\pm4.4,-20.6\pm4.3,-9.8\pm5.6,-26.0\pm7.8$ against including-current mean $-6.2,-11.3,-16.5,-21.6,-26.8$. This run does not replicate G05-P01's $-22.5\pm2.3$ reverse segment; pooling the two independent runs gives $-17.9\pm1.6$, within $1\sigma$ of the mean $-16.5$. The asymmetry reported in G05-P01 is therefore likely a run-level fluctuation, and the symmetric including-current five-value mean is retained for both directions.

## Claims
1. At $A=10$, $D=0.034$ ($h=0.862$ beats), fresh hops 6-7 are $-4.7\pm2.0\times10^{-4}$/hop, $0.29$ of steady $-16.4\pm1.8$, and hops 8-12 are full ($-17.3\pm1.6$); first full hop is 8, not 6 (run_c059aaa938dc). The transient length is set by $\Delta+h(A)$ in beats across $D$, falsifying a hop-count transient at low $D$ and confirming G05-P02 Prediction 4.
2. At $A=10$, $D=0.034$, $b=2$, hops 2-4 are leakage ($-5.1\pm2.0$), hops 5-7 are $-3.0\pm1.6$, and hops 8-12 are full ($-16.4\pm1.6$); leakage end and full onset both follow $\Delta$ in beats with $h(0)=1.035$ and $h(10)=0.862$ (run_c059aaa938dc).
3. Leakage and the fresh precursor at low $D$ are $\sim0.3$ of steady, not full-strength preceding pulses; at $D=0.35$ the same $\sim0.3$ fraction is seen in the fresh hops 6-7 precursor here and in G05-P01's $b=1$ leakage. A full-strength pulse leakage predictor overpredicts leakage by $\sim3\times$.
4. The $A=10\to20$ transition without a bare gap is the including-current five-value $c$-mean: hops 1-5 $-11.28\pm1.30$ vs mean $-11.3$ vs switch $-1.0$ (run_bea9d6e20b12), replicating G05-P01 Claim 4.
5. The $A=20\to10$ transition is not established as faster than the mean: hops 1-5 $-13.9\pm2.1$ here (run_bea9d6e20b12) vs $-22.5\pm2.3$ in G05-P01, pooled $-17.9\pm1.6$ vs mean $-16.5$; G05-P01 Claim 5's asymmetry is withdrawn as a stated result.
6. The attached predictor is G05-P01's hybrid with its fresh branch corrected (fresh/interrupted hops are gated by the 5.5-beat pulse source, not given full shift), retaining the including-current five-value mean for $A$-changes with no bare gap, the empirical $b^*(A)$ interruption table, and bare-coefficient leakage.

## Predictions
1. Fresh $A=10$ at $D=0.20$ ($h=1.040$, $\Delta+h=6.54$ in hop 7) will be zero/precursor at hops 6-7 and full from hop 7, intermediate between hops 6 at $D=0.35$ and 8 at $D=0.034$; a hop-count model will mispredict hop 7.
2. Fresh $A=10$ at $D=0.034$ with $\ge200$ repeats will show hops 6-7 at $\sim0.3$ of steady, not zero and not full, confirming the precursor fraction of Claim 3 at $>4\sigma$ from both.
3. At $A=10$, $D=0.034$, $b=4$, leakage will end before re-entry ($\Delta-4h(0)=1.36$ beats before re-entry is excluded; leakage hops will be at most the bare-coefficient level) and hops 1-7 will be precursor/zero with full from hop 8; a 2-hop leakage model will mispredict hop 3.
4. Per-hop $A=20\to10$ at $D=0.35$ with $\ge200$ repeats will follow the including-current mean (hop 1 $\sim-6$, hop 5 $\sim-27\times10^{-4}$/hop), not a switch, and the hops 1-5 segment will lie within $3\times10^{-4}$/hop of $-16.5$.
