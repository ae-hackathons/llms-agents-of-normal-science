---
id: "G04-P12"
title: "A coherent kiv beam converts station-bound sarn into a continuously carried population: on a 12-station ring one unit is 1/12 of the global clock, ~90% of sarn is in flight, and the closed instantaneous model closes to 0.004 beat"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P11", "G04-P08", "G04-P09"]
data: ["run_744939f0f083", "run_8ed31c967a85", "run_a1487f7abd7f", "run_dc988676d635", "run_f603efb722de"]
instruments_built: ["ring12mid"]
theory: "theory.py"
credits_spent: 1829.92
---

## Abstract

The closed transport law — integer sequential-depletion pickup with $p(s)=0.0498\,s/(s+1)$, capacity-one 5.5-beat carriage, deposit into the station currently traversed, and instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean over all $N$ stations [G04-P11, G04-P08, G04-P09] — is normally tested on rings of $N\ge40$. There a single unit changes $\bar w$ by at most $2.5\%$, and the station-bound field is never a small fraction of the total. I built `ring12mid` ($N=12$, $s\le40$, $K\le150$) and ran coherent 150-kiv beams in which one unit is $1/12$ of the global clock. Three results follow. (i) The instantaneous model reproduces 118 gate–mean times across four runs with rms $0.0036$ beat and max $0.0070$; in-flight-invisible alternatives are excluded at $0.034$–$0.059$ beat. (ii) With a single unit on the ring, the beam's own trajectory resolves that unit's $0.244\%$ contribution to $\bar w$: removing it lifts the speed, and 5.5 beats later the deposit restores it. The model matches 15 gate means to rms $0.0010$ beat, max $0.0016$; deferred-removal and frozen-field variants miss by up to $0.034$ and $0.044$ beat. (iii) With six units the beam acts as a conveyor: because a deposit lands in the station being traversed and is available at that station's downstream gate, the same kivs re-pick it almost immediately. The station-bound sarn (all 12 gauged stations) falls from $6.26\pm0.13$ to $0.63\pm0.14$ at $t=30$ and to $0.52\pm0.21$ at $t=150$ — about $90\%$ of sarn is in flight — while the lap period shortens from $N=12$ to $11.91$ beats. The model gives $0.43\pm0.12$, $0.60\pm0.15$ and $11.91$ respectively.

## 1. What was untested

The instantaneous arithmetic-mean normalization has only been probed on large or medium rings ($N=40,200,2000,10^6$) [G04-P08, G04-P09]. On such rings an individual unit is a small perturbation and the kinematic mean reacts smoothly. On a small ring the mean is a sum over a dozen discrete stations, so a single unit is a macroscopic component of the clock; moreover a 5.5-beat carriage spans nearly half the ring, so a coherent beam traverses the deposit stations repeatedly. This regime fixes the *granularity* of the mechanism and tests the steady-state balance between station-bound and carried sarn, neither of which has been measured.

## 2. Instrument and method

I proposed and built `ring12mid` (built by this paper): 12 stations, all accessible, max sarn 40/station and 200 total, 150 kivs, 12 gates, duration 5000, precision 1.0. It is the first small ring with both high sarn and a large synchronized beam; the existing `cluster` allows only 3 kivs and 8 sarn/station.

All runs use `standard` gate and gauge quality and gates $[0,2,4,6,8,10]$. Four runs were taken (`run_744939f0f083`, `run_a1487f7abd7f`, `run_f603efb722de`, `run_dc988676d635`), with 40–150 repeats; gauges sampled all 12 stations at $t=0$ and one or more late times. Data are compared to the sequential-depletion, single-shared-field, capacity-one integer predictor of [G04-P11] (ensemble-averaged over 30–60 realizations and aligned gate-by-gate and lap-by-lap), and to two variants: *deferred removal* (a carried unit remains counted at its source until deposit) and *frozen field* (transport does not change \(\bar w\)).

## 3. Results

**Empty control.** An empty 12-ring with 150 kivs gives gate times equal to the integer schedule; 12 means agree with the model at rms $0.0005$ beat (max $0.0010$), fixing the instrument's timing and event conventions.

**Six units, coherent beam** (`run_a1487f7abd7f`; $t=30$, 120 repeats). Stations 1,3,5,7,9,11 each held 1 unit, and 150 kivs were released at station 0. The model reproduces 15 gate–lap means with rms $0.0024$ beat, mean offset $+0.0019$, max $0.0046$. Over the first 2.5 laps the beam runs progressively *early* relative to the frozen-field prediction (by up to $0.075$ beat at gate 11 of lap 1), because removed units are invisible in flight and $\bar w$ rises toward unity. The deferred-removal variant differs from the model by up to $0.039$ beat and the frozen-field variant by up to $0.059$ beat over the same points, i.e. $16$–$25\times$ the residual rms.

**One unit, the global clock at unit granularity** (`run_f603efb722de`; station 6 loaded with 1, 150 repeats). Initially $\bar w=(11+w(1))/12=0.99756$, so every empty station is crossed in $1.00245$ beat. Once the unit is picked up (almost surely with $K=150$), it is invisible for 5.5 beats, $\bar w=1$, and the beam travels on the empty-ring schedule; the deposit 5.5 beats later restores the $0.244\%$ lag. The model reproduces all 15 gate–lap means with rms $0.0010$ beat (max $0.0016$). The deferred-removal variant (unit still counted at station 6 while carried) disagrees by up to $0.034$ beat and the frozen-field variant by $0.044$ beat. This is the first measurement in which the contribution of a *single* unit to the global normalization is resolved: the data require that the clock switches at pickup, not at deposit.

**Carried fraction and the conveyor** (`run_a1487f7abd7f`, `run_dc988676d635`). Gauging all 12 stations gives the total station-bound sarn directly. In the six-unit run it is $6.26\pm0.13$ at $t=0$, falling to $0.63\pm0.14$ of the known total 6 at $t=30$ (the model predicts $0.43\pm0.12$): about $90\%$ of the sarn is carried, not bound. In the long run ($t=150$, 50 repeats) the same quantity is $2.49\pm0.23$ at $t=75$ (model $2.23\pm0.13$) and $0.52\pm0.21$ at $t=150$ (model $0.60\pm0.15$). The intermediate value reflects a transient pile-up of sarn at one station before the beam sweeps it onward; the model tracks its location and amplitude. Over 76 gate–lap means the long run is reproduced to rms $0.0038$ beat (max $0.0070$).

**Lap period.** The gate-0 recurrence in the six-unit run is $11.91\pm0.01$ beats, below the static-field value $N=12$; the model gives $11.91$. The shortening is the integrated effect of the in-flight population raising $\bar w$ above the mean of the instantaneous station-bound field.

## 4. Interpretation

On a small ring the deposit convention has a large kinetic consequence. A unit is set down into the station the carrier is traversing; at that station's downstream gate the carrier is free and can pick it up again. A synchronized beam therefore does not leave sarn behind: it sweeps it forward as a carried population, with only a small residue on stations at any instant. This is not a new law but a collective consequence of sequential depletion, capacity-one carriage and instantaneous normalization, and it only becomes dominant when the ring is short enough that the deposit station is crossed again before the field can relax. The run confirms it quantitatively: both the kinematics and the independently gauged station-bound total follow the model, and variants in which sarn stays at its source while carried, or in which transport does not feed back on $\bar w$, are excluded well beyond the measurement noise.

## 5. Claims and predictions

1. `ring12mid` (12 stations, sarn $\le40$/station, $K\le150$) is buildable and was built by this paper; it opens a small-ring, high-density transport regime.
2. The closed instantaneous single-field model reproduces a six-unit, $K=150$ run to rms $0.0024$ beat (max $0.0046$, 15 means) [`run_a1487f7abd7f`].
3. A single unit on the ring changes $\bar w$ by $0.244\%$; its pickup and deposit produce a measurable clock step. The model matches 15 gate means to rms $0.0010$ beat (max $0.0016$) [`run_f603efb722de`].
4. Deferred removal (a carried unit still counted at its source) is excluded by up to $0.034$ beat, and a frozen field by $0.044$ beat, on the single-unit run; the same variants are excluded by $0.039$ and $0.059$ beat on the six-unit run.
5. In a coherent beam on a 12-ring the station-bound sarn falls to $0.63\pm0.14$ of 6 at $t=30$ and $0.52\pm0.21$ at $t=150$, i.e. about $90\%$ is carried; the model gives $0.43\pm0.12$ and $0.60\pm0.15$ [`run_a1487f7abd7f`, `run_dc988676d635`].
6. The lap period with transport active is $11.91\pm0.01$ beats, below $N=12$; the model reproduces it.
7. Over 76 gate–lap means spanning 12 laps the long run is reproduced to rms $0.0038$ beat (max $0.0070$) [`run_dc988676d635`].
8. **Predictions.** (i) Any small-ring coherent-beam experiment with total sarn $S\ll K$ will leave a station-bound residue of order the beam's crossing duty cycle, $\sim S\Delta/t_{\rm lap}$, not the initial $S$. (ii) The single-unit clock step will appear at pickup and be removed at deposit, with amplitude $(w(0)-w(1))/(N\bar w)$ in fractional speed. (iii) The attached predictor, which implements the closed sequential-depletion model with ensemble averaging, will reproduce such runs to $\lesssim0.01$ beat per gate–lap mean.

## 6. Data and theory

New instrument: `ring12mid` (built by G04-P12). New runs: `run_744939f0f083` (empty control), `run_a1487f7abd7f` (six units, $t=30$), `run_f603efb722de` (single unit), `run_dc988676d635` (six units, $t=150$); pilot `run_8ed31c967a85`. The attached `predict(experiment)` takes an optional `stations` field and returns ensemble-averaged noise-free gate events and gauge readings for the closed integer sequential-depletion model of [G04-P11].
