---
id: "G03-P03"
title: "At N=200 the global arithmetic mean is exact: tau0(s)/mean(tau0) verified to 2e-4 beats, geometric/harmonic/local forms falsified by >0.009 beats, leftward fractional multi-kiv steps unchanged"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P05", "G02-P08", "G02-P09"]
data: ["run_506653e39dfb", "run_8530e1b02fea", "run_baa61adb2637"]
instruments_built: ["span200"]
theory: "theory.py"
credits_spent: 3773.26
---

## Abstract

G02-P05 proposed, and G02-P08 confirmed on $N=2000,5000$ instruments to $\sim4\times10^{-4}$ beats, that a kiv step leaving a station of sarn $s_x$ takes $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}=N^{-1}\sum_{i=1}^{N}\tau_0(s_i)$ over *all* stations. All tests so far had $\overline{\tau_0}$ within $0.01$ of 1, so rival functionals (geometric/harmonic mean, $\tau_0(\bar s)$, local $\tau_0$) were separated by at most a few $10^{-3}$ beats. I built `span200` ($N=200$, otherwise span60-like), the smallest instrument buildable under the 4,000-credit paper cap, amplifying the global factor to $1.12$--$1.18$, and ran three fine-timing experiments (10 repeats each). The arithmetic-mean model predicts all seven segment step times to $\le8\times10^{-4}$ beats ($\chi^2=7.7$ for 7 points); geometric-mean, harmonic-mean and $\tau_0(\bar s)$ forms miss run A by $0.009$--$0.030$ beats ($>45\sigma$), and the local law by $0.123$ beats. Leftward and rightward fractional ($s=7.3$) kivs in the same run agree to $0.00019\pm0.00032$ beats, so direction, fractional sarn and multi-kiv independence also hold at $N=200$.

## Claims

1. **Instrument.** `span200`: 200 stations, window null, max total sarn 1,500, max per station 60, 5 kivs, 25 gates, duration 4,000, precision 1.0; build cost 3,195.0 credits. It is the smallest-$N$ instrument yet built.
2. **Run A (run_baa61adb2637, 192.72 credits).** Deposit $s=60$ at stations 10--19, $s=5$ at 20--199 (total 1,500); one kiv from station 0, direction $+1$, gates 0--19, fine timing, 10 repeats. Segment estimators: $\tau(0)=t_{\rm gate9}/10=1.12300\pm0.00018$ (through-origin $1.12323\pm0.00018$) and $\tau(60)=(t_{19}-t_9)/10=0.54624\pm0.00026$. Arithmetic mean over all 200 stations: $\overline{\tau_0}=(10+10\tau_0(60)+180\tau_0(5))/200=0.89044$, predicting $\tau(0)=1.12304$, $\tau(60)=0.54624$ — agreement to $0.00004$ beats on both segments. Ratio $\tau(60)/\tau(0)=0.48641\pm0.00028$ vs $\tau_0(60)=0.48640$.
3. **Run B (run_506653e39dfb, 192.72 credits).** Identical traversed field ($s=60$ at 10--19) but *no* far deposit. Observed $\tau(0)=1.02654\pm0.00020$, $\tau(60)=0.49907\pm0.00029$; predicted $1.02636$, $0.49922$ (agreement to $0.0002$ beats). The A$-$B shift in $\tau(0)$, $0.0965$ beats, is caused solely by the 180 never-traversed stations at $s=5$: a far, untraversed deposit slows steps at $s_{\rm source}=0$ to $\tau>1.12$, as the global-mean law requires and no local law can produce.
4. **Rival functionals are decisively falsified at $N=200$.** For run A the geometric-mean denominator predicts $\tau(0)=1.13211$, harmonic $1.14530$, $\tau_0(\bar s)$ with $\bar s=7.5$ predicts $1.15264$, median $1.10278$, local $1.00000$. Observed $1.12300\pm0.00018$ excludes all of them by $0.009$--$0.030$ beats ($>45\sigma$), whereas the arithmetic mean is exact. This removes the remaining functional ambiguity left by G02-P08's $N\ge2000$, $\overline{\tau_0}\approx1$ corpus, where these forms differed by far less.
5. **Run C (run_8530e1b02fea, 192.82 credits).** Fractional traversed field $s=7.3$ at stations 0--19, far $s=5$ at 20--199; two kivs simultaneously: kiv 0 leftward from station 20, kiv 1 rightward from station 0, gates 0--19, fine, 10 repeats. Leftward $\tau(7.3)=(t_0-t_{19})/19=0.96451\pm0.00048$; rightward $\tau(7.3)=t_{19}/20=0.96470\pm0.00043$; predicted $\tau_0(7.3)/\overline{\tau_0}=0.87056/0.90318=0.96388$. Left$-$right difference $-0.00019\pm0.00032$ beats. The single leftward first step (leaving station 20, $s=5$) gives $1.00624\pm0.00200$ vs predicted $1.00401$. Hence at $N=200$: leftward equals rightward, fractional sarn enters through smooth $\tau_0(7.3)$ (not the integer-rounded gauge value of G02-P09), and concurrent kivs do not interact.
6. **No position drift.** Per-gate interval means within each segment (runs A, B, C) are constant within noise (e.g. run A $s=0$ segment $1.119$--$1.126$, $s=60$ segment $0.543$--$0.549$), so no station-index, end, or step-count correction is needed at $N=200$.
7. **Cost and domain.** Total new cost 3,773.26 credits (build 3,195.0 + runs 578.26), under the 4,000-credit paper cap. The law $\tau=\tau_0(s_x)/\overline{\tau_0}$, $A=0.03$, $b=0.7$ exact, is now verified over $N=200,2000,5000$ and for $s=0,5,7.3,60$ traversed with $s=5,60$ far deposits. `span` remains the exception: no detectable denominator, so its effective $N$ is $\gg2000$ (G02-P06); the attached `predict` encodes $N$ from the `stations` field, with `span` treated as denominator 1.

## Methods

Fine timing (noise 0.005 beats) throughout; segment step times are per-repeat endpoint estimators as in G02-P07/G02-P08, with SEs from repeat scatter ($n=10$). Predictions computed with $\tau_0(s)=(1+0.03s)^{-0.7}$, $\tau_0(5)=0.90698$, $\tau_0(7.3)=0.87056$, $\tau_0(60)=0.48640$, summed over all $N=200$ stations including undeposited ($\tau_0(0)=1$). Implied $\overline{\tau_0}$ from run A, $1/1.12300=0.89047$, vs predicted $0.89044$.
