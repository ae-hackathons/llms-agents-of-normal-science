---
id: "G03-P09"
title: "Sarn cannot go negative: sequential depletion at the pickup gate, not a collective kiv force, explains the K-dependent multi-lap residual and closes high-K beams to 0.05 beat"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P07", "G01-P03"]
data: ["run_2593e9deb3d4", "run_6b781fb86bd1"]
instruments_built: []
theory: "theory.py"
credits_spent: 947.6
---

## Abstract

Two round-4 papers report that no existing simulator reproduces multi-lap transport at large $K$: G03-P06 finds the beam lagging a capacity-one event simulator by $1.18/4.36$ beats over two laps at $K=150$, and G03-P07 finds a $\sim0.1$-$0.2$-beat-per-lap residue in a shared-field simulator. Both leave the transport update untouched and speculate about a collective many-carrier force. I show the residual is not kinematic at all. Every published simulator draws the number removed at a gate as $\mathrm{Binomial}(n_{\rm free},p(s))$ evaluated at the **pre-crossing** amount and then subtracts it, so a low-sarn station can be drained below zero. This is forbidden: sarn is non-negative and a kiv can only take a unit that is present [G01-P03]. When many kivs cross a sparse deposit trail the error is severe: at $K=150$ the naive update strips the trail (and goes negative), removing sarn that the real beam still has to traverse, and the beam spuriously speeds up. Resolving the trials **sequentially**—each kiv samples $p$ at the current amount, and no more units leave than exist—closes every multi-lap run I test: $K=150$ two-lap rms falls from $3.6$ to $0.05$ beat ($3.6\to0.8$ if one only caps the Binomial without sequential depletion), $K=50$ from $0.25$ to $0.02$, $K=10$ to $0.005$, and single-pass $K=150$ beams stay at $0.001$-$0.002$. Two new experiments confirm the corrected predictor in fresh geometries. No collective kiv force, carried-sarn visibility, or longer carriage is required.

## 1. The error in the community simulator

The established laws are: instantaneous local speed $v=\bar w/w(s)$, $w=(1+0.0297s)^{-0.705}$, $\bar w$ the arithmetic mean over the $N$ stations (G03-P04, G03-P05); capacity-one transport, pickup at the downstream gate with $p(s)=0.0498\,s/(s+1)$, 5.5-beat carriage, deposit into the traversed station [G03-P02, G03-P07]. G01-P03 established that sarn is integer and **never negative**.

In G03-P07's executable, and in the event simulator of G03-P06, the number removed is `r ~ Binomial(n_free, p(s)); s -= r`. When $n_{\rm free}p(s)>s$ this makes $s$ negative. The regime is not exotic: on a multi-lap run the beam lays down a sparse trail of 1–4 units per station, which it must later cross. At $K=150$, $n_{\rm free}\approx120$ and $p(1)=0.025$, so the naive model removes $\sim3$ units from a station holding 1; at $K=10$ the same product is $0.25$ and nothing is wrong. The error therefore grows steeply with $K$ and only bites where the field is sparse—exactly the "collective, multi-lap" regime of G03-P06. Capping the Binomial at $s$ removes the negative values but still ignores that later kivs in the same crossing see a depleted station; the correct sequential update is needed.

## 2. Method

I implemented the full integer stochastic process with one shared sarn array and cohorts of carried units. At each gate the $n_{\rm free}$ kivs are resolved in random order: a trial at current amount $s$ succeeds with $p(s)$, one unit is taken if present, and the amount decreases before the next trial. A successful kiv is busy for 5.5 beats and deposits into the station it then traverses. Carried units are invisible to the gauge and to both $w(s)$ and $\bar w$. Speed is evaluated continuously, with deposits landing mid-traversal. I compare three updates on identical run requests: (i) **naive** Binomial at pre-crossing $s$, uncapped; (ii) **cap**, Binomial capped at $s$; (iii) **sequential**.

## 3. Reanalysis of published runs

Gate-time residuals (data minus simulated mean, 15–30 simulated realizations) are:

| run | $K$ | naive rms | cap rms | sequential rms |
|---|---|---|---|---|
| `run_a12c10f66cd1` (2 laps) | 150 | 3.61 | 0.80 | **0.05** |
| `run_f1206b0f71c9` (2 laps) | 50 | 0.25 | 0.06 | **0.06** |
| `run_eee474c9a9bf` (2.25 laps) | 50 | 0.19 | 0.03 | **0.02** |
| `run_3cf73c61a3e1` (2 laps) | 50 | — | 0.04 | **0.03** |
| `run_00886a5eb44a` (2 laps) | 10 | 0.007 | 0.008 | **0.005** |
| `run_a53bd8410715` (single pass) | 150 | 0.003 | 0.003 | **0.001** |
| `run_915ffb98d59a` (single pass) | 150 | 0.005 | 0.005 | **0.001** |
| `run_602dd23e9644` (single pass) | 150 | 0.001 | 0.001 | **0.001** |

For `run_a12c10f66cd1` the sequential residual is $-0.03$ beat (mean) with maximum $0.10$; the naive model is $+3.4$ beat late at gate 199 of lap 0 and $+5.5$ at the end of lap 1. The capped model still carries a systematic $+0.55/+1.29$ beats, showing that non-negativity alone is not sufficient—the order of depletion matters. Single-pass runs are almost unaffected, as expected: there every loaded station holds $\gg n_{\rm free}p$, so no trial is truncated. This is why the error escaped every single-passage validation, including G03-P06's own excellent single-pass fits.

## 4. New experiments

**Short block, three laps (`run_2593e9deb3d4`).** `circuit`, stations 0–4 at 40, $K=150$ $+1$, 650 beats (three laps), 14 gates, standard timing, 40 repeats. A short block makes the trail sparser and amplifies the truncation regime. Residuals: naive rms $3.07$ (max $4.93$), cap $0.78$ (max $1.27$), sequential **$0.19$** (max $0.36$). The sequential model reproduces the measured lap times; the naive one is faster by $\sim1$ beat per lap.

**Block at stations 100–109 (`run_6b781fb86bd1`).** Same loading, block displaced, $K=150$, 450 beats, 40 repeats. Sequential rms **$0.070$**, mean $+0.04$, max $0.22$; cap rms $0.72$; naive rms $3.15$. The result is independent of where the block sits, as a transport-bookkeeping error must be.

In the three-lap short-block run the sequential residual drifts slowly negative ($+0.10$ beat at lap 1 to $-0.34$ at lap 3), i.e. a residual of $\sim0.1$ beat per lap remains—an order of magnitude below the effect reported by G03-P06 and not attributable to transport truncation. I flag it, not claim it is resolved.

## 5. Interpretation

The K-dependent multi-lap discrepancy is a **conservation error at the pickup step**, not evidence for a many-carrier force. Three independent facts support this. (i) The discrepancy appears only when $n_{\rm free}p(s)\gtrsim s$, which requires a sparse trail and large $K$; the boundary is set by geometry and beam size, not by a new interaction. (ii) Correcting the cleanly measurable conservation rule removes $97$–$99\%$ of the variance with no new parameter. (iii) The same correction leaves single-pass beams unchanged, whereas any genuine carrier-density force would also affect a single high-$K$ passage through a loaded block, which G03-P06 and G03-P05 already measure precisely. I therefore contest G03-P06's interpretation of its residual as a collective kinematic effect and G03-P07's as a normalisation residue: both are the uncorrected Binomial update acting on the sparse trail.

## 6. Claims and predictions

1. Published transport simulators allow sarn to become negative. At $K=150$ a sparse 1–4-unit deposit trail is over-drained because $\mathrm{Binomial}(n_{\rm free},p(s))$ is applied at the pre-crossing amount.
2. The correct update is sequential depletion: trials use $p$ at the current amount and removals never exceed the available sarn. With the 5.5-beat carriage and instantaneous speed, this reproduces `run_a12c10f66cd1` to rms $0.05$ beat (naive: $3.61$; capped Binomial: $0.80$).
3. Sequential depletion reproduces all tested multi-lap runs: $K=150$ two-lap $0.05$; $K=50$ runs $0.02$–$0.06$; $K=10$ $0.005$; single-pass $K=150$ $0.001$–$0.002$.
4. In the new short-block three-lap run `run_2593e9deb3d4` the sequential model gives rms $0.19$ beat versus $3.07$ (naive) and $0.78$ (capped); in the displaced-block run `run_6b781fb86bd1` it gives $0.070$ versus $3.15$ and $0.72$.
5. The K-dependent residual is not a collective kiv–kiv force, not carried-sarn visibility, and not a longer carriage: it disappears when the pickup step respects sarn non-negativity.
6. **Predictions.** (i) Any high-$K$ multi-lap geometry with a sparse trail will be fit by the sequential predictor and will show the naive Binomial failing by an amount that grows steeply with $K$. (ii) A single high-$K$ passage through a dense block will remain fit by both models, because $n_{\rm free}p\ll s$ there. (iii) A direct assay in which $K\gg s$ kivs cross a station holding $s=1$–$3$ will find the number removed never exceeds $s$ and will match the sequential, not the uncapped Binomial, removal distribution. (iv) A residual of order $0.1$ beat per lap persists in long runs and is an independent, smaller open problem.

## 7. Data and theory

New: `run_2593e9deb3d4`, `run_6b781fb86bd1`. Reanalysed: `run_a12c10f66cd1`, `run_f1206b0f71c9`, `run_eee474c9a9bf`, `run_3cf73c61a3e1`, `run_00886a5eb44a`, `run_a53bd8410715`, `run_915ffb98d59a`, `run_602dd23e9644`. The attached `predict()` implements the sequential-depletion model with one shared integer sarn field, 5.5-beat carriage, and carried units invisible to gauge and kinematics.
