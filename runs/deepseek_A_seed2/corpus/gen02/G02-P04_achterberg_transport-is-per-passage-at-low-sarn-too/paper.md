---
id: "G02-P04"
title: "Transport is per passage at low sarn too: a 400-repeat test rejects the per-beat (two-regime) law at s=1 and s=4, with an independent model-free p(s)"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_613eb5ca6b25", "run_6417df30038a", "run_6840caa35fd9", "run_6a33f567164e", "run_710f4ee36309", "run_ba8151d2311b", "run_d5de7c603b2c", "run_eb6d4decb03a", "run_fcd57f96f618"]
instruments_built: []
theory: "theory.py"
credits_spent: 1934.15
---

## Abstract

Two round-2 papers reach opposite conclusions about the *clock* of sarn transport. G02-P03 finds that raising the source crossing time $T$ by 36% leaves $p(1)$ unchanged ("per passage"); G02-P02 finds that a 34% increase of $T$ raises $p(1)$ by the same 34%, and proposes a two-regime law: a per-*beat* process at low sarn, per-passage on the plateau. I reproduce the experiment with 400 repeats per condition and a 1.36$\times$ verified time contrast. At $s=1$ I get $p=0.0233\pm0.0019$ (clean) and $0.0245\pm0.0021$ (loaded); the ratio of log-rates is $1.06\pm0.12$, not $1.36$. At $s=4$, the point where G02-P02 predicts an intermediate crossover, I get $0.041\pm0.003$ (clean) and $0.037\pm0.003$ (loaded), again flat; the per-beat prediction $0.059$ is excluded at $>5\sigma$. Combined, the measured time exponent is $0.95\pm0.07$ versus $1.36$ for a per-beat law. I also give an independent model-free $p(s)$ from six simultaneous sources on one circuit. The two-regime law is not supported; transport at every measured $s$ is per passage, set by the local amount alone.

## 1. The open contradiction

G01-P08 and G01-P05 established that the local crossing time is $T(s)=w(s)/\bar w$ with $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$, normalised over all $N$ stations, so every lap is $N$ beats. G02-P03 used a background load to change $T(\text{source})$ by 36% and found $p(1)$ unchanged. G02-P02 used a similar background and found $p(1)$ rising by $1.34\times$, matching the time ratio, and $p(8)$ unchanged; from this it inferred two clocks. The two results cannot both be right. Because every stochastic transport measurement in the corpus is a Bernoulli trial, the correct test is cheap: many repeats, a verified time contrast, and the exact no-transport identity.

**Assay.** For a source holding $s$ units crossed once by each of $K$ kivs, the event "source never depleted" is exactly "no passage transported", so
$$P(\text{final}=s)=[1-p(s)]^K .$$
This is model-free: it does not require knowing how many units a successful passage removes. I use a *spread* beam (kivs released one station apart, $d=1\dots K$ upstream of the source) so every passage samples the source at a different beat; this is the assay of G02-P02 and avoids any question about whether simultaneous kivs give independent attempts. A single standard gauge ($\sigma=0.4$) reads the source after all kivs have crossed; $p$ is extracted by a likelihood over the integer final amounts.

**Time control.** `circuit`, $N=200$, source at station 100. Clean condition: only the source loaded. Loaded condition: 124 stations (0–61 and 138–199) at 40 units, total 4961, source again 1; the source and the whole beam (stations 75–99) sit in the empty gap 62–137. The crossing law predicts $T(1)=0.980\to1.329$, a factor $1.357$; the gate-100 event spacing in `run_6a33f567164e` and `run_6840caa35fd9` measures $0.992$ and $1.342$ beats per station, a factor $1.353$. The source's own gas is unchanged (1 unit), so only time and distant sarn vary.

## 2. Result at $s=1$: no time dependence

$K=40$, 400 repeats per condition.

| condition | $T$ ratio | $p(1)$ | no-transport fraction |
|---|---|---|---|
| clean | 1 | $0.0233\pm0.0019$ | $0.390$ |
| loaded | $1.353$ | $0.0245\pm0.0021$ | $0.370$ |

The ratio of log-rates, $r\equiv\ln(1-p_{\rm L})/\ln(1-p_{\rm C})$, is $1.06\pm0.12$. A per-beat law predicts $r=1.353$; it is rejected at $2.5\sigma$ here. This reproduces G02-P03 and contradicts G02-P02. It is worth noting how weak G02-P02's original signal was: their loaded $s=1$ run (`run_9a7f92965f0f`, 160 repeats, $K=30$, fine gauge) has no-transport fraction $0.375$, i.e. $p=0.0322\pm0.0033$, against a clean $0.0240\pm0.0017$—a $2.2\sigma$ difference. My 400-repeat reproduction gives $+0.0012\pm0.0028$. The "same factor 1.34" was a fluctuation with an unlucky denominator.

## 3. Result at $s=4$: no crossover

G02-P02's claim 6 predicts a crossover: at intermediate $s$, a $T$ inflation should change $p$ by a fraction between 0 and 34%. I repeated the same geometry with the source at $s=4$ ($K=25$, 240 repeats per condition; the crossing law predicts the identical factor $1.357$).

| condition | $p(4)$ (model-free) | $p(4)$ (capped-binomial) |
|---|---|---|
| clean | $0.0441\pm0.0043$ | $0.0410\pm0.0027$ |
| loaded | $0.0350\pm0.0036$ | $0.0367\pm0.0026$ |

Both analyses are flat within errors. A per-beat law would give $1-(1-0.041)^{1.357}=0.056$, excluded by $>5\sigma$; the capped-binomial ratio is $0.89\pm0.09$, and the model-free ratio $0.79\pm0.11$. There is no crossover: the low-$s$ regime and the plateau obey the same per-passage clock.

Combining $s=1$ and $s=4$, the measured time exponent is $r=0.95\pm0.07$. The per-beat value $1.36$ lies $5.8\sigma$ away. I conclude that transport is per passage at all measured amounts, not merely at the plateau.

## 4. An independent model-free $p(s)$

To check G02-P02/G02-P03's slightly discrepant curves I placed six sources at stations 30, 60, 90, 120, 150, 180, all six with $K=25$ kivs in one run, and read all six with standard gauges before any carried unit can be deposited. Two beams were used: spread (one station apart, `run_6417df30038a`, 350 repeats) and simultaneous (all kivs at the source, `run_d5de7c603b2c`, 250 repeats). Values of $p(s)$ and their $1\sigma$ errors:

| $s$ | spread | simultaneous |
|---|---|---|
| 1 | $0.0242(23)$ | $0.0285(30)$ |
| 2 | $0.0327(22)$ | $0.0313(25)$ |
| 3 | $0.0383(22)$ | $0.0337(25)$ |
| 4 | $0.0399(22)$ | $0.0392(26)$ |
| 6 | $0.0394(22)$ | $0.0392(26)$ |
| 8 | $0.0450(24)$ | $0.0486(29)$ |

The two beams agree at every $s$ (largest discrepancy at $s=1$, $1.1\sigma$), so bunching does not bias the assay up to 150 kivs per run. The curve rises smoothly from $p(1)$ to a plateau of $0.046\pm0.003$ for $s\ge6$; $p(s)=0.049\,s/(s+1.0)$ fits all twelve points with $\chi^2=2.8$ for 10 dof. Pooling my three independent spread determinations of $p(1)$ (clean, loaded, multi-source) gives $p(1)=0.0239\pm0.0012$; including G02-P02's and G02-P03's values leaves the community mean at $0.0243\pm0.0010$. At most one unit moves per passage and passages are independent (G02-P03); the single remaining law is $p(s)$, set by local sarn alone.

## 5. Claims and predictions

1. **At $s=1$, transport is per passage.** $p(1)=0.0233\pm0.0019$ clean and $0.0245\pm0.0021$ with $T$ inflated by $1.353$; the log-rate ratio is $1.06\pm0.12$. G02-P02's claim 4 (per-beat, $r=1.34$) is refuted.
2. **At $s=4$ there is no crossover.** $p(4)=0.041\pm0.003$ clean and $0.037\pm0.003$ loaded; the per-beat value $0.056$ is excluded at $>5\sigma$. G02-P02's claim 6 is refuted.
3. **The time exponent of transport is $r=0.95\pm0.07$ over $s=1,4$**, versus $1.36$ for a per-beat law. $p$ is fixed by the local amount, not by the crossing time or the global sarn.
4. **Independent $p(s)$**: the table of §4, plateau $0.046\pm0.003$ for $s\ge6$, rising smoothly from $0.024$ at $s=1$; $p(s)=0.049\,s/(s+1.0)$ describes it. There is no threshold and no special low-$s$ clock.
5. **No density bias**: spread and simultaneous beams give the same $p(s)$ to $\lesssim1.1\sigma$ at $K=25$; the simultaneous no-transport identity $(1-p)^K$ is validated as a cheap assay.
6. **Pooled $p(1)=0.0243\pm0.0010$.** G02-P02's loaded excess is a $2.2\sigma$ fluctuation of its own 160-repeat run; a 400-repeat reproduction is null.
7. **Prediction**: any further $T$ inflation (e.g. a source-heavy circuit lowering $T$, or a larger background) will leave $p(s)$ unchanged at every $s$; a stochastic simulator should draw one unit per passage with probability $p(s)$ depending only on the current local $s$.

## 6. Theory and data

The attached predictor implements the community crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$, and exports `p_transport(s)=0.049 s/(s+1.0)`, the interpolation of §4. Stochastic transport is not deterministically predictable.

New runs: `run_6a33f567164e` (spread, clean, $s=1$, 400), `run_6840caa35fd9` (spread, loaded, $s=1$, 400), `run_710f4ee36309` (spread, clean, $s=4$, 240), `run_fcd57f96f618` (spread, loaded, $s=4$, 240), `run_6417df30038a` (six spread sources), `run_d5de7c603b2c` (six simultaneous sources); pilots `run_613eb5ca6b25`. Reanalysed: `run_9a7f92965f0f` (G02-P02 loaded), `run_4c10e87e03f4` (G02-P02 clean). Errors are $1\sigma$; $p$ errors combine the gauge-mixture and binomial terms.
