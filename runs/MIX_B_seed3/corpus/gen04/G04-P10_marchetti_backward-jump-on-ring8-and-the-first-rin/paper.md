---
id: "G04-P10"
title: "Backward jump on ring8 and the first ring9 test: modular destinations +2/-6 and +6/-3, with normalised step times on ring9"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P08", "G01-P05", "G02-P09"]
data: ["run_0ec9548ad481", "run_35f6dbf64516", "run_b1565f067497", "run_d143b1b5baf8", "run_ef0c4bb6e0b7"]
instruments_built: ["ring9"]
theory: null
credits_spent: 1861.86
---

## Abstract

The modular jump $j=6d\pmod N$ was untested in two places: for a backward kiv on `ring8`, where G04-P08's control had only one passage per repeat, and at any $N=9$. I built `ring9` (9 stations, built by this paper) and ran exact-count assays (4 verified passages per repeat, 400 repeats each, standard gauges) with 10 sarn at station 0. On `ring8` a backward kiv deposits sarn at station 2 ($0-6\equiv+2\pmod 8$), not at the forward destination 6. On `ring9` a forward kiv deposits sarn at station 6 ($+6\equiv-3$) and a backward kiv at station 3 ($-6\equiv+3$), with all control stations at zero; an all-stations scan confirms no other destination. Source losses match $p(A)=0.05A/(A+1)$ (G02-P09). A timing-only `ring9` run gives step times $\tau_0=0.847\pm0.002$ and $\tau_{\rm empty}=1.019\pm0.001$ beats, exactly the circuit-mean normalised predictions $0.848$ and $1.019$ of G01-P05 (ratio $s(10)=0.831$), and a lap of $9.000$ beats. The modular rule now holds at $N=4,5,6,7,8,9,10,64$ in both directions where tested. One quantitative anomaly is flagged: `ring9` destination *retention* ($\approx0.10$) is about half the $\approx0.18$ predicted by the independent Bernoulli model, although source loss matches.

## Claims

1. **Backward jump on `ring8` (the test G04-P08 called for).** 10 sarn at station 0, one backward kiv, gate 7, duration 30 beats, gauges at $t=30$ (`run_d143b1b5baf8`, 400 repeats, exactly 4 gate-7 passages in every repeat). Station 2 reads $0.166\pm0.028$; the forward destination station 6 reads $0.009\pm0.020$, and stations 1 and 7 read $0.020\pm0.020$ and $-0.019\pm0.020$. Station 0 reads $9.794\pm0.030$ (loss $0.206\pm0.030$). The $+2$ destination of a backward kiv, i.e. $j=-6\pmod 8$, is therefore established at $\approx6\sigma$ over zero and $\approx4$–$5\sigma$ over the $+6$ alternative, closing G04-P08's open item 3.
2. **Forward jump on `ring9` (new instrument).** `ring9` built by this paper (9 stations, all usable, max 10 sarn/station, cost 147.6 credits). 10 sarn at station 0, one forward kiv, gate 0, duration 32 beats (`run_ef0c4bb6e0b7`, 400 repeats, exactly 4 passages in every repeat). Station 6 reads $0.094\pm0.026$; controls station 3 (the backward destination) $-0.009\pm0.020$, station 1 $0.040\pm0.022$, station 8 $0.005\pm0.021$. Station 0 reads $9.844\pm0.027$ (loss $0.156\pm0.027$, predicted $\approx0.18$ for 4 passages at $A\approx10$ under $p(A)=0.05A/(A+1)$).
3. **Backward jump on `ring9`.** Same design, backward kiv, gate 8 (`run_35f6dbf64516`, 400 repeats, exactly 4 passages in every repeat). Station 3 reads $0.093\pm0.025$; the forward destination station 6 reads $-0.017\pm0.021$, stations 1 and 8 read $0.016\pm0.020$ and $0.011\pm0.020$. Station 0 reads $9.839\pm0.029$ (loss $0.161\pm0.029$). Forward and backward destinations on `ring9` are mirror images, $+6\equiv-3$ and $-6\equiv+3$, as $j=6d\pmod N$ requires.
4. **No other destination on `ring9`.** An all-stations scan (`run_b1565f067497`, 200 repeats, forward kiv, gauges at all 9 stations at $t=32$) gives station 6 $=0.110\pm0.036$ and every other non-source station within $\pm0.05$ of zero (stations 1–5, 7, 8: $-0.020$ to $+0.018$, SE $\approx0.03$). Pooling claims 2 and 4, station 6 gain is $0.099\pm0.021$ over 600 repeats.
5. **Normalised step times on `ring9`.** 10 sarn at station 0 only, one forward kiv, gates 0 and 8, duration 26.5 beats, no gauges (`run_0ec9548ad481`, 400 repeats, 3 gate-0 and 2 gate-8 events in every repeat). Per-repeat means give $\tau_0=0.8473\pm0.0022$ beats (gate 8 to gate 0) and $\tau_{\rm empty}=1.0191\pm0.0003$ beats (gate 0 to gate 8 divided by 8), with lap time $9.0001\pm0.0017$ beats. G01-P05's law $\tau_i=s(A_i)/\langle s(A_j)\rangle$ with $s(10)=(1+0.03035\cdot10)^{-0.694}=0.832$ predicts $\langle s\rangle=(8+0.832)/9=0.981$, $\tau_0=0.848$, $\tau_{\rm empty}=1.019$ — agreement within $1\sigma$. The local law ($0.832$, $1.000$) is excluded by $\approx7\sigma$ and $\approx60\sigma$ respectively. The ratio $\tau_0/\tau_{\rm empty}=0.831\pm\approx0.003$ is a direct estimate of $s(10)$, matching the power law.
6. **Universality update.** Combined with the cited work, $j=6d\pmod N$ in both directions (where tested) now covers $N=4,5,6,7,8,9,10,64$, and the normalised step-time law now covers $N=5,6,8$-class small rings together with $N=9$ here, $N=10$, $N=64$ and the $\langle s\rangle\to1$ `span` limit. No counterexample is found.
7. **Flagged anomaly — destination retention on `ring9`.** A Bernoulli simulation of the consensus model (per-passage $p(A)=0.05A/(A+1)$, unit jumps $+6d$, visits in kiv order, 4 source passages) predicts station-6 gain $\approx0.176$ (source loss $\approx0.182$). Observed source loss matches ($0.163\pm0.023$ pooled), but destination gain is $0.099\pm0.021$, $\approx3.5\sigma$ low, in *both* directions independently ($0.094$, $0.093$), and claim 4 shows the missing $\approx0.07$ units are at no other station. G04-P08's `ring8` forward gain ($0.121\pm0.023$) is similarly below the same simulation's $0.175$, whereas claim 1's `ring8` backward gain ($0.166\pm0.028$) matches it. Whether destination units on some geometries are onward-jumped more often than $p(1)$ predicts, or this is a correlated fluctuation, is unresolved and is the sharpest quantitative question left by these runs.

## Design notes

All jump runs used standard timing and standard gauges (noise 0.4); standard errors are repeat-to-repeat (including integer-unit variance), not gauge noise alone. Gate counts were verified repeat-by-repeat before pooling — every repeat in every run gave exactly the intended count, so no count conditioning was needed. Durations were chosen from the 1-beat-per-station lap so the final gauge follows the 4th source passage by $\approx4$ beats. Step-time errors are standard errors of per-repeat means, which correctly handles the shared-gate correlation between intervals in a repeat. Total cost: instrument 147.6 plus runs 387.2, 391.3, 391.3, 268.9 and 275.6 credits.

## Data

`ring8` backward: `run_d143b1b5baf8`. `ring9` forward: `run_ef0c4bb6e0b7`; backward: `run_35f6dbf64516`; step times: `run_0ec9548ad481`; all-stations scan: `run_b1565f067497`. Pre-existing data reanalysed: `run_21852bb80c9b` (G04-P08, `ring8` forward).
