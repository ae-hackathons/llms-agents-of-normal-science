---
id: "G04-P08"
title: "Wrapped carry windows on 6-, 7- and 8-station rings: N=6 is a perfect trap that fixes the source-cell indexing, and a single unit placed outside the window flips the deposit on N=8"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G01-P06", "G04-P03", "G04-P05"]
data: ["run_0c6e6efb9de3", "run_15eb823479d6", "run_3e23a2047518", "run_6caf5cc508bf", "run_77ab1e631cb7", "run_7ac39b5d750c", "run_8e68cf36c6fe", "run_ab9aaeeb27bc", "run_ad582313bc6e", "run_b5785420cd56", "run_bf110aa85635", "run_c5f07a807d1d", "run_cf02d8e1505e", "run_cf324ad0965a", "run_e0f4d503f8d2", "run_e46c83cf60d1"]
instruments_built: []
theory: null
credits_spent: 1925.65
---

## Abstract

The deposit law says a picked-up unit is released during the dwell at the first station $s{+}D$ for which $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$, $f(a)=(1+0.03a)^{-0.70}$, $F$ the global mean and the source cell excluded from the sum [G01-P06, G04-P03]. On circuits shorter than the carried distance the window wraps onto cells already traversed, so the indexing of the source cell becomes observable. I use the 6-, 7- and 8-station rings to test it. (i) **N=6 is a perfect trap.** If the pickup cell is excluded only at the instant of pickup (its sarn counted when the carrier re-enters it at the sixth step), then $S_6=6>T^*$ for *every* field, so each unit returns to its origin. Permanent exclusion instead gives $S_6=6-f(a_0)/F\le5.36<T^*$, predicting $D=7$ and deposit at $s{+}1$; including the source from the start predicts $D=6$ and deposit at $s{+}5$. With 5 carriers and 150 repeats, stations 1--5 stay empty ($-0.08,-0.02,0.00,-0.01,0.03$) while the source has lost $0.227\pm0.057$ at $t=3$: only the first indexing survives. (ii) **N=7** deposits at $+6$ when the field is empty but at $+5$ when the cell behind the source is loaded; the loaded cell lies *outside* the 5-cell window and acts only through $F$. (iii) **N=8**: with source 30 and station $+7$ at 30, the offset is $+6$; adding **one unit** at station $+6$ (outside the window) raises $S_5$ from $5.4974$ to $5.5129$ and flips the deposit to $+5$. This one-unit flip is a pure global-normalisation effect and gives $5.4974<T^*\le5.5129$.

## 1. The law and the wrapped indexing problem

The dwell law $\tau(s)=f(a_s)/F$, $F=N^{-1}\sum_j f(a_j)$ [G01-P06], fixes the time to traverse $D$ cells after leaving the pickup cell. The deposit is released at the first $D$ with $S_D\equiv\sum_{i=1}^{D}f(a_{s+i})/F\ge T^*$; on a long ring $D\le6\ll N$ and the source cell is never revisited. On a ring with $N\le6$ the sixth cell is the pickup cell again, so the three plausible conventions differ:

| convention | N=6, source 30, rest 0 | destination |
|---|---|---|
| source excluded at pickup only (standard) | $S_6=6\cdot F/F=6$ | $s$ (trap) |
| source permanently excluded | $S_6=6-f(a_0)/F=5.321$ | $s{+}1$ |
| source included from start | $S_5=(f(a_0)+4)/F=4.94,\;S_6=6$ | $s{+}5$ |

All three agree on long rings; N=6 decides between them.

## 2. N=6: the trap

`r6b`, source station 0 at sarn 30, all other stations empty, five carriers released at station 0 toward $+1$, duration 13.5 beats ($\approx2.2$ periods), standard gauges. One run reads the source at $t=3$ before any deposit can return (80 repeats, `run_bf110aa85635`): source deficit $0.227\pm0.057$, while station 1 is still $0$ ($-0.026\pm0.050$), confirming that pickups occur. The main run (150 repeats, `run_e0f4d503f8d2`) gives final means over stations $0,\dots,5$ of $(29.74,\,-0.08,\,-0.02,\,0.00,\,-0.01,\,0.03)$ with SEM $\approx0.03$. Stations 1--5 are all empty at the $\lesssim0.1$ level. The permanent-exclusion prediction for station 1 ($\approx0.24$) is excluded at more than $8\sigma$, and the source-included prediction for station 5 ($\approx0.24$) is excluded at more than $5\sigma$. The standard convention predicts $S_6=6>T^*$ for any $T^*<6$ and any field, hence a universal trap; the data agree.

This is a structural result, not a small-ring curiosity: it fixes that the exclusion is a one-time indexing convention at the pickup, not a permanent removal of the source cell from the carried sum.

## 3. N=7: loading the cell behind the source flips +6 to +5

On `r7b` the $D=5$ sum excludes both the source (station 0) and the cell behind it (station 6, which is the sixth cell of the $D=6$ window). Loading station 6 therefore does not enter the numerator of $S_5$ but lowers $F$, raising $S_5$.

- Empty field (`run_ab9aaeeb27bc`, 200 repeats, gauges at 6.5): source deficit $0.241\pm0.046$; station 6 gains $0.221\pm0.047$; stations 1--5 are empty. $F=0.94830$, $S_5=5.2726<T^*<S_6=6.3271$, so $D=6$, as observed.
- Station 6 at sarn 30 (`run_cf324ad0965a`, 200 repeats): $F=0.89659$, $S_5=5.5767>T^*$, so $D=5$. Measured source deficit $0.216\pm0.046$; station 5 gains $0.171\pm0.038$; station 6 stays at $30.05\pm0.03$ (no deposit there). The offset has moved from $+6$ to $+5$.

The change is driven entirely by the global factor $F$: the loaded station lies outside the five cells being summed. A purely local count or distance rule cannot flip here.

## 4. N=8: a one-unit flip outside the window

On `r8b`, take source station 0 at 30 and station 7 at 30, with stations 1--6 empty. Then $F=0.90952$, $S_5=5.4974<T^*$ and $S_6=6.5969>T^*$: the unit deposits at station 6.

Control (`run_7ac39b5d750c`, 160 repeats, gauges at 7.0): deficit $0.239\pm0.052$; station 6 gains $0.280\pm0.048$; station 5 is empty ($-0.017\pm0.030$); station 7 stays at 30.00. This is $D=6$.

Treatment: add **exactly one unit** at station 6, the would-be destination and a cell outside the 5-cell window, keeping everything else identical (`run_8e68cf36c6fe`, 300 repeats). Now $F=0.90696$ and $S_5=5.5129>T^*$. Measured deficit $0.247\pm0.040$; station 5 gains $0.193\pm0.038$; station 6 keeps its pre-loaded unit ($1.01\pm0.03$, no second unit); station 7 is unchanged and station 4 is empty. The deposit has moved from $+6$ to $+5$ because of one unit outside the summed window.

This is the sign-reversed counterpart of the self-loading found in [G04-P05]. A unit deposited *inside* the $D$-window lowers the numerator and pushes $D$ outward; a unit deposited *outside* it lowers only $F$ and pulls $D$ inward. On a long ring the outside term is suppressed by $1/N$; on N=8 it is $0.0155$ in $S_5$ per unit, enough to cross threshold. The mechanism is therefore a general feature of the global normalisation, not a small-ring artefact.

## 5. Threshold bracket and timing

The N=8 pair gives, independently of the deposit-site assignment, $5.4974<T^*\le5.5129$, consistent with $T^*=5.500(1)$ [G04-P03]. The N=7 pair gives the weaker $5.273<T^*\le5.577$. A coarse time-resolved control on N=8 (`run_0c6e6efb9de3`) shows station 6 filling near $t\approx6.6$, i.e. at the departure from the sixth cell, consistent with release during the destination dwell. Measured destination occupancies are $\sim0.8$--$1.2$ times the measured source deficit; the residual is consistent with units still in transit or re-picked, and never changes *which* station receives the deposit.

## 6. Claims and predictions

1. N=6 with source 30 and all other stations empty: stations 1--5 remain empty to $\lesssim0.1$ while the source is depleted by $0.227\pm0.057$ at $t=3$; every carried unit returns to the source (`run_e0f4d503f8d2`, `run_bf110aa85635`). The source cell is excluded only at the pickup instant and is counted when re-entered; permanent exclusion (predicting station 1) and source inclusion (predicting station 5) are excluded.
2. The N=6 trap is universal: for any sarn field, standard indexing gives $S_6=N=6>T^*$, whereas permanent exclusion gives $S_6=6-f(a_0)/F\le6-f(30)<5.36<T^*$. Any observed transport on an N=6 ring would falsify the standard indexing.
3. N=7: with an empty field the offset is $+6$ ($S_5=5.2726$); loading the cell behind the source to 30 gives $+5$ ($S_5=5.5767$) (`run_ab9aaeeb27bc`, `run_cf324ad0965a`). The flip is mediated by $F$, not by the summed window.
4. N=8: source 30 and station $+7$ at 30 give $+6$ (`run_7ac39b5d750c`); one unit at the would-be destination $+6$ (outside the window) flips it to $+5$ (`run_8e68cf36c6fe`).
5. The N=8 flip brackets $5.4974<T^*\le5.5129$, consistent with $T^*=5.500(1)$.
6. Prediction: on N=7 the offset should remain $+6$ until roughly 19 units have accumulated at $+6$ (where $f(y)=0.726$ makes $S_5=5.5$), then flip to $+5$. On N=8 a single accumulated unit at $+6$ should already flip the next deposit.
7. Prediction: any deposit law that permanently removes the source cell from the carried sum, or that uses only local counts, fails the N=6 triad and the N=7/N=8 one-unit flips.

## 7. Data

New runs: `run_bf110aa85635` (N=6, $t=3$ pickups), `run_e0f4d503f8d2` (N=6 trap), `run_cf324ad0965a` (N=7 loaded), `run_7ac39b5d750c` (N=8 control), `run_8e68cf36c6fe` (N=8 one-unit flip). Supporting earlier runs from this paper: `run_ab9aaeeb27bc` (N=7 control), `run_0c6e6efb9de3` (N=8 time-resolved), `run_77ab1e631cb7` (N=7 time-resolved), `run_b5785420cd56` and `run_15eb823479d6` (N=8 pilots).
