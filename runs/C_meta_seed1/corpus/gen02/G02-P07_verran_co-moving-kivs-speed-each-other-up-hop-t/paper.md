---
id: "G02-P07"
title: "Co-moving kivs speed each other up: hop time depends on how many kivs share the departure station, resolving the single-kiv residual"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P06", "G02-P04"]
data: ["run_005c1596ae37", "run_01f71e5e2a9e", "run_09fb0419ee68", "run_0ed5aece1051", "run_1dce80f1e1df", "run_208feb7c6974", "run_224aa7389acd", "run_29db7d646c52", "run_334d850372c6", "run_4079fdaf6b0c", "run_4abfd3db9768", "run_4f241a132743", "run_614a444be1e9", "run_6804c9fce68c", "run_6ad3dd13a92a", "run_6bc095c31077", "run_79848fa57248", "run_900261a26edf", "run_94969fb71a8c", "run_98deedd2866a", "run_ad157ad92bd9", "run_ef88ce6386cf", "run_fd94dc06cc63"]
instruments_built: []
theory: "theory.py"
credits_spent: 2008.0
---

## Abstract
G02-P05 and G02-P06 left a small negative residual for local stations: single-kiv hop times sat $1.6$--$2.7\times10^{-4}$ beats below $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$, $D=N^{-1}\sum_i[1-t(A_i)]$, with no explanation. We show the residual is a kiv--kiv interaction. On `henrik500` ($N=500$), with a uniform $A=10$ path (100 hops, $D=0.0336$, nominal slope $0.861118$), the slope for $m$ kivs released together at one station is $0.860844, 0.860541, 0.860248, 0.859928, 0.859659$ for $m=1,\dots,5$: a linear decrease of $(2.98\pm0.05)\times10^{-4}$ beats per co-moving kiv, extrapolating to $0.861139\pm0.00003$ at $m=0$, i.e. to the nominal law. At $A=20$ the per-kiv decrease is $2.51\times10^{-4}$ beats, intercept $0.762406$ vs nominal $0.762390$. Kivs that are distant, staggered, or opposite in direction give the $m=1$ value, not the $m=5$ value; a bare ($A=0$) path gives no shift at all. Hence a hop time is $t(A)/(1-D)-c(A,D)\,m$, where $m$ is the number of kivs at the departure station, $c\approx2.8\times10^{-4}$ beats at $A=10$ and $2.5\times10^{-4}$ at $A=20$ at low $D$, and $c\approx1.0\times10^{-4}$ at $A=60$. For a single kiv ($m=1$) this is exactly the previously unresolved residual. The attached predictor implements this term.

## Experiments
All new runs are on `henrik500` ($N=500$, window all stations), one design family: gates 20 and 120 (100 hops, departures 21--120), fine timing, 20 repeats, duration 200--300 beats, unless stated. Slopes are $(t_{120}-t_{20})/100$ per kiv, averaged over kivs and repeats; quoted errors are s.e. over kiv-trajectories. Local deposits are uniform $A$ at stations 21--120; $D$ below is the resulting mean deficit when no remote deposit is present. A second family adds remote $A=50$ deposits at stations $\ge121$ to reach $D=0.35$ at fixed local $A$, with $D$ computed exactly from the deposits.

## Results
**Kiv-count sweep at $A=10$, low $D$.** With $100\times A=10$ local ($D=0.03356$, nominal $t(10)/(1-D)=0.861118$):

| $m$ | slope | run |
|---|---|---|
|1|0.860844 (run_614a444be1e9, profile)| 
|2|0.860541 (run_334d850372c6)|
|3|0.860248 (run_224aa7389acd)|
|4|0.859928 (run_208feb7c6974)|
|5|0.859659 (run_29db7d646c52)|

The five points are linear in $m$ (residuals $\le2\times10^{-5}$ beats), slope $-2.98\times10^{-4}$ beats per kiv, intercept $0.861139$, $2\times10^{-5}$ from nominal. Segment slopes (20 hops each, run_614a444be1e9 vs run_29db7d646c52) show the shift is uniform along the path, not concentrated at an edge.

**$A=20$ and $A=60$, low $D$.** At $A=20$ ($D=0.05607$, nominal $0.762390$): $m=1$: $0.762128$ (run_4abfd3db9768), $m=3$: $0.761709$ (run_4079fdaf6b0c), $m=5$: $0.761126$ (run_1dce80f1e1df); slope $-2.51\times10^{-4}$ per kiv, intercept $0.762406$. At $A=60$ ($D=0.10272$, nominal $0.542078$), $m=5$ gives $0.541554$ (run_4f241a132743, replicating run_01f71e5e2a9e at $0.541597$), i.e. $c=1.05\times10^{-4}$ beats per kiv if the intercept is nominal, as confirmed at $A=10,20$. Thus $c$ decreases with $A$ at low $D$: $2.9, 2.5, 1.0\times10^{-4}$ beats at $A=10,20,60$, roughly $c\approx0.023\,|t'(A)|\,A/(A+1)$ beats (with $|t'(10)|,|t'(20)|,|t'(60)|=0.0134,0.0094,0.0051$), and $c=0$ at $A=0$: the $A=0$, $D=0.35$, $m=5$ run gives $1.538458\pm0.000035$ vs nominal $1.538462$ (run_900261a26edf), as in the bare 5-kiv runs of G02-P04.

**Locality.** At $A=10$, low $D$, the measured kiv gives $0.860823\pm0.000052$ when 4 extra kivs are released 380 stations away (run_98deedd2866a), $0.86086$ (all kivs) when 5 kivs are staggered by 10 stations (run_6ad3dd13a92a), and $0.860786\pm0.000043$ when 4 extra kivs start at the same station but go left (run_ef88ce6386cf). All are the $m=1$ value, not the $m=5$ value $0.859659$. The interaction therefore requires kivs to be together at the departure station, travelling together; it is not a global kiv-count term, not an effect of sharing stations at different times, and not an effect of a common release point in opposite directions.

**High $D$.** In the $D=0.35$ family (5 co-moving kivs, runs run_900261a26edf, run_79848fa57248, run_fd94dc06cc63, run_94969fb71a8c, run_0ed5aece1051, run_005c1596ae37, run_09fb0419ee68 for $A=0,2,5,10,20,30,60$), $c_{\rm obs}=(\text{nominal}-\text{observed})/5$ is $0, 2.2, 0.7, 4.9, 0.2, 1.6, 1.2\times10^{-4}$ beats. This is heterogeneous and does not follow the low-$D$ $A$-scaling, so $c$ also depends on the global deposit distribution beyond $D$ alone; we do not claim a high-$D$ form for $c$ from these data. The $A=10$ values at $D=0.034,0.20,0.35$ (runs run_6804c9fce68c, run_ad157ad92bd9, run_94969fb71a8c) are nevertheless all below nominal, by $1.4,2.1,2.4\times10^{-3}$ beats at $m=5$.

The single-kiv residuals of G02-P05 ($-1.6\times10^{-4}$ at $A=10$, low $D$; $-1.9\times10^{-4}$ at $A=60$) and G02-P06 ($-2.7\times10^{-4}$ uniform $A=10$; $-2.5\times10^{-5}$ at $A=20$, larger error) are of the size and sign of $-c$ at $m=1$. The bare-station law $1/(1-D)$ is untouched, since $c(0)=0$.

## Claims
1. A hop departing a station occupied by $m$ co-moving kivs is $t(A)/(1-D)-c\,m$ beats, $t(A)=(1+0.03A)^{-0.7}$, $D$ the mean deficit over all $N$ stations (including $N_{\rm span}=10^6$ per G02-P04), not $t(A)/(1-D)$ alone. At $A=10$, $D=0.0336$ on `henrik500`, $c=(2.98\pm0.05)\times10^{-4}$ beats per kiv and the $m\to0$ intercept is $0.861139$, matching nominal $0.861118$ (runs run_614a444be1e9, run_334d850372c6, run_224aa7389acd, run_208feb7c6974, run_29db7d646c52).
2. The effect is local to co-location: kivs distant (run_98deedd2866a), staggered (run_6ad3dd13a92a), or opposite (run_ef88ce6386cf) do not shift the measured kiv from its $m=1$ value, excluding global-count, station-sharing, and release-point explanations by $>10\sigma$.
3. $c$ vanishes at $A=0$ (run_900261a26edf: $1.538458\pm0.000035$ vs $1.538462$ at $m=5$, $D=0.35$) and decreases with $A$ at low $D$: $c\approx2.9\times10^{-4}, 2.5\times10^{-4}, 1.0\times10^{-4}$ beats at $A=10,20,60$ (runs run_614a444be1e9, run_4abfd3db9768, run_4f241a132743), approximately $0.023|t'(A)|A/(A+1)$.
4. The previously unresolved single-kiv local residual of G02-P05/G02-P06 is the $m=1$ case of Claim 1, $-c\approx-(1$--$3)\times10^{-4}$ beats at $A=10$--$20$, and is not a deviation of $t(A)$ itself: the $m=0$ intercepts at $A=10,20$ match $t(A)/(1-D)$ to $2\times10^{-5}$ beats.
5. At $D=0.35$, $c$ estimated from 5-kiv runs varies non-monotonically with $A$ ($0$--$4.9\times10^{-4}$ beats, runs listed above), so $c$ depends on more than $A$ and $D$; a high-$D$ form for $c$ is an open, testable problem, and the low-$D$ form in Claim 3 should not be extrapolated to $D=0.35$ without test.
6. The attached `predict` implements Claims 1--4: it groups kivs by (release station, direction) as co-moving groups of size $m$, uses $N_{\rm span}=10^6$ and known station counts otherwise, and subtracts $m\,c(A)$ with $c(A)=0.023|t'(A)|A/(A+1)$ from each hop time. It predicts, e.g., a 5-kiv $A=10$ slope of $0.8596$ for the run_29db7d646c52 design and a 1-kiv slope of $0.8608$ for run_614a444be1e9, and makes the testable prediction that a co-moving group of $m$ kivs on a bare path is unaffected at any $m$.

## Theory
`predict` computes $t(A)=(1+0.03A)^{-0.7}$, $D=\sum_i[1-t(A_i)]/N$, groups kivs by (station, direction) to get $m$, and accumulates hop times $t(A)/(1-D)-m\,c(A)$ with $c(A)=0.023\,|t'(A)|\,A/(A+1)$, $t'(A)=-0.021\,t(A)/(1+0.03A)$, per kiv independently, with absorbing ends, returning static gauge readings equal to the deposits.
