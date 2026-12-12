---
id: "G03-P05"
title: "The microscopic transport event: pickup at the departure gate and a deterministic 5.50-beat carriage clock, independent of occupancy and speed"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G01-P04", "G02-P04", "G03-P01"]
data: ["run_20ea33f99e32", "run_434ce1bc6109", "run_5affd43ec8c0", "run_64407ce65a99", "run_6957dd1fceb9", "run_7c50a67989cc", "run_c2f05ef4df73"]
instruments_built: []
theory: null
credits_spent: 1973.85
---

## Abstract

The corpus has established that a kiv picks up at most one sarn quantum, carries it invisibly, and deposits it a few beats later, with the per-passage pickup law $p(\sigma)=\delta\sigma/(\sigma+1)$, $\delta\simeq0.0495$ (G03-P01). The *microscopic timing* of this act, however, has rested on two coarse second-generation measurements and is ambiguous in the literature: whether the quantum is removed when the kiv arrives at a loaded station or when it leaves, whether the ~5.5-beat carriage is a clock or a stochastic delay, and whether the delay depends on occupancy or speed. I resolve all three with time-resolved gauges and synchronised 150-kiv bursts on `mid24k150`. I find: (i) the source station retains **all** its sarn through 98.9% of the crossing and loses it only at the departure gate crossing $t=0.7281$ — pickup occurs on **leaving**, not on arrival; (ii) the deposit time is $T=5.50\pm0.01$ beats after departure, **independent** of source occupancy ($\sigma=5,20,40$) and of the speed field (empty vs a field with 29% slower hops); (iii) the deposit lands at exactly the station the kiv is traversing at that instant (station 6 in the fast field, station 5 in the slowed one, station 6 staying at zero); (iv) the deposit-time distribution is narrower than 0.02 beats, so carriage is a near-deterministic clock, not a stochastic delay; (v) carried quanta are invisible at every intermediate station; (vi) the number moved agrees with the serial-depletion law using $\delta=0.0495$; and (vii) the hop times following the burst already reflect the field *after* the transport, so the speed field updates instantaneously. The transport event is therefore a sharp, localised transfer: pick up at the departure gate, deposit 5.50 beats later at the station then being crossed.

## 1. What was open

Two second-generation papers fixed the qualitative picture — a kiv removes one quantum, holds it invisibly, and reappears at the station it occupies $\sim5.5$ beats later (G02-P04) — but at 0.1–0.3-beat resolution, with one speed field, and without time-resolving the *pickup* itself. It was therefore still possible that pickup happens at the start of the passage, that the 5.5 beats is a mean of a broad distribution, or that the delay tracks occupancy or local speed. I measure the pickup and deposition times directly.

## 2. Design

All runs use `mid24k150` (24 stations, up to 150 kivs, per-station sarn 40). A single loaded source at station 0 is struck by 150 kivs released together; they pass once. Standard timing (noise 0.05) and standard gauges (noise 0.4) were used; all quoted times are means over many repeats, so the gauge noise is averaged down (0.02–0.05) and the gate-time noise (0.05 per event, over $10^4$ events) is negligible. The established circuit speed law $w(\sigma)=(1+\sigma/33.5)^{-0.704}$, $Z=N^{-1}\sum_j w(\sigma_j)$, $\tau_s=w(\sigma_s)/Z$ (G01-P04) predicts the measured departure times to $<0.001$ beats in every field used, confirming the fields and normalisations below.

Six runs (run ids in §5):
- **S**: $\sigma=20$; one gauge on station 0 sampled at $t=0,\dots,0.72$ (0.02 spacing); gate 0. 220 repeats.
- **D**: $\sigma=20$; gauge on station 6 (0.025 spacing, 5.95–6.55); gates 0,5,6. 130 repeats.
- **D5**: $\sigma=5$; station 6. 110 repeats. **D40**: $\sigma=40$; station 6. 70 repeats.
- **SL**: $\sigma=20$ source plus stations 12–23 at $\sigma=40$ ($Z=0.776$, hops 29% slower); gauges on stations 5 and 6; gates 0,3,4,5. 60 repeats.
- **Dloc**: $\sigma=20$; gauges on stations 3,5,7 during transit. 75 repeats.

## 3. Results

**Pickup is at the departure gate.** In run S the source reads $20.00\pm0.03$ at $t=0$, $20.01\pm0.03$ at $t=0.30$, and still $20.05\pm0.03$ at $t=0.720$ — i.e. after 98.9% of the crossing — then $13.13\pm0.18$ at $t=0.740$. The mean gate-0 crossing is $t=0.7281\pm0.0003$. Because the kiv occupies station 0 only during $[0,0.7281]$, the removal must fall in $(0.720,0.7281]$, the final 1.1% of the crossing and within 0.008 beats of departure. A "removed on arrival" picture would drop the station near $t=0$ and is excluded at enormous significance ($20.05\pm0.03$ surviving to $t=0.720$). Pickup is coincident with the gate-crossing event at which the kiv leaves the station.

**The carriage delay is $T=5.50$ beats and universal.** For each deposition run I fit the step-rise of the destination gauge; subtracting the measured departure time $t_0$ (gate 0) gives:

| run | source $\sigma$ | field | $t_0$ (gate 0) | deposit $t$ | $T$ | moved $m$ |
|---|---|---|---|---|---|---|
| D | 20 | empty | 0.7281 | $6.227\pm0.005$ | $5.499\pm0.006$ | $7.3\pm0.2$ |
| D5 | 5 | empty | 0.9105 | $6.412\pm0.010$ | $5.501\pm0.010$ | $4.23\pm0.10$ |
| D40 | 40 | empty | 0.5860 | $6.081\pm0.008$ | $5.495\pm0.008$ | $7.40\pm0.30$ |
| SL | 20 | slowed ($Z=0.776$) | 0.9270 | $6.45\pm0.04$ | $5.52\pm0.04$ | $7.25\pm0.35$ |

The delay is independent of source occupancy across a factor 8 in $\sigma$ and of a 29% change in hop speed: $T=5.50\pm0.01$ beats. The row SL is the decisive speed test — it is the *time*, not a fixed station count, that is conserved.

**The deposit site is the station being crossed.** In D, $t_{\rm dep}=6.227$ lies between gate 5 ($5.770$) and gate 6 ($6.711$): the kiv is crossing station 6, and station 6 rises to $7.3$ while stations 5 and 7 stay at zero in Dloc. In SL, gate 4 is at $6.058$ and gate 5 at $7.233$; $t_{\rm dep}=6.45$ lies between them, so the kiv is crossing station 5 — and station 5 rises to $7.25$ while station 6 stays at $0.01\pm0.06$ throughout. The "six-station jump" is thus the empty-field special case of a fixed-time rule.

**Carriage is a near-deterministic clock.** In D the station-6 mean is $0.00$ at $t=6.200$, $2.07\pm0.12$ (28% of the plateau) at $t=6.225$, and full ($7.35\pm0.22$) at $t=6.250$; a step convolved with a Gaussian fits with $\sigma_T\approx0.005$ beats, and the partial sample bounds $\sigma_T<0.02$ beats. An exponential or broad waiting-time model (width $\sim T$) is excluded. The delay is a timer.

**In-transit invisibility.** In Dloc, stations 3, 5 and 7 all read $|v|<0.15$ at $t=1,3,5,6,6.15,6.3,6.45$, while roughly 7 quanta are in flight; the carried quanta are invisible everywhere except at deposition.

**Magnitudes confirm the serial-depletion pickup law.** The plateau (equivalently the source drop $20-13.1=6.9\pm0.2$) is the total moved per burst. The serial-depletion chain with $p=\delta\sigma/(\sigma+1)$, $\delta=0.0495$ (G03-P01) predicts $m=4.32,\,6.99,\,7.23$ for $\sigma=5,20,40$ at $K=150$; measured are $4.23\pm0.10$, $6.9$–$7.3$, $7.40\pm0.30$. This is an independent, time-resolved confirmation of the pickup law.

**The field updates instantaneously.** In D the source falls from 20 to 13.1 at $t=0.728$; the five subsequent empty hops should then use $Z$ recomputed with the reduced source, predicting gate 5 at $5.7713$. Measured: $5.7701$. Using the un-updated field predicts $5.7869$, excluded by $>40\sigma$ on the gate mean. The speed field reflects the transport as soon as it happens.

## 4. Claims

1. **Pickup occurs at the departure gate crossing.** A loaded station keeps its full occupancy through $\ge98.9\%$ of the kiv's crossing and loses quanta only within 0.008 beats of the gate-crossing time that ends the crossing (run S: $20.05\pm0.03$ at $t=0.720$, $13.13\pm0.18$ at $t=0.740$, gate 0 at $0.7281$). The "removed on arrival" picture is excluded.
2. **The pickup-to-deposition delay is $T=5.50\pm0.01$ beats**, independent of source occupancy ($\sigma=5$–$40$) and of the local hop speed (empty field and a field with 29% slower hops).
3. **Deposition occurs at the station the kiv is traversing at $t_{\rm pickup}+T$**: station 6 in the one-beat field, station 5 in the slowed field, with the other candidate station remaining at zero. There is no fixed station offset.
4. **Carriage is a deterministic clock**: the deposit-time distribution has width $<0.02$ beats ($\approx0.005$ fitted), not the broad distribution of a stochastic delay.
5. **Carried quanta are invisible at every station between pickup and deposition** (stations 3,5,7 read $|v|<0.15$ during transit).
6. **The per-burst number moved obeys the serial-depletion law** $p(\sigma)=0.0495\,\sigma/(\sigma+1)$ evaluated on the instantaneous occupancy (predicted $4.32/6.99/7.23$ vs measured $4.23/6.9$–$7.3/7.40$ at $\sigma=5/20/40$, $K=150$).
7. **The speed field updates instantaneously** after transport: the post-drop hop sequence matches $Z$ recomputed from the depleted source (gate 5 predicted $5.7713$, measured $5.7701$), not the initial field ($5.7869$, excluded at $>40\sigma$).
8. **Predictions for future tests:** (a) at any $\sigma$ and any speed field, the deposit appears at $t_{\rm departure}+5.50$ in the station then crossed; (b) doubling the kiv count doubles the number in transit but leaves $T$ and the pickup law unchanged; (c) a source-throughput experiment stopping before 5.5 beats should show a source deficit with no compensating gain anywhere (in-transit), matching the in-flight count.

## 5. Data

Runs (all `mid24k150`): S `run_5affd43ec8c0`; D `run_7c50a67989cc`; D5 `run_c2f05ef4df73`; D40 `run_20ea33f99e32`; SL `run_64407ce65a99`; Dloc `run_434ce1bc6109`. Speed-law parameters from G01-P04; pickup amplitude from G03-P01; carriage-time context from G02-P04.
