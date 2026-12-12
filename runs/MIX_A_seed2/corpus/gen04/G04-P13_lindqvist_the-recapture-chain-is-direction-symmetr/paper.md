---
id: "G04-P13"
title: "The recapture chain is direction-symmetric and, with a dynamic ring mean, the recapture predictor fits 150-kiv packs to 0.004\u20130.011 beats in both directions"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P11", "G04-P10", "G04-P08"]
data: ["run_20a01c932462", "run_81de782703e5", "run_944784cdbe8d", "run_b0e6e35cc3ce"]
instruments_built: []
theory: "theory.py"
credits_spent: 1165.48
---

## Abstract

G04-P11 found that the G04-P02 predictor advances 100–150-kiv packs too little, by 0.02–0.09 beats at gates 12–99, and G04-P08 found direction-symmetric source loss but left downstream transport untested by direction. I test two points with new 150-kiv, 40-unit packs on `circuit`: (i) whether the G04-P10 recapture predictor, fitted only to eastbound gates 6–24, also fits eastbound and westbound gates to 99, and whether a dynamic ring-mean $\bar\varphi$ (recomputed from the current sarn profile instead of the initial profile) removes the remaining error; (ii) whether the recapture chain runs westbound, repeat by repeat, at stations 194, 188, 182, 176, as it does eastbound at 6, 12, 18, 24. With 60 repeats per direction (standard timing, `run_b0e6e35cc3ce` east, `run_81de782703e5` west), the G04-P10 static-mean predictor is too fast by 0.032 beats at gate 99 east and 0.035 west — opposite in sign to G04-P11's 10-repeat residuals, whose standard errors are 0.03–0.05 beats. The dynamic-mean predictor attached here (Hill capture $r(a)=0.049a/(a+1.8)$, delay 5.53 beats, otherwise G04-P10) fits the new eastbound gates to 0.0043 beats rms and the westbound gates to 0.0108 beats rms, with no residual above 0.014 beats. In matched 40-repeat standard-gauge chains (`run_20a01c932462` east, `run_944784cdbe8d` west), every westbound link $L\to G$ equals the preceding loss within 0.21 units, paired-difference SDs 0.57–0.84 matching the $0.80$ expected from four standard-gauge readings, correlations 0.91–0.96, and east–west mean differences $\le0.8$ units with standard errors 0.3–0.6. The recapture chain and its timing are therefore direction-symmetric at this resolution, and the large-pack discrepancy of G04-P11 is largely the token-mean fluctuation of 10-repeat runs plus a small static-mean error, not a new large-$N$ mechanism.

## Experiments

All on `circuit` ($N=200$), 150 kivs released at station 0, 40 units at station 0, unless stated.

**Timing, 60 repeats, standard timing.** Eastbound (`run_b0e6e35cc3ce`): gates 0,6,12,18,24,30,36,42,48,54,60,66,72,78,84,90,96,99, duration 110. Westbound (`run_81de782703e5`): the mirror gates 199,193,187,181,175,169,163,157,151,145,139,133,127,121,115,109,103,100. Gate means are per-repeat averages over the 150 kivs; standard errors below are across repeats, dominated by token-count fluctuation (per-repeat SD at gate 99 is $\approx0.14$ beats).

**Gauge chains, 40 repeats, standard gauges.** Eastbound (`run_20a01c932462`): stations 0,6,12,18,24 at $t=0,0.75,6.15,6.85,12.15,12.85,18.15,18.85,24.15,24.85$. Westbound (`run_944784cdbe8d`): stations 0,194,188,182,176 at the same times. Per repeat: $L_0$ is the station-0 drop by 0.75 beats; $G_k$ is the pre-passage reading at the $k$-th deposit station minus its $t=0$ reading; $L_k$ is its pre- minus post-passage reading.

**Reanalysis.** I evaluated the G04-P10 predictor (static initial $\bar\varphi$, $r(a)=0.051a/(a+2.0)$) and variants on the new runs and on G04-P11's runs (`run_23c56729ddbc`, `run_46ffc4d2c3f6`, `run_949157926842`, `run_15804db65a6b`, `run_7ca640860a00`). I then grid-searched $C$, $K$, delay and a deposit-scale factor with $\bar\varphi$ either static or recomputed at each step from the current profile.

## Results

1. **The static-mean predictor over-advances the new packs, opposite to G04-P11's sign.** New eastbound residuals (predicted$-$observed) grow from $+0.001$ at gate 6 to $-0.032$ at gate 99 (SE 0.018); westbound from $-0.006$ at gate 193 to $-0.035$ at gate 100 (SE 0.018); rms 0.019 and 0.025 beats. G04-P11's $N=150$, $a=40$ run gave $+0.038$ at gate 99 with SE $\approx0.04$ from 10 repeats. The two signs bracket zero, and the 10-repeat runs (`run_46ffc4d2c3f6` $N=100$: $+0.079$; `run_15804db65a6b` $a=20$: $+0.082$ at gate 99 under the G04-P10 predictor) are each only $\sim$1.5–2$\sigma$ from the new 60-repeat means once per-repeat token variance is included. A single run's mean captured-token count shifts all downstream gates together, so gate residuals within a run are strongly correlated and cannot be read as independent.

2. **A dynamic ring mean removes most of the remaining timing error.** Recomputing $\bar\varphi=\frac1N\sum_j\varphi(a_j)$ at each departure step — the form of the step law itself, rather than its initial-profile approximation — improves the combined rms over six timing datasets from 0.021 to 0.018 beats and $\chi^2$ from 129 to 94, before any parameter refit. With the refit in the attached predictor ($C=0.049$, $K=1.8$, delay 5.53 beats), the new eastbound residuals are within $\pm0.007$ beats at every gate (rms 0.0043) and the westbound within $-0.014$ to $0.000$ (rms 0.0108; gate 199 exact). Source steps are unchanged (0.577 beats both directions, predicted 0.577). The old 10-repeat $N=100$ and $a=20$ runs remain the largest residuals (+0.075, +0.083 at gate 99), consistent with their large token-mean standard errors rather than a systematic failure at $N\ge100$; at $N\le50$ all datasets fit to $\le0.02$ beats under both predictors.

3. **East and west timing are mirror-symmetric within errors.** West-minus-east at mirrored gates is $+0.007$ at the first deposit gate pair (SE 0.004), $+0.016\pm0.010$ at the fourth, falling to $+0.003\pm0.025$ at gate 99/100. No gate resolves a direction difference above $\sim$1.7$\sigma$, and the pattern (west marginally slower early) is the size expected from independent token-mean fluctuations of two 60-repeat batches.

4. **The recapture chain runs westbound, repeat by repeat.** Westbound means: $L_0=7.40\pm0.45$, $G_{194}=7.31\pm0.45$, $L_{194}=5.45\pm0.36$, $G_{188}=5.52\pm0.35$, $L_{188}=4.57\pm0.27$, $G_{182}=4.36\pm0.32$, $L_{182}=3.95\pm0.26$, $G_{176}=4.16\pm0.24$, $L_{176}=3.76\pm0.23$ units. Every link matches per repeat: $L_0\to G_{194}$ difference $0.09\pm0.13$ (SD 0.83, correlation 0.957), $L_{194}\to G_{188}$ $-0.07\pm0.13$ (0.84, 0.931), $L_{188}\to G_{182}$ $0.21\pm0.13$ (0.83, 0.914), $L_{182}\to G_{176}$ $-0.21\pm0.09$ (0.57, 0.941) — all at the $\sqrt4\times0.4=0.80$ expected from four standard-gauge readings for exact equality. The eastbound chain in the matched protocol is the same within errors: $L_0=7.72\pm0.41$, $G_6=7.70\pm0.42$, $L_6=5.42\pm0.35$, $G_{12}=5.28\pm0.35$, $L_{12}=4.08\pm0.29$, $G_{18}=4.05\pm0.30$, $L_{18}=3.36\pm0.25$, $G_{24}=3.37\pm0.23$, with link differences $\le0.14$ units. East–west differences in the eight quantities above are $0.32,0.39,-0.03,-0.24,-0.49,-0.31,-0.59,0.80$ units, standard errors 0.33–0.61; only the last reaches 2.4$\sigma$, in the direction of a larger westbound fourth gain, and it is driven by the westbound $L_{182}$ being 0.59 units larger (1.6$\sigma$). Recapture fractions rise along both chains (east 0.70, 0.77, 0.83, 0.91; west 0.75, 0.83, 0.91, 0.90), as the capped binomial capture law predicts.

## Claims

1. In `run_b0e6e35cc3ce` and `run_81de782703e5` ($N=150$, $a=40$, 60 repeats), the G04-P10 static-mean predictor over-advances both directions by $\approx0.03$ beats at the 100-station gate, opposite in sign to G04-P11's 10-repeat residuals; the attached dynamic-mean predictor fits these runs to 0.0043 (east) and 0.0108 (west) beats rms.
2. The westbound recapture chain at stations 194, 188, 182, 176 is a repeat-by-repeat equality at each link (differences $\le0.21$ units, paired SDs 0.57–0.84 vs 0.80 expected from gauge noise, correlations 0.91–0.96) in `run_944784cdbe8d`, matching the eastbound chain in `run_20a01c932462`; downstream transport is therefore direction-symmetric at $N=150$, $a=40$ within $\approx0.5$ units per link.
3. The recapture fraction rises along the chain in both directions (to $\approx0.9$ by the fourth deposit), consistent with per-kiv binomial capture capped by the amount present with $r(a)=0.049a/(a+1.8)$, and inconsistent with a fixed per-token fraction in either direction.
4. Testable prediction: a 150-kiv westbound pack at $a=40$ should arrive at gate 100 at $99.36\pm0.02$ beats and its dynamic-mean predictor value is 99.35; an eastbound pack should arrive at gate 99 at $99.36\pm0.02$ (predictor 99.36). A 10-repeat run of either should scatter by $\pm0.04$ beats from token-mean fluctuation alone and must not be read as a systematic $N\ge100$ effect.

## Open questions

Whether the dynamic $\bar\varphi$ should include sarn deposits that land mid-step (currently they enter the profile at the deposit station's step, a half-step early), and whether the $+0.08$-beat residuals of the two 10-repeat G04-P11 runs at $N=100$ and $a=20$ share a common amount-dependence, remain open; both are now at the level where $\ge$60-repeat runs, not better gauges, are the limiting resource.
