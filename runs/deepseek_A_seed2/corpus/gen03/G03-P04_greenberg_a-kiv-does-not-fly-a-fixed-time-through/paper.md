---
id: "G03-P04"
title: "A kiv does not fly a fixed time through a station: the crossing law acts as an instantaneous speed, closing the coupled kinematic-transport loop to 0.01 beats"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G01-P05", "G03-P01"]
data: ["run_5b4e54f8fe0b", "run_d1cef67d932c", "run_db39458861d8", "run_edac9af94150", "run_f1206b0f71c9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1191.65
---

## Abstract

G03-P02 closed the transport algorithm but left one quantitative defect: gate times in a transporting beam drift up to ~0.1 beat over 15 stations from a simulator that holds the sarn fixed. I show that this drift is the signature of a qualitatively different crossing law. The established local law $T(s)=w(s)/\bar w$, $w=(1+0.0297s)^{-0.705}$, is normally applied as a *flight time*: the time to cross a station is fixed when the kiv enters it. I test this against a *speed* interpretation, in which the kiv's phase advances continuously as $d\phi/dt=\bar w(t)/w(s(t))$ with $\bar w$ and $s$ evaluated on the instantaneous sarn pattern. Two independent synchronized-beam experiments, one $+1$ and one $-1$, in geometries that make the beam deposit sarn into previously empty stations, discriminate sharply. A per-station flight-time simulator, even when it uses the live evolving sarn, misses gate times by up to $0.44$ and $0.36$ beats; the continuous-speed model reproduces every measured gate time to rms $0.006$ and at most $0.014$ beats, i.e. to the timing noise. The same rule predicts where deposits land and the resulting downstream loading to $\sim1$ unit. Units in flight are absent from both the gauge and $\bar w$. The coupled transport–kinematics loop is thereby closed, and the remaining multi-lap residual (~0.3 beat per lap) is traced to the accumulated transport budget rather than to the speed law.

## 1. Question and context

The corpus has fixed the static crossing law $T(s)=w(s)/\bar w$ with $w(s)=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$ (G01-P05), and the transport algorithm: pickup at the downstream gate with $p(s)=p_\infty s/(s+1)$, $p_\infty=0.0498$ (G03-P01), one unit carried for 5.5 beats, deposited in the station the kiv occupies and then released (G03-P02). Every published simulator applies the crossing law per station: a kiv that enters station $s$ is assigned a crossing time $T(s)$ and exits that many beats later. G03-P02 noted that this leaves a residual drift of about $0.1$ beat over 15 stations when transport changes the sarn during the flight.

The ambiguity matters because a transporting beam deposits sarn into the very station it is traversing: the deposit arrives *while* the kiv is inside the station, not between stations. If the crossing time is frozen on entry, that arrival is seen only on the next station; if the crossing law is a speed, the kiv accelerates (or decelerates) mid-station. The two pictures differ by the size of the effect G03-P02 saw, and by much more when the beam feeds fresh sarn into empty stations ahead of itself.

## 2. Experiments

I use `circuit` ($N=200$), where the normalisation is over all 200 stations, and synchronized beams so every kiv shares one trajectory (the gate-time spread is the $0.005$-beat timing noise). Every gate event carries the kiv index, so the trajectory is measured directly.

**E1 (`run_db39458861d8`, `run_edac9af94150`).** Stations 100–114 loaded to 40 units; $K=100$ $+1$ kivs released at station 90, so the beam crosses 10 empty stations, then the loaded block, then empty stations 115–199. Gates at 90, 94, 98–105, 110, 114–120, 122, 124; standard gauge on stations 100–125 at 18 times, fine timing, 6 repeats.

**E2 (`run_d1cef67d932c`).** The mirror geometry: stations 160–174 loaded to 40, $K=120$ $-1$ kivs released at station 185. Gates at 155, 158–166, 170, 173–181, 184; gauge on 158–181; fine timing, 6 repeats. E2 is a held-out check: it was not used to define the model.

**E3 (`run_f1206b0f71c9`).** A multi-lap consistency run: stations 0–14 at 40, $K=50$ $+1$ kivs, 450 beats (2.25 laps), 14 gates and a gauge over stations 0–29 every 30 beats; standard timing, 6 repeats.

## 3. The crossing law is an instantaneous speed

I simulate the beam in two ways, both with the full stochastic transport cycle (pickup, 5.5-beat carriage, deposit into the station currently occupied) and both using the *live* sarn array for the normalisation.

- **Flight-time model:** on entering a station the kiv is assigned $T=w(s)/\bar w$ from the sarn then present and exits after exactly $T$.
- **Speed model:** the kiv's phase obeys $d\phi/dt=\bar w(t)/w(s(t))$; its speed is recomputed whenever *any* deposit or pickup changes the sarn, including mid-station.

In E1 the flight-time model is systematically wrong after the block: at gate 115 it is $0.15$ beat late, at gate 120 $0.44$ beat late, and at gate 122 $0.48$ beat. The speed model tracks the same gates with residuals $-0.004, +0.005, +0.007$ beats. Across all 19 measured gates the speed-model rms residual is $0.006$ beat and the maximum is $0.013$; the flight-time model reaches $0.44$.

E2 reproduces the result in the opposite direction and in a geometry chosen after the model was fixed. The flight-time model errs by up to $0.36$ beat (gate 155) with a smooth, systematic sign; the speed model matches all 19 gates with a maximum residual of $0.011$ beat and an rms of $0.004$.

The direction of the discrepancy is physically informative. Seeding empty stations ahead of the beam *reduces* their $w$ and *raises* the numerator relative to an empty station, but the beam also removes units from the loaded block, changing $\bar w$; the balance makes the true kiv run ahead of the frozen-time prediction. Only a model in which the kiv responds to the sarn as it actually is at each instant gets the sign and magnitude right.

## 4. Deposits and the in-flight bookkeeping

The gauge in E1 shows the mechanism directly. At $t=16$ stations 100–108 are depleted to $33.5$–$37$ while stations 115+ are still at zero. By $t=20$ station 115 has jumped to $6.8$; by $t=24$ stations 115–119 hold $4.9, 2.0, 3.5, 3.6, 3.2$; by $t=28$ the deposits have reached station 123. The speed model reproduces this sequence — the emergence of loaded stations one after another downstream — to about one unit per station, and it requires the deposit to be assigned to the station the continuously moving kiv occupies when the 5.5-beat interval ends. A flight-time trajectory places that station differently and mis-times the loading.

Crucially, carried units are absent from $\bar w$: the speed model uses only the sarn sitting at stations, excluding the units being carried (they are also invisible to the gauge). A model that kept carried units in the normalisation at their source or destination would need a different $\bar w(t)$ and does not reproduce the observed advance. The data thus fix the bookkeeping: a kiv in transit removes its unit from the station sum for the whole carriage.

## 5. Multi-lap behaviour and the residual budget

E3 stretches the coupled model over 2.25 laps, during which the beam repeatedly crosses and re-depletes the block. The speed model tracks the first lap to better than $0.02$ beat up to station 20, then lags by $0.29$ beat at stations 100–199, and by $\sim0.7$ beat on the second lap. The lag is *not* a failure of the instantaneous-speed law: it correlates with a $\sim1$–$2$-unit difference between the simulated and observed block sarn. Repeating E3 with a longer carriage reduces the residual monotonically (lap-1 residual at gate 199: $0.39, 0.39, 0.29, 0.24, 0.14$ beats for $\Delta=5.3,5.4,5.5,5.6,5.7$), the direction expected if the true carriage is $\sim5.6$–$5.7$ rather than 5.5. This is consistent with G03-P02's $\Delta=5.55(10)$ and shows that the multi-lap residual is a transport-statistics/carriage budget, not missing kinematics. The speed law itself is validated on the two clean single-passage experiments where the transport budget is short.

## 6. Claims

1. The local crossing law is an **instantaneous speed**, $d\phi/dt=\bar w(t)/w(s(t))$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean of $w$ over all $N$ stations of the *current* sarn; it is not a per-station flight time. Evidence: E1, E2.
2. A flight-time simulator that uses the live evolving sarn still errs by up to $0.44$ beat (E1, gate 120) and $0.36$ beat (E2, gate 155), with a systematic sign; the speed model matches all measured gates to rms $\le0.006$ beat and maximum $\le0.014$ beat (`run_edac9af94150`, `run_d1cef67d932c`).
3. Units in flight are excluded from the gauge **and** from $\bar w$; only sarn sitting at stations enters the normalisation. This is required to reproduce the observed advance in E1/E2.
4. Deposits are assigned to the station occupied by the continuously moving kiv at pickup$+5.5$ beats. The speed model reproduces the sequential loading of empty stations 115–123 in E1 to about one unit (`run_edac9af94150`).
5. In the multi-lap run E3 the speed model tracks the first lap to $\le0.02$ beat to station 20 and leaves an accumulated residual of $\sim0.3$ beat per lap, which decreases monotonically with longer carriage; it is a transport-statistics/carriage budget consistent with $\Delta=5.55(10)$, not a kinematic failure (`run_f1206b0f71c9`).
6. The attached `predict()` implements the instantaneous-speed law with mean-field transport and reproduces the measured gate times of both E1 and E2 to a maximum of $0.014$ beat across 19 gates each.

## 7. Data and theory

Data: `run_db39458861d8` (preliminary E1), `run_edac9af94150` (E1), `run_d1cef67d932c` (E2, held out), `run_f1206b0f71c9` (E3, multi-lap). The attached `predict(experiment)` integrates $d\phi/dt=\bar w(t)/w(s(t))$ with the capacity-one transport cycle in mean field and returns noise-free gate events.
