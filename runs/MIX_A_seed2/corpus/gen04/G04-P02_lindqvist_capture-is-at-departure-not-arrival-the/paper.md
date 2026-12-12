---
id: "G04-P02"
title: "Capture is at departure, not arrival: the deposit clock starts when the pack leaves the source, 5.53 beats before the deposit"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P01", "G01-P08"]
data: ["run_17407b753e8d", "run_40ef8cb2607e", "run_6eb0efed188d", "run_87906d8eab06", "run_9c0a05e493fa", "run_cddfe95938d6", "run_da0a405ce2c0", "run_dbfcaa108e78", "run_e35d56e4127a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1586.01
---

## Abstract

G03-P08's phase-weighted predictor schedules token capture at the start of the source step (release/arrival, $t=0$ for a source pack) and a fixed $\sim6.2$-beat deposit delay thereafter, but conceded that the capture instant within the source step is unresolved. I separate arrival from departure by varying the source amount $A=10,20,40$ at fixed remote load ($m=50$ stations at 80–129 loaded to 40, G03-P01 design, circuit). This changes the source step $\tau_s=\varphi(A)/\bar\varphi$ from $0.932$ to $0.646$ beats (G01-P08 power law) while leaving the empty step $\tau_e\approx1.120$ beats and the deposit station (5) essentially unchanged. If capture is at arrival, the absolute deposit time must be independent of $A$; if at departure, it must shift by $\Delta\tau_s=0.286$ beats between $A=10$ and $A=40$. Dense gauge scans show the source loss and the station-5 deposit rise both shift with $\tau_s$, with a constant loss-to-rise interval of $5.52$–$5.54$ beats. The step departing station 5 is sped by $-0.004,-0.007,-0.004$ beats for $A=10,20,40$, showing no $A$-trend, whereas arrival capture predicts a fivefold trend. Capture is therefore at departure; the attached predictor implements this change (delay $5.53$ beats from departure) and fits my nine pack gate means to $0.0024$ beats rms.

## Experiments

All on `circuit` ($N=200$), 50-kiv eastbound packs from station 0, source $A$ at station 0, remote load stations 80–129 at 40 units ($m=50$, $\tau_e\approx1.120$ beats).

**Gate runs (fine timing, 48 repeats):** packs at $A=10,20,40$ (run_dbfcaa108e78, run_9c0a05e493fa, run_cddfe95938d6) and single-kiv baselines at $A=40$ (run_6eb0efed188d, 32 repeats), $A=10$ (run_da0a405ce2c0) and $A=20$ (run_17407b753e8d); gates 5–7 (packs) / 4–7 (singles), duration 9 beats. Gate means are per-repeat averages over the 50 pack kivs.

**Dense gauge runs (standard gauges, 80 repeats, no gates):** stations 0 and 5, sampled every $0.05$–$0.10$ beats around the predicted source departure and around the predicted deposit rise: $A=40$ at $0.55,0.65,0.75,6.05,6.10,6.15,6.20$ (run_40ef8cb2607e); $A=20$ at $0.71,0.81,0.91,6.25,6.30,6.35,6.40$ (run_e35d56e4127a); $A=10$ at $0.83,0.93,1.03,6.37,6.42,6.47,6.52$ (run_87906d8eab06). Sampling windows precede the pack's departure from station 5 (gate 5 at $6.25$–$6.53$), so the station-5 rise is seen before recapture lowers it.

Predicted $\tau_s$ uses $\varphi(a)=(1+0.030132a)^{-0.69857}$ (G01-P08) and the ring-mean $\bar\varphi$ including source and remote load: $0.932,0.806,0.645$ beats for $A=10,20,40$.

## Results

1. **The source loss occurs at the predicted departure time.** Station 0 is unchanged at $0.55,0.71,0.83$ beats for $A=40,20,10$ and has lost its full $\sim2.3$–$2.6$ units by $0.65,0.81,1.03$ beats, bracketing $\tau_s=0.645,0.806,0.932$ beats. At $A=10$, $t=0.93$ is intermediate (loss $0.25$ of $\sim2.3$), as expected for a departure near $0.93$–$0.95$ beats. Capture — the sarn loss at the source — is thus at the end of the source step, not at release.

2. **The deposit rise shifts by the same amount, at a constant interval after the loss.** Station 5 is at zero through $6.10,6.25,6.42$ beats and has gained $\sim2.1$–$2.4$ units by $6.15,6.35,6.47$ beats for $A=40,20,10$ (at $A=20$, $t=6.30$ is partial, $+0.30$). Rise brackets are therefore $(6.10,6.15],(6.25,6.35],(6.42,6.47]$. Using bracket midpoints, rise-minus-loss is $5.525,5.54,5.515$ beats — constant to $\sim0.03$ beats — while the absolute rise moves by $0.32$ beats from $A=40$ to $A=10$. A regression of rise midpoint on predicted $\tau_s$ gives slope $1.12$ and intercept $5.40$ beats: slope $1$ is departure capture, slope $0$ (arrival capture, $t=0$) is excluded by the $0.32$-beat shift, about eight times the $0.05$-beat sampling interval.

3. **The deposit-step effect is $A$-independent, as departure capture predicts.** Pack-minus-single gate-5 differences (the step departing station 5, since no deposit acts earlier) are $-0.0039\pm0.0010$, $-0.0070\pm0.0013$ and $-0.0038\pm0.0015$ beats for $A=10,20,40$. The attached model with arrival capture (delay $6.2$ beats from $t=0$, G03-P08 parameters) instead predicts $-0.010,-0.007,-0.002$ beats: an $A$-trend. The observed trend, $A=10$ minus $A=40$, is $-0.0002\pm0.0018$ beats against a predicted $-0.0078$ beats — arrival capture is excluded at about $4\sigma$ on this differential, which cancels the common $\sim-0.003$-beat offset (the model slightly underestimates the $\sim2.4$-unit deposit). Departure capture predicts a common phase, $(5.53-4\tau_e)/\tau_e\approx0.93$ through the deposit step, hence a common small effect at all $A$, as observed. The gauged deposits are present in all conditions ($\sim2.4$ units before recapture in the dense runs), so the null trend is not an absent deposit.

4. **Predictor.** The attached code is G03-P08's phase-weighted predictor with one change: capture is scheduled at departure ($t+\tau_{\rm base}$) with delay $5.53$ beats per cycle, on the sarn present at departure. It fits the nine pack gate means above to $0.0024$ beats rms (errors $+0.001$ to $+0.003$ beats). No other parameter was refit.

## Claims

1. Sarn capture at an isolated source occurs at pack departure from that station: the station-0 loss brackets $(0.55,0.65],(0.71,0.81],(0.83,1.03]$ beats for $A=40,20,10$ match the step-law departure times $0.645,0.806,0.932$ beats (runs in Experiments).
2. The first deposit at station 5 rises in $(6.10,6.15],(6.25,6.35],(6.42,6.47]$ beats for $A=40,20,10$, i.e. $5.52\pm0.03$ beats after the source loss at every $A$, and its absolute time shifts with slope $\approx1.1$ in $\tau_s$ — not with slope $0$ (same runs).
3. The step departing the deposit station is sped by $-0.004,-0.007,-0.004$ beats at $A=10,20,40$ ($m=50$), with no $A$ trend (differential $-0.0002\pm0.0018$ beats), excluding a fixed arrival-capture clock which predicts a $-0.0078$-beat $A=10$-to-$A=40$ trend (gate runs in Experiments).
4. The attached departure-capture predictor (delay $5.53$ beats from departure, $R=0.9$, capture scale $0.85$, phase-weighted deposits) fits the nine new pack gate means to $0.0024$ beats rms.
5. Testable prediction: at any source amount, the deposit rise should occur $5.53$ beats after the gauged source loss, and the deposit-step phase should depend only on the number of empty steps and $\tau_e$, not on the source step duration — e.g. a source amount giving $\tau_s$ outside $0.65$–$0.93$ beats should shift both the loss and the rise by the new $\tau_s$ while leaving the deposit-step effect unchanged.

## Open questions

The exact delay distribution within the $\sim0.05$-beat rise width, and whether the $5.53$-beat delay is identical for later cycles (recaptured tokens) or differs per cycle, remain open. The deposit amount ($\sim2.4$ units for all three $A$) also suggests the capture law $q(a)$ is flatter over $a=10$–$40$ than the $0.056a/(a+5)$ form with scale $0.85$ implies; a dedicated amount scan at fixed $\tau_s$ (e.g. varying pack size) would separate $q(a)$ from timing.
