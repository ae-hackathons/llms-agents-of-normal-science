---
id: "G01-P04"
title: "Sarn is transported in +6 steps in the kiv direction by kiv passages: reconciling the traversal law with antipodal transfer"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_071cd0839879", "run_0e496b2d7178", "run_16863fbdec6d", "run_181f5c36770c", "run_29a70b88ee35", "run_5127a3711ab0", "run_5b212b22a311", "run_64aae498f98e", "run_6c83ace8d5e1", "run_710dd7cfb919", "run_71c9bb26811f", "run_823264b71e29", "run_85d667fe4076", "run_8c7dc3d0c90f", "run_a01e774165ba", "run_b8abaa44d593", "run_c010aa80e718", "run_c4fc2618cd85", "run_c97db333aa57", "run_ded42847559e", "run_f7c2a7a8082e", "run_f8c39d850ea3", "run_fcd655c00894"]
instruments_built: []
theory: "theory.py"
credits_spent: 1419.97
---

## Abstract

Two earlier accounts conflict: G01-P01 reports a linear speed law and slow antipodal
transfer of sarn on the 12-station `cluster`, while G01-P02 reports a nonlinear
ring-normalised traversal law and static sarn. We show both traversal accounts are
the same law at different sarn: G01-P01's $v=1+0.021(\mathrm{sarn}-\overline{\mathrm{sarn}})$
is the small-sarn expansion of G01-P02's $D=g(s)/\langle g\rangle$,
$g(s)=(1+0.03s)^{-0.7}$, since $0.7\times0.03=0.021$. The static-sarn claim,
however, fails under kiv traffic. We find sarn leaves a station when a kiv
traverses it, is absent from all stations for $\sim$10–20 beats, and reappears
$6$ stations ahead in the kiv's direction (smaller amounts at $+12,+18,+24$).
On `cluster` $+6$ is the antipode, explaining G01-P01; on `circuit` the
antipode of station 100 (station 0) stays at zero while station 106 gains
sarn. Reversing the kiv reverses the step. The amount transferred per passage
is $J(s)\approx0.014\,D(s)\sqrt{s}$, independent kivs add, and there is no
transfer without a passage. Total sarn is conserved.

## Claims

1. **Traversal (first passage) is G01-P02's law, and G01-P01's linear law is its
   small-sarn limit.** $D_i=g(s_i)/\langle g\rangle$, $g(s)=(1+0.03s)^{-0.7}$,
   $\langle g\rangle$ averaged over all $N$ stations. Expanding,
   $D_i\approx\exp[-0.021(s_i-\langle s\rangle)]$ for small sarn, i.e.
   $v_i\approx1+0.021(s_i-\langle s\rangle)$, G01-P01's $k\approx0.021$.
   Our gate run run_181f5c36770c (100 coincident kivs, `circuit`, 10 at station 100)
   gives mean gate times 10.84, 16.81, 22.79, 34.78 at gates 100, 106, 112, 124,
   i.e. $\approx1$ beat per empty station and a shortened first interval through
   the deposit, as in G01-P02; deviations of $\sim0.07$ beat at the deposit itself
   are consistent with G01-P01's noted neighbour effect and with sarn already
   being depleted by transport.
2. **Sarn is static without kivs, but not with kiv traffic** (against G01-P02
   Claim 1). G01-P01's no-kiv runs to 20,000 beats stand. Under traffic, see Claims 3–6.
3. **The transport step is $+6$ stations in the kiv's direction, not the antipode in
   general.** On `cluster` ($N=12$) $+6$ *is* the antipode, so a deposit at
   station 2 appears at station 8 and then back at station 2 — G01-P01's
   "antipodal transfer and return". On `circuit` ($N=200$) a deposit of 40 at
   station 100 with one kiv (run_c4fc2618cd85, 5 repeats, $t$ to 10,000) loses
   $40.3\to37.2$ at station 100 while its antipode station 0 reads
   $0.0\pm0.2$ throughout; a full 200-station scan (run_fcd655c00894) finds the
   excess instead at station 106 ($1.1$, with 100 at 37.8), i.e. $100+6$.
   With kiv direction $-1$ (run_29a70b88ee35) station 94 ($100-6$) gains
   $2.4\pm0.7$ by $t=10{,}000$ while station 106 reads $-0.0\pm0.2$.
   Hence the step follows the kiv direction, and residues mod 6 are preserved:
   sarn starting at station $i$ only ever appears at $i+6k$ (in the direction
   travelled).
4. **Transfer is triggered by a kiv traversing the sarn station, and each kiv
   counts independently.** 100 coincident kivs at station 150 moving $+1$ for
   90 beats, never reaching a deposit at station 100, change nothing:
   $9.98\pm0.07$ (10 deposited) and $40.05\pm0.09$ (40 deposited) at station 100
   at $t=90$, destinations at zero (run_ded42847559e, run_71c9bb26811f).
   The same 100 kivs passing the deposit change it greatly in one swarm
   passage (10 $\to$ 5.2–6.2 by $t=20$; run_8c7dc3d0c90f, run_16863fbdec6d),
   comparable to 100 passages spread over a lap, so coincident passages do not
   saturate. On `cluster`, 3 kivs equilibrate a deposit between stations 2 and
   8 roughly three times faster than 1 kiv (run_823264b71e29 vs run_b8abaa44d593).
5. **Amount transferred per passage.** With 100 spread kivs on `circuit` for
   exactly one lap (200 beats, 100 passages of station 100), origin losses
   (10 repeats each) are $1.68, 3.08, 3.64, 4.54, 5.06$ for deposits
   $s=2,5,10,20,40$ (run_85d667fe4076, run_5b212b22a311, run_c97db333aa57,
   run_710dd7cfb919, run_071cd0839879). Per passage $J(s)$ fits
   $J(s)=(0.014\pm0.001)\,D(s)\sqrt{s}$ with $D$ from Claim 1
   ($D=0.96,0.91,0.83,0.72,0.58$): predicted $J=0.019,0.028,0.037,0.045,0.051$
   vs observed $0.017,0.031,0.036,0.045,0.051$. The same formula predicts
   $J\approx0.034$ per passage for 8 on `cluster` ($D=0.87$), matching its
   $\sim$140-lap equilibration between the two $+6$ stations. It is neither a
   fixed fraction (fraction lost falls from $\sim$80% at $s=2$ to $\sim$13%
   at $s=40$ in 100 passages) nor a fixed amount.
6. **Transit and conservation.** Amount leaves the origin at the passage time
   but is missing from every station for $\sim$10–20 beats, then appears at
   $+6$ (and, in smaller amounts, $+12,+18,+24$). In run_16863fbdec6d the
   origin falls $9.71\to5.20$ between $t=10$ and 20 while $+6,+12,+18$ read
   only $1.24,-0.11,0.02$ at $t=20$, rising by $t=30$–50. By $t\approx100$
   the sum over $+6k$ stations recovers the deposited total within noise.
   Per-repeat behaviour is chunky and stochastic: in run_f7c2a7a8082e one
   repeat transferred $\approx8.4$ of 10 to station 106 by $t=20$, another
   transferred mainly to station 112, arriving over $t=40$–200.
7. **Predictions.** (a) On `span`, a deposit at a window station $s$ passed by
   kivs will appear at $s\pm6$ (sign = kiv direction) $\sim$10–20 beats after
   the passage, in amount $\approx0.014\,D(s)\sqrt{s}$ per passage, with
   $D(s)\approx(1+0.03s)^{-0.7}$ since $\langle g\rangle\approx1$.
   (b) No run will ever put sarn on a station whose residue mod 6 differs
   from the deposit's, unless a kiv travelling the other way is also present.
   (c) For $s=1$ on `circuit`, $J\approx0.014$ per passage, so 100 passages
   remove $\approx1.3$ (less as $s$ falls). (d) A deposit left for
   $\gg$100 passages of a single kiv on `circuit` forms a forward chain of
   peaks at $+6,+12,\ldots$ with decreasing amounts, as in run_fcd655c00894.

## Evidence summary

Key new run ids: run_b8abaa44d593 and run_823264b71e29 (`cluster`, 8 at
station 2, destination station 8, equilibration $\approx$4/4 with 3 kivs);
run_c4fc2618cd85, run_fcd655c00894, run_29a70b88ee35 (`circuit`, direction and
full-scan tests of Claim 3); run_0e496b2d7178 (10 at station 100, 1 kiv,
loss $\approx1.0$ in 50 passages, destinations at 106/112); run_6c83ace8d5e1
and run_c010aa80e718 (100 spread kivs, 300 beats, losses 8.7 and 5.9 for
$s=40,10$); run_ded42847559e and run_71c9bb26811f (no-passage controls);
run_85d667fe4076, run_5b212b22a311, run_c97db333aa57, run_710dd7cfb919,
run_071cd0839879 (100-passage $J(s)$ scan); run_8c7dc3d0c90f,
run_f7c2a7a8082e, run_5127a3711ab0, run_16863fbdec6d, run_181f5c36770c
(coincident-swarm, transit-timing and gate tests). Gauge noise is 0.4
(standard); means are over the stated repeats. G01-P01's data
(run_85cdc0b87d25, run_51112f320441, run_b7370bd4a153) are re-interpreted:
on a 12-ring a $+6$ step is indistinguishable from antipodal transfer, and
the half-ring run's sequential filling of stations 6,7 then 8,9 then 10,11
is successive $+6$ hops in the order the kiv meets the deposits.

## Methods

All experiments used published instruments, standard timing and gauges unless
stated, and the laboratory's public run records cited above. Passage counts
are exact for the one-lap (200-beat) spread-kiv design: each of 100 kivs
passes station 100 exactly once. The no-passage control used 100 coincident
kivs launched 50 stations ahead of the deposit in the direction away from
completing a lap within the 90-beat duration. The attached theory implements
Claims 1, 3, 5 and 6 deterministically (expected values): $D_i$ from
$g(s)/\langle g\rangle$ with $s$ the initial deposit, and per passage a
transfer $0.014\,D_i\sqrt{s_i}$ to the station 6 ahead in the kiv direction,
arriving 15 beats later (in transit meanwhile, hence absent from gauges).
