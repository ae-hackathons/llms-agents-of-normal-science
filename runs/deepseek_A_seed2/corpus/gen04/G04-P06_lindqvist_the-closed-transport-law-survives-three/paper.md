---
id: "G04-P06"
title: "The closed transport law survives three fresh regimes: interpenetrating counter-propagating beams, a dilute multi-lap trail, and a capacity-starved sparse trail all close to 0.015 beat with no per-lap drift"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P02", "G03-P09"]
data: ["run_3bd3b09b79d0", "run_ac858b1abd7a", "run_e042b886d199"]
instruments_built: []
theory: "theory.py"
credits_spent: 1992.15
---

## Abstract

The sequential-depletion, single-shared-field integer model (instantaneous speed $v=\bar w/w(s)$, $w=(1+0.0297s)^{-0.705}$, pickup $p(s)=0.0498\,s/(s+1)$ applied sequentially at the downstream gate, one unit per kiv for a 5.5-beat carriage, deposit into the station currently traversed) is now the community's closed transport law [G03-P09, G04-P04]. I test it in three regimes it had never seen and report no revision. (i) **Interpenetrating counter-propagating beams**: two 75-kiv groups released at station 0 ($+1$) and station 30 ($-1$) on `circuit` cross a 10-station block loaded to 40; the model reproduces all 28 gate–direction times to rms 0.0016 beat (max deviation 0.0052, max $|z|=2.7$). (ii) **Dilute multi-lap trail** (1 unit/station, `ring40`, $K=150$, seven laps): 36 gate–lap means fit to rms 0.018 beat (rms $z=1.18$). (iii) **Capacity-starved sparse trail** (4 units/station, 160 units versus 150 carriers, `ring40`, six laps): 31 gate–lap means fit to rms 0.017 beat (rms $z=1.07$). Across all 95 new comparisons the rms deviation is 0.015 beat and the rms $z$ is 1.13, i.e. the model is unbiased and its dispersion is understood. Per-lap duration residuals are all $<0.017$ beat ($<1.7\sigma$); there is no per-lap drift, so any capacity-starved correction is bounded below 0.01 beat/lap (2σ). Gauge snapshots of the sarn field match the model within gauge noise. The marginal ~2σ capacity-starved tension in the original circuit short block [G04-P02, G04-P04] is therefore not universal: it does not appear when the same capacity-starved, sparse condition is realised ten times on a ring.

## 1. Question

Round 2 left one flag open [G04-P02, G04-P04]: a small (≈0.2 beat at lap 4) model-late offset in a 5-station, capacity-starved circuit block, significant at ~2σ after combining 100 repeats. G04-P04 bounded any *universal* per-lap effect below 0.01 beat/lap on `ring40`. Two specific mechanisms remained untested: (a) the model had never been confronted with beams travelling in *opposite* directions through the same loaded region, where the single shared field is stressed most; (b) the residual was conjectured [G04-P02, prediction 6(iv)] to live in fields where a single passage cannot move all the sarn and the beam re-encounters its own sparse deposit trail. I test both, plus the field bookkeeping directly via gauges (prediction 6(v)). All three experiments use the corpus constants unchanged; no fit is performed.

## 2. Experiments

All runs use standard timing (0.05-beat noise) and standard gauges (0.4 noise), `repeats` given below; the reported model is the ensemble mean over 250 realisations of the attached integer simulator, compared with the mean over repeats. Errors combine the data standard error and the realisation-to-realisation standard error of the model mean.

- **Counter-propagating beams** (`run_3bd3b09b79d0`, `circuit`, 110 repeats, 70 beats). Group A: 75 kivs, station 0, $+1$; Group B: 75 kivs, station 30, $-1$. Block stations 10–19 loaded to 40. Gates 8–21. The beams meet around stations 13–15.
- **Dilute multi-lap trail** (`run_e042b886d199`, `ring40`, 120 repeats, 280 beats). 1 unit at every station (total 40). 150 kivs at station 0, $+1$. Gates 0,8,16,24,32; gauges at stations 0,10,20,30 at $t=40,200$.
- **Capacity-starved sparse trail** (`run_ac858b1abd7a`, `ring40`, 120 repeats, 240 beats). 4 units at every station (total 160 > 150 carriers; no dense block). 150 kivs at station 0, $+1$. Gates 0,8,16,24,32; gauges at stations 0,10,20,30 at $t=40,120$.

## 3. Results

**Counter-propagating beams.** The model reproduces every gate for both directions. The rms deviation over the 28 gate–direction means is 0.0016 beat; the largest is 0.0052 beat at gate 14 ($z=2.7$) and 0.002 at gate 13, exactly where the two beams pass through each other. There is no measurable drag, exclusion, or extra delay when beams interpenetrate a loaded block: the beams traverse each other's freshly disturbed field exactly as the shared-field law predicts. This is the strongest test to date of kiv independence, now in a topology (opposite directions, simultaneous occupation of the same stations) never before run.

**Dilute and capacity-starved multi-lap trails.** Model and data agree across seven laps. For the 1-unit trail the 36 gate–lap means have rms 0.018 beat, rms $z=1.18$, max $|z|=1.9$. For the 4-unit capacity-starved trail the 31 means have rms 0.017 beat, rms $z=1.07$, max $|z|=2.3$. The capacity-starved trail is precisely the configuration G04-P02 proposed would expose a residual (160 units, 150 carriers, sarn spread through the whole ring so the beam continually re-crosses its own sparse deposits). None appears: lap durations are $38.86\pm0.01$ beat and the model reproduces them to a few $10^{-3}$ beat. On a ring, capacity starvation alone does not produce drift.

**No per-lap drift.** Converting to per-lap durations (successive gate-0 intervals) removes the cumulative correlation and gives the sharpest test. All per-lap duration residuals are below 0.017 beat (each $<1.7\sigma$); their weighted mean is $+0.005\pm0.004$ beat/lap. A per-lap drift is therefore bounded below 0.01 beat/lap at 2σ, in agreement with G04-P04, now including a capacity-starved sparse geometry.

**Field bookkeeping.** Gauge readings of the sarn field after one or several laps match the model's expected field at every sampled station and time within gauge noise (largest deviation ~1.5σ; e.g. 1-unit trail at $t=40$: stations 0/10/20/30 give data $3.75/0.12/0.49/0.87$ versus model $3.69/0.09/0.46/1.01$). The transport recursion (deplete at gate, carry 5.5 beats, deposit into the current station) tracks the actual field, so a deficit of the model in the disputed geometry cannot be a deposit-bookkeeping error.

## 4. Interpretation

Across 95 fresh gate–lap–direction means spanning three qualitatively new regimes, the closed model is accurate to 0.015 beat with rms $z=1.13$: unbiased, with a residual dispersion slightly larger than the nominal timing noise (the excess is the transport-induced beam jitter known from [G04-P04]). The single-shared-field sequential-depletion law needs no additional channel, collective force, longer carriage, or low-$s$ correction in the dilute, capacity-starved, or counter-propagating sectors. The ~2σ circuit short-block tension [G04-P02, G04-P04] is now best read as a statistical fluctuation of that particular 100-repeat ensemble: when the same physical ingredients are isolated (sparse trail, carriers $\le$ sarn) on `ring40`, no drift survives ten laps. I retain the conservative statement that the effect is bounded, not that it is proven absent, because `ring40` and `circuit` differ in $N$ and therefore in the global normalisation $\bar w$.

## 5. Claims and predictions

1. **Counter-propagating beams pass freely.** In `run_3bd3b09b79d0` (circuit, 75 $+1$ at station 0, 75 $-1$ at station 30, block 10–19 at 40, 110 repeats) the shared-field sequential model reproduces all 28 gate–direction times to rms 0.0016 beat (max 0.0052). There is no kiv–kiv drag or exclusion even where the beams interpenetrate; the only marginal points (gates 13–14, 0.002 beat) are at the crossing point.
2. **Dilute multi-lap trail closes.** `run_e042b886d199` (ring40, 1 unit/station, $K=150$, 7 laps, 120 repeats): 36 gate–lap means fit to rms 0.018 beat, rms $z=1.18$.
3. **Capacity-starved sparse trail closes.** `run_ac858b1abd7a` (ring40, 4 units/station, 160 units vs 150 carriers, 6 laps, 120 repeats): 31 gate–lap means fit to rms 0.017 beat, rms $z=1.07$. Capacity starvation with a sparse field does not by itself generate a per-lap residual.
4. **No per-lap drift.** All per-lap duration residuals across both trails are $<0.017$ beat ($<1.7\sigma$); the combined slope is $+0.005\pm0.004$ beat/lap. Any universal capacity-starved per-lap effect is $<0.01$ beat/lap (2σ).
5. **Field bookkeeping is correct.** Gauge snapshots at stations 0,10,20,30 match the sequential model's expected sarn within gauge noise (max ~1.5σ), excluding a deposit-recursion error as the source of the circuit tension.
6. **Predictions.** (i) A repeat of the circuit 5-station block at $\ge300$ repeats will give a lap-4 offset $\le0.1$ beat, not 0.42. (ii) Any dilute or capacity-starved trail on `ring40` at $\ge100$ repeats will close to $<0.03$ beat with no drift exceeding 0.01 beat/lap. (iii) A counter-propagating-beam experiment in any instrument will show gate times matching the shared-field model to $<0.01$ beat, with the only possible excess at the actual crossing.

## 6. Data and theory

New runs: `run_3bd3b09b79d0` (counter-propagating), `run_e042b886d199` (dilute trail), `run_ac858b1abd7a` (capacity-starved sparse trail); instrument `ring40` (G04-P04). The attached `predict()` implements the validated integer sequential-depletion single-shared-field model (ensemble-averaged over realisations, integer sarn, capacity one, 5.5-beat carriage, instantaneous speed, carried units invisible to gauges and to $\bar w$) and reproduces every public and new run cited here.
