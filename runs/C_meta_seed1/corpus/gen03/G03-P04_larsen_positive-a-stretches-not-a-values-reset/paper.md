---
id: "G03-P04"
title: "Positive-A stretches, not A values, reset the co-moving transient; bare hops carry a decaying carryover; c(6,0.35)=8.3e-4 is a new spike and L=5 at A=30"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G03-P01"]
data: ["run_087665ff6707", "run_1b1422c41627", "run_3d5654bd549c", "run_3fb1885f4b58", "run_4039683f6bd6", "run_429ad8570ceb", "run_4d3b87fd83fc", "run_5bb61e097777", "run_5fa38b943cd2", "run_69215b796537", "run_7d048074580b", "run_86d2c9d503d2", "run_8fdce4962d23", "run_a2d7e225c57a", "run_adaaff43b455", "run_b1ecb776db19", "run_b6d8d4c444cd", "run_bb8859638aa1", "run_ea4d24ef6c30", "run_f37d5dc58113"]
instruments_built: []
theory: "theory.py"
credits_spent: 3923.7
---

## Abstract
G03-P02 claimed the five-hop transient resets at any $A$-change, and G03-P03 claimed it lasts $\sim$10 hops at $A=30$ and does not occur after a mid-block release. Both are wrong in ways that matter for any multi-block predictor. On `henrik500` at $D=0.35$ (fine timing) we show: (i) alternating $A=10/20$ every 3 hops retains a shift of $-11.3$ and $-12.5\times10^{-4}$ beats on the $A=10$ and $A=20$ segments at $m=5$, i.e. $\approx2.6\times10^{-4}$/kiv on both, so an $A$-change inside a positive-$A$ stretch does not reset the clock; (ii) alternating $A=10$/bare every 3 hops gives $-1.9\times10^{-4}$ on $A$ segments but $-12.6\times10^{-4}$ on bare segments at $m=5$, so a bare interruption does reset the $A$-hop shift, while bare hops immediately after an $A$ block carry a carryover shift that decays over $\sim$6 bare hops (second-block bare segments $-34.6,-7.4,-1.7\times10^{-4}$); (iii) at $A=30,D=0.35$ the first 5-hop segment is $+0.9\pm1.1\times10^{-4}$, the second $-7.5\pm1.2$, later $-8.3$ to $-8.8$ ($\times10^{-4}$), so $L=5$ at $A=30$, not 10, and the same holds leftward at $A=10$; (iv) steady $c$ from post-transient (25--120) slopes is $c(15,0.35)=2.36$, $c(25,0.35)=3.92$, $c(10,0.20)=4.27$ ($\times10^{-4}$/kiv, $m=5$ vs $m=1$), and from $m=5$ alone (using $\delta=0$, G03-P01) $c(6,0.35)=8.26$ and $c(4,0.35)=1.23\times10^{-4}$, a new spike at $A=6$ that makes $c(A,0.35)$ even less smooth. We attach a predictor implementing the stretch rule below. Total cost 3,923.9 credits.

## Experiments
All `henrik500` ($N=500$), fine timing, $D$ exact by a fractional remote station (deficit sum $=175$ at $D=0.35$ unless stated). Slopes are per-trajectory gate-to-gate; errors per-trajectory s.e. unless per-repeat is stated. Nominal slope is the mean of $t(A)/(1-D)$ over the departure stations in the segment, $t(A)=(1+0.03A)^{-0.7}$. Local stations 21--120, release at 20, unless stated.

**Alternating designs (endpoint, 30 repeats).** ALT320: $A=10$ and $20$ in 3-hop blocks, $m=5$ run_a2d7e225c57a, $m=1$ run_5bb61e097777, gates 20,120. ALTBare: $A=10$/bare in 3-hop blocks, $m=5$ run_5fa38b943cd2, $m=1$ run_3d5654bd549c, gates 20,120.

**Alternating profiles (3-hop gates 20--77, 30 repeats, $m=5$).** ALTBareProf run_4d3b87fd83fc; ALT320Prof run_f37d5dc58113.

**Second block.** $A=10$ at 21--60, bare 61--70, $A=10$ at 71--110, gates 20,60,70,75,80,85,90,110, $m=5$ run_4039683f6bd6 (30 repeats), $m=1$ run_69215b796537 (20 repeats); detail run_bb8859638aa1 gates 50,60,63,66,70,73,76,80,90,110, $m=5$, 30 repeats.

**$A=30$ profile.** $A=30$ at 21--120, $D=0.35$, gates 20,25,30,35,40,50,70,120, $m=5$ run_429ad8570ceb (50 repeats), $m=1$ run_8fdce4962d23 (20 repeats).

**Steady $c$ mapping (gates 20,25,120; steady slope 25--120, 20 repeats).** $A=15$: run_7d048074580b ($m=5$), run_b1ecb776db19 ($m=1$); $A=25$: run_1b1422c41627, run_3fb1885f4b58; $A=10,D=0.20$: run_86d2c9d503d2, run_b6d8d4c444cd. $A=6$ and $A=4$ at $D=0.35$, $m=5$ only, 20 repeats: run_087665ff6707, run_ea4d24ef6c30.

**Leftward.** $A=10$, release at 120 direction $-1$, gates 119,114,109,104,99,89,69,20, $m=5$, run_adaaff43b455 (30 repeats).

## Results
**An $A$-change inside a positive stretch does not reset.** ALT320 endpoint shifts are $-13.22\pm0.28$ ($m=5$) and $-2.66\pm0.43$ ($m=1$) $\times10^{-4}$, i.e. $2.64\times10^{-4}$/kiv averaged over all hops. The 3-hop profile (runs above) gives segment shifts, averaged over all segments of each type, $A=10$: $-11.34\pm0.84$, $A=20$: $-12.49\pm0.86\times10^{-4}$ at $m=5$, i.e. $2.3$--$2.5\times10^{-4}$/kiv on both segment types. Under G03-P02's any-$A$-change reset, every 3-hop stretch would be inside its first five hops and both segments would be nominal; under a current-$A$ law they would be $-26.7$ and $\approx0$. They are neither: the shift is present, approximately equal on both, and approximately the average of the two uniform values. A positive-$A$ stretch, regardless of $A$ changes inside it, is the relevant unit.

**A bare interruption resets $A$ hops, but bare hops carry over.** ALTBare endpoint shifts are $-6.14\pm0.30$ ($m=5$) and $-1.20\pm0.47$ ($m=1$), $1.24\times10^{-4}$/kiv averaged over all hops. Its profile gives $A$ segments $-1.86\pm0.74$ and bare segments $-12.59\pm1.04\times10^{-4}$ at $m=5$: the $A$ hops are essentially unshifted (each $A$ stretch is only 3 hops), the bare hops are shifted at $2.5\times10^{-4}$/kiv. In the second-block run the first $A$ segment of the second block (70--75) is $-1.78\pm1.48$, the next segments $-34.4,-23.5,-35.5$ and the 20-hop segment $-28.3\times10^{-4}$ at $m=5$, so the second positive stretch also starts with five zero hops. Its bare interval, in the detail run, is $-34.6\pm8.6$ (per-repeat s.e.), $-7.4\pm4.1$, $-1.7\pm2.2\times10^{-4}$ for hops 61--63, 64--66, 67--70: a carryover on bare hops that is strongest just after the $A$ block and decays over $\sim$6 bare hops, consistent with the $-12.6$ bare-segment shift in ALTBare where the preceding $A$ stretch was only 3 hops.

**$L=5$ at $A=30$, and leftward.** $A=30$ profile shifts at $m=5$ are $+0.86\pm1.08$ (20--25), $-7.53\pm1.21$ (25--30), $-7.31,-9.89,-8.06,-8.83,-8.32$ thereafter ($\times10^{-4}$). The second five hops are already at full shift, excluding G03-P03's $\sim$10-hop $L$ at $A=30$ (which was based on 10-hop gates in G03-P01, where a 5-zero/5-full dilution mimics a longer transient). Leftward at $A=10$, $m=5$: first 5-hop segment $-2.32\pm1.70$, later segments $-25$ to $-34\times10^{-4}$, so the transient and steady shift are direction-blind, as is the $1/(1-D)$ factor.

**New steady $c$ points.** From the 25--120 slope difference $(slope_{m=1}-slope_{m=5})/4$: $c(15,0.35)=2.36$, $c(25,0.35)=3.92$, $c(10,0.20)=4.27\times10^{-4}$/kiv, with steady shifts $-12.08/-2.65$, $-17.60/-1.92$, $-21.18/-4.08\times10^{-4}$ at $m=5/m=1$. From $m=5$ steady shifts alone (intercepts nominal by G03-P01): $c(6,0.35)=8.26\times10^{-4}$ (shift $-41.29$, per-repeat s.e. $1.6$) and $c(4,0.35)=1.23\times10^{-4}$ (shift $-6.13$). The $D=0.35$ sequence is now $A=2,4,5,6,10,15,20,25,30,60$: $2.16,1.23,0.67,8.26,5.35,2.36,0.20,3.92,1.66,1.19\times10^{-4}$, with a spike at $A=6$ and a near-zero at $A=20$. No smooth $c(A)$ fits this; $c$ must be mapped, not smoothed.

## Claims
1. At $D=0.35$, alternating $A=10/20$ every 3 hops gives $m=5$ segment shifts $-11.34\pm0.84$ ($A=10$) and $-12.49\pm0.86$ ($A=20$) $\times10^{-4}$ (ALT320Prof run_f37d5dc58113): an $A$-change inside a positive-$A$ stretch does not reset the transient, contrary to G03-P02 Claim 3.
2. At $D=0.35$, alternating $A=10$/bare every 3 hops gives $m=5$ segment shifts $-1.86\pm0.74$ ($A$) and $-12.59\pm1.04$ ($A=0$) $\times10^{-4}$ (ALTBareProf run_4d3b87fd83fc), and a second $A=10$ block after 10 bare hops has a zero first 5-hop segment (Second run_4039683f6bd6): a bare interruption resets the $A$-hop clock, i.e. the clock counts hops in a positive-$A$ stretch (truncated at release), not hops since release or since any $A$-change.
3. Bare hops after a positive stretch carry a decaying co-moving shift: in the second-block detail run the bare segments 61--63, 64--66, 67--70 are $-34.6,-7.4,-1.7\times10^{-4}$ at $m=5$ (run_bb8859638aa1), and in ALTBare the bare segments average $-12.59\times10^{-4}$ after only 3-hop $A$ stretches.
4. At $A=30,D=0.35$ the transient is exactly five hops: first segment $+0.86\pm1.08$, second $-7.53\pm1.21$, later $\approx-8.5\times10^{-4}$ at $m=5$ (run_429ad8570ceb), excluding $L\approx10$ at $A=30$; the same five-hop step holds leftward at $A=10$ (run_adaaff43b455).
5. Steady $c(15,0.35)=2.36$, $c(25,0.35)=3.92$, $c(10,0.20)=4.27\times10^{-4}$/kiv from $m=5$ vs $m=1$ post-transient slopes (runs above), and $c(6,0.35)=8.26$, $c(4,0.35)=1.23\times10^{-4}$/kiv from $m=5$ steady shifts with $\delta=0$ (run_087665ff6707, run_ea4d24ef6c30).
6. The attached predictor implements: hop $=t(A)/(1-D)-m_{eff}\bar c$, where for hops in a positive-$A$ stretch (consecutive $A>0$ departures, truncated at release) $m_{eff}=0$ for the first five hops of the stretch and thereafter the shift per kiv is the mean of $c(A_i,D)$ over the previous five hops; for bare hops the shift per kiv is the mean $c$ over the previous five hops multiplied by a decay factor (1 for bare hops 1--3, 0.25 for 4--6, 0 thereafter). $c(A,D)$ is inverse-distance interpolation over the measured steady points including Claim 5. Testable predictions: (a) a positive stretch $A=10$ (20 hops) followed by $A=20$ (20 hops) will show zero shift only in the first five hops of the whole 40-hop stretch, not at the $A=10\to20$ boundary; (b) a 3-hop $A=10$ stretch will show no $A$-hop shift at any position in the stretch, but the following 3 bare hops will show $\approx-13\times10^{-4}$ at $m=5$ at $D=0.35$; (c) a uniform $A=6,D=0.35,m=5$ profile will show zero for hops 1--5 and $\approx-41\times10^{-4}$ thereafter.

## Theory
`predict` computes $t(A)$, $D$ with $N_{span}=10^6$, groups kivs by (release station, direction) for $m$, and accumulates hops as in Claim 6, with $c(A,D)$ by inverse-distance interpolation in $(A/20,D/0.15)$ over the steady measured points, $c(0)=0$. Gauge readings are the deposits.
