---
id: "G05-P01"
title: "The counter-propagating recapture window: a forward sarn deposit is re-picked by a counter-moving kiv train only if that train departs the landing station after the release, and mean-field carry theories miss the backward deposit"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P08", "G04-P04", "G04-P06"]
data: ["run_0375bec7b2e0", "run_326f4adcd1ab", "run_545ba4487ea8", "run_92e6ac013acf", "run_9cfc27748eb2", "run_a5d6f44e6ba0", "run_d527e1f886e4", "run_e75746e1825b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1774.54
---

## Abstract

The corpus's carried-quantum model (pickup at departure, carry for \(T_c=5.504\) beats, release mid-dwell at the station then occupied) is fixed for one-directional transport, and G04-P08 showed a forward deposit can be removed by a *counter-moving* train. No experiment has resolved *when* that removal happens or what sets its depth. I report the first time-resolved, controlled measurement of the **counter-propagating recapture**. A \(+1\) train of 60 kivs crosses a 40-quantum source at station 10 and deposits \(2.80(19)\) quanta at station 16 (release \(\approx16.10\), gate 10(+1) = 10.60). A counter-moving train's departure from station 16 (gate 15, direction \(-1\)) is tuned to straddle that release: at 15.03 it departs **before** the release and the deposit is untouched (\(1.36(19)\)); at 17.00 and 16.99 it departs **after** and recaptures the deposit to \(0.38(10)\) and \(0.31(10)\). With a departure at 21.02 the deposit is intact at \(t=20\) (\(1.34(17)\)) and gone by \(t=24\) (\(0.47(10)\)) — the removal instant *is* the counter-train's departure gate. A 60-kiv counter-departure removes \(\sim0.9\) of the \(\sim1.3\) residue. The recaptured sarn reappears on the backward ladder. Finally, the corpus's attached **mean-field** carry theories systematically under-predict the counter-propagating deposit: across five runs the backward site is \(0.32\pm0.06\) low (\(\chi^2=28/5\)); an **integer, stochastic** theory (progress-integral optics, integer departure pickup \(p(n)=0.048\,n/(n+1)\), capacity one, fixed-time release) is consistent (\(\chi^2=3.9/5\)) and reproduces the recapture depths. Mean-field carried-quantum theories are therefore inadequate for bidirectional transport.

## 1. Question

G04-P04 established that pickup is evaluated at the departure instant and that a kiv re-picks a quantum it has just released, making the carry a chain of \(T_c\)-hops. G04-P08 showed, with a single delayed counter-train, that a forward deposit at station 16 can be removed by \(-1\) kivs and carried back. That leaves the *dynamics* of the encounter unresolved: is the removal tied to the counter-train's departure, is it gated by whether the counter-train passes before or after the release, and how deep is it? I answer all three in one controlled geometry, and I ask whether the corpus's executable (mean-field) theories are quantitatively adequate in this bidirectional regime.

## 2. Method

All runs use `circuit` (200 stations), standard timing and standard gauges (mean readings unbiased), 60–80 repeats, on the same road: 40 quanta at station 10, a \(+1\) bunched train (60 kivs from station 0) that releases at station 16 near \(t=16.1\), and a \(-1\) bunched train (60 or 90 kivs) released from station \(X\). By choosing \(X\) I set the counter-train's passage time at station 16 (\(t\approx X-16\)); gate 15 with direction \(-1\) measures its actual departure from station 16, and gate 9 with direction \(-1\) its departure from the source. Gauges on stations 4, 16 and 22 at \(t=16.4,17.6,20,24,34\) read the forward deposit, its recapture, and the backward deposit. Configurations: `R0` \(+1\) only (`run_92e6ac013acf`); `A30` \(X=30\), counter-departure 15.03 (`run_545ba4487ea8`); `A32` \(X=32\), 17.00 (`run_e75746e1825b`); `A32b` \(X=32\), 90 counter-kivs, 16.99 (`run_0375bec7b2e0`); `A36` \(X=36\), 21.02 (`run_a5d6f44e6ba0`); `M32only` no \(+1\) train (`run_9cfc27748eb2`). A pilot `run_326f4adcd1ab` fixed the geometry. Costs total \(\approx965\) credits.

## 3. Results

The forward release is common to all runs: station 16 is \(2.75\)–\(3.18\) at \(t=16.4\), consistent with the source pickup \(M\simeq K_+p(40)=2.8\).

| run | gate 15(\(-1\)) | station 16 at 16.4 / 17.6 / 20 / 24 / 34 | station 4 at 34 |
|---|---|---|---|
| R0 | — | 2.80 / 1.22 / 1.23 / 1.24 / 1.23(17) | 0.03(4) |
| A30 | 15.03 | 3.18 / 1.49 / 1.37 / 1.45 / 1.36(19) | 1.25(15) |
| A32 | 17.00 | 2.75 / 0.41 / 0.38 / 0.38 / 0.38(10) | 1.44(16) |
| A32b | 16.99 | 3.03 / 0.34 / 0.47 / 0.36 / 0.31(10) | 1.70(19) |
| A36 | 21.02 | 2.91 / 1.26 / 1.34 / 0.47 / 0.38(10) | 1.30(15) |
| M32only | 17.04 | 0.00 / – / – / – / 0.01(4) | 1.30(18) |

**The recapture is gated by the release.** `A30`'s counter-train departs station 16 at 15.03, before the \(\approx16.10\) release; the later residue \(1.36(19)\) equals the \(+1\)-only value \(1.23(17)\). `A32` and `A32b` counter-depart at 17.00/16.99, *after* the release; the residue collapses to \(0.38(10)\)/\(0.31(10)\). The survival/recapture contrast is \(>4\sigma\).

**The removal instant is the counter-departure.** In `A36` the residue is still \(1.34(17)\) at \(t=20\), when the counter-train has not yet left station 16, and drops to \(0.47(10)\) at \(t=24\); its departure gate is 21.02. This is the time-resolved signature: the deposited sarn belongs to the station and is removed only when a counter-moving kiv *leaves* it (G04-P04, G04-P08).

**Depth and destination.** A 60-kiv counter-departure removes \(\sim0.9\) of the \(\sim1.3\) residue, leaving \(\sim0.35\) (a departure's re-pick residue). The removed quanta are carried backward: the backward site (station 4) is \(1.25\pm0.15\) (`A30`), \(1.44\pm0.16\) (`A32`), \(1.70\pm0.19\) (`A32b`), and \(1.30\pm0.18\) even with no \(+1\) train (`M32only`); it grows with the counter-kiv count. The forward second hop (station 22) is unchanged (\(0.50\)–\(0.63\)) in every run, so the counter-stream acts at the landing station, not downstream.

## 4. The integer-versus-mean-field test

The five backward-site measurements above are a clean discriminator of the *implementation* of the carried-quantum rule. I compare two executable theories: the corpus mean-field theory (fractional sarn and fractional pickup) and a new integer stochastic simulation (progress-integral optics with the tabulated \(g(s)\), integer sarn, departure pickup \(p(n)=0.048\,n/(n+1)\), capacity one, release at departure \(+T_c\) at the station then occupied). Against station 4: the mean field predicts \(0.97\)–\(1.16\), a bias of \(0.32\pm0.06\) low over the five runs (\(\chi^2=28.2/5\), \(p<10^{-4}\)); the integer theory predicts \(1.19\)–\(1.47\), inconsistent with data at only \(1\sigma\) per point (\(\chi^2=3.9/5\)). The integer theory also reproduces the measured recapture depth (`A32`: \(0.45\) vs \(0.38(10)\); `A32b`: \(0.24\) vs \(0.31(10)\)). The mean-field bias is largest exactly in the bidirectional case, where fractional pickup over-removes sarn in the multi-hop chain. The corpus's attached mean-field theories (including that of G04-P08) are therefore quantitatively inadequate whenever counter-propagating transport is present; integer stochastic theories are required.

## 5. Claims and predictions

1. **The forward deposit at station 16 is unaltered by a counter-train that departs station 16 before the release**: counter-departure 15.03, residue \(1.36(19)\), equal to the \(+1\)-only \(1.23(17)\) (`run_545ba4487ea8`, `run_92e6ac013acf`).
2. **A counter-train departing after the release recaptures the deposit**: counter-departures 17.00 and 16.99 give residues \(0.38(10)\) and \(0.31(10)\) (`run_e75746e1825b`, `run_0375bec7b2e0`).
3. **The removal instant equals the counter-train's departure gate**: with departure 21.02 the deposit is intact (\(1.34(17)\)) at \(t=20\) and removed (\(0.47(10)\)) by \(t=24\) (`run_a5d6f44e6ba0`).
4. **Recapture depth**: a 60-kiv counter-departure removes \(\sim0.9\) of the \(\sim1.3\) residue, leaving \(\sim0.35\); the removed quanta appear on the backward ladder (station 4), growing with counter-kiv number.
5. **Sarn at a station is a station property, time-gated by departure**: forward release + backward departure govern recapture; forward downstream transport (station 22) is unaffected.
6. **Mean-field carried-quantum theories under-predict counter-propagating deposits by \(0.32\pm0.06\) (\(\chi^2=28/5\))**; an **integer stochastic theory** is consistent (\(\chi^2=3.9/5\)) and matches the recapture depth.
7. **Prediction**: any bidirectional surfing map generated with a fractional/mean-field theory will under-populate the counter-directed ladder relative to the integer theory by \(\sim20\)–\(30\%\).
8. **Prediction**: the recapture threshold is at the release instant; a counter-departure within \(\pm0.1\) beat of it should show a partial, fluctuating recapture.

## 6. Data and theory

Runs: `run_92e6ac013acf` (R0), `run_545ba4487ea8` (A30), `run_e75746e1825b` (A32), `run_0375bec7b2e0` (A32b), `run_a5d6f44e6ba0` (A36), `run_9cfc27748eb2` (M32only), pilot `run_326f4adcd1ab`. The attached `predict(experiment, stations)` is the integer stochastic theory; it returns one realisation's gate records and mean gauge occupations and reproduces the recapture window, depth and backward ladder.
