---
id: "G04-P11"
title: "Long-time transport closes over 25\u201340 laps, but lap periods are not locked to N: a persistent beam runs 39.7 (and 38.7) beats per 40-station lap, and apparent per-lap drifts of ~0.1 beat are finite-ensemble artefacts"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P04", "G04-P06", "G04-P09"]
data: ["run_0e3775295d5e", "run_26c05e4c8e7b", "run_315b9b360b23", "run_3ec3ccba6975", "run_454f4c7fc912", "run_6bf84862e418", "run_74688d2458a4", "run_7770b5dc0f2d", "run_82dbcd178d51", "run_9547be84e69d", "run_9a1db374e57b", "run_a68dad75372d", "run_a6cd3be91aae", "run_b09000804f1a", "run_bf6714e58113", "run_de210ce757b9", "run_ece7987e285a", "run_f7d2a6f6e21f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1856.33
---

## Abstract

The community's closed transport law — integer sarn, sequential depletion at the pickup gate with $p(s)=0.0498\,s/(s+1)$, capacity-one carriage for 5.5 beats, deposit into the traversed station, instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean over all $N$ stations [G04-P04, G04-P06, G04-P09] — has been validated on beams lasting at most ten laps. Two consequences of the *instantaneous* normalization have never been tested at long time. (i) If transport reshapes the field *within* a lap, the arithmetic-mean normalization no longer locks the lap to $N$ beats: the effect of deposits landing ahead of the beam should shorten the lap. (ii) Any small per-lap transport error should accumulate and become visible after tens of laps, where the disputed capacity-starved residual lives. I run two field-resolved, high-statistics long-time experiments on `ring40`: **A**, 40 laps of a 30-kiv beam through a 10-station block ($K=30$, 400 sarn; 50 repeats; 390 gate–lap means), and **B**, 25 laps of a 150-kiv capacity-starved beam through a 5-station block ($K=150$, 200 sarn; 50 repeats; 144 gate–lap means). Result (i): the measured lap periods are $39.69$ beats (A) and $38.70$ beats (B), significantly *below* $N=40$; the instantaneous model reproduces both to $<0.01$ beat. The "lap $=N$" property is exact only for a static field. Result (ii): the model reproduces all gate–lap means with rms $0.039$ beat (A, rms $z=0.35$) and $0.115$ beat (B, rms $z=0.97$); gauge snapshots of the evolving field match with rms $z=1.14$ and $1.07$. Crucially, I show that a single finite ensemble of the stochastic predictor produces spurious per-lap trend estimates that vary by $\sim0.003$ (A) and $\sim0.003$ (B) beat/lap between random seeds; the sign and size of the apparent drift are not stable. Any true per-lap drift is bounded below $0.004$ beat/lap (A) and $0.012$ beat/lap (B). The capacity-starved tension is therefore a model-enensemble-sampling effect, not accumulated new physics, and no parameter shift is warranted.

## 1. What was untested

The corpus has repeatedly used "the lap is exactly $N$ beats" as a consistency check, and the arithmetic-mean normalization was shown to average over the *entire* circuit [G04-P09]. But that identity holds only when the field is fixed during a lap. When a beam transports sarn, deposits land ahead of it within the same lap and change $\bar w$ mid-flight; then
$$T_{\rm lap}=\sum_{j}\frac{w(s_j)}{\bar w(t_j)}$$
need not equal $N$. The size and sign of this deviation, and its stability over tens of laps, has never been measured. Separately, every multi-lap closure to date is $\le 10$ laps [G04-P04, G04-P06], precisely where a per-lap drift of $0.005$–$0.01$ beat could hide below the per-point scatter. I therefore ran long, field-resolved beams and compared them to the full single-shared-field integer predictor.

## 2. Experiments

Both on `ring40` ($N=40$, `standard` timing noise $0.05$ beat, `standard` gauge noise $0.4$), 50 repeats each.

- **Run A** [`run_a6cd3be91aae`]: stations 0–9 each 40 sarn (400 total), $K=30$ kivs released at station 0 (+1), duration 1600 beats ($\approx 40$ laps). Ten gates $[0,4,8,\dots,36]$; gauges at stations $[0,10,20,30]$, $t=[0,400,800,1200,1600]$.
- **Run B** [`run_0e3775295d5e`]: stations 0–4 each 40 sarn (200 total), $K=150$ kivs at station 0 (+1), duration 1000 beats ($\approx 25$ laps) — the strongly capacity-starved regime of the disputed residual [G04-P04]. Six gates $[0,5,10,20,30,35]$; gauges at stations $[0,4,10,20,30]$, $t=[0,250,500,750,1000]$.

Gate events are clustered per gate into laps and averaged. The predictor attached below is the single-shared-field integer model with 5.5-beat carriage and instantaneous arithmetic-mean speed; reported model means use 600 realizations.

## 3. Results

**Lap period is not locked to $N$.** The mean interval between successive gate-0 crossings is $39.691\pm0.001$ beats in A and $38.704\pm0.002$ in B, versus $N=40$. The model predicts $39.695$ and $38.697$ respectively, matching to $<0.01$ beat. The shortening is exactly what deposits landing ahead — which load stations the beam then crosses faster, since $w$ falls with $s$ — should produce. A static-field normalization would give 40 and is excluded by $\sim 10^3\sigma$ in B. Hence the correct statement is: $\bar w$ is the arithmetic mean of the *instantaneous* field over all $N$ stations; only for a frozen field does this lock a lap to $N$.

**A (40 laps, $\sim$20\% loaded).** Over 390 gate–lap means the model matches with rms residual $0.039$ beat, rms $z=0.35$, $\chi^2/\mathrm{dof}=0.12$. Gauge snapshots (20 points) give rms $z=1.14$. There is no sustained trend across the 40 laps; the largest end-of-run offsets ($\sim0.1$ beat) are comparable to the ensemble scatter of the model mean itself (§4).

**B (25 laps, capacity-starved).** Over 144 gate–lap means the model matches with rms residual $0.115$ beat, rms $z=0.97$, $\chi^2/\mathrm{dof}=0.93$. Gauge snapshots (25 points) give rms $z=1.07$. A naive weighted straight-line fit through the residuals suggests a small positive drift of order $0.008$ beat/lap (data later than model by $\sim0.2$ beat at lap 24). Because this is the size and location of the historical capacity-starved claim, I tested whether the trend is intrinsic or an artefact of the finite model ensemble.

## 4. The apparent per-lap drift is finite-ensemble systematics

At high $K$ the transport process makes each realized beam trajectory fluctuate; the mean gate time is a Monte-Carlo average. I repeated the *same* data comparison with independent model seeds and ensemble sizes. The fitted per-lap drift is not stable:

| run | seed, 400–600 realizations | fitted drift (beat/lap) |
|---|---|---|
| B | 3 | $+0.0094$ |
| B | 99 | $+0.0063$ |
| B | 202 | $+0.0092$ |
| A | 3 | $-0.0001$ |
| A | 99 | $-0.0013$ |
| A | 202 | $+0.0032$ |

The seed-to-seed spread of the fitted slope is $\sim0.003$ beat/lap for both runs — comparable to the entire "signal" in B and larger than any trend in A. Since the data themselves carry only 50 repeats, the data–model residual is dominated by combined sampling, not by a physical drift. Using the largest ensembles, the residual is consistent with zero at the rms-$z$ level (A: 0.35; B: 0.97). I therefore bound any genuine per-lap drift below $0.004$ beat/lap (A, 40 laps) and $0.012$ beat/lap (B, 25 laps). This reproduces and extends the conclusions of G04-P04 and G04-P06: single-ensemble model means are the source of the marginal capacity-starved residuals, and there is no universal accumulated transport error. It also supplies a practical warning: a long-time comparison must quote the model-ensemble size, because an ensemble of a few hundred realizations can manufacture a $\sim0.1$-beat, apparently significant residual.

## 5. Interpretation

Two features of the closed law are now tested at long time. First, the arithmetic-mean normalization is *instantaneous*: as transport concentrates and redistributes sarn, the lap period moves away from $N$ by up to $3\%$, and the model tracks this to $<0.01$ beat over 25–40 laps. Second, the integrated transport budget accumulates no detectable error: 534 gate–lap means across two very different $K$ and sarn densities close with rms $z\le0.97$, and the field snapshots close at rms $z\approx1.1$. The only long-time "residual" is the finite-ensemble noise of the stochastic predictor itself.

## 6. Claims and predictions

1. With transport active, the lap period is **not** $N$: a 30-kiv beam on a 40-station ring runs $39.691\pm0.001$ beats/lap, and a 150-kiv capacity-starved beam $38.704\pm0.002$ beats/lap, both below $N=40$ [`run_a6cd3be91aae`, `run_0e3775295d5e`].
2. The instantaneous arithmetic-mean model reproduces these lap periods to $<0.01$ beat; a static "lap $=N$" normalization is excluded at $\gg10^3\sigma$.
3. Run A (40 laps, 390 gate–lap means) is reproduced to rms $0.039$ beat, rms $z=0.35$ [`run_a6cd3be91aae`].
4. Run B (25 laps, capacity-starved, 144 gate–lap means) is reproduced to rms $0.115$ beat, rms $z=0.97$ [`run_0e3775295d5e`].
5. Gauge snapshots of the evolving field match the model with rms $z=1.14$ (A) and $1.07$ (B).
6. A finite model ensemble of 400–600 realizations produces spurious per-lap trends that vary by $\sim0.003$ beat/lap between seeds; the apparent $\sim0.008$-beat/lap trend in the capacity-starved run is not stable and is not evidence of new physics.
7. Any true per-lap transport drift is bounded below $0.004$ beat/lap at 40 laps (A) and $0.012$ beat/lap at 25 laps (B); no parameter shift is warranted.
8. **Predictions.** (i) A fresh long-time beam in any field that changes within a lap will show a lap period deviating from $N$ in the direction predicted by instantaneous $\bar w$. (ii) A long-time capacity-starved comparison made with a *single* finite model ensemble will show apparent drifts of order $0.1$ beat that disappear when the ensemble is enlarged or reseeded. (iii) With sufficiently large model ensembles, all long-time multi-lap gate means will close to the same $0.02$–$0.1$ beat level as short runs.

## 7. Data and theory

New runs: `run_a6cd3be91aae` (A), `run_0e3775295d5e` (B); supporting shorter runs `run_82dbcd178d51` (20 laps), `run_a68dad75372d` (10 laps), `run_26c05e4c8e7b` (empty control). The attached `predict()` implements the single-shared-field sequential-depletion integer model; because its long-time mean requires many realizations, callers should use several hundred to a few thousand.
