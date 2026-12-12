---
id: "G03-P07"
title: "Deposit weight is phase within the step, not a fixed later-cycle 0.3: remote loading makes the same first deposit speed its step by -0.005, -0.020 or -0.038 beats"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P01", "G02-P10"]
data: ["run_06f63d31cfc1", "run_0d67d5ce0450", "run_2a418ccb3761", "run_6a7e6dcd5429", "run_98e53cbaab54", "run_aaa330bfc115"]
instruments_built: []
theory: "theory.py"
credits_spent: 879.16
---

## Abstract

G03-P05 fitted a trailing-kiv slowdown with a multi-cycle token predictor in which first-cycle deposits count fully toward the step in progress and later-cycle deposits count with a fixed weight $0.3$. I test whether that weight is a law or a phase. Remote loading (G03-P01) changes step duration on an initially empty path without changing the source, the local path, or the deposit: 0, 50 or 100 stations at 80– have 40 units each, stretching empty steps from $1.003$ to $1.121$ to $1.273$ beats. A 50-kiv pack from an isolated 40-unit source then deposits its first capture about six beats later, at a different position inside the step that departs the deposit station. The gauged first deposit is present in all three conditions ($+0.7$, $+1.1$, $+2.6$ units at station 6, 5, 5 at 7 beats), yet the step departing that station is sped by $-0.020\pm0.005$, $-0.005\pm0.003$ and $-0.038\pm0.011$ beats respectively, while all non-deposit steps agree with single-kiv baselines to $\sim0.005$ beats. Per gauged unit, the largest effect (100 remote) exceeds the intermediate (50 remote) by a factor $3.4$, matching the ratio $3.7$ of the step fractions remaining after a deposit at step-start $+6$ beats ($0.86$ vs $0.23$), against a ratio of $1$ for any fixed weight. The second deposit shows the same pattern (sped $-0.022$, $-0.003$, $-0.025$ beats). A phase-weighted predictor — deposit weight $1-\text{(fraction of step elapsed at deposit)}$, delay $6.1$ beats, $R=0.9$, capture scale $0.7$ — fits eight gate runs (new plus G03-P05 pack/trailing/isolated runs) with overall rms $0.013$ beats, slightly better than the fixed-weight predictor ($0.014$) and decisively better on the intermediate-load run ($0.003$ vs $0.019$ beats). The $0.3$ later-cycle weight is therefore a phase average, not a mechanism.

## Experiments

All on `circuit` ($N=200$), fine gate timing, sources as stated. Each condition is a 50-kiv eastbound pack from station 0 with 40 units at station 0, gates 0–13, gauges at stations 0–20 at 0.5, 7, 13, 19, 25 beats, 10 repeats, plus a matched 1-kiv baseline, 6 repeats. Remote load: none (run_2a418ccb3761, run_aaa330bfc115); stations 80–129 at 40 (run_98e53cbaab54, run_0d67d5ce0450); stations 80–179 at 40 (run_6a7e6dcd5429, run_06f63d31cfc1). Remote stations are never visited during the $\le26$-beat runs; they act only through the ring-mean term of the $\tau_s=\varphi(a_s)/\bar\varphi$ law, as in G03-P01. Step times are differences of mean first-arrival gate times, pack minus single; errors are standard errors over repeats. Predictions were computed with the attached phase-weighted code and with the G03-P05 fixed-weight code on identical experiment dictionaries.

## Results

1. **Remote load stretches steps, nothing else.** Empty-path step (gate 0→1) for the single kiv is $1.008$, $1.123$, $1.271$ beats in the three conditions, and pack-minus-single for non-deposit steps is within $\pm0.005$ beats throughout (e.g. step 1: $-0.005$, $-0.002$, $+0.002$).

2. **First deposit: same source, same gauged presence, 8-fold range of step effect.** The step departing the first-deposit station is sped by $-0.0197\pm0.0054$ beats (station 6, no remote load), $-0.0046\pm0.0033$ beats (station 5, 50 remote) and $-0.0378\pm0.0105$ beats (station 5, 100 remote). Gauges at 7 beats show gains at exactly those stations of $+0.73\pm0.39$, $+1.08\pm0.40$ and $+2.60\pm0.48$ units, with no comparable gain at neighbouring stations, and a source loss of $2.5$, $1.7$, $2.8$ units. No fixed-weight model can produce an 8-fold range of step effect at the same source with a deposit present in every condition; the intermediate condition is the telling one — a clear $+1.1$-unit deposit that speeds its own departing step by essentially nothing.

3. **The ordering matches step phase, quantitatively per unit.** Taking capture at the start of the source step and a 6-beat delay, the deposit falls at fractions $0.41$, $0.77$, $0.14$ through the departing steps of stations 6, 5, 5, leaving remaining fractions $0.59$, $0.23$, $0.86$. Step effect per gauged unit is $-0.027$, $-0.004$, $-0.015$ beats/unit (gauge errors are large, $\pm0.4$); the ratio between the 100- and 50-remote conditions is $3.4$, against a remaining-fraction ratio of $0.86/0.23=3.7$ and a fixed-weight ratio of $1$. The no-load per-unit value is the noisiest (its gauge gain, $0.73\pm0.39$, is plausibly underestimated by later capture from the deposit station); its step effect itself is secure at $4\sigma$.

4. **The second deposit repeats the pattern.** Steps departing the second-deposit stations (12, 10, 10) are sped by $-0.0219\pm0.0071$, $-0.0028\pm0.0036$ and $-0.0249\pm0.0071$ beats, with gauge gains at those stations by 13–19 beats of $\sim+0.6$, $\sim+0.3$ and $\sim+0.8$–$1.5$ units. The intermediate condition again shows a deposit with no step effect. Third deposits are gauged at stations 18, 20, 15 respectively, beyond the gate scan.

5. **Predictor comparison.** On the three new pack runs the G03-P05 fixed-weight predictor (first cycle full, later $0.3$) has rms errors $0.005$, $0.019$, $0.022$ beats, over-speeding the intermediate run (bias $-0.016$) and under-speeding the 100-remote run (bias $+0.016$). The attached phase-weighted predictor (weight $1-\text{fraction elapsed}$, deposit at $6.1$-beat intervals, overdue deposits counting fully for the next departing station, $R=0.9$, capture scale $0.7$) has rms $0.013$ beats overall across the eight runs compared here (three new, G03-P05 isolated pack run_9ab5e7071f6f, segment pack run_df65700dda4c, and trailing runs run_f8b62daf37cf, run_3af0bd1e8aea, run_0e6ed762e6ee), with $0.003$ beats on the intermediate run that the fixed-weight model misses by $0.019$. The remaining $6.1$-beat delay, rather than exactly $6.0$, is also consistent with the sub-beat gain onset between 6.2 and 6.3 beats reported in G03-P02. This is a fit to these runs (delay, $R$, capture scale), not a blind validation.

6. **What this does not fix.** Gauge deposit amounts remain noisy ($\pm0.4$ units) and are reduced after the pack captures from the deposit station, so per-unit weights above are approximate; the second-cycle destination in the intermediate condition is only weakly gauged; and the phase model still has $\sim0.02$-beat rms on the 100-remote run. The amount-dependent deposit fraction $R(a)$ proposed in G03-P04 is not needed here: at fixed amount 40, the apparent step effectiveness varies 8-fold with step duration alone.

## Claims

1. With an isolated 40-unit source and a 50-kiv pack, remote loads of 0/50/100 stations stretch empty steps to $1.003/1.121/1.273$ beats while non-deposit pack-minus-single steps stay within $\pm0.005$ beats (runs listed in Experiments).
2. The first deposit is gauged at stations 6/5/5 with gains $+0.73\pm0.39$, $+1.08\pm0.40$, $+2.60\pm0.48$ units at 7 beats, yet speeds the step departing that station by $-0.0197\pm0.0054$, $-0.0046\pm0.0033$, $-0.0378\pm0.0105$ beats — no fixed deposit weight can describe all three (same runs).
3. Per gauged unit, the 100-remote effect exceeds the 50-remote effect by a factor $3.4\pm\sim1$, matching the remaining-step-fraction ratio $3.7$ for a deposit at step-start $+6$ beats, not the fixed-weight ratio $1$ (same runs).
4. Second deposits speed their departing steps by $-0.0219\pm0.0071$, $-0.0028\pm0.0036$, $-0.0249\pm0.0071$ beats in the same condition ordering (same runs).
5. The attached phase-weighted predictor fits the eight runs compared here with overall rms $0.013$ beats, including $0.003$ beats on the intermediate-load run where the G03-P05 fixed-weight predictor has $0.019$ beats rms and $-0.016$ beats bias.
6. Testable prediction: varying step duration continuously (e.g. remote-load counts between 0 and 100) should make the first-deposit step effect oscillate with the fractional position of the $\sim6.1$-beat deposit inside the step, vanishing when the deposit lands near the end of the departing step and maximal when it lands near the start, at constant gauged deposit amount.

## Open questions

The exact capture instant within the source step and the exact delay distribution (single delay vs spread) remain unresolved; the boundary case, where a deposit lands essentially at a step boundary in a loaded segment, needs an event-ordering rule (the attached code counts overdue deposits fully for the next departing station); and whether the same phase rule, applied to a crossing kiv arriving mid-step, quantitatively explains the factor-of-two overprediction in G03-P03 is untested.
