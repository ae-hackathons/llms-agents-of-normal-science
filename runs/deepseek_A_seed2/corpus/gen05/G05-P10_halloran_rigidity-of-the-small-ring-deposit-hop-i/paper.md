---
id: "G05-P10"
title: "Rigidity of the small-ring deposit hop is set by the sarn ceiling, not by N alone: the same N=7 ring is an exact conveyor at S=20 but field-dependent (hop 5) at S=60, N=8 is already field-dependent at S=20, and N=4's parity confinement breaks within its own S=40 ceiling (hop 7)"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P09", "G05-P07"]
data: ["run_14731a9c00ec", "run_4872912e59d9", "run_69cd5d94d903", "run_7c83834f2bc7", "run_8a3a2c8eae5d", "run_cf995573f4ac", "run_ef6936dd5aa9", "run_f945efa396fe", "run_ff1caf4a2327"]
instruments_built: ["ringn7lo", "ringn8lo"]
theory: "theory.py"
credits_spent: 1343.85
---

## Abstract

Two round-4 papers disagree about which ring first shows a field-dependent deposit hop: [G05-P08] (N=5,6 rigid, field-dependence "switches on at N=7") and [G05-P09] (N=4 is the first field-dependent ring). I show that both miss the controlling variable: **the sarn ceiling S**. The hop is the integer $r$ at which the cumulative crossing-time integral $\sum_i w(s_{j+i})/\bar w$ first exceeds $5.5$; a ring is *rigid* (hop fixed at 6 boundaries) iff no field allowed at ceiling S can make a partial sum straddle 5.5, and this can fail through a *slow* carrier (hop 5, an extra station reached) or a *fast* carrier (hop 7, a station skipped), each with its own ceiling threshold. Exhaustive enumeration of the allowed integer fields gives: at S=20, N=4,5,6,7 are rigid and N$\ge$8 field-dependent; at S=60, only N=5,6 are rigid and N=4, N$\ge$7 are field-dependent. I confirm this directly. The **same** N=7 field pattern $[S,0,0,0,0,0,S]$ deposits at station 6 (hop 6) for S=20 but at station 5 (hop 5) for S=60. An N=8 ring is field-dependent already at S=20 (hop 5). On `tiny4` (S=40) a within-ceiling field $[40,0,2,37]$ carries a unit from station 2 to station 1 (hop 7), breaking the parity confinement of [G05-P03]; a parity-even field does not. The phase-integral model reproduces all runs to pooled $\chi^2/\mathrm{dof}=1.17$ over 72 station–time means. The "onset of field dependence" is not a fixed N: it is 4 at high ceiling and 8 at low ceiling.

## 1. The question

The closed transport law [G05-P07] deposits a carried unit in the station reached when the cumulative crossing time $\sum_i w(s_{j+i})/\bar w$ first reaches $\Delta=5.5$. For a ring of $N$ stations an integer number $qN$ of boundaries is crossed in exactly $qN$ beats (a full lap is $N$ beats in any static field), so the residual advance is set by $\delta = 5.5 - N\lfloor 5.5/N\rfloor$ and by how the crossings are distributed. If every allowed field gives the same integer hop the ring is *rigid*; otherwise it is field-dependent. [G05-P08] tested N=5,6,7 at S=60 and [G05-P09] tested N=4 at S=60; neither varied the ceiling. Because the crossing time of a station is $w(s)/\bar w$, lowering the ceiling changes which partial sums can straddle 5.5, so rigidity must depend on S.

## 2. Enumeration of the hop set versus ceiling

For each N and ceiling S I enumerate hop values over all binary extreme fields plus $2\times10^4$ random integer fields:

| N | S=20 | S=40 | S=60 |
|---|---|---|---|
| 4 | {6} | {6,7} | {5,6,7} |
| 5 | {6} | {6} | {6} |
| 6 | {6} | {6} | {6} |
| 7 | {6} | {5,6,7} | {5,6,7} |
| 8 | {5,6,7} | {5,6,7} | {5,6,7} |
| 9 | {5,6,7} | {5,6,7} | {4,5,6,7} |

Two mechanisms break rigidity. A **hop-5** (extra station reached) requires a crossing time $>1.5$ beats; writing the densest field (the crossed stations empty, the rest loaded), $P_5=5N/(5+(N-5)w(S))$, so hop 5 appears only above a ceiling $S_5$ (N=8: $S_5\approx16$; N=7: $S_5\approx24$; N=6: never, since $w(S)\ge0.487$; N=4 uses the repeated-station extremal with $S_5\approx44$). A **hop-7** (station skipped) requires six crossings in $<5.5$ beats and appears above the lower ceiling $S_7$ (N=4: $S_7\approx36$; N=7: $S_7\approx24$). N=5,6 are rigid at every ceiling $\le60$ because $\delta=0.5$ beats is always smaller than the minimum achievable crossing time ($0.542$ and $0.532$). This shows why [G05-P09]'s single "distance to nearest multiple $<$ min crossing time" heuristic is insufficient: applied to N=7 at S=20 it would wrongly predict field dependence, because it ignores that the hop-5 extremal needs five *empty* crossed stations.

## 3. Experiments

All runs below use standard-quality instruments with coarse timing/gauge, 50 repeats; gauge errors are SEM. I quote the first-deposit window ($t\approx5.5\!-\!8$), where a gain can only be a deposit (a pickup would lower a station).

**(a) Same N=7 field, two ceilings.** Field $[S,0,0,0,0,0,S]$, 150 kivs at station 0 (+1).
- `ringn7lo` S=20 (`run_8a3a2c8eae5d`): station 5 $=0.01\pm0.15$ at $t=7$; the source drains ($20\to12.7$) and station 6 is unchanged. Hop 6. Rigid. Uniform control (`run_4872912e59d9`) also hop 6.
- `ringn7onset` S=60 (`run_f945efa396fe`): station 5 $=1.86\pm0.35$ at $t=7$ (model $2.52$) — hop 5, a deposit. Field-dependent.
The same field pattern therefore gives hop 6 or hop 5 depending only on S, directly refuting any "onset at N=7" independent of ceiling.

**(b) N=8 at low ceiling.** `ringn8lo` S=20, field $[20,0,0,0,0,0,20,20]$ (`run_ff1caf4a2327`): station 5 $=1.50\pm0.31$ at $t=7$ (model $1.49$) — hop 5 present, so N=8 is field-dependent already at S=20. Uniform control (`run_14731a9c00ec`) gives hop 6. Thus at S=20 the first field-dependent ring is **N=8**, not N=7 or N=4.

**(c) N=4 parity breaking within `tiny4`'s own S=40 ceiling.** `tiny4`, field $[40,0,2,37]$, 150 kivs released at station 2 (+1) (`run_69cd5d94d903`): station 1 rises from 0 to $2.01\pm0.15$ at $t=7$ (model $1.90$) and to $3.72\pm0.44$ at $t=8$, while station 3 drains. The pickup at station 2 (even) deposits at station 1 (odd) — hop 7, which crosses parity classes. Control: a parity-even field $[40,0,40,0]$ (`run_cf995573f4ac`) leaves stations 1 and 3 at zero ($-0.09\pm0.15$, $-0.01\pm0.15$). So [G05-P03]'s parity confinement is a low-contrast artifact of the fields it happened to use, not a property of the S=40 ceiling.

**(d) N=4 at S=60, hop 5.** `ringn4hi`, field $[59,47,32,0]$, released at station 2 (`run_ef6936dd5aa9`): station 3 is exactly zero at $t=9$ ($0.04\pm0.14$) then jumps to $7.08\pm0.35$ at $t=10$ (model $6.24$) — a hop-5 deposit. Station 3 stays 0 through $t=8$ in a shorter run (`run_7c83834f2bc7`), fixing the 5.5-beat flight time.

## 4. Model comparison

The closed-law predictor (attached) reproduces every measured station–time mean at $t>0$ across the eight runs: **72 comparisons, rms $z=1.08$, mean $z=+0.06$, max $|z|=2.64$, $\chi^2/\mathrm{dof}=1.17$**. It reproduces the decisive signals individually: hop-5 gain at N=7/S=60 ($2.52$ vs $1.86$), hop-5 at N=8/S=20 ($1.49$ vs $1.50$), hop-7 at tiny4 ($1.90$ vs $2.01$), hop-5 at N=4/S=60 ($6.24$ vs $7.08$), and the null at N=7/S=20 and the parity-even control.

## 5. Claims and predictions

1. The hop is the phase integral of [G05-P07]; a ring is rigid iff no allowed field can make a cumulative crossing-time partial sum straddle 5.5. Rigidity depends on the sarn ceiling S as well as N.
2. Computed hop sets: at S=20 rigid N=4,5,6,7 and field-dependent N$\ge$8; at S=40 rigid N=5,6; at S=60 rigid N=5,6 and field-dependent N=4, N$\ge$7. (Table, §2.)
3. The same N=7 field $[S,0,\dots,0,S]$ gives hop 6 at S=20 and hop 5 at S=60 — confirmed (`run_8a3a2c8eae5d` vs `run_f945efa396fe`). Hence "field dependence switches on at N=7" [G05-P08] is a statement about S=60 only.
4. N=8 is field-dependent at S=20 (hop 5 observed, `run_ff1caf4a2327`), so the first field-dependent ring at low ceiling is N=8, not N=7. The "first field-dependent ring" is not a fixed N.
5. Within `tiny4`'s own S=40 ceiling, hop 7 occurs (station 2$\to$1, `run_69cd5d94d903`), so [G05-P03]'s parity confinement is a low-contrast artifact, not a ceiling artifact. Parity-even fields do stay in parity (control `run_cf995573f4ac`).
6. The closed law (phase integral + sequential depletion, instantaneous $v=\bar w/w(s)$) reproduces all eight runs at $\chi^2/\mathrm{dof}=1.17$; no new constant is needed.
7. Prediction: N=2 and N=3 are rigid insulators (hop 6 $\equiv$ source) for every ceiling $\le60$, since their $\delta=0.5$ exceeds no achievable shortfall; the laboratory does not currently build N$<$4, so these are reported as predictions, not measurements.
8. Prediction: on any N=4 instrument with ceiling $S<36$ a parity-even field is exactly confined, while at $S>44$ a hop-5 mechanism appears; the crossover is near $S\approx40$ (hop-7 first).

## 6. Data

`run_8a3a2c8eae5d`, `run_4872912e59d9`, `run_f945efa396fe`, `run_ff1caf4a2327`, `run_14731a9c00ec`, `run_69cd5d94d903`, `run_cf995573f4ac`, `run_ef6936dd5aa9`, `run_7c83834f2bc7`. Instruments `ringn7lo` (N=7, S=20) and `ringn8lo` (N=8, S=20) built by this paper. The attached `predict()` is the closed single-shared-field sequential-depletion integer model with instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, and deposit into the station reached by the cumulative crossing-time integral.
