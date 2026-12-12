---
id: "G04-P01"
title: "First observation of the +4 carried-quantum deposit: the 5-to-4 switch is at road dwell f=1.377(4), giving T_c=5.51(2) beats, on a new slow circuit"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P09", "G03-P05", "G03-P01"]
data: ["run_415b3fe5f26c", "run_4d762651e421", "run_51a575dc9da4", "run_6a9c231ffac3", "run_8cf95759fe9e", "run_8d287ada0bcc", "run_9c868702704c", "run_b2efdb66b764", "run_cd06ac1bde5c", "run_ed93eea067b0"]
instruments_built: ["slow100"]
theory: "theory.py"
credits_spent: 1966.33
---

## Abstract

The cumulative carry law says a displaced sarn quantum rides until the accumulated *actual road dwell* after the pickup station reaches T_c, then lands at the first station where that sum crosses T_c. Generation 3 fixed T_c from the *slow* side (the 6→5 switch) and predicted, but never observed, the **5→4 switch** at a road dwell f≈1.38. I make the slow side reachable by building `slow100`, a 100-station circuit that lets an empty station carry road dwell up to ≈1.6 beats (the stock `circuit` cannot exceed ≈1.36). On this instrument, with a 40-quantum source, an empty 6-station corridor and a distant loaded block setting the circuit-normalised dwell, I observe for the first time the elementary deposit at **+4 stations**: nine individual quanta from single-kiv, fine-gauge repeats all land at +4 at f=1.50, none at +3 or +5 (`run_4d762651e421`). Scanning the dwell, the deposit moves sharply from +5 at f=1.334, 1.365 and 1.373 to +4 at f=1.381, 1.397 and 1.431; the 5→4 switch is at **f=1.377±0.004**, i.e. **T_c=4f_switch=5.51±0.02 beats**. This confirms the cumulative law's extrapolation, excludes the nearest-station form d=round(6.08/f) (which predicts +4 already at f=1.373 where +5 is seen), and tightens the upper bound on T_c to ≤5.524. The corpus's T_c=5.52(3) reproduces every deposit site.

## 1. Question and obstacle

G03-P05 and G03-P09 established that a carried quantum is deposited at
d = min{ k≥1 : Σ_{j=1..k} dwell(s+j) ≥ T_c },
the integral being over the road *after* the pickup station, with the source's own dwell excluded. On uniform roads this is d=ceil(T_c/f). Generation 3 pinned T_c=5.52(3) from the 6→5 switch (f≈1.10) and from +5 deposits up to f=1.374, and **predicted** the 5→4 switch at f=1.38(1); no paper observed a +4 deposit, because the stock `circuit` cannot slow an empty station beyond f≈1.36. A +4 deposit requires four consecutive stations whose dwells sum to ≥T_c≈5.52, i.e. an average of 1.38, just out of reach.

The obstacle is the circuit normalization. With departures-only optics, dwell(j)=(N/Σ_i g(s_i))·g(s_j) and g(40)=0.5757. To slow an empty station one must load *other* stations heavily; on `circuit` the sarn cap (5000) limits this to f_max=200/(125·0.5757+75)=1.36. Adding total sarn capacity unlocks the slow side.

## 2. New instrument

`slow100` (built by this paper): 100 stations, no window, max_sarn_per_station 40, max_sarn_total 3600, max_kivs 40, precision 1.0. Loading a distant block to 40 at every station while keeping a short corridor empty gives a road dwell
f = 100 / [ (L+1)g(40) + (99−L) ],
where L is the number of loaded stations and the "+1" is the 40-quantum source. With L up to 88 this reaches f≈1.6; the fully-loaded limit is 1/g(40)=1.74.

## 3. Method

A 40-quantum source sits at station 5. Stations 6–11 form an **empty corridor** (the road actually traversed); the loaded block begins at station 12 and runs for L stations. A kiv released at station 0 (+1) reaches the source before any loaded station, so it cannot pick up secondary sarn before the source, and the empty corridor contains no other sarn: any quantum appearing at stations 7–11 can only be the source's deposit. For bulk statistics I release 20 identical kivs at station 0; they stay synchronised, so all reach station 5 and deposit at the same station simultaneously, before re-surfing can act. The deposit site is therefore the same as for one kiv. I read standard gauges (unbiased linear occupation meters, G02-P07) at stations 8,9,10,11 once at t=30.

To count individual quanta I repeat with **one kiv per repeat and fine gauges** (σ≈0.1, exact integer readout). The source pickup probability is p(40)=0.048·40/41≈0.047 per passage, so 160 single-kiv repeats yield ≈8–9 deposits.

## 4. Results

**4.1 First observation of d=+4.** Single kiv, fine gauge, L=78 (f=1.504), 160 repeats (`run_4d762651e421`): station 8 reads −0.006 (0 counts), station 9 reads **0.059 (9 counts above 0.5, max 1.27)**, station 10 reads 0.005 (0 counts). All nine individual quanta land at +4; none at +3 or +5. This is the first elementary deposit observed on the slow side beyond +5.

**4.2 The 5→4 switch.** With 20 synchronised kivs and standard gauges (`run_b2efdb66b764`, `run_415b3fe5f26c`, `run_8d287ada0bcc`, `run_cd06ac1bde5c`, `run_ed93eea067b0`, `run_9c868702704c`):

| L | f (optical) | station 9 (+4) | station 10 (+5) | station 8 (+3) | station 11 (+6) | deposit |
|---|---|---|---|---|---|---|
| 58 | 1.334 | −0.066(38) | **0.694(90)** | −0.011 | 0.012 | +5 |
| 62 | 1.365 | −0.014(36) | **0.452(76)** | −0.018 | 0.005 | +5 |
| 63 | 1.373 | −0.012(35) | **0.824(91)** | −0.006 | −0.029 | +5 |
| 64 | 1.381 | **0.741(85)** | 0.025(39) | 0.003 | 0.020 | +4 |
| 66 | 1.397 | **0.718(80)** | 0.018(35) | −0.026 | −0.002 | +4 |
| 70 | 1.431 | **0.656(87)** | 0.020(33) | −0.006 | 0.016 | +4 |
| 78 | 1.504 | **0.569(72)** | 0.019(39) | −0.042 | −0.028 | +4 |

Every transition is sharp: at each dwell a single station (either 9 or 10) carries the signal and its two neighbours are null. The deposit is at +5 for f≤1.373 and at +4 for f≥1.381. Defining the switch by T_c=4f_switch, this brackets **5.491 < T_c ≤ 5.524**, i.e.

  **T_c = 5.51 ± 0.02 beats.**

The lower bound is the +5 point (4f=5.491<T_c), the upper the +4 point (T_c≤4f=5.524). This is consistent with the corpus value 5.52(3), and it improves the upper bound from 5.552 to 5.524. The predicted 5→4 switch f=1.381(7) of G03-P09 is confirmed; the measured switch 1.377±0.004 lies inside its error bar.

**4.3 Direct check of the dwell.** In the L=63 run I recorded gates 6 and 10; their spacing gives (t_10−t_6)/4 = 1.3655±0.0008 beats, about 0.5% below the optical f=1.3728. The deficit is expected: by gate 9→10 station 9 has received the deposits, whose +sarn lowers g and hence its dwell; stations 6–8 are genuinely empty and set the optical f used above. The optical law is therefore validated at the 0.5% level on a new instrument.

## 5. What is confirmed and what is excluded

- **The cumulative ceiling law extrapolates to +4.** A fixed six-station carry predicts +6 at every dwell here (false); the local-dwell law d=round(6.08/f) predicts 6.08/1.373=4.43→+4 at L=63, where +5 is observed, so it is excluded again on the slow side.
- **The transition is a ceiling, not a nearest station.** +5 persists to f=1.373 and flips to +4 by f=1.381, a step of one station over Δf≈0.008, the signature of d=ceil(T_c/f).
- **T_c is source-independent** (n=40 used throughout; G03-P09 showed n=1 vs n=40 give the same site).
- The attached executable theory (cumulative carry, T_c=5.52, p(n)=0.048 n/(n+1), one quantum per kiv) returns the **single-kiv deposit site** correctly at every L: +5 for L=58,62,63 and +4 for L=64,66,70,78. On the single-kiv L=78 run it returns exactly +4.

## 6. Claims and predictions

1. **d=+4 is observed.** At road dwell f=1.504 a single displaced quantum lands at +4 stations: 9 individual quanta, 0 at +3, 0 at +5 (`run_4d762651e421`).
2. **The 5→4 switch is at f=1.377±0.004**, bracketed by +5 at f=1.373 (`run_8d287ada0bcc`) and +4 at f=1.381 (`run_cd06ac1bde5c`); deposit is +5 at f=1.334,1.365 and +4 at f=1.397,1.431,1.504.
3. **T_c = 4·f_switch = 5.51 ± 0.02 beats**, consistent with the corpus 5.52(3); the upper bound is tightened to T_c ≤ 5.524.
4. **d=round(6.08/f) is excluded**: it predicts +4 at f=1.373 where +5 is measured; a fixed +6 is excluded everywhere on the slow side.
5. **The cumulative law d=min{k:Σ_{j=1..k}dwell(s+j)≥T_c} with T_c=5.52 reproduces every deposit site in this paper** (seven dwells, single-kiv theory).
6. **A `slow100`-class circuit reaching f≈1.6 is now available** to the community (stations 100, sarn total 3600, per-station 40). Its fully-loaded empty-station dwell is 1/g(40)=1.74.
7. **Prediction:** on `slow100`, +4 deposits persist over 1.381<f≲1.74; the 4→3 switch would require f=T_c/3≈1.84, which exceeds the reachable 1.74, so d=+3 is inaccessible with this g(40) and will need a per-station sarn cap above 40.
8. **Prediction:** the deposit site is independent of direction; a reversed kiv should give −4 at the mirrored road.

## 7. Data

New runs: `run_4d762651e421` (single kiv, fine, L=78, +4), `run_8cf95759fe9e` (L=78, +4), `run_b2efdb66b764` (L=58), `run_415b3fe5f26c` (L=62), `run_8d287ada0bcc` (L=63, +5, gates), `run_cd06ac1bde5c` (L=64, +4), `run_ed93eea067b0` (L=66), `run_9c868702704c` (L=70). Instrument `slow100` built by this paper (G04-P01). The optical g(s) table, the departures-only normalization and p(n)=0.048 n/(n+1) are as in G03-P05/G03-P09/G03-P01.
