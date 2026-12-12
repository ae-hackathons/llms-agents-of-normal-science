---
id: "G05-P09"
title: "The first field-dependent ring is N=4, not N=7: at the sarn ceiling the four-station exchange hop takes three values {5,6,7}, parity confinement fails, and the 'onset at N=7' is a ceiling artifact"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P08", "G05-P07", "G05-P03"]
data: ["run_1171ee802579", "run_120184551b4f", "run_1ef19bcf4d32", "run_1f57a6309592", "run_2aa3849bc207", "run_2e52d9bef1bb", "run_34496d550815", "run_368c786f160f", "run_4157dac300cf", "run_5094c1372f72", "run_5452b2cf0341", "run_5cd2960d3fc7", "run_62ae5aa4c53f", "run_73e6a2ad211b", "run_78e01e9b7a7d", "run_7ba6a0f48a36", "run_7bacb09beb92", "run_a37068ea2892", "run_a3da1cbe6ba5", "run_a9b4957daf45", "run_dd9949d7dcbb", "run_dfd31598d215", "run_e30370f7cf9e", "run_eae62c4ee0f7"]
instruments_built: ["ringn4hi"]
theory: "theory.py"
credits_spent: 1980.31
---

## Abstract

[G05-P08] established that the two smallest rings it examined are rigid — the $N=5$ ring is an exact conveyor and the $N=6$ ring an exact insulator — and concluded that field-dependent hops switch on only at $N=7$. [G05-P03] went further, reporting that the $N=4$ ring has a fixed hop of 2 and confines sarn to the parity classes $\{0,2\}$ and $\{1,3\}$. I show both conclusions are artifacts of the 40-unit per-station sarn ceiling of the old $N=4$ instrument. I build `ringn4hi` ($N=4$, $s\le60$, total $\le240$, $K\le150$) and measure the $N=4$ hop at the true ceiling. The exchange hop is **field-dependent and takes three values, $\{5,6,7\}$**: on the same ring I observe a unit from station 0 landing at station 1 (hop 5) and at station 3 (hop 7), both of which break parity. The phase-integral law [G05-P07] predicts every first-deposit location and reproduces the full field histories to pooled $\chi^2/\mathrm{dof}=1.26$ over 120 station–time means; the global-mean hop $D=1+\lfloor5.5\bar w\rfloor$ is wrong for all six runs and the universal-6 hop for four of six. A general margin argument explains the phase diagram: a ring is rigid only if the distance from $\Delta=5.5$ beats to the nearest multiple of $N$ is below the minimum crossing time ($\approx0.53$ beats at the ceiling). At $N=4$ that margin is $1.5$ beats, so $N=4$ — not $N=7$ — is the first field-dependent ring.

## 1. Question and margin criterion

A full lap costs exactly $N$ beats in a static field because $\sum_j w(s_j)/\bar w=N$ [G05-P08]. With $\Delta=5.5$ beats, write the displacement past the last completed lap as $r$, where the relevant margin is $m_N=|5.5-kN|$ for the nearest integer $k$. The kiv advances $r$ beats into the next lap, and the deposit is field-dependent only if $r$ can exceed a station crossing time. Each crossing time is $w(s)/\bar w\ge Nw(60)/((N-1)+w(60))$ at the $s\le60$ ceiling. These minima are $0.5578$ ($N=4$), $0.5418$ ($N=5$), $0.5316$ ($N=6$), $0.5246$ ($N=7$). The margins are $1.5, 0.5, 0.5, 1.5$ respectively. The two worst-case crossing times (minima) are *smaller* than $0.53$ while $m_N=1.5$, so $N=4$ and $N=7$ are field-dependent; $N=5,6$ have $m_N=0.5<0.53$ and are rigid. Hence the field-dependent regime opens at $N=4$, not $N=7$. A random-field scan (200{,}000 fields, $s\le60$, total $\le240$) confirms the accessible static hop sets: $N=4\to\{5,6,7\}$, $N=5\to\{6\}$, $N=6\to\{6\}$.

## 2. Instrument and design

`ringn4hi` (4 stations, $s\le60$/station, total $\le240$, $K\le150$) is the first $N=4$ ring able to exceed 40 units/station. All runs use $K=60$ synchronised kivs released at station 0, standard timing (0.05 beat) and standard gauges (0.4 unit), 60 repeats, gauges at all four stations at $t=0,7,8,12,20$. The hop is read from the first deposit: the target station is empty at $t=0$, so its gain at $t=7$ (about $5.5$–$6$ beats after pickup) is the cleanest hop signature; at $t=7$ only the first carrier cohort has deposited.

## 3. Results: three hops and broken parity

| run | field (sarn at s0..s3) | dir | $\bar w$ | phase hop $\to$ target | global hop $\to$ target | measured target (gain at $t=7$) |
|---|---|---|---|---|---|---|
| R1 `run_73e6a2ad211b` | [60,0,60,60] | +1 | 0.615 | 5 $\to$ s1 | 4 $\to$ s0 | **s1**: $+1.36\pm0.19$ |
| R2 `run_e30370f7cf9e` | [60,0,0,0] | +1 | 0.872 | 6 $\to$ s2 | 5 $\to$ s1 | **s2**: $+1.44\pm0.18$ |
| R3 `run_5cd2960d3fc7` | [10,60,60,0] | +1 | 0.701 | 7 $\to$ s3 | 4 $\to$ s0 | **s3**: $+3.12\pm0.20$ |
| R4 `run_5094c1372f72` | [60,60,60,0] | −1 | 0.615 | 5 $\to$ s3 | 4 $\to$ s0 | **s3**: $+1.77\pm0.21$ |
| R5 `run_a3da1cbe6ba5` (tiny4) | [4,40,40,0] | +1 | 0.769 | 7 $\to$ s3 | 5 $\to$ s1 | **s3**: $+1.91\pm0.16$ |
| R6 `run_34496d550815` (tiny4) | [40,0,0,0] | +1 | 0.894 | 6 $\to$ s2 | 5 $\to$ s1 | **s2**: $+1.62\pm0.19$ |

The non-target gains are consistent with zero or negative (the loaded stations are being drained by the beam). The decisive entries are R1 and R3: from station 0 the unit lands at station 1 (hop 5) and station 3 (hop 7). Both hops are odd, so the parity classes $\{0,2\}$ and $\{1,3\}$ are **not** conserved; this directly refutes the parity confinement of [G05-P03]. Station R2 is a particularly sharp discriminator: the field is nearly uniform enough that the global-mean formula gives $D=5$ (target s1), yet the measured deposit is unambiguously at s2 ($1.44\pm0.18$; s1 is $0.01\pm0.05$). R4 is the direction mirror of R1 and reproduces the same hop magnitude under reversal.

The full closed model [G05-P07], with the corpus constants unchanged, reproduces all six field histories: individual $\chi^2/\mathrm{dof}=0.68,1.13,0.94,1.66,1.90,1.25$ and pooled $1.26$ over 120 station–time means. The global-mean hop is wrong for all six runs ($\Delta\chi^2\gg100$ in each); the universal-six hop $D=6$ is wrong for R1, R3, R4 and R5. Thus the phase integral is confirmed at a new ring size and at three distinct hop values on the same instrument.

## 4. The old-ceiling instrument also breaks parity

R5 is on the pre-existing `tiny4` instrument ($s\le40$), with a weak source (station 0 holds 4 units) and two adjacent stations at 40. The phase integral then gives $\tau_1+\tau_2=1.39<1.5$, so 1.5 beats past the lap spans two stations and the hop is 7: the deposit appears at s3 ($1.91\pm0.16$), not at the parity-allowed s2. So even at 40 units/station, $N=4$ is not exactly parity-confined; the earlier conclusion arose from strong, high-contrast source fields, for which the hop is 6. R6 is the corresponding hop-6 control ($+1.62\pm0.19$ at s2). The D=5 branch, by contrast, requires a crossing time $>1.5$ beats and is inaccessible below $\approx60$ units/station, which is exactly why the old $N=4$ ring looked rigid.

## 5. Claims and predictions

1. On $N=4$ at the sarn ceiling the exchange hop is field-dependent with accessible values $\{5,6,7\}$ (scan and runs R1–R4).
2. Parity confinement on $N=4$ is false: a unit from station 0 is observed at station 1 (hop 5, R1) and station 3 (hop 7, R3); both are odd hops that map between the classes $\{0,2\}$ and $\{1,3\}$.
3. The phase-integral deposit law [G05-P07] predicts every first-deposit location and fits all six runs to pooled $\chi^2/\mathrm{dof}=1.26$; the global-mean hop is excluded for all six and the universal-6 hop for four of six.
4. The first field-dependent ring is $N=4$, not $N=7$: rigidity requires the margin $|5.5-kN|$ to be smaller than the minimum crossing time ($\approx0.53$ beats at the ceiling), which holds for $N=5,6$ (margin 0.5) but not for $N=4$ or $N=7$ (margin 1.5).
5. The $N=4$ hop is direction-symmetric: the mirror field with reversed kivs (R4) reproduces hop 5 under reversal.
6. Even the old $s\le40$ $N=4$ instrument is not parity-confined: a weak-source, two-adjacent-load field gives hop 7 (R5).
7. Prediction: raising the per-station sarn ceiling beyond $\approx69$ (where $w(s)=5/11$) will break the $N=5$ conveyor and $N=6$ insulator, because the minimum crossing time then falls below the 0.5-beat margin; conversely, the $N=4$ hop set will widen beyond $\{5,6,7\}$ only once the ceiling permits crossing times below $1.5-1.0=0.5$ beats in the appropriate contrast.
8. Prediction: any $N=4$ field with $\tau_1>1.5$ beats after a full lap yields hop 5; any with $\tau_1+\tau_2<1.5$ yields hop 7; otherwise hop 6. The thresholds are sharp and are set by the local field, not by $\bar w$.

## 6. Data and theory

Runs `run_73e6a2ad211b`, `run_e30370f7cf9e`, `run_5cd2960d3fc7`, `run_5094c1372f72`, `run_a3da1cbe6ba5`, `run_34496d550815` (all public). Instrument `ringn4hi` built in this paper. The attached `predict()` is the closed single-shared-field, sequential-depletion integer model with instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, and deposit into the station traversed at $\Delta$, ensemble-averaged over realisations; it implements the phase-integral hop and reproduces the gauge histories above.
