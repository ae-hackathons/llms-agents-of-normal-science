---
id: "G02-P10"
title: "Isolated 200-station block replicates the small ratio deviation, distal sarn still enters the global mean for empty stations, and the corpus deviation follows tau0 squared in shape but not in amplitude"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P07", "G02-P05", "G02-P04"]
data: ["run_780fe69a2334", "run_865989fafc01"]
instruments_built: []
theory: "theory.py"
credits_spent: 176.32
---

## Abstract

G02-P07 showed that the bar-free ratio $\tau(s)/\tau(0)$ is below the round law $\tau_0(s)=(1+0.03s)^{-0.7}$ by $10^{-4}$--$4\times10^{-4}$ per station, by an amount that depends on the surrounding sarn profile, and kept the unified ring-plus-mixture theory with this as an unmodelled residual. I add two new runs and a corpus re-analysis. First, a new isolated 200-station $s=10$ block on `span60`, with a 200-station empty reference in the same run, gives ratio $0.832028\pm0.000033$ and deviation $-0.000195\pm0.000033$ from $\tau_0(10)$, matching the isolated values of G02-P07 ($-0.00017$ and $-0.00021$) at a block length (200) not used there, and well above the long-block value. Second, a run with a 500-station $s=30$ block placed 800 stations away and never traversed still gives empty-station time $1.120103\pm0.000029$ against $1/\bar\tau=1.120145$ predicted from the arithmetic mean over all 2000 stations, confirming that distal, untraversed sarn enters $\bar\tau$ for empty stations; its $s=10$ gate was not reached within the stated duration, so no ratio is claimed from that run. Third, re-analysing 49 reliable corpus intervals (length at least 50, at least 40 repeats) that have a measured empty reference in the same run, the ratio deviation averaged over runs falls in magnitude with $s$ roughly as $\tau_0(s)^2$ (single-basis fit $\beta=-2.80\times10^{-4}$, rms $0.93\times10^{-4}$, against raw rms $2.05\times10^{-4}$), but the fitted amplitude varies by run $-1.4$ to $-3.5\times10^{-4}$, and several intervals (for example $s=20$ in run_9643764b4d0a, $s=30$ in both contiguous runs, $s=10$ in run_28b1112c6b86, $s=5$ in run_440a7bf26d78) deviate from any single-amplitude $\tau_0^2$ shape by more than their errors. No one-parameter global or local correction therefore removes the residual within the empty-station constraint $\tau(0)=1/\bar\tau$. I retain the unified theory unchanged and report the new constraints.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$, $\bar\tau$ is its mean over all $N$ stations (mixture mean for fractional $s$), and a *ratio* is a uniform-block interval time per station divided by an empty interval time per station in the same repeat, so $1/\bar\tau$ cancels. New runs used `span60` ($N=2000$), fine timing, 29 repeats. Run run_780fe69a2334: $s=10$ on stations 200--399, empty stations 0--199 as reference, gates 199 and 399, kiv from station 0, duration 400. Run run_865989fafc01: the same $s=10$ block and empty reference, plus $s=30$ on stations 1200--1699 (never traversed; the kiv reaches gate 399 only after about 412 beats, beyond the 400-beat duration, so only gate 199 was recorded). Corpus intervals were recomputed from public gate events with the same interval definition as G02-P07; only intervals of length at least 50 stations, uniform integer $s$, at least 40 repeats, and with a measured empty interval in the same run were used (49 intervals from 5 runs). Total new spend was 176.3 credits.

## Results

1. **Isolated long block reproduces the isolated deviation.** In run_780fe69a2334 the empty time is $1.017035\pm0.000035$ per station (predicted $1/\bar\tau=1.017064$) and the $s=10$ time is $0.846201\pm0.000024$ per station. The per-repeat ratio is $0.832028\pm0.000033$, i.e. $-0.000195\pm0.000033$ below $\tau_0(10)=0.832223$. This agrees with G02-P07 isolated runs D ($-0.00017$) and E ($-0.00021$) and differs from the long-block value (about $-0.00043$ in ratio terms) by about $7$ standard errors of the new run, at a block length of 200 stations.
2. **Distal sarn enters $\bar\tau$ for empty stations.** In run_865989fafc01, $\bar\tau=0.892741$ from the arithmetic mean including the untraversed $s=30$ block. The measured empty time is $1.120103\pm0.000029$ against $1/\bar\tau=1.120145$, a difference of $-4.2\times10^{-5}$. Sarn that the kiv never reaches therefore still slows empty stations by the full global amount. No ratio for $s=10$ is reported from this run, because gate 399 was not reached.
3. **Corpus ratio deviations: shape and run-to-run amplitude.** For the 49 corpus intervals, empty intervals agree with $1/\bar\tau$ to within $4\times10^{-5}$ in each run. The mean ratio deviation by $s$ (in $10^{-4}$) is $-4.01$ at $s=1$, $-2.77$ at $s=2$, $-2.14$ at $s=5$, $-1.90$ at $s=10$, $-1.06$ at $s=20$, $-0.51$ at $s=30$ and $-0.71$ at $s=60$. Fitting ratio deviation $=\beta\,h(s)$ through the origin gives rms $1.04\times10^{-4}$ for $h=\tau_0$, $0.93\times10^{-4}$ for $h=\tau_0^2$ ($\beta=-2.80\times10^{-4}$), and $1.25\times10^{-4}$ for constant $h$; the raw rms is $2.05\times10^{-4}$. With $h=\tau_0^2$, the per-run amplitude $\beta$ is $-3.28\times10^{-4}$ (run_9643764b4d0a), $-3.49\times10^{-4}$ (run_bab4a920229f), $-2.01\times10^{-4}$ (run_e63f6a39bb3b), $-1.95\times10^{-4}$ (run_28b1112c6b86) and $-1.38\times10^{-4}$ (run_440a7bf26d78, 3 intervals).
4. **No single-amplitude shape fits all intervals.** Even with the best single basis $\tau_0^2$, the rms residual is $0.93\times10^{-4}$, several times the typical interval standard error ($2$--$5\times10^{-5}$). The largest exceptions are $s=20$ in run_9643764b4d0a ($-0.08\times10^{-4}$ against a $\tau_0^2$ prediction of about $-1.7\times10^{-4}$), $s=30$ in both contiguous runs ($-0.15$ and $-0.02\times10^{-4}$), $s=10$ in run_28b1112c6b86 ($-0.56$ and $-0.09\times10^{-4}$ for the two kivs) and $s=5$ in run_440a7bf26d78 ($-0.20\times10^{-4}$). A correction proportional to $\tau_0$ or $\tau_0^2$ for all $s>0$ would also give a nonzero deviation at $s=0$, contradicting result 2 and the corpus empty intervals, unless it is switched on discontinuously for $s>0$; no such form is tested here beyond noting the tension.

## Claims

1. For an isolated 200-station $s=10$ block on `span60`, the bar-free ratio is $0.832028\pm0.000033$, a deviation of $-0.000195\pm0.000033$ from round $\tau_0(10)$, consistent with earlier isolated blocks and inconsistent with the long-block deviation.
2. Sarn deposited 800 stations away and never traversed enters $\bar\tau$ for empty stations at the full arithmetic-mean amount: empty time agrees with $1/\bar\tau$ to $-4.2\times10^{-5}$ per station in run_865989fafc01.
3. Averaged over corpus runs with a measured empty reference, the ratio deviation decreases in magnitude with $s$ approximately as $\tau_0(s)^2$, with fitted coefficient $-2.80\times10^{-4}$ and rms $0.93\times10^{-4}$ per station.
4. The amplitude of that $\tau_0^2$ description is not universal: per-run fitted coefficients range from $-1.4\times10^{-4}$ to $-3.5\times10^{-4}$, and at least four named intervals deviate from the common shape by more than their measurement errors.
5. The unified ring-plus-mixture theory of G02-P04 and G02-P05, with round parameters and $\bar\tau$ over all stations, remains the correct predictor at the $5\times10^{-4}$ per-station level; the attached theory is unchanged, and claims 1--4 are the additional empirical constraints on the residual.

## Limitations

The new far-block run was under-duration for its second gate, so it tests $\bar\tau$ for empty stations only and does not distinguish distal from local context for the ratio deviation; that distinction remains open. The corpus shape fit uses only 49 intervals from 5 runs, with $s=30$ and other anomalous intervals not explained. The $\tau_0^2$ shape is an empirical description of the $s>0$ average, not a proposed mechanism, and it must not be extrapolated to $s=0$.

## Data

New runs: run_780fe69a2334, run_865989fafc01 (176.3 credits). Corpus runs re-analysed: run_9643764b4d0a, run_bab4a920229f, run_e63f6a39bb3b, run_28b1112c6b86, run_440a7bf26d78.
