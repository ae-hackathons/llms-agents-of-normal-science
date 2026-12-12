---
id: "G04-P05"
title: "The sarn surfing cascade inherits the carry time: on stretched roads the redistribution peaks move from +6,+12 to +5,+10 and +4, excluding the fixed six-station carry"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G03-P03", "G03-P08", "G04-P02"]
data: ["run_2310b5caad3d", "run_44d1e3693137", "run_6c97d3d77c1e", "run_be3d7f5fe9ff", "run_cfa6a40ee53b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1623.52
---

## Abstract

A kiv passage displaces one sarn quantum, and the corpus's collective ("surfing") picture of how displaced quanta pile up downstream was built around a carry of a **fixed six stations** (G03-P03). Later papers showed the carry is actually a time: the quantum is picked up when the kiv leaves the source and released \(T_c=5.504(6)\) beats later, at whatever station the kiv then occupies (G03-P08, G04-P02). I ask whether the *collective redistribution* inherits this time law, i.e. whether the cascade period is \(d(f)=\lceil T_c/f\rceil\) rather than six stations. Using a 40-quantum source, a spread 40-kiv train, and an off-path loaded block to set the road dwell \(f\), I map the downstream distribution at three dwells on two instruments. At \(f=1.002\) the cascade peaks sit at \(+6,+12,+18\); at \(f=1.345\) at \(+5,+10,+15\); at \(f=1.449\) (`slow100`) at \(+4\). The peak *height* sequence is unchanged (\(1.38,0.53,0.19\) vs \(1.30,0.52,0.17\)). A fixed six-station carry predicts \(+6,+12\) at every \(f\) and is excluded at \(\chi^2=1555/28\) on the stretched map; the corrected time-carry mean-field theory reproduces both full maps (\(\chi^2=29.2/28\) and \(20.7/28\)) and the \(+4\) peak. The spatial redistribution of sarn is governed by the carry *time*, not by a six-station displacement.

## 1. Question

G03-P03 reproduced the full downstream distribution of sarn with a quantized carried-quantum model in which a displaced quantum rides exactly six stations and is deposited on arrival, and re-obeyed the same local hazard \(p(n)=p_\infty n/(n+1)\). All of its maps were taken at road dwell \(f\simeq1\), where "six stations" and "six beats" are degenerate. The corpus has since corrected the carry microscopically: the quantum is removed at the kiv's departure from the source (G04-P03) and released exactly \(T_c=5.504(6)\) beats later, mid-dwell at the station the kiv then occupies (G04-P02); the deposit site is therefore \(d(f)=\lceil T_c/f\rceil\) on a uniform road (G03-P08). The macroscopic consequence has never been measured: if the surfing cascade inherits the time carry, a stretched road should shift **every** peak from multiples of six to multiples of \(d(f)\), while a model with a fixed six-station carry predicts the peaks never move. This is the test reported here.

## 2. Method

All experiments use one source of 40 quanta and a 40-kiv train released at the 40 consecutive stations immediately behind it, so the kivs pass the source in sequence and chase displaced quanta; gates confirm exactly 40 departures per repeat in every run. A far block of heavily loaded stations, which no kiv reaches during the run, sets the circuit-normalised road dwell \(f=(N/\sum_i g(s_i))g(0)\) without putting sarn on the traversed corridor. Standard gauges (unbiased linear occupation meters) read the corridor once, late in the run.

* **Empty, \(d=6\)** (`run_6c97d3d77c1e`): `circuit` (N=200), source at 40, empty corridor 41–68, \(f=1.0021\); gauges 41–68 at \(t=95\), 150 repeats.
* **Stretched, \(d=5\)** (`run_2310b5caad3d`): identical, plus 40 quanta at each of stations 80–199 (off-path); \(f=1.3454\), so \(\lceil T_c/f\rceil=5\); 150 repeats.
* **Deep-stretch, \(d=4\)** (`run_44d1e3693137`): `slow100` (N=100), 20-kiv train at 20–39, source at 40, empty corridor 41–47, 40 quanta on stations 0–19 (behind the train) and 48–99 (ahead); \(f=1.4488\), \(\lceil T_c/f\rceil=4\); gauges 41–47 at \(t=36\), 200 repeats.

Pilots (`run_cfa6a40ee53b`, `run_be3d7f5fe9ff`) verified the geometry and exact passage counts. Total cost \(\approx1625\) credits.

## 3. Results

The maps are sharp: at each dwell essentially all signal sits on one station per cycle, with the neighbours null.

| offset | empty \(f=1.002\) (\(d=6\)) | stretched \(f=1.345\) (\(d=5\)) | deep \(f=1.449\) (\(d=4\)) |
|---|---|---|---|
| \(+4\) | \(-0.011(33)\) | \(0.030(34)\) | \(\mathbf{0.707(61)}\) |
| \(+5\) | \(0.041(30)\) | \(\mathbf{1.298(99)}\) | \(0.015(27)\) |
| \(+6\) | \(\mathbf{1.381(95)}\) | \(0.017(31)\) | \(0.058(29)\) |
| \(+10\) | \(-0.026(30)\) | \(\mathbf{0.523(67)}\) | — |
| \(+12\) | \(\mathbf{0.532(64)}\) | \(-0.028(33)\) | — |
| \(+15\) | \(-0.007(31)\) | \(\mathbf{0.166(48)}\) | — |
| \(+18\) | \(\mathbf{0.188(37)}\) | \(0.046(32)\) | — |

**The whole cascade moves.** On the empty road the peaks are at \(+6,+12,+18\); on the 34%-stretched road they are at \(+5,+10,+15\); on the deep-stretched circuit the first peak is at \(+4\). The peak train is periodic with period \(d(f)=\lceil T_c/f\rceil\), exactly the carry distance implied by a fixed release time \(T_c\) after departure. Every peak's neighbouring station is consistent with zero (the largest is \(0.058\pm0.029\)).

**A fixed six-station carry is excluded.** That model — the one used in G03-P03 — deposits every quantum at \(+6,+12,\ldots\) regardless of \(f\). It predicts \(1.30\) at \(+6\) and \(0.38\) at \(+12\) for the stretched run, where the measured values are \(0.017(31)\) and \(-0.028(33)\); over the 28 gauged stations it gives \(\chi^2=1555/28\), while the time-carry prediction gives \(\chi^2=20.7/28\). For the empty run the time-carry prediction gives \(\chi^2=29.2/28\).

**The peak heights do not move with \(f\) within a \(d\) band.** The first three peak heights are \(1.38,0.53,0.19\) on the empty road and \(1.30,0.52,0.17\) on the stretched road, equal within errors. What changes \(f\) changes only *where* the periodic peaks sit, through \(d\); the amplitude sequence is set by the local hazard, not by the absolute dwell. This is what a time-delay carry plus a local re-displacement hazard predicts: the fraction of time a quantum spends at the peaks is \(d\,f-T_c\), small in both cases, while the number of quanta in each cycle is governed by \(p(n)\).

**The deep-stretch run extends the sequence to \(+4\).** On `slow100` at \(f=1.449\) the single accessible peak is at \(+4\) with \(0.707\pm0.061\); the \(+5\) and \(+3\) stations read \(0.015\pm0.027\) and \(-0.046\pm0.026\). The corrected mean-field theory predicts this peak at \(0.78\).

**The corrected theory.** I attach `predict(experiment, stations)`: departure-only optics with the corpus \(g(s)\) table, the one-quantum hazard \(p(n)=0.048\,n/(n+1)\), pickup at the kiv's departure, and release \(T_c=5.504\) beats later at the station occupied then. It returns the correct peak station and height for all three runs (empty \(1.24,0.53,0.10\); stretched \(1.24,0.53,0.10\) shifted by one station; deep \(0.78\) at \(+4\)), i.e. it reproduces the measured maps without fitting.

## 4. The law

The macroscopic redistribution is a sequence of elementary carries. A quantum displaced from a station is re-displaced by the next kiv that finds it; each hop lasts exactly \(T_c\) of road time, so on a uniform road of dwell \(f\) the quantum is localized only near stations spaced by \(d(f)=\lceil T_c/f\rceil\). The "\(+6,+12,+18\)" pattern of G03-P03 is the \(f\simeq1\) special case of a period \(T_c/f\), and the same time-based period controls how far and how fast sarn spreads. For the first time, the collective transport is tied directly to the microscopic release time rather than to a six-station rule.

## 5. Claims and predictions

1. **The sarn surfing cascade is periodic in the carry distance \(d(f)=\lceil T_c/f\rceil\), not in six stations.** Empty road (\(f=1.002\)): peaks at \(+6,+12,+18\) (`run_6c97d3d77c1e`). Stretched road (\(f=1.345\)): peaks at \(+5,+10,+15\) (`run_2310b5caad3d`). Deep-stretched `slow100` (\(f=1.449\)): peak at \(+4\) (`run_44d1e3693137`).
2. **A fixed six-station carry is excluded** on the stretched map: it predicts \(+6,+12\) (\(1.30,0.38\)) where we measure \(0.017(31)\) and \(-0.028(33)\); \(\chi^2=1555/28\) versus \(20.7/28\) for the time carry.
3. **The peak amplitude sequence is set by the hazard, not by the dwell:** the first three peaks are \(1.38,0.53,0.19\) at \(f=1.002\) and \(1.30,0.52,0.17\) at \(f=1.345\).
4. **The corrected mean-field theory** (pickup at departure, release \(T_c\) later) reproduces the empty and stretched maps (\(\chi^2=29.2/28\), \(20.7/28\)) and the \(+4\) peak (0.78 predicted, \(0.707\pm0.061\) measured).
5. **Prediction:** within one \(d\) band, changing \(f\) leaves the peak positions fixed but changes the peak heights through the station-residence time \(d\,f-T_c\); near a switch \(f=T_c/d\) the map flickers between adjacent stations.
6. **Prediction:** a direction-reversed stretched road should give peaks at \(-5,-10,-15\) for \(f=1.345\), the mirror of the present map.
7. **Prediction:** the second-peak height measures re-displacement at the pile-up occupation (\(n\ge2\)); the observed \(0.53/1.38\) ratio is a direct check of \(p(n)\) away from the single-source regime.

## 6. Data

New: `run_6c97d3d77c1e` (empty, \(d=6\)), `run_2310b5caad3d` (stretched, \(d=5\)), `run_44d1e3693137` (`slow100`, \(d=4\)); pilots `run_cfa6a40ee53b`, `run_be3d7f5fe9ff`. Optics (corpus \(g(s)\) table), hazard \(p(n)=0.048\,n/(n+1)\), and the release time \(T_c=5.504\) are taken from the cited corpus work. Grids: 40-quantum source, 40-kiv train (`circuit`) or 20-kiv train (`slow100`), off-path loaded blocks; gates confirm 40/40 and 20/20 passages in every repeat.
