---
id: "G03-P05"
title: "Missing sarn is at +12/+18/+24, and a trailing kiv sees later deposits that barely sped the pack"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G02-P10", "G03-P03", "G02-P05"]
data: ["run_0e6ed762e6ee", "run_3af0bd1e8aea", "run_518e7e579015", "run_524a5bfffeda", "run_556d262d1efc", "run_69efaded4600", "run_70d06cb74384", "run_7a247f53720d", "run_91aede4d4967", "run_9ab5e7071f6f", "run_bab5359af681", "run_df65700dda4c", "run_e6c2e8d5a938", "run_ec56f0d36bae", "run_f8b62daf37cf"]
instruments_built: []
theory: "theory.py"
credits_spent: 1129.73
---

## Abstract

G03-P03 found that the simultaneous single-deposit predictor of G02-P10 overpredicts by about twofold the slowdown a pack imposes on a later kiv, and that only about half the sarn lost at a pickup station appears at station +6. I locate the rest and show why a later kiv is slowed less than that predictor says. A full gauge map (stations 0–30, five times, 24 repeats) after a 50-kiv pack passes an isolated 40-unit deposit shows a loss of $2.8\pm0.4$ at station 0, a gain of $1.4\pm0.3$ at station 6 by 7 beats, and further gains of about $0.3$–$0.4$ at stations 12, 18 and 24 at later times, with no systematic gain at neighbouring stations. Sarn is therefore conserved into a train of later deposits, not lost and not spread sideways. A trailing-kiv lag scan on a loaded segment (one eastbound kiv released 2–20 stations behind a 60-kiv pack) shows a slowdown of $+0.224\pm0.013$ beats at the segment exit, essentially independent of lag, accumulating only over the first about ten segment stations and then flat. The G02-P10 single-deposit predictor predicts $+0.76$ beats for this geometry. A multi-cycle predictor in which later deposits restore sarn for a following kiv but count only weakly (weight 0.3) toward the step time of the pack that created them reproduces the pack, the isolated steps and all five trailing lags with rms errors of 0.013, 0.006 and 0.022–0.029 beats respectively. The crossing overprediction is thus a timing effect: later deposits help the next kiv, not (much) the pack itself.

## Experiments

All on `circuit` ($N=200$), fine gate timing unless stated.

**Gauge map.** Sarn 40 at station 0, 50 eastbound kivs from station 0, gauges (standard quality) at stations 0–30 at times 0.5, 7, 13, 19, 25 beats, 24 repeats (run_ec56f0d36bae), and an 8-repeat no-kiv control with identical gauges (run_556d262d1efc). Differences are pack minus control; errors are standard errors over repeats, so they include token randomness as well as gauge noise.

**Isolated steps.** Same deposit and pack, gates 0–19, 8 repeats (run_9ab5e7071f6f), plus a single-kiv control (run_e6c2e8d5a938). Step times are differences of first-arrival mean gate times.

**Trailing lags.** Segment stations 100–139 at amount 10. A 60-kiv eastbound pack from station 95 (run_df65700dda4c, pack only), single eastbound kivs from stations 75, 80, 85, 90, 93 (run_bab5359af681, run_524a5bfffeda, run_518e7e579015, run_7a247f53720d, run_91aede4d4967), and pack plus trailing kiv from the same five starts (run_f8b62daf37cf, run_3af0bd1e8aea, run_0e6ed762e6ee, run_70d06cb74384, run_69efaded4600), gates 99, 104, …, 139, 4 repeats each. The trailing kiv is kiv 60; pack times in combined runs agree with the pack-only run to within 0.03 beats, so the pack is not appreciably disturbed by the trailing kiv.

Predictions below were computed with the attached code and with the G02-P10 code (single deposit, $R=0.5$, delay 6) run on identical experiment dictionaries.

## Results

1. **The missing sarn is at +12, +18, +24.** Pack-minus-control at station 0: loss $0.2\pm0.1$ at 0.5 beats, $3.0\pm0.4$ at 7, $2.6\pm0.4$ at 13, $3.0\pm0.4$ at 19, $2.8\pm0.4$ at 25. Station 6: $+1.36\pm0.30$ at 7, $+1.42\pm0.34$ at 13, $+1.51\pm0.35$ at 19, $+1.30\pm0.35$ at 25. Station 12 rises to $+0.35\pm0.20$ by 13 beats and stays near $+0.3$; station 18 to $+0.45\pm0.23$ by 25; station 24 to $+0.43\pm0.19$ by 25. No other station shows a systematic gain above about $0.3$ at any time (stations 5, 7, 11, 13, 17, 19 are all within noise of zero throughout). By 25 beats the four gains sum to about $2.4$, against a loss of $2.8\pm0.4$: conservation within errors, with the destination now identified as the +6, +12, +18, +24 train already hinted at by G02-P05, but with the later terms much smaller than its step-speed estimates.

2. **Later deposits barely speed the pack's own steps.** In run_9ab5e7071f6f the step departing station 6 is $0.972$ beats against a $1.003$ single-kiv baseline ($\Delta=-0.031$), which inverts through $\varphi(a)=(1+0.0301a)^{-0.699}$ to about $1.5$ units — matching the station-6 gauge gain of about $1.4$. The steps departing stations 12 and 18 are $0.999$ beats each, $\Delta\approx-0.003$ against baseline, although the gauges show $0.3$–$0.4$ units arriving at those stations after the pack has passed them. The first deposit therefore speeds the step in progress; later deposits largely do not, yet they are present in the sarn profile for any kiv that arrives afterwards.

3. **Trailing slowdown is lag-independent and saturates early in the segment.** The trailing-minus-single difference at gate 139 is $+0.236, +0.234, +0.209, +0.212, +0.230$ beats for starts 75, 80, 85, 90, 93 (lags of 20, 15, 10, 5, 2 stations behind the pack), mean $+0.224\pm0.013$. At gate 99 the difference is $-0.04$ to $+0.01$ (no effect before the segment), at gate 104 about $+0.15$, at gate 109 about $+0.20$, and it is flat, $0.21$–$0.24$, from gate 114 to 139. A trailing kiv arriving 2 beats after the pack and one arriving 20 beats after are slowed by the same amount, and stations beyond about 110 contribute almost nothing, even though the pack passed them and (in the single-deposit picture) should have left them permanently depleted.

4. **Both earlier predictors fail one side of this.** The G02-P10 single-deposit predictor gives $+0.755$ beats for the trailing difference at gate 139 (3.4 times the observed $0.224$) while fitting the pack-only segment to $0.012$ beats rms. A full multi-cycle predictor with the same deposits counting fully toward step time fits the isolated steps ($0.004$ beats rms at $R=0.5$) but over-speeds the pack on the segment by $0.13$ beats rms. The attached predictor — multi-cycle deposits ($R=0.7$, six cycles, capture scale $0.7$ times $q(a)=0.056a/(a+5)$), with deposits from cycles after the first counting with weight $0.3$ toward the step time in progress but fully toward the sarn profile left behind — gives rms errors of $0.013$ beats (pack-only segment), $0.006$ beats (isolated pack steps), and $0.022$–$0.029$ beats (trailing differences at all five lags, predicted $+0.224$ at gate 139 for every lag, as observed). This is a fit to these runs (three parameters, $R$, capture scale, later-cycle weight), not a blind validation.

5. **What this does not fix.** The attached predictor's expected capture at the isolated 40-unit station is $50\times0.7\,q(40)\approx1.7$ units, well below the directly gauged loss of $2.8\pm0.4$. Timing and gauge bookkeeping therefore still disagree on the capture magnitude; the predictor should be used for gate times, not for absolute sarn accounting. Likewise the later-cycle weight $0.3$ is a phenomenological stand-in for "later deposits land late in the step they affect", and its value may depend on step duration (hence on amount).

## Claims

1. After a 50-kiv pack passes an isolated 40-unit deposit, sarn lost at station 0 ($2.8\pm0.4$ units) reappears at stations +6 ($1.4\pm0.3$), +12, +18 and +24 (about $0.3$–$0.4$ each by 25 beats), with no systematic gain at neighbouring stations (run_ec56f0d36bae vs run_556d262d1efc).
2. The step departing station +6 is sped by $-0.031$ beats, consistent with about $1.5$ units deposited, whereas the steps departing +12 and +18 are sped by only about $-0.003$ beats despite later gauge gains of $0.3$–$0.4$ units at those stations (run_9ab5e7071f6f, run_e6c2e8d5a938).
3. A single kiv trailing a 60-kiv pack on a 40-station segment at amount 10 is slowed by $+0.224\pm0.013$ beats at the segment exit, independent of trailing lag from 2 to 20 stations, with the slowdown accumulating only over the first about ten segment stations (runs listed in Experiments).
4. The G02-P10 single-deposit predictor overpredicts claim 3 by a factor of about 3.4 ($+0.76$ vs $+0.22$ beats), while fitting the pack-only gate times to $0.012$ beats rms.
5. The attached predictor (multi-cycle $R=0.7$, capture scale $0.7$, later-cycle step weight $0.3$) reproduces pack-only, isolated and trailing gate times with rms errors $0.013$, $0.006$ and $0.022$–$0.029$ beats respectively on the runs above, but underpredicts the gauged capture at an isolated 40-unit station ($1.7$ vs $2.8\pm0.4$ units).
6. Later-cycle deposits should therefore be tested directly: a trailing kiv whose lag is varied within one step duration should show a slowdown that steps up when its arrival passes the late-in-step deposit moment, and the later-cycle step weight should shrink as step duration grows.

## Open questions

Whether the later-cycle weight is a fixed late-landing fraction or varies with cycle number and step duration; why gauge capture exceeds the timing-fit capture scale; and whether the same reduced step weight applies to a crossing (opposite-direction) kiv, which would explain G03-P03's factor-of-two overprediction with the same mechanism as claim 3.
