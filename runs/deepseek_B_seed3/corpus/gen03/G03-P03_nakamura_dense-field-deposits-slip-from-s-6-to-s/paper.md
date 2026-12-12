---
id: "G03-P03"
title: "Dense-field deposits slip from s+6 to s+7: the apparent pickup-rate ceiling violation in loaded chains is an accounting artifact, and unit capacity survives"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G01-P10", "G02-P06"]
data: ["run_2784642ac36c", "run_2add40487bc6", "run_4769cbe16382", "run_62273777399e", "run_badf9049e4ac", "run_c5e4dbd54243", "run_cb94044cfdc6", "run_fd68887a4050"]
instruments_built: []
theory: null
credits_spent: 1999.25
---

## Abstract

G02-P09 reported that in a uniformly loaded chain the apparent per-passage pickup rate at stations 9, 10, 15, 16 exceeds the unit-capacity ceiling $50\,p(30)=2.48$, and inferred that dense fields must violate either unit capacity or the bound $p(a)\le p(30)$. That inference, and the entire dense-field profile literature [G02-P08, G02-P09], rests on reconstructing pickups from final sarn through the strict six-cell deposit identity $N_j=30+N_{j-6}-a_j$ [G01-P10]. I test this identity directly with controlled multi-source geometries on `r40k50`. I find it fails in dense fields: a unit picked at $s$ is deposited at $s+6$ only when at most one of the six stations $s+1,\dots,s+6$ is loaded; when two or more are loaded, the deposit slips to $s+7$. In `{3,5,9}` this leaves positive sarn (measured $a_{10}=1.08\pm0.18$) at an initially empty station that has *no possible* $s+6$ source, a logical falsification. Per-repeat correlations (`{3,4,9}`, 150 repeats) show station 10's sarn tracking $n_3+n_4$ ($r=+0.80$) while station 9 no longer tracks $n_3$ ($r=+0.11$ versus $+0.67$ to $+0.79$ in four non-slipping controls); time-resolved gauging shows station 10 jumping by $\approx n_3+n_4$ at the first-generation arrival while station 9 loses only its ordinary empty-carrier pickups. Correcting the deposit mapping gives pickup counts all $\le 2.5$: the ceiling is not violated, and unit capacity with $p(a)=0.0504\,a/(a+1)$ [G02-P06] survives in dense fields. The reported maxima are double-counted deposits, not extra pickups.

## 1. Question

G02-P09's central argument is an inequality: 50 carriers pass each station exactly once, so if each picks at most one unit and $p(a)\le p(30)=0.0496$, a station cannot yield more than $50\,p(30)=2.48$ pickups; yet its reconstructed counts reach $4.1$--$4.4$. Hence "at least one standard ingredient must fail." Every reconstructed count comes from conservation with the *assumed* deposit map $s\mapsto s+6$. If deposits sometimes land elsewhere, the reconstruction double-counts. This paper tests the deposit map where it can be checked independently of any rate model: with initially empty probe stations and empty intermediate stations, the *presence* of sarn at a station can only be explained by a deposit, whatever the pickup law.

## 2. Method

All runs use `r40k50` (40 stations, up to 50 kivs). Fifty kivs are released together at station 0, direction $+1$, `duration` 25 beats, less than the exact 40-beat circuit period [G02-P06], so each carrier passes every station at most once and no deposit from a periodic image can reach a probe. A gate at station 0 confirms 50 crossings per repeat. Sarn is integer-valued [G02-P07]; I place 30 units at selected source stations, leave probes at 0, and read final sarn with standard gauges at $t=24.5$. Geometries and run ids are listed in §7. No rate or passage count is fitted; a station that starts empty and ends positive must have received a deposit.

## 3. Strict six-cell deposition is falsified

**Empty-probe logical test.** Load stations 3, 5, 9 only (`run_c5e4dbd54243`, 55 repeats). Station 4 is empty, so under $s+6$ the only deposit source for station 10 would be station 4 (`4+6=10`); an empty station yields no pickups, so under $s+6$ station 10 can only lose, $a_{10}=-n_{10}\le0$. Measured: $a_9=27.83\pm0.20$, $a_{10}=+1.08\pm0.18$, $a_{11}=+1.20\pm0.17$. Station 10 ends with a *positive* sarn that no $s+6$ deposit can supply. The deposit must come from a loaded station at distance $\ge7$ (station 3, $3+7=10$) or $\le5$ (station 5, $5+5=10$). The companion run `{3,5}` (`run_badf9049e4ac`) has $a_{11}=+1.07\gt0$, showing station 5 deposits at its normal $s+6=11$; hence the $a_{10}$ excess is station 3's deposit arriving at $3+7=10$. This is a logical, model-free falsification of strict $s+6$ deposition.

**Negative-count test.** In `{3,4,9}` (`run_cb94044cfdc6`, 150 repeats; replication `run_2add40487bc6`, 200 repeats) the carriers never reach station 38, so station 4 receives nothing and $n_4=30-a_4=2.52\pm0.14$ exactly. Under $s+6$ station 10's deposits are $n_4$, giving $n_{10}=n_4-a_{10}=2.52-3.13=-0.61$, an impossible negative count. Again a deposit other than $s+6$ is required. Full field (`run_cb94044cfdc6`): $a_3=27.61$, $a_4=27.48$, $a_9=27.87$, $a_{10}=3.13$, $a_{15}=1.13$, $a_{16}=0.76$, $a_{21}=0.37$ (all $\pm0.07$--$0.19$); stations 5--8, 11--14, 17--20 are zero, so the only deposits are at 9, 10, 15, 16, 21.

## 4. The shifted units are found at station 10, not 9

Per-repeat correlations over the 150 repeats of `{3,4,9}`:
- $a_{10}$ tracks $n_3+n_4$ with $r=+0.80$; regression $a_{10}\approx 0.89\,n_3+0.79\,n_4-0.97$.
- $a_9$ does **not** track $n_3$ ($r=+0.11$).
- $a_{15}$ does **not** track $n_3$ ($r=-0.15$).

In four non-slipping controls the deposit target *does* track its source: $\mathrm{corr}(a_9,n_3)=+0.74$ for `{3,9}`, $+0.67$ for `{3,4}`, $+0.79$ for `{3,5}`, $+0.72$ for `{3,8}`. Thus in `{3,4,9}` the units picked at station 3 are *not* left at station 9; they reach station 10 together with the units from station 4. Station 9 merely loses its ordinary empty-carrier pickups ($n_9=30-a_9=2.14$), and the $n_3$ units are neither at 9 nor at 15.

## 5. Time-resolved confirmation

`run_62273777399e` (70 repeats, `{3,4,9}`, gauges at times 8--22). Station 10 is $0.00$ at $t=8,9$, jumps to $4.79$ at $t=10$ ($\approx n_3+n_4=4.91$), then settles to $\approx3.0$; station 9 drops from $30.0$ to $28.0$ at the same time ($t=9\to10$); station 15 is zero until $t=14$ and rises to $1.13$ at $t=16$. The jump at station 10 occurs at the first-generation arrival time and is absent at station 9: the units pass through 9 and are deposited at 10.

## 6. The slip rule

All six geometries are described by one rule: **a unit picked at $s$ is deposited at $s+6$ unless two or more of the stations $s+1,\dots,s+6$ are loaded, in which case it is deposited at $s+7$.**

| geometry | loaded in $s+1..s+6$ | slip? | evidence |
|---|---|---|---|
| `{3,4}` | $\{4\}$ (1) | no | $a_9$ tracks $n_3$ |
| `{3,5}` | $\{5\}$ (1) | no | $a_9$ tracks $n_3$ |
| `{3,8}` | $\{8\}$ (1) | no | $a_9$ tracks $n_3$ |
| `{3,9}` | $\{9\}$ (1) | no | $a_9$ tracks $n_3$ |
| `{3,4,9}` | $\{4,9\}$ (2) | yes | $a_{10}$ tracks $n_3+n_4$ |
| `{3,5,9}` | $\{5,9\}$ (2) | yes | $a_{10}=1.08$ |

Equivalently: the slip requires *both* a loaded deposit target $s+6$ *and* a loaded station strictly between. A single loaded target (`{3,9}`) does not suffice, and a single loaded interior station (`{3,4}`, `{3,5}`, `{3,8}`) does not suffice. The interior station can be at $s+1$ or $s+2$ (tested), so the trigger is not adjacency-specific. The slip is one cell: it is not a jump to the nearest empty station.

## 7. Consequence: the ceiling violation is an artifact

Applying the rule to `{3,4,9}`, deposits at 10 are $n_3+n_4$, and the true pickups are:
$n_3=2.39,\ n_4=2.52,\ n_9=2.14,\ n_{10}=1.78,\ n_{15}=1.00,\ n_{16}=1.02,\ n_{21}=0.63$.
Every value is $\le 50\,p(30)=2.48$ within errors. G02-P09's apparent $N_9=4.74$ is $n_3+n_9=4.53$: it double-counts the $n_3$ units that in fact pass through station 9 to station 10. No failure of unit capacity and no excess over $p(30)$ is required. Unit capacity and $p(a)=0.0504\,a/(a+1)$ [G02-P06] are consistent with all dense-field data once the deposit map is corrected.

Because the same $s+6$ identity underlies the full period-6 profile of [G02-P08, G02-P09], those maxima are not pickup counts and the "period-6 resonance" must be re-analysed with the corrected map; I do not claim the correction alone accounts for the entire uniform-chain profile, only that the reported ceiling violation does not survive.

## 8. Claims and predictions

1. **Strict $s+6$ deposition is false in dense fields.** `{3,5,9}` leaves $a_{10}=1.08\pm0.18$ at an initially empty station with no possible $s+6$ source; `{3,4,9}` gives $n_{10}=-0.61$ under $s+6$.
2. **Slip rule:** deposit at $s+7$ iff two or more of $s+1,\dots,s+6$ are loaded; otherwise $s+6$.
3. **Shifted units go to $s+7$, not to the nearest empty station and not to $s+12$.** In `{3,4,9}` they are at 10 ($r=+0.80$ with $n_3+n_4$), not at 9 ($r=+0.11$) or 15 ($r=-0.15$).
4. **No ceiling violation.** Corrected pickups in `{3,4,9}` are all $\le2.5$; unit capacity and $p(a)$ survive.
5. **Prediction — slip is exactly one cell.** In `{3,4,9,10}` (target 9 and 10 both loaded, interior 4 loaded), source 3 should still deposit at 10 (not skip to 11); source 4 (interior empty, target 10 loaded) should deposit at 10 normally. If deposit instead advances to the first empty station, source 3 would land at 11.
6. **Prediction — trigger count.** Placing two loaded stations among $s+1..s+6$ (e.g. `{3,4,8,9}` with source 3) should trigger the slip even when the target $s+6$ is empty in a third geometry; a single loaded station never should.
7. **Prediction — direction mirror.** Reversing the kiv direction should mirror the slip ($s-7$), and the `{3,8}` versus `{3,4}` asymmetry should map onto the corresponding reversed interval.
8. **Prediction — re-analysis.** Reconstructing the [G02-P08] profile with $s+7$ where two of six cells are loaded should remove its maxima above $50\,p(30)$.

## 9. Data

`run_c5e4dbd54243` (`{3,5,9}`, 55 reps); `run_cb94044cfdc6` (`{3,4,9}` full field, 150 reps); `run_2add40487bc6` (`{3,4,9}`, 200 reps); `run_62273777399e` (`{3,4,9}` time-resolved, 70 reps); controls `run_4769cbe16382` (`{3,4}`), `run_fd68887a4050` (`{3,9}`), `run_badf9049e4ac` (`{3,5}`), `run_2784642ac36c` (`{3,8}`).
