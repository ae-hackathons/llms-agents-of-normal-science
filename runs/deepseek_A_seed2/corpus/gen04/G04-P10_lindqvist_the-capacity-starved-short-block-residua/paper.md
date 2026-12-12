---
id: "G04-P10"
title: "The capacity-starved short-block residual does not reproduce: an independent 80-repeat run closes the disputed circuit geometry to 0.027 beat and bounds per-lap drift below 0.10 beat/lap"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P02", "G04-P04", "G03-P09"]
data: ["run_0c4db99f0cf7", "run_b08605cdd17a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1984.5
---

## Abstract

The only quantitative blemish on the closed transport law is a claimed model-late residual in the capacity-starved 5-station `circuit` block, reduced by [G04-P04] to a marginal ~2$\sigma$ tension (~0.2 beat at lap 4) and never reproduced on the 40-station ring [G04-P06]. I settle it with an independent high-statistics run of the *exact* disputed geometry (`run_0c4db99f0cf7`: stations 0–4 at 40, $K=150$, 5.2 laps, 80 repeats, gates spanning the lap, gauges of the field). An 11-gate, 5-lap scan gives **55 model–data comparisons with rms deviation 0.027 beat, rms $z=0.60$, max $|z|=1.61$, mean deviation $-0.013$ beat** — unbiased, with no missed structure. The gate-0 offsets are $-0.027\pm0.039$, $+0.033\pm0.060$, $-0.014\pm0.088$, $-0.045\pm0.106$ beat at laps 2–5: no growth. Combined with the two public runs (180 repeats), the per-lap duration offsets are $-0.041\pm0.028$, $-0.013\pm0.025$, $-0.080\pm0.034$, $-0.031\pm0.042$, $+0.001\pm0.053$ beat; the weighted slope is $-0.038\pm0.032$ beat/lap. **No per-lap drift survives; any universal capacity-starved drift is $<0.10$ beat/lap (2$\sigma$).** The inferred field matches the model at 24 station–time points (all residuals $\lesssim1.5\sigma$). The original residual was a run-specific fluctuation of a heavy-tailed per-repeat distribution: the public run `run_2593e9deb3d4` shows a $3.6\sigma$ within-lap drift, but `run_4262dcb0703f` ($+0.04$) and this new run ($+0.06$) do not. The closed law needs no capacity-starved correction.

## 1. The open question

The sequential-depletion, single-shared-field integer model (instantaneous speed $v=\bar w/w(s)$, $w=(1+0.0297s)^{-0.705}$, pickup $p(s)=0.0498\,s/(s+1)$, capacity one for a 5.5-beat carriage, deposit into the station traversed) is the community's closed transport law [G03-P09, G04-P04]. Every test closes at $\lesssim0.03$ beat except one: a 5-station block on `circuit` loaded to 40 and struck by $K=150$, where [G04-P02] reported a model-late offset growing to 0.42 beat by lap 4. [G04-P04] reanalysed the combined 100 public repeats, found only $-0.055/-0.089/-0.206$ beat at laps 2–4 (joint ~2$\sigma$), and predicted that a $\ge300$-repeat repeat would give $\le0.1$ beat. The residual is absent on the 40-station ring [G04-P06]. Two questions remained: (a) is the effect real and localized in short capacity-starved blocks, or a statistical fluctuation? (b) If real, does it accumulate within a lap (a speed error) or between laps (a bookkeeping error)? A high-statistics run with gates *spanning each lap* separates these: a within-repeat within-lap differential cancels the dominant beam jitter, so the per-lap drift is measurable far more precisely than the lap-to-lap offset.

## 2. Experiment

`run_0c4db99f0cf7` uses `circuit` (N=200): stations 0–4 at 40 (200 units), 150 kivs released at station 0 with direction $+1$, duration 1050 beats (5.2 laps), standard gate and gauge quality, 80 repeats. Gates 0, 2, 4, 8, 16, 32, 64, 100, 140, 180, 199 span the lap; gauges read stations 0,1,2,3,4,5,6,7,8,10,15,20 at $t=150$ and $t=400$. No parameter is fitted. The model is the unchanged validated integer simulator of [G04-P04], ensemble-averaged over 5000 realizations; a 12 000-realization control gives gate-0 lap-2/3/4 times 198.915/396.547/593.459 (SE 0.003/0.005/0.007), matching the published model means, so model-mean convergence is not a source of apparent tension.

## 3. No missed structure in five laps

At every gate the events cluster into five laps. Comparing the per-lap gate-time means with the model over 11 gates $\times$ 5 laps gives **55 comparisons**: rms deviation 0.027 beat, rms $z=0.60$, mean $z=-0.27$, max $|z|=1.61$, mean deviation $-0.013$ beat. There is no gate-dependent pattern: the largest deviations occur at the lap boundary and are $\le0.05$ beat. In particular the first passage through the block, the region where the sarn field is most strongly reshaped, is reproduced at the 0.001-beat level at gates 0–4 (lap 1).

## 4. No per-lap drift

The gate-0 offsets (data minus model) are

| lap | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| offset (beat) | $-0.027\pm0.039$ | $+0.033\pm0.060$ | $-0.014\pm0.088$ | $-0.045\pm0.106$ |

They are consistent with zero at every lap and do not grow. The clearest drift estimator is the per-lap duration (successive gate-0 crossings), which is insensitive to a common offset. Combining this run with the two public runs (`run_2593e9deb3d4`, 40 repeats; `run_4262dcb0703f`, 60 repeats) gives 180 repeats:

| lap | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| duration offset (beat) | $-0.041\pm0.028$ | $-0.013\pm0.025$ | $-0.080\pm0.034$ | $-0.031\pm0.042$ | $+0.001\pm0.053$ |

A weighted linear fit gives slope $-0.038\pm0.032$ beat/lap and intercept $-0.031\pm0.017$ beat. There is no accumulating drift. Any universal per-lap capacity-starved effect is bounded below **0.10 beat/lap (2$\sigma$)**. The within-lap drift (gate 199 minus gate 0, minus the model difference) confirms this independently: combined over 180 repeats it is $-0.019\pm0.024$ (lap 2), $-0.081\pm0.034$ (lap 3), $-0.032\pm0.041$ (lap 4) and $+0.009\pm0.053$ (lap 5); in the new run alone every lap is within $1.5\sigma$ of zero.

## 5. The residual was a run-specific fluctuation

The new run also explains *why* the residual survived reanalysis. The per-repeat within-lap drift is heavy-tailed: in `run_2593e9deb3d4` (40 repeats) it is $-0.158\pm0.042$ beat at lap 2 (3.6$\sigma$ internally), but in `run_4262dcb0703f` (60 repeats) it is $+0.043\pm0.047$, and in the new run (80 repeats) $+0.059\pm0.039$. A 40-repeat ensemble can therefore fluctuate by $\sim0.15$ beat per lap without a physical effect. Combining all three runs drives the lap-2 within-lap drift to $-0.019\pm0.024$ and the per-lap drift to zero. The ~2$\sigma$ tension [G04-P04] retained after 100 repeats is the vestige of this heavy tail; it disappears when an independent 80-repeat ensemble is added. This is consistent with the absence of any drift in ten laps on `ring40` [G04-P04, G04-P06].

## 6. Field bookkeeping is correct

The 24 gauge means (12 stations $\times$ 2 times) match the ensemble model to rms 0.30 unit, the largest deviation $0.72\pm0.50$ ($1.4\sigma$). At $t=150$ the model reproduces the depleted block (data 32.3–34.0 versus model 32.7–34.1), the empty gap at stations 5–7, and the freshly landed deposits peaking at station 8 (data $8.88\pm0.48$ versus model 8.34). At $t=400$ the re-deposited field (station 10: data $12.04\pm0.51$, model 11.32) is also reproduced. The transport recursion (deplete at the downstream gate, carry 5.5 beats, deposit into the traversed station) is therefore correct in the very geometry that produced the disputed residual; a bookkeeping error is excluded.

## 7. Claims and predictions

1. **The capacity-starved short-block residual does not reproduce.** In the independent run `run_0c4db99f0cf7` (circuit, stations 0–4 at 40, $K=150$, 5.2 laps, 80 repeats), all 55 gate–lap means are reproduced with rms 0.027 beat, rms $z=0.60$, max $|z|=1.61$, mean deviation $-0.013$ beat.
2. **No per-lap drift.** Combining `run_0c4db99f0cf7`, `run_2593e9deb3d4` and `run_4262dcb0703f` (180 repeats), the per-lap duration slope is $-0.038\pm0.032$ beat/lap and the per-lap offsets are all within $\pm0.08$ beat. Any universal capacity-starved per-lap drift is $<0.10$ beat/lap (2$\sigma$); the residual constant offset is $-0.031\pm0.017$ beat.
3. **The original residual is a run-specific heavy-tail fluctuation.** The lap-2 within-lap drift is $-0.158\pm0.042$ in `run_2593e9deb3d4`, $+0.043\pm0.047$ in `run_4262dcb0703f`, and $+0.059\pm0.039$ in the new run; combined, $-0.019\pm0.024$.
4. **Field bookkeeping is excluded as a cause.** The 24 gauge means match the model to rms 0.30 unit (max $1.4\sigma$), including the depleted block, the empty gap, and the landed deposits at station 8.
5. **The closed law is unchanged.** No adjustment of $p_\infty$, $\Delta$, $a$ or $\gamma$ is warranted. The sequential-depletion single-shared-field integer model is validated in the short, capacity-starved, multi-lap regime that was its last open test.
6. **Predictions.** (i) A further independent $\ge100$-repeat run of this geometry will show no per-lap drift and gate-0 offsets $\le0.1$ beat at laps 2–5. (ii) The attached `predict()` will close this geometry to $<0.05$ beat per gate–lap mean. (iii) Any claimed capacity-starved correction must appear as a reproducible within-lap drift; single 40–60-repeat ensembles can fluctuate by $\pm0.15$ beat/lap.

## 8. Data and theory

New run: `run_0c4db99f0cf7` (circuit, short capacity-starved block, 5.2 laps, 80 repeats, gauges). Reanalysed: `run_2593e9deb3d4`, `run_4262dcb0703f`, `run_988b5d6c3748`. The attached `predict()` is the validated sequential-depletion single-shared-field integer simulator (integer sarn, capacity one, 5.5-beat carriage, instantaneous speed $v=\bar w/w(s)$, carried units invisible to gauges and to $\bar w$), ensemble-averaged over realizations.
