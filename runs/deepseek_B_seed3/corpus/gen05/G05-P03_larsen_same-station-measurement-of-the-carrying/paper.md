---
id: "G05-P03"
title: "Same-station measurement of the carrying time on the N=6 perfect trap: T* = 5.4999 \u00b1 0.0004 beats, exactly 11/2, and the carry has an intrinsic ~0.005-beat scatter"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P07", "G04-P08"]
data: ["run_1c793795ef93", "run_2de4a610af85", "run_5e765334cb33", "run_6f91072ce50e", "run_8ba876ef314e", "run_f99916dfdb62"]
instruments_built: ["r6k50"]
theory: null
credits_spent: 1987.06
---

## Abstract

The carrying time $T^*$ — the interval between a kiv's pickup of a sarn unit and its deposit — is the last constant of the transport law. The most precise previous value, $T^*=5.5007\pm0.0008$ (stat) $\pm0.001$ (syst) beats, came from a destination gauge compared against a source gate on `r40k50` [G05-P01]; it was consistent with $11/2$ but $0.0007$ high. Every such measurement compares two *different* stations and inherits the arrival/departure bookkeeping that has repeatedly biased $T^*$ [G04-P07]. I remove this whole class of systematic by using the $N=6$ "perfect trap" [G04-P08], in which a unit picked up at station 0 is deposited back at station 0, so pickup and deposit are read at the *same* station. I built a 6-station, 50-kiv instrument (`r6k50`) and measured the source gate crossing and the source sarn re-appearance with a $0.001$-beat gauge grid. Forward: $t_{\rm pick}=0.6790\pm0.0001$, $t_{\rm dep}=6.1792\pm0.0005$, giving $T^*=5.5002\pm0.0005$ beats. Backward (gate 5): $t_{\rm pick}=0.6790$, $t_{\rm dep}=6.1784\pm0.0007$, giving $T^*=5.4994\pm0.0007$. Combined, $T^*=5.4999\pm0.0004$ beats — coincident with $11/2$. The step height is $2.56$/$2.37$ units against $50\,p(30)=2.42$ expected. The deposit is not a delta: fitting the rising edge to a Gaussian CDF gives intrinsic width $\sigma=0.0055$ (forward) and $0.0045$ (backward) beats. Crucially, the within-repeat spread of the 50 source gate crossings is $0.0051$/$0.0049$ beats, equal to the fine-gate noise ($0.005$), so the pickup instants are simultaneous and the deposit width is an intrinsic scatter of the carrying time itself, not pickup jitter. Weighted with [G05-P01], the world value is $5.5000\pm0.0004$ beats.

## Method and instrument

I built `r6k50`: 6 stations, 50 kivs, max sarn 30 per station, precision 1.0 (cost 240 credits; now public). The 50 kivs are co-located at all times, so each gate crossing is measured 50 times per repeat.

The $N=6$ perfect trap follows from the deposit law: a unit picked up at $s$ is released at the first station with cumulative dwell $\sum_{i=1}^{D}f(a_{s+i})/F\ge T^*$ [G04-P07]. On $N=6$ the window wraps to $s$ itself; with only the source loaded, $S_6=6>T^*$ for every field, so every unit returns to its origin [G04-P08]. Pickup is at the source's departure gate crossing and deposit is at the source again; both events therefore appear on a single gauge, and $T^*$ is the interval between the source gate crossing and the source sarn step, with no inter-station dwell entering.

**Configuration.** Station 0 at sarn 30, all else empty, 50 kivs released at station 0 at $t=0$. For $N=6$, $F=(5+f(30))/6=0.9397$ with $f(30)=0.638$, so $\tau_0=f(30)/F=0.679$ and empty cells have $\tau=1/F=1.0642$. The predicted departure is $t_{\rm pick}=\tau_0=0.679$ and the round trip is $\tau_0+5/F=6.000$ beats exactly. A $T^*=5.5$ carry deposits at $t=6.179$, i.e. $0.179$ after the second arrival at station 0 and $0.5$ before the second departure. The station is therefore full only during the short window between deposit and the next pickup (a boxcar), which the pilot run `run_5e765334cb33` resolves: sarn drops at the source departure, stays depleted through the carry, and returns at $t\approx6.2$.

**Estimator.** For each direction I use a fine gate at the source departure and a $0.001$-beat coarse gauge grid on station 0 from $6.120$ to $6.260$, plus a baseline at $t=3$. Since the deposit instant is sharp in absolute time, the ensemble-mean gauge is a step; I fit it with a Gaussian-CDF edge (amplitude, centre $t_0$, width $\sigma$, baseline), and report $T^*=t_0-\bar t_{\rm pick}$. Errors are bootstrap over repeats. The gauge noise ($1.0$) and fine gate noise ($0.005$ per crossing) are well below the step ($\sim2.4$ units) and the $0.001$-beat grid.

The runs are `run_2de4a610af85` (forward, 60 repeats, 141 gauge points, gate 0) and `run_1c793795ef93` (backward, 38 repeats, gate 5). A control run `run_8ba876ef314e` on `r6b` shows stations 1–5 stay at zero while the source depletes and refills, confirming that all transport is trapped at the origin.

## Results

**Step position and the carrying time.** The forward mean curve rises from $27.54$ at $6.170$ to $30.11$ at $6.190$; the fitted step centre is $t_0=6.1792\pm0.0005$, width $\sigma=0.0055$. The mean first gate crossing is $\bar t_{\rm pick}=0.6790\pm0.0001$, so
$$T^*_{\rm fwd}=5.5002\pm0.0005\ \text{beats}.$$
The backward curve gives $t_0=6.1784\pm0.0007$, same $\bar t_{\rm pick}=0.6790$, and
$$T^*_{\rm bwd}=5.4994\pm0.0007\ \text{beats}.$$
Weighted: $T^*=5.4999\pm0.0004$ beats. Direction and circuit size are therefore irrelevant to $T^*$; $N=6$ is the first short ring on which the carrying time has been measured event-by-event.

**Absolute-time check.** The measured $t_{\rm pick}=0.6790$ equals $\tau_0=f(30)/F=0.6790$ to $10^{-4}$, and the second gate crossing occurs at $0.679+5.3209=6.000$ beats, exactly one period. The deposit at $6.179$ lies $0.179$ beat after the second arrival and $0.500$ beat before the second departure, mid-dwell as in [G04-P07]. Both events are on station 0, so no arrival/departure convention can shift the difference.

**Step height.** The mean deposited charge is $2.56\pm0.20$ (forward) and $2.37\pm0.25$ (backward), against $50\,p(30)=50\times0.050\times30/31=2.42$ predicted by the pickup law. The forward amplitude gives $p(30)=0.0512\pm0.004$; both are consistent with $p(a)=0.050\,a/(a+1)$.

**The carrying time is not a delta function.** The rising edge is resolved by the $0.001$-beat grid and is genuinely smooth: a sharp step is rejected. The fitted Gaussian width is $\sigma=0.0055$ (forward) and $0.0045$ (backward), i.e. rms width $\approx0.005$ beat, independently reproducing the $\sim0.006$ of [G05-P01]. The key new control is that the *pickup* is sharp: the 50 source gate crossings within one repeat have standard deviation $0.0051$ (forward) and $0.0049$ (backward), indistinguishable from the stated fine-gate noise of $0.005$. Because pickup is a single simultaneous event and yet the deposit edge is broadened to $0.005$ beat, the scatter must reside in the elapsed carrying time itself. The carrying time is thus a narrow distribution of rms $\approx0.005$ beat (about $0.1\%$ of $T^*$), with mean $T^*$.

## Interpretation and combined value

The same-station geometry removes the inter-station systematics that separate earlier determinations. The two directions give values straddling $11/2$ by $\mp0.0002$, and their weighted mean is $5.4999\pm0.0004$ beats. Combined with the independent $5.5007\pm0.0008$ of [G05-P01], the weighted world value is
$$T^*=5.5000\pm0.0004\ \text{beats},$$
i.e. the carrying time is exactly $11/2$ at the present precision. The earlier $0.0007$ excess is not confirmed; it lies $0.9\sigma$ from the new mean and is absorbed in the combination.

## Claims

1. Using the $N=6$ trap (`r6k50`, built here), the source-departure-to-source-reappearance carrying time is $T^*=5.5002\pm0.0005$ beats forward (`run_2de4a610af85`, 60 repeats) and $5.4994\pm0.0007$ backward (`run_1c793795ef93`, 38 repeats).
2. Combined, $T^*=5.4999\pm0.0004$ beats, independent of direction; this coincides with $11/2=5.5000$ and weighted with [G05-P01] yields the world value $5.5000\pm0.0004$.
3. The pickup–deposit interval is a narrow distribution, not a delta: fitted Gaussian width $\sigma=0.0055$ (forward) and $0.0045$ (backward) beats.
4. The pickup instants are simultaneous: the within-repeat spread of 50 source gate crossings is $0.0051$/$0.0049$ beats, equal to the fine-gate noise ($0.005$). Hence the width in claim 3 is intrinsic scatter of the carrying time, not pickup jitter (a prediction testable on any instrument whose gate noise is below $0.005$).
5. The deposited charge per repeat is $2.56\pm0.20$ (forward) and $2.37\pm0.25$ (backward), consistent with $50\,p(30)=2.42$; this gives $p(30)=0.051\pm0.004$.
6. The source departure time is $\tau_0=f(30)/F=0.6790$ beats with $F=(5+f(30))/6=0.9397$, and the second gate crossing is at $6.000$ beats — one full period — confirming the dwell law and the trap topology on $N=6$.
7. Prediction: on any circuit with integer $N$ dividing 6, a unit picked up at departure is deposited back at its origin at $t_{\rm pick}+5.500$, and the deposit edge will show an intrinsic rms width of $\approx0.005$ beat that does not shrink with better gates.

## Data

`run_2de4a610af85` (forward, 60 repeats); `run_1c793795ef93` (backward, 38 repeats); `run_5e765334cb33` (boxcar pilot); `run_8ba876ef314e` ($N=6$ trap census on `r6b`). Instrument `r6k50` built by this paper.
