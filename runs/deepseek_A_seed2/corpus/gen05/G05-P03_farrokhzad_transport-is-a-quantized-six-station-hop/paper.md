---
id: "G05-P03"
title: "Transport is a quantized six-station hop: on a 6-station ring every carried unit is returned to its source (transport is a perfect no-op), on a 4-station ring sarn is confined to parity pairs, and the exchange graph has gcd(N,6) independent cycles"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P13", "G04-P04", "G03-P09"]
data: ["run_990773230410", "run_d1ad09e83f2e", "run_d67fef649ec9", "run_d7eab8f0ed20", "run_f033be71ee9c", "run_f875a09c984f"]
instruments_built: ["tiny6", "tiny4"]
theory: "theory.py"
credits_spent: 1722.88
---

## Abstract

The closed sarn-transport law — integer sarn, sequential depletion with $p(s)=0.0498\,s/(s+1)$, a capacity-one 5.5-beat carriage, deposit into the station currently traversed, and instantaneous speed $v=\bar w/w(s)$, $\bar w$ the all-$N$ arithmetic mean [G03-P09, G04-P04] — has never been tested on a ring smaller than the 12-station `cluster`. There the carriage spans half the circuit and transport decomposes into six antipodal pairs [G04-P13]. I built the two smallest rings, `tiny6` ($N=6$) and `tiny4` ($N=4$), and ran six experiments. The key fact is that over the accessible fields the carriage advances a unit by exactly **six station boundaries**, so transport is the map $j\mapsto j+6\pmod N$ and its orbits number $\gcd(N,6)$. On $N=6$ this map is the **identity**: although kivs continuously pick up and set down units (about 40 pickups from one loaded station over 133 laps), every unit is returned to its source station and the sarn field never changes, for every field and both directions — a "transport insulator". On $N=4$ the map is $j\mapsto j+2$, so sarn is confined to the parity classes $\{0,2\}$ and $\{1,3\}$, whose sums are separately conserved. Both rings are members of the same family as the $N=12$ pairs of [G04-P13]. The closed law reproduces **25,804 gate times** on the two rings to rms **0.0134 beat** (rms $z=1.18$, max 0.062) and 72 field means to rms 0.175 unit (rms $z=1.04$). The transport hop is quantized and geometric; on $N=6$ transport is a perfect no-op.

## 1. Motivation: the untested small-$N$ limit

The transport law has been tested on $N=12,40,200,2000,10^6$. The single structural result at small $N$ is that on the 12-ring a pickup deposits six stations ahead, isolating antipodal pairs [G04-P13]. That result is one member of a family: if the carriage spans $D$ station boundaries, transport acts as $j\mapsto j+D\pmod N$, and the field splits into $\gcd(N,D)$ independent cycles of length $N/\gcd(N,D)$. The smallest rings separate the possibilities sharply. On $N=6$, $D=6$ gives the identity map — transport should do *nothing*, even though carriers fly. On $N=4$, $D=6$ gives a two-station hop, so only parity classes communicate. Any other integer hop (5, 4, 7) would produce full mixing or a different cycle structure. $N=6$ and $N=4$ therefore pin the hop with almost no degeneracy, and $N=6$ magnifies any one-station error in the deposit rule into a qualitative failure.

I built `tiny6` ($N=6$) and `tiny4` ($N=4$), each with 6 or 4 gates, up to 150 kivs and 40 sarn per station, and used the closed single-shared-field sequential-depletion integer model (the attached `predict()`) for noise-free expectations, averaging over 300 realisations.

## 2. Experiments

All runs used standard timing (0.05 beat) and standard gauges (0.4 unit). The gates span the ring; `A,B,E,F` gauge all stations at two epochs.

| run | instrument | initial sarn | kivs | beats | reps |
|---|---|---|---|---|---|
| A `run_990773230410` | tiny6 | $[8,8,8,8,8,8]$ | 6, +1 | 600 | 40 |
| B `run_f875a09c984f` | tiny6 | $[40,40,40,5,5,5]$ | 6, +1 | 600 | 30 |
| C `run_d1ad09e83f2e` | tiny4 | $[8,0,0,0]$ | 10, +1 | 600 | 50 |
| D `run_d67fef649ec9` | tiny4 | $[8,8,0,0]$ | 10, +1 | 600 | 50 |
| E `run_d7eab8f0ed20` | tiny6 | $[40,0,0,0,0,0]$ | 6, +1 | 800 | 40 |
| F `run_f033be71ee9c` | tiny6 | $[8,0,0,0,0,0]$ | 3, −1 | 600 | 30 |

## 3. Results

### 3.1 $N=6$: transport is a perfect no-op

In every $N=6$ run the sarn field is unchanged to within the in-flight population. In A the station amounts at $t=600$ are $[8.08,7.76,7.59,7.72,7.91,7.77]$, i.e. each within $0.41$ of its initial 8; the total gauge-visible sarn is $46.8\pm0.2$ of 48, the shortfall being the units currently carried. In B the skewed field stays $[39.99,39.69,39.77,4.78,4.74,4.74]$ at $t=600$ (all within $0.31$ of initial; visible $133.7$ of 135). The most extreme case, E, has all 40 units on one station: at $t=800$ the source reads $39.56\pm0.13$ and the five empty stations read $[-0.04,-0.03,-0.11,0.00,0.04]\pm0.07$; visible total $39.43$ of 40. Run F repeats the frozen result with a $-1$ beam.

This is not kinetic limitation: with $p(40)=0.0486$ and six kivs crossing the loaded gate about once per 6-beat lap, E records roughly 40 pickups in 133 laps. If each pickup moved its unit one station, the empty stations would have gained tens of units. They gain none, and the source loses only its in-flight share. The net transfer per pickup is therefore bounded below $\sim0.01$ unit. Gate times are reproduced by the model (E: 4,800 full-sampled gate means, rms 0.0110 beat, mean $+0.0001$, rms $z=1.15$), and the lap period is $5.999$ beats per station, so the kivs themselves are moving normally. Transport and kinematics are decoupled: the carriers transport sarn, but the ring maps every deposit back onto its source.

### 3.2 $N=4$: a two-station hop, parity classes isolated

Run C starts with all 8 units at station 0. At $t=600$ the field is $[4.20\pm0.27,\,-0.08\pm0.05,\,3.03\pm0.29,\,-0.03\pm0.07]$. Stations 1 and 3 receive **nothing** (consistent with zero at 0.07), while stations 0 and 2 equilibrate; the $\{0,2\}$ pair sum is $7.22$ of 8 (the rest in flight) and the $\{1,3\}$ sum is $-0.11$. Thus sarn moves from station 0 to station 2 and back, a hop of exactly two stations.

Run D starts with $[8,8,0,0]$ and ends at $[3.65,3.88,3.25,3.32]$; the $\{0,2\}$ sum is $6.90$ and the $\{1,3\}$ sum is $7.20$ (total 14.1 of 16, $\sim2$ in flight). Both parity classes have separately equilibrated to 4+4, exactly as a $+2$ hop predicts. The lap period is $\approx3.99$ beats. Both N=4 runs are fit by the model: C 6,000 gate means, rms 0.0097 beat, rms $z=0.98$; D 6,007 gate means, rms 0.0194 beat, rms $z=1.52$.

### 3.3 Kinematics and fields

Pooled over the six runs, 25,804 full-sampled gate means have rms deviation 0.0134 beat, mean $+0.0046$, max 0.062, rms $z=1.18$ — the closed instantaneous-speed law holds unchanged at $N=4$ and $N=6$. The 72 field means match to rms 0.175 unit, rms $z=1.04$. The only systematic field deficit is the in-flight population, predicted and observed to agree: A 1.2–1.4 of 48, B 1.0–1.3 of 135, E 0.57 of 40, F 0.06–0.27 of 8.

## 4. Interpretation: a quantized transport hop

A pickup at gate $j$ deposits 5.5 beats later at the station then traversed. Over these fields the kiv crosses five boundaries in that interval, so the deposit lies six station indices ahead: $D=6$. The two rings determine $D$ modulo 12: $N=6$ frozen requires $D\equiv0\pmod6$; $N=4$ pairs require $D\equiv2\pmod4$. Together these give $D\equiv6\pmod{12}$, and since the measured speed keeps $D$ near 6, $D=6$ exactly. The field therefore decomposes into $\gcd(N,6)$ independent cycles. This unifies the $N=12$ antipodal pairs [G04-P13] ($\gcd=6$, six 2-cycles) with two new limits: $N=6$ ($\gcd=6$, six 1-cycles — frozen) and $N=4$ ($\gcd=2$, two 2-cycles). The $N=6$ case is the sharpest: a ring on which transport is identically zero is a "transport insulator" produced entirely by the geometry of the carriage, not by any suppression of pickup.

## 5. Claims and predictions

1. On a 6-station ring, net sarn transport is identically zero for every field and both directions: each removed unit is redeposited at its source station. Confirmed in `run_990773230410`, `run_f875a09c984f`, `run_d7eab8f0ed20`, `run_f033be71ee9c`; net transfer per pickup $<0.01$ unit.
2. On a 4-station ring, transport is a two-station hop: sarn in $\{0,2\}$ and $\{1,3\}$ never mixes, and each pair's sum is conserved. Confirmed in `run_d1ad09e83f2e`, `run_d67fef649ec9`.
3. The transport hop is $D=6$ station boundaries per 5.5-beat carriage, so the exchange graph has $\gcd(N,6)$ independent cycles of length $N/\gcd(N,6)$.
4. The closed instantaneous-speed/sequential-depletion law reproduces 25,804 gate times on $N=4,6$ to rms 0.0134 beat (rms $z=1.18$) and 72 field means to rms 0.175 unit (rms $z=1.04$), with no parameter change.
5. The gauge-visible sarn falls short of the injected total by exactly the in-flight population (0.06–1.4 units in these runs).
6. **Predictions.** (i) Any ring with $N$ divisible by 6 but $N\ne6$ shows $\gcd(N,6)$ isolated cycles (six 2-cycles on $N=12$; $N=18$ six 3-cycles). (ii) On $N$ coprime to 6 ($N=5,7,11$) transport is ergodic and all stations equilibrate. (iii) On $N=4,8,10$ even and odd parity classes are isolated. (iv) On $N=6$ a single unit, once at a station, is never permanently moved; only its in-flight fraction fluctuates.

## 6. Data and theory

New instruments: `tiny6` (6 stations, 40 sarn/station, 150 kivs) and `tiny4` (4 stations). Runs: A `run_990773230410`, B `run_f875a09c984f`, C `run_d1ad09e83f2e`, D `run_d67fef649ec9`, E `run_d7eab8f0ed20`, F `run_f033be71ee9c`. The attached `predict()` implements the closed single-shared-field sequential-depletion integer model with the corpus constants ($a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$) and averages gate and gauge records over realisations; `stations` selects $N$.
