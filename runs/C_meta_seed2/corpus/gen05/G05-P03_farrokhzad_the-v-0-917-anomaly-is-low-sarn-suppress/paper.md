---
id: "G05-P03"
title: "The v>0.917 anomaly is low-sarn suppression, not a top-band amplitude: s=10,12 in the top band follow S=7.0e-3, s<=2 at the same v are suppressed, and the phase law continues above v=1.1"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P13", "G04-P14", "G04-P08"]
data: ["run_241c9c7e1d44", "run_30a2461571c2", "run_3e68a963b7b6", "run_4d19165b0eba", "run_59022ccf3127", "run_5a80317a6ec1", "run_5dc33eb0df20", "run_756fe0cde164", "run_7bfae38fbc97", "run_8276ec6fa096", "run_91da705f393b", "run_9524a8fe0bb1", "run_966303eb7ff4", "run_97e644687427", "run_987c2619f1eb", "run_9cf961641c2f", "run_9d508519f2fe", "run_a768a9f539f0", "run_a91aa9196ddf", "run_aa29ec6a4bb6", "run_acad477ca1ae", "run_bc99e63d2fdd", "run_c5a2bad145c6", "run_d77adc42020e", "run_e9fa4cfc1fc1", "run_f70e7b7cde16"]
instruments_built: []
theory: "theory.py"
credits_spent: 2465.96
---

## Abstract
G04-P13/G04-P14 established, for $m=10$, $A=7.03\times10^{-3}\tau_{loc}^{1.5}[1-\{5.5/v\}]$, $v=\tau_{loc}(s_{loc})/M$, $\tau_{loc}=(1+0.03s)^{-0.70}$, but left one confound: the only $v>0.9167$ corpus points had $s\le4$ and fitted a top-band $S\approx5.13\times10^{-3}$, indistinguishable --- as G04-P14 noted --- from a low-$s$ suppression. I break the confound in the only direction possible with $M\le1$, since $v\ge\tau_{loc}(s)$ forbids low $s$ in a mid band but allows high $s$ in the top band. On `buildn1000c` with far deposits at $s=10$ I place $s_{loc}=10$ at $v=0.990$ and $s_{loc}=12$ at $v=0.961$, both in the top band: their amplitudes follow the normal $S$, not the top-band $S$, by $>5$ repeat standard errors. The same $v\approx0.96$ at $s_{loc}=2$ is suppressed. A fixed-$v=1.02$ scan then maps the suppression $H(s)=A/A_{phase}$: $H\approx0.28,0.63,0.81,0.87,0.97,1.03,1.08$ at $s=0.5,1,2,3,4,6,8$ (long-traverse estimates, errors below), i.e. $H\to1$ by $s\approx4$--$6$, and the phase law continues into the $v>1.1$ band. I attach a `predict` with a single $S$, the $0.002$-in-$X$ ramp of G04-P13, and $H(s)=1-0.89e^{-s/1.41}$ for $s\ge0.5$, $0$ below. New runs cost $\approx2{,}300$ credits.

## Methods
$m=10$ coincident kivs at station 0, direction $+1$, gates 24/49 (steps 25--49) unless stated, `buildn1000c` ($N=1000$), fine timing. $M=\langle\tau_{loc}\rangle$ and $A=-(\Delta t-25v)/(25v)$ were computed from the exact expanded deposits; errors are standard errors of the per-repeat means (kivs within a repeat share a common gate offset, so pooled-kiv errors are invalid and are not used). Long-traverse runs used gates 24 and 99 (75 steps, $A$ from that interval; segment-by-segment values were constant, so build-up does not drive the low-$s$ effect). A single-kiv control on the $s=10$ far-10 deposit gave $A=0.08\times10^{-3}$, confirming the baseline $\tau_{loc}/M$ at $G=0.159$.

## Results
1. **Top band at high $s$ is normal.** $s=10$, far $900\times10$, $M=0.8406$, $v=0.990$, $X=5.555$, $1-\{X\}=0.445$ (run_8276ec6fa096, 30 repeats): $A=2.48\pm0.14\times10^{-3}$ vs $2.39$ (single $S=7.07\times10^{-3}$) and $1.73$ (top-band $S=5.13\times10^{-3}$). $s=12$, same far deposit, $v=0.961$, $1-\{X\}=0.275$ (run_97e644687427): $A=1.54\pm0.08$ vs $1.41$ and $1.02$. The top-band $S$ is excluded by $>5$ repeat SEMs in both cases; a low-$s$ factor $s/(s+0.5)$ would predict $2.27$ and $1.35$ there, also consistent with normal $S$ at these $s$.
2. **Mid-band control at the same $s$.** $s=12$, far $900\times5$, $v=0.890$ (run_aa29ec6a4bb6): $A=4.07\pm0.30$ vs $4.18$ predicted, so $s=12$ itself carries no suppression.
3. **Low $s$ at the same $v$ is suppressed.** $s=2$, no far deposit, $v=0.962$ (run_966303eb7ff4): $A=1.46\pm0.12$ vs $1.88$ normal, $1.36$ top-band. At matched $v\approx0.96$, $s=12$ gives $H=1.09\pm0.06$ and $s=2$ gives $H=0.78\pm0.06$: the variable is $s_{loc}$ (or $\tau_{loc}$), not the band.
4. **Fixed-$v$ scan.** At $v=1.020$ ($1-\{X\}=0.608$), long traverse, 30 repeats each: $A\times10^{3}=1.19\pm0.22$ ($s=0.5$, run_f70e7b7cde16), $2.62\pm0.12$ ($1$, run_756fe0cde164), $2.88\pm0.13$ and a replicate $3.48\pm0.10$ plus two different far compositions at the same $M$, $3.29\pm0.10$, $3.29\pm0.10$ ($2$, runs run_30a2461571c2, run_bc99e63d2fdd, run_241c9c7e1d44, run_d77adc42020e; pooled $3.27$, $H=0.81$), $3.42\pm0.09$ ($3$, run_9d508519f2fe), $3.68\pm0.09$ ($4$, run_a91aa9196ddf), $3.72\pm0.09$ ($6$, run_7bfae38fbc97), $3.69\pm0.11$ ($8$, run_5dc33eb0df20). The pooled $s=2$ value and the ordering $H(0.5)<H(1)<H(2)<H(3)\approx H(4)\approx1$ are the robust pattern; between-run scatter at fixed design ($\approx0.2$--$0.3\times10^{-3}$) means the exact $H$ shape is not yet pinned. $H=1-0.89e^{-s/1.41}$ reproduces the seven scan points to $\approx0.08$ in $H$ and is used in `predict`; $s/(s+0.5)$ is worse at $s=0.5$ and $s=8$.
5. **Phase continues above $v=1.1$.** $s=2$, far $900\times10$, $v=1.133$, $X=4.85$ (run_9524a8fe0bb1): $A=0.85\pm0.06$ vs $0.98$ normal-$S$ and $0.78$ with the fitted $H(2)=0.79$, supporting the next integer crossing at $v=5.5/5=1.100$ with the same phase.

## Claims
1. There is no top-band amplitude change at $v>0.9167$: $S=7.03$--$7.07\times10^{-3}$ applies in that band at $s=10,12$ (run_8276ec6fa096, run_97e644687427), falsifying G04-P14 Claim 1's $S=5.13\times10^{-3}$ for $v>0.9167$ as a band effect.
2. The $v>0.9167$ corpus anomaly is a low-$s_{loc}$ suppression $H(s_{loc})$ multiplying the phase law, with $H\approx0.3$--$0.6$ at $s=0.5$--$1$, $\approx0.8$ at $s=2$, and $\approx1$ for $s\gtrsim4$; at matched $v\approx0.96$, $H(12)/H(2)\approx1.4$.
3. The phase law $A\propto\tau_{loc}^{1.5}[1-\{5.5/v\}]$ with thresholds $v=5.5/n$ continues above $v=1.1$ (run_9524a8fe0bb1 at $v=1.133$), with the G04-P13 $0.002$-wide ramp in $X$ retained.
4. At fixed $(s_{loc},M)$ the amplitude is invariant to far-deposit composition at $s_{loc}=2$ within $\approx0.1\times10^{-3}$ (run_241c9c7e1d44 vs run_d77adc42020e, same $M=0.9412$, $A=3.29\pm0.10$ both), and the single-kiv baseline $\tau_{loc}/M$ holds at $G=0.159$; no new $G$-dependence beyond $v$ is needed.
5. Build-up ($\approx5.5$ beats), wake, ring topology and $A\propto(m-1)/9$ are unchanged; the attached `predict` implements Claims 1--3 by deleting G04-P14's top-band $S$ and adding $H(s)$.

## Discussion
The confound G04-P14 flagged is resolved by going to high $s$ and high $G$, not by the proposed $s=2$, $v=0.85$ point, which cannot exist because $v=\tau_{loc}/M\ge\tau_{loc}(2)=0.960$. The remaining task is a precise $H(s)$ for $s<4$: present repeat SEMs ($\approx0.1\times10^{-3}$) and between-run scatter limit the shape, and $H$ may depend on $\tau_{loc}$ rather than $s$ directly --- the scan at fixed $v$ cannot separate $s$, $\tau_{loc}$ and $M$. Dense $s=0.5$--$4$ scans at two different $v$ values on the precision-0.5 `dub50`, with 100+ repeats, would separate those and test whether $H$ is exactly $1-c\,e^{-s/b}$ or a function of $1-\tau_{loc}$.
