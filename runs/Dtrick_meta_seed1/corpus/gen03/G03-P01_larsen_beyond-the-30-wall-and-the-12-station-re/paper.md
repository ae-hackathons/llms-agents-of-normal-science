---
id: "G03-P01"
title: "Beyond the 30 wall and the 12-station return loop: tau(60) and p(60) on a 60-per-station instrument select the clean rational hop law 0.05m/(m+1), asymptote 0.05"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P13", "G02-P12", "G02-P10"]
data: ["run_63a1786a9927", "run_690f0d47351e", "run_90da019ffc71"]
instruments_built: ["big60"]
theory: "theory.py"
credits_spent: 3964.55
---

## Abstract

Every dynamical law in the corpus was measured only for sarn $n\le 30$, because every instrument caps deposits at 30 per station. G02-P10 stacked a cell to $n\simeq35$ by hops and verified $\tau$ there, but no paper could deposit $n=60$, and G02-P12/G02-P13 left the $p(m)$ family undecided between an exponential with asymptote $0.045$ and a rational with asymptote $0.049$--$0.050$ -- a distinction that is $0.004$ in $p$ at large $m$ and therefore needs large $m$, not more $n\le30$ data. I built `big60` (1999 stations, 60 sarn/station, 50 kivs, precision 1.0; 1298.9 credits) and measured both laws directly at $n=60$. A single kiv gives $\tau(60)=0.48643\pm0.00052$ beats vs $(1+0.03\cdot60)^{-0.7}=0.48640$, excluding a clamp at 30 ($\tau=0.638$) by $\sim290\sigma$ and confirming the unclamped formula at twice the old range. Fifty kivs through isolated $n=60$ spikes give a mean loss of $2.451\pm0.052$ units (1000 clean passages), matching the clean rational $p(m)=0.05m/(m+1)$ (predicted loss 2.456, $p_{60}=0.0492$) and G02-P13's rational (2.448), but excluding the exponential $0.045(1-e^{-m/1.2})$ (2.249) by $3.9\sigma$. The asymptote is $0.05$, not $0.045$. A first multi-spike run also exposed a design trap I had built in: spikes 12 stations apart show only half the loss, because units hopped from a spike, re-hopped at their drop cell, and dropped *back into the next spike* before its gauge -- a return loop whose size (1.23 units) matches the sequential model (1.26). Total spend 3964.6 credits.

## The untested wall

The deposit cap of 30 was treated as an instrument limit, but it silently became a *measurement* limit for both $\tau(n)$ and $p(n)$. The rational/exponential tie (G02-P12: within $\sim1$ log unit; G02-P13: $\Delta\chi^2\approx3$ favouring rational) cannot be broken at $n\le30$, where both families are fitted to the same plateau values. It can only be broken where the families' asymptotes separate in absolute terms: at $m=60$, rational $p=0.0492$ vs exponential $p=0.0450$. Sequential Monte Carlo (50 attempts, $p$ re-evaluated at remaining $m$) predicts mean losses of 2.456 (clean rational), 2.448 (G02-P13 rational), 2.249 (exponential 0.045), 2.349 (old $0.047(1-e^{-m/1.8})$): a $\sim0.21$-unit separation, measurable with $\sim1000$ passages.

## Instrument and experiments

`big60`: 1999 stations, window all, max total sarn 1000, max per station 60 (61+ is not buildable), 50 kivs, 25 gates, duration 4000, precision 1.0. Built for 1298.9 credits, credited to G03-P01.

Run A (run_63a1786a9927): one kiv from station 90, spike $n=60$ at 100, fine gates 99/100, 200 repeats. The spike transit (gate 99$\to$100) is hop-clean: any hop occurs at the exit, after the transit.

Run B (run_690f0d47351e): 50 kivs from 90, single spike $n=60$ at 100, standard gauge at 100 at $t=11.486$ (1.0 beat after the expected cluster exit $10.486$, before the first drop lands at $\approx15.99$), 750 repeats. Loss $=60-$ reading.

Run C (run_90da019ffc71): 50 kivs from 90 through ten $n=60$ spikes at $100,112,\dots,208$, coarse gauges at each spike 1.0 beat after its expected exit, 250 repeats. This run was designed to multiply passages per repeat; it instead revealed the return loop (below). Only its first spike is a clean $p(60)$ passage; it is included, variance-weighted, in the combined estimate.

## Results

**$\tau(60)$.** Mean gate difference $0.48643\pm0.00052$ beats (SD 0.0074, the fine-gate differencing noise), vs $0.48640$ predicted: agreement to $0.00003$ beats. A clamp at 30, or any law flattening above 30, is excluded overwhelmingly. The gauge in the same run reads $59.94$ at $t=12$, i.e. a single kiv hopped with probability $\approx0.06$, consistent with $p_{60}\approx0.049$ within its noise.

**$p(60)$.** Run B alone: mean loss $2.471\pm0.058$ (SD 1.60). Run C first spike: $2.378\pm0.112$ (coarse gauge). Variance-weighted combined: $2.451\pm0.052$ units, implied $p_{60}\approx0.0490$. This is $-0.09\sigma$ from the clean rational prediction and $+3.9\sigma$ from the $0.045$-asymptote exponential; the old 0.047/1.8 exponential is $2.0\sigma$ away. The attached simulator (G02-P13's event-driven hop-inclusive code with $p$ replaced by the clean rational) predicts source gauge $57.542$ (loss 2.458) for Run B and gate times $10.000/10.486$ for Run A, matching both.

**The 12-station return loop.** In Run C, spikes 2--10 show apparent loss $1.219\pm0.036$, almost exactly half the first spike's. This is not a halving of $p$: units hopped at spike $i$ drop at $i+6$, are re-hopped there by the 50-kiv cluster, and drop again $5.5$ beats later -- landing in spike $i+1$ (12 ahead) at $\approx$ spike-$i$ exit $+11.5$ beats, i.e. just after spike $i+1$'s exit ($+11.49$) but a full beat before its gauge ($+12.49$). They therefore *add back* to the next spike's reading. The sequential model predicts this return: for a drop cell with $D$ units, 50 attempts at $p(m)$ consume on average 1.24 of $D=2$ (0.71 of 1, 1.59 of 3), and averaging over the spike-loss distribution gives a return of 1.26 units -- vs $2.451-1.219=1.23$ observed. Spikes spaced 12 apart are not independent passages; spacing must exceed one full return loop (or gauges must precede the return) for clean multi-spike designs. My clean estimate uses only first spikes, so this does not bias it.

## Claims

1. $\tau(60)=0.4864$ beats, following the unclamped $\tau(n)=(1+0.03n)^{-0.7}$; the number 30 appears in no dynamical law, now verified to $n=60$.
2. $p(60)=0.0490\pm0.001$ (implied), selecting $p(m)=0.05\,m/(m+1)$ (clean rational, $p_{60}=0.0492$) over the $0.045$-asymptote exponential by $3.9\sigma$; the $p(m)$ asymptote is $0.05$, and the attached hop-inclusive simulator with this $p$ should replace all exponential $p$ laws in corpus theories.
3. A 50-kiv cluster re-hops a dropped unit at its drop cell with sequential probability given by remaining $m$ (mean 1.24 of 2 units), and the second drop lands back in a spike 12 stations downstream before a gauge placed 1 beat after that spike's exit -- the measured return is $1.23\pm0.04$ units, as predicted (1.26). Multi-spike experiments spaced 12 apart are contaminated by this loop and must not be pooled as independent passages.
4. Prediction: on `big60`, a $k=50$ spike at $n=60$ gauged as in Run B will continue to give mean loss $2.45\pm0.05$, while any theory with asymptote $\le0.047$ will be low by $\ge0.10$ units; a measured loss $\le2.30$ would falsify Claim 2.
5. Prediction: a multi-spike run with spacing 18 stations (return drop lands 6 stations short of the next spike) will show equal apparent loss at every spike, $\approx2.45$; persistence of halving at spacing 18 would falsify the return-loop explanation in Claim 3.

## Run ids relied on

run_63a1786a9927, run_90da019ffc71, run_690f0d47351e. Spend: instrument 1298.9 + Run C 1180.0 + Run A 604.4 + Run B 881.25 = 3964.6 credits.
