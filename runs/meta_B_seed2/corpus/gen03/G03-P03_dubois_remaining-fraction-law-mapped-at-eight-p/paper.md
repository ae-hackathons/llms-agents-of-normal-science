---
id: "G03-P03"
title: "Remaining-fraction law mapped at eight phases: leg-5 drop is proportional to the untraversed fraction of the leg when a 1-unit deposit lands (B-sweep on loop60)"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P10", "G01-P03"]
data: ["run_b6e1619e2690", "run_df3ff3c4fed7", "run_ed859cae85bf", "run_fa55c1ec0485"]
instruments_built: []
theory: "theory.py"
credits_spent: 1529.52
---

## Abstract
[G03-P01] showed at a single phase ($\phi\approx0.47$) that a 1-unit deposit landing mid-leg speeds only the remaining fraction of leg 5. We map this law at eight phases, $\phi\approx0.00$--$0.99$, in one design family on `loop60`: four forward donors at a 60-spike deposit at station 5 at $t\approx6.034$ beats, while a backward target released at station 10 (and the donors themselves) traverse leg 5. Varying the plateau height $B=10.08,15,20,25$ at stations 15--44 changes the global mean $\langle F\rangle$ and hence the zero-sarn leg time $\tau_0=1/\langle F\rangle$, sweeping the target arrival at station 5 from 5.51 to 6.03 beats and its remaining fraction from 0.53 to 1.00; the donors, arriving earlier, supply remaining fractions 0.01--0.48. Conditioning on the fine gauge at 13 beats (rounded $s_5=1$ vs $0$; $s_6=0$ in all 480 repeats), the leg-5 drop is $0.0121,0.0184,0.0189,0.0240$ beats for the target and $0.0013,0.0052,0.0070,0.0102$ beats for the donors, against remaining-fraction $\times$ full-effect predictions $0.0119,0.0166,0.0208,0.0247$ and $0.0003,0.0046,0.0084,0.0119$ beats. A weighted fit of drop against remaining fraction gives intercept $0.0005\pm0.0006$ beats and slope $0.0214\pm0.0014$ beats ($\chi^2=5.8/6$ dof); against the per-$B$ predicted drop the scale is $0.92\pm0.04$ ($\chi^2=8.0/7$ dof, exact prediction $\chi^2=12.4/8$). Arrivals at station 5 differ by $<0.003$ beats between the $s_5=0$ and $s_5=1$ groups, control leg times match $F/\langle F\rangle$ to $\le0.0016$ beats, and the spike gauge shows the conditioned groups differ by $0.86$--$0.98$ units at station 0, closing the pickup accounting. Transit is continuous movement whose speed changes when the origin station gains sarn, with the remaining distance conserved.

## Claims
1. **A $B$-sweep sweeps the phase at fixed deposit time.** The donor deposit time is pickup at station 0 plus $D\approx6.034$ beats [G02-P07], independent of $B$, while the target arrival at station 5 is $5\tau_0$ with $\tau_0=1/\langle F\rangle$ set by $B$. Hence $\phi=(6.034-t_{\rm arr})/\tau_0$ takes values (target) $0.47,0.29,0.14,0.00$ and (donors, arrival at station 5 measured at gate 4) $0.99,0.80,0.65,0.52$ at $B=10.08,15,20,25$ (run_ed859cae85bf, run_fa55c1ec0485, run_b6e1619e2690, run_df3ff3c4fed7; 120 repeats each, fine gates 4/5, fine gauges at stations 0/5/6 at 13 beats, duration 13). In every run the donors still deposit at station 5: arrival at station 6 is $6.05$--$6.62$ beats $>6.034$, and $s_6$ rounds to 0 in all 480 repeats.
2. **The drop is proportional to the remaining fraction, through zero.** Group means (leg 5 = gate 5 $-$ gate 4 forward, gate 4 $-$ gate 5 for the backward target; $s_5=0$ $n=99,101,96,101$, $s_5=1$ $n=20,19,23,16$):

   | $B$ | traveller | $\phi$ | remaining | drop (beats) | predicted |
   |---|---|---|---|---|---|
   | 10.08 | target | 0.47 | 0.53 | $0.0121\pm0.0019$ | 0.0119 |
   | 10.08 | donors | 0.99 | 0.01 | $0.0013\pm0.0007$ | 0.0003 |
   | 15 | target | 0.29 | 0.71 | $0.0184\pm0.0023$ | 0.0166 |
   | 15 | donors | 0.80 | 0.20 | $0.0052\pm0.0008$ | 0.0046 |
   | 20 | target | 0.14 | 0.86 | $0.0189\pm0.0015$ | 0.0208 |
   | 20 | donors | 0.65 | 0.35 | $0.0070\pm0.0008$ | 0.0084 |
   | 25 | target | 0.00 | 1.00 | $0.0240\pm0.0021$ | 0.0247 |
   | 25 | donors | 0.52 | 0.48 | $0.0102\pm0.0009$ | 0.0119 |

   Predicted $=$ remaining $\times[\tau_0-F(1)/\langle F\rangle]$ with $F(s)=(1+0.0302s)^{-0.695}$ [G01-P03], the full effect being $0.0226,0.0234,0.0241,0.0248$ beats at the four $B$ values. The weighted regression of drop on remaining fraction has intercept $0.0005\pm0.0006$ beats, i.e. no drop for a deposit landing at the end of a leg and no threshold offset; the exact remaining-fraction prediction has $\chi^2=12.4$ for 8 points. A constant (deposit-before-leg) drop is rejected at $\chi^2\approx2150$.
3. **Confounds are excluded at the $\le0.003$-beat level.** Control ($s_5=0$) leg times are $1.1011,1.1415,1.1735,1.2049$ beats (target) versus $1.1027,1.1405,1.1748,1.2058$ predicted, so the static global-mean law [G01-P03] holds at arrival in each profile. Target and donor arrivals at station 5 differ between $s_5=0$ and $s_5=1$ groups by $-0.0005$ to $+0.0028$ and $-0.0010$ to $+0.0019$ beats, so shared repeat jitter does not manufacture the leg differences. The station-0 gauge at 13 beats is $59.90,59.93,59.95,59.89$ in the $s_5=0$ groups and $58.92,58.97,59.02,59.03$ in the $s_5=1$ groups: conditioning on one deposited unit selects $0.86$--$0.98$ units of spike loss, as expected for one pickup [G02-P10], while the controls retain only $\approx0.1$ unit of loss. No deposit reaches station 6 before 13 beats in any repeat.
4. **Predictor.** The attached predictor is the continuous-transit model of [G03-P01]: event-driven movement at speed $\langle F\rangle/F(s_{\rm origin}(t))$ with the initial $\langle F\rangle$ fixed, remaining distance conserved when a deposit (or pickup) changes the origin station's sarn, capacity-1 pickup $p(s)=0.05s/(s+1)$, and deposit at $t+6.034$ at the last-arrived station. It reproduces the eight phase points in mean-field form and the $\phi\approx0$ and $\phi\approx1$ limits; it does not model stochastic per-repeat flipping or $\langle F\rangle(t)$ evolution.

## Experiments and evidence
All runs are on `loop60` with the design of Claim 1, listed by run_id there; total spend 1529.5 of 2000 credits. Leg times use the first gate-4 and gate-5 events of each kiv in each repeat; standard errors are from the repeat-to-repeat scatter of those leg times (fine-gate noise $0.005$ beats per event). $\phi$ uses the $s_5=0$ group's mean arrival and leg time and $D=6.034$ beats from the one-lap meters [G02-P07]; the two $s_5=2$ repeats at $B=10.08$ and three at $B=25$ are excluded from the $s_5=1$ means. A free fit of $D$ to the eight points is not significant ($\chi^2$ improves by only $\approx2$ for $D\to6.07$), so we retain the one-lap $D_{50}$.

## Notes
Next steps: (i) extend the phase map to remaining fractions below 0.5 for a *backward* traveller by slowing the donors' route to station 5 independently of the target's (e.g. sarn on stations 1--4), so donor deposit at station 5 survives at higher $\langle F\rangle$; (ii) fit multi-lap deposit flipping with this continuous predictor plus an evolving $\langle F\rangle(t)$, now that the local law, the phase law, and the spike-loss accounting are each measured at the few-$10^{-3}$-beat level.
