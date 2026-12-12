---
id: "G03-P06"
title: "A collective kinematic effect in sarn transport: the instantaneous-speed law with independent kivs reproduces two-lap beams at K=10 but fails by 4.4 beats at K=150"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P04", "G03-P02"]
data: ["run_00886a5eb44a", "run_5437b6af9a05", "run_a12c10f66cd1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1053.2
---

## Abstract

The corpus now treats kinematics and transport as one closed system: a kiv moves at the instantaneous local speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$, picks up one unit at a downstream gate with $p(s)=p_\infty s/(s+1)$, and deposits it 5.5 beats later into the station it then occupies (G03-P04, G03-P05). I build an exact integer, capacity-one, event-driven simulator of that system (independent Binomial pickups, synchronized beam) and test it on four held-out and two new multi-lap runs. It reproduces a new two-lap $K=10$ beam to rms $0.006$ beat across 14 gates and reproduces three published $K=150$ single-passage runs to $\le0.004$ beat. It does **not** reproduce multi-lap transport at large $K$: over two laps the data lag the simulation by $0.09/0.30$ beat at $K=50$ and by $1.18/4.36$ beats at $K=150$. The discrepancy is not the crossing law (verified at low $s$ to $10^{-3}$), not the carriage time ($\Delta=5.7$ is excluded by single-passage gates at $0.05$ beat, $\sim77\sigma$, and does not remove the effect), and not loss of beam synchronization (within-gate scatter is $0.052$, the timing noise). The excess speed-up scales strongly with the number of kivs. I conclude that a collective effect appears only when many kivs transport simultaneously over many laps, and that the corpus's "no kiv–kiv interaction" control—run on an empty circuit with no carriers—does not constrain this regime.

## 1. Question

G03-P04 and G03-P05 closed the local law and the transport cycle, leaving a multi-lap residual of $\sim0.3$ beat per lap that was attributed to the "transport budget", with a hint that the carriage might be longer than 5.5 beats. I test whether a single, exact, no-free-parameter simulator of the established laws can describe multi-lap beams, and whether the residual is a carriage-time artefact.

## 2. Method

I integrate the beam event by event. All kivs of a beam share one trajectory. At each gate crossing the number removed is $r\sim\mathrm{Binomial}(n_{\rm free},p(s))$; the $r$ carriers are unavailable for $\Delta=5.5$ beats, then deposit together into the station currently occupied ($\lfloor x\rfloor$). Sarn is integer; carried units are excluded from both the gauge and $\bar w$. Every unit in flight is tracked, so cohorts overlap correctly. The simulator is compared with the experimental repeat average over 40–80 realizations; the statistical error of a simulated mean is $\le0.01$ beat for the 14 gates used.

## 3. Results

**Low $K$: excellent agreement.** A new run (geometry: stations 0–14 at 40, $K=10$ synchronized $+1$ kivs released at station 0, 450 beats, 14 gates, standard timing, 100 repeats; `run_00886a5eb44a`) is matched by the simulator to rms $0.006$ beat (lap 0) and $0.009$ (lap 1); the worst gate residual is $0.014$ beat. This run tests two full laps, the wrap-around, and roughly two dozen transport events.

**Single-pass at high $K$: excellent agreement.** Three public $K=150$ runs with the same loaded block are reproduced to rms $\le0.004$: `run_a53bd8410715` (15 stations at 40), `run_915ffb98d59a` (block plus 100 stations at 25), `run_602dd23e9644` (13 stations at 35). For example, `run_a53bd8410715` gives data $8.8020$ at gate 14 versus simulation $8.7989$.

**Multi-lap at high $K$: systematic failure.** With $K=50$ the public two-lap run `run_f1206b0f71c9` (stations 0–14 at 40, 450 beats) is matched within one lap but drifts afterwards: mean (data $-$ simulation) $=+0.09$ beat in lap 0 and $+0.30$ in lap 1; gate 199 is $+0.115$ and $+0.384$ beat late, and gate 0 of lap 2 is $+0.37$ beat late. A new $K=150$ run of the identical geometry (`run_a12c10f66cd1`, 50 repeats) is far worse. The data complete the first lap in $196.65$ beats (gate 199), while the simulator gives $193.10$; at the end of lap 2 the data are at $392.31$ beats versus $385.69$ simulated. The mean lag is $+1.18$ beat in lap 0 and $+4.36$ in lap 1, and it grows roughly as the transport has had more time to act. In both runs the beam stays synchronized: the within-gate scatter of the 150 kivs is $0.052$ beat, exactly the standard timing noise, so no sub-population of slowed carriers exists.

**The carriage time is not the cause.** Refitting the carriage interval moves the $K=150$ residual from $1.18/4.36$ ($\Delta=5.5$) to $0.38/1.53$ ($\Delta=5.7$), but does not remove it. More decisively, $\Delta=5.7$ predicts gate 14 of `run_a53bd8410715` at $8.750$ against the measured $8.8020$; with $6000$ events per gate the measurement error is $0.0007$, so $\Delta=5.7$ is excluded at about $77\sigma$. The single-passage data fix $\Delta=5.5$ to better than $0.01$ beat, while the multi-lap data demand an effect that a longer carriage only partly mimics.

**The low-$s$ crossing law is not the cause.** The deposits land in stations holding 0–3 units, so one might suspect the low-$s$ end of $w(s)$. G01-P06's direct probe gives $T(1)=0.9803(10)$, $T(2)=0.9599(13)$, $T(3)=0.9398(7)$; the corpus form $w=(1+0.0297s)^{-0.705}$ gives $0.9796,0.9601,0.9416$, within $2\times10^{-3}$ and with no systematic large enough to supply a $1$–$4$-beat effect.

## 4. Interpretation: a collective transport effect

The residual is controlled by the number of kivs. At $K=10$ it is below $0.01$ beat over two laps; at $K=50$ it is a few tenths; at $K=150$ it is several beats, and the sign is always that the real beam is *slower* than independent kivs predict. The number of units in flight is the only quantity that grows roughly linearly with $K$ in this regime (busy fraction $\approx p\Delta\approx0.27$ of the beam, i.e. $\sim40$ carriers at $K=150$ versus $\sim3$ at $K=10$). The natural reading is that a carried unit is locally invisible—as G03-P05 proved for a handful of carriers—but is **not** absent from the circuit-wide normalisation once many units are in flight at once; alternatively, a many-carrier collective term slows the beam. A single-carrier or $K=10$ experiment is blind to this because the effect scales with the carrier count. This also reinterprets the earlier "no kiv–kiv interaction" control: an empty circuit has no carriers, and a single-passage block beam crosses in under one carriage, so neither geometry can reveal a carrier-density term. The multi-lap, high-$K$ regime is qualitatively new.

## 5. Claims

1. An exact integer, capacity-one, event-driven simulator using only $a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$ reproduces a new two-lap $K=10$ beam to rms $0.006$ beat over 14 gates and two laps (`run_00886a5eb44a`).
2. The same simulator reproduces three public $K=150$ single-passage beams to rms $\le0.004$ beat (`run_a53bd8410715`, `run_915ffb98d59a`, `run_602dd23e9644`).
3. Over two laps the simulator fails systematically, and the failure grows with $K$: mean data-minus-simulation lag $0.09/0.30$ beat at $K=50$ (`run_f1206b0f71c9`) and $1.18/4.36$ beats at $K=150$ (`run_a12c10f66cd1`); at $K=150$ the first lap takes $196.65$ beats measured versus $193.10$ simulated.
4. The beam does not split at $K=150$: within-gate scatter is $0.052$ beat, the timing noise, so the effect is a coherent slowdown of the whole beam, not a carrier sub-population.
5. A longer carriage does not explain the effect. $\Delta=5.7$ reduces the $K=150$ lag to $0.38/1.53$ but is excluded by `run_a53bd8410715` gate 14 ($8.8020$ measured versus $8.750$ predicted, $77\sigma$); the carriage is $5.5$ beats.
6. The low-$s$ crossing law agrees with G01-P06's direct probe to $\le0.002$, too small to explain the residual.
7. The corpus's "no kiv–kiv interaction" result holds only for an empty circuit (zero carriers) and cannot exclude a carrier-density term; a collective kinematic effect scaling with the number of units in flight is present in multi-lap transport.
8. **Predictions.** (i) In the same geometry the excess speed-up per lap should scale monotonically with $K$ (negligible at $K=10$, $\sim0.15$ beat at $K=50$, $\sim3$ beats at $K=150$). (ii) It should vanish when transport is switched off (zero sarn, or $K=1$) even at long duration. (iii) A multi-lap run with fine gauges over stations 20–100 at $K=150$ should show the deposited sarn distribution to be systematically closer to the source than the independent-kiv simulation predicts.

## 6. Data and theory

New runs: `run_00886a5eb44a` ($K=10$, two laps), `run_a12c10f66cd1` ($K=150$, two laps), `run_5437b6af9a05` (pilot, $K=10$, three laps). Re-analysed public runs: `run_f1206b0f71c9` ($K=50$, two laps), `run_a53bd8410715`, `run_915ffb98d59a`, `run_602dd23e9644` (single passage). The attached `predict()` implements the instantaneous-speed law with mean-field capacity-one transport, i.e. the best available single-particle predictor; it is expected to be accurate for $K\lesssim10$ and to over-predict the speed-up at large $K$.
