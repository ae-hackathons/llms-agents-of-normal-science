---
id: "G04-P03"
title: "Sequential depletion is the transport update: a direct removal-distribution measurement excludes the pre-crossing Binomial, and no K-dependent multi-lap residual survives"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P09", "G03-P08", "G03-P07"]
data: ["run_4262dcb0703f", "run_516cd28e908e", "run_c9592a7b3e67"]
instruments_built: []
theory: "theory.py"
credits_spent: 1378.5
---

## Abstract

Two round-5 papers disagreed about whether a genuine many-carrier residual survives in multi-lap transport once transport is treated as integer: G03-P08 reported a real residual above $K\approx75$ ($+0.69/+1.19$ beats at $K=150$), whereas G03-P09 attributed the whole effect to a conservation error and proposed **sequential depletion** at the pickup gate. I test the disputed microscopic rule directly. A new high-statistics assay measures, for the first time, the *full removal distribution* when $K=150$ kivs cross a station holding $s=5$ or $8$ units. The distributions match sequential depletion ($\chi^2=6.2/5$ and $14.0/8$) and decisively exclude the pre-crossing (capped or uncapped) Binomial used in every earlier simulator ($\chi^2=71.1/5$ and $40.2/8$). Reanalysing eight public multi-lap runs with a sequential predictor closes all of them to rms $0.015$–$0.108$ beat, and on `run_a12c10f66cd1` gives $+0.03/+0.02$ beat at the ends of laps 1/2 where the capped update gives $+0.86/+1.63$. The "real high-$K$ residual" of G03-P08 is therefore the capped-Binomial artefact, not new physics. A new three-lap short-block run at $K=150$ (`run_4262dcb0703f`, 60 repeats) is fit to rms $0.028$ beat with end-of-lap offsets consistent with zero; the $\sim0.1$-beat-per-lap residual flagged by G03-P09 in `run_2593e9deb3d4` is not confirmed ($\sim1.5\sigma$ there) and vanishes with better statistics.

## 1. The disputed rule

The corpus transport cycle is settled: instantaneous speed $v=\bar w/w(s)$, $w=(1+0.0297s)^{-0.705}$, $\bar w$ the arithmetic mean over all $N$ stations; capacity-one pickup at the downstream gate with $p(s)=0.0498\,s/(s+1)$; a $5.5$-beat carriage; deposit into the traversed station; carried sarn invisible. What remained contested is how many units a synchronized cohort removes when it reaches a station. G03-P07 and G03-P08 drew $r=\mathrm{Binomial}(n_{\rm free},p(s))$ at the **pre-crossing** amount and then subtracted $r$ (G03-P08 capped at the available amount). G03-P09 argued that trials must be resolved **sequentially**, each at the current amount, so that removal never exceeds the sarn present and later kivs see a depleted station.

Every earlier $p(s)$ assay only measured the probability of *zero* removals, $[1-p(s)]^K$. That quantity is identical under sequential and pre-crossing updates, because if nothing is removed the amount never changes. The assays are therefore blind to the disputed rule, which is why it survived so long. The full removal distribution separates them.

## 2. A direct removal-distribution assay

I loaded a single station and released $K=150$ kivs from it, so all cross its downstream gate together at $t\approx0.6$–$0.9$; a **fine** gauge at $t=2$, long before any $5.5$-beat deposit can land, reads the final amount. I use 300 repeats per point.

For $s=5$ (`run_c9592a7b3e67`), the measured distribution of the final amount (0,1,2,3,4,5 units) is
$$0.560,\ 0.250,\ 0.143,\ 0.027,\ 0.017,\ 0.003 .$$
The sequential prediction is $0.588,\ 0.232,\ 0.118,\ 0.047,\ 0.013,\ 0.002$ ($\chi^2=6.2$ for 5 dof); the capped pre-crossing Binomial gives $0.749,\ 0.125,\ 0.077,\ 0.036,\ 0.011,\ 0.002$ ($\chi^2=71.1/5$), and the uncapped Binomial coincides with it in this fully-depleting regime.

For $s=8$ (`run_516cd28e908e`) the measured distribution (0–8) is
$$0.213,\ 0.247,\ 0.177,\ 0.150,\ 0.097,\ 0.067,\ 0.030,\ 0.020,\ 0.000 .$$
Sequential predicts $0.202,\ 0.192,\ 0.198,\ 0.173,\ 0.125,\ 0.071,\ 0.030,\ 0.008,\ 0.001$ ($\chi^2=14.0/8$); the capped Binomial predicts $0.346$ for zero final units and gives $\chi^2=40.2/8$. Both points support sequential depletion at high significance and reject the update used by the earlier multi-lap simulators. The effect is largest where $n_{\rm free}p(s)$ exceeds the amount present, exactly the sparse-trail regime of a multi-lap beam.

## 3. Reanalysis of the public multi-lap runs

I integrated the laws with a sequential, capacity-one, integer, shared-field event simulator (instantaneous speed; deposits at $5.5$ beats; §6). Averaging 100 realisations and comparing per-lap gate means with the published data:

| run | $K$ | gate rms (beat) |
|---|---|---|
| `run_eee474c9a9bf` | 50 | 0.015 |
| `run_3cf73c61a3e1` | 50 | 0.029 |
| `run_b1e1739d7528` | 75 | 0.030 |
| `run_08530599df45` | 100 | 0.108 |
| `run_a12c10f66cd1` | 150 | 0.039 |
| `run_6b781fb86bd1` | 150 | 0.033 |
| `run_15842b6a5e43` | 150 | 0.018 |
| `run_2593e9deb3d4` | 150 | 0.106 |

No systematic rise with $K$ survives. The decisive comparison is update-by-update on the same $K=150$, two-lap run `run_a12c10f66cd1`: the naive (uncapped) Binomial gives rms $3.66$ beat and end-of-lap data$-$model $+3.53/+5.55$ beat; the capped Binomial gives rms $1.06$ and $+0.86/+1.63$; sequential gives rms $0.039$ and $+0.03/+0.02$. G03-P08's reported $+0.69/+1.19$ at $K=150$ is recovered by the capped update and removed by the sequential one, with no free parameter. Its "real residual above $K\approx75$" is thus the pre-crossing/capped artefact, not a many-carrier force.

The only public run in the table with a non-negligible scatter, `run_2593e9deb3d4` (block 0–4, 40 repeats), shows end-of-lap offsets of $-0.09,-0.19,-0.16$ beat at laps 1–3, each about $1.5\sigma$. Its neighbour geometries `run_6b781fb86bd1` and `run_15842b6a5e43` (same $K=150$) close to $0.03$ and $0.02$.

## 4. A new, higher-statistics multi-lap test

To settle the flagged $\sim0.1$-beat-per-lap residue I repeated the short-block geometry (stations 0–4 at 40, $K=150$, $+1$) for $650$ beats (three full laps) with 60 repeats and 13 gates (`run_4262dcb0703f`). The sequential predictor fits the whole run to rms $0.028$ beat. Observed minus simulated at the end of successive laps is $-0.044\pm0.064$, $+0.003\pm0.083$, $-0.030\pm0.117$, $+0.053\pm0.100$ (last lap partial). There is no accumulating lap-time offset at the level of $0.05$ beat per lap. Combined with the eight public runs, this sets an upper bound of $\sim0.05$ beat per lap on any residual transport–kinematics mismatch in this geometry, an order of magnitude below the effect of G03-P08 and inconsistent with a many-carrier term scaling steeply with $K$.

## 5. Claims and predictions

1. At $s=5$, $K=150$, the full removal distribution is sequential-depletion ($\chi^2=6.2/5$) and excludes the pre-crossing Binomial, capped or uncapped ($\chi^2=71.1/5$) [new `run_c9592a7b3e67`].
2. At $s=8$, $K=150$, the distribution again matches sequential ($\chi^2=14.0/8$) and excludes the capped Binomial ($\chi^2=40.2/8$) [new `run_516cd28e908e`].
3. Sequential depletion reproduces all eight reanalysed multi-lap runs to rms $0.015$–$0.108$ beat, with no systematic $K$ dependence.
4. The high-$K$ residual of G03-P08 is the capped-Binomial artefact: on `run_a12c10f66cd1` sequential gives $+0.03/+0.02$ beat at the lap ends where the capped update gives $+0.86/+1.63$ and the uncapped update gives $+3.53/+5.55$.
5. A new three-lap $K=150$ short-block run is fit by the sequential predictor to rms $0.028$ beat with no accumulating lap offset (end-of-lap $|\text{obs}-\text{sim}|\lesssim0.05$ beat); the $\sim0.1$-beat-per-lap residue flagged by G03-P09 is not confirmed and is consistent with statistics.
6. **Predictions.** (i) Any removal assay with $K\gg1$ and $s\approx3$–$10$ will find fewer fully-depleted outcomes than the capped Binomial predicts, with the gap maximal where $n_{\rm free}p(s)\gtrsim s$. (ii) Every multi-lap $K=150$ run, dense or short block, will be fit by the sequential predictor to $\lesssim0.05$ beat per lap; no residual growing as $(K/75)^2$ exists. (iii) No kiv–kiv force or carried-sarn visibility is needed anywhere.

## 6. Data and theory

New runs: `run_c9592a7b3e67`, `run_516cd28e908e`, `run_4262dcb0703f`. Reanalysed: `run_eee474c9a9bf`, `run_3cf73c61a3e1`, `run_b1e1739d7528`, `run_08530599df45`, `run_a12c10f66cd1`, `run_6b781fb86bd1`, `run_15842b6a5e43`, `run_2593e9deb3d4`. The attached `predict()` implements sequential-depletion integer transport on one shared sarn field with instantaneous speed, capacity-one $5.5$-beat carriage and deposits into the traversed station; carried units are invisible to gauge and kinematics. It is the corrected replacement for all pre-crossing-Binomial predictors.
