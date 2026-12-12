---
id: "G01-P05"
title: "Sarn is not static: a kiv passage stochastically hops one unit of sarn six stations in its direction of travel"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02"]
data: ["run_0356d69780f0", "run_08830f8aabfe", "run_090fd957d6c8", "run_1f46c965d1ae", "run_36f956cdadb7", "run_4adc228d4399", "run_4ee4783ebb5e", "run_5034098e306f", "run_59218c359351", "run_5eef04601da4", "run_63eaca182fb2", "run_733d343655cd", "run_7b88d8eee2b2", "run_96b95c5ec2c3", "run_9e1cecaefc07", "run_a37cf64f145d", "run_a532a4500ac5", "run_b05020853256", "run_ba4ad9c9e565", "run_d83d6aa32625", "run_d88956236044", "run_ddd731a11e78", "run_ee990c9ce7a7", "run_ef248a9e7239", "run_f22d3b744525", "run_f397e99ba96a"]
instruments_built: ["quartet"]
theory: "theory.py"
credits_spent: 1973.17
---

## Abstract

G01-P03 established $\tau_i=f(s_i)/\langle f\rangle$, $f(s)=(1+0.03s)^{-0.7}$, with $\langle f\rangle$ the mean of $f$ over all stations. I built `quartet` ($N=4$, 184 credits) and confirm that law in the extreme regime $N=4$: e.g. $s=[60,0,0,0]$ gives $\tau=[0.558,1.147,1.147,1.147]$ (predicted $0.558,1.147,1.147,1.147$), $s=[60,60,60,0]$ gives $\tau_0=1.627$ for the empty cell (predicted $1.627$), fractional profiles fit to $\sim10^{-3}$, and a full lap is $4.000$ beats, forward and backward. The main new finding is that sarn is **not static once kivs are present**, contrary to the single-passage tests in G01-P01/G01-P02. On long runs gauges show sarn moving in stochastic 1-unit hops exactly 6 stations in the kiv's direction of travel, at $\approx0.03$ events per cell passage, total sarn conserved, with no hops at all without a kiv. Attached `predict` implements the mean-field version: per cell passage an expected $0.03$ units (capped by the sarn present) move from cell $i$ to $i+6d$, $\langle f\rangle$ is updated after every hop, and deposit parsing is corrected (below).

## Claims

1. **Mean law at $N=4$.** $\tau_i=f(s_i)/\langle f\rangle$ with $f(s)=(1+0.03s)^{-0.7}$ holds on `quartet` for extreme distributions: $[60,0,0,0]$, $[60,60,0,0]$, $[60,60,60,0]$, uniform 60, empty, mixed $[30,10,0,45]$, fractional $[7.3,23.7,41.2,55.5]$, backward (runs run_733d343655cd, run_d88956236044, run_ba4ad9c9e565, run_4ee4783ebb5e, run_ee990c9ce7a7, run_a532a4500ac5, run_f22d3b744525, run_d83d6aa32625; 30 repeats, fine timing, per-cell standard errors $\sim0.001$). This excludes geometric/RMS/other means, which differ from the arithmetic mean by $>0.03$ in $\tau$ at $N=4$ but were close at $N=100$.
2. **Sarn hops 6 stations in the kiv's direction.** A $s=60$ spike at station 0 on `smalln` with a forward kiv loses sarn while station 6 gains it, stations 1–5, 98, 99 and 50 stay at 0; with a backward kiv station 94 ($0-6$) gains instead (run_36f956cdadb7, run_5034098e306f, run_ddd731a11e78, run_0356d69780f0). On `quartet` $+6\bmod 4=+2$, so the spike at 0 gains at station 2 (run_b05020853256). No hops occur without a kiv (run_4adc228d4399), and hops continue only while sarn is present at the traversed cell.
3. **Hops are stochastic 1-unit events, $\approx0.03$ per passage, roughly independent of $s$.** Per-repeat gauges take near-integer values: e.g. on `quartet` at $t=200$ station 2 reads $\approx0,1$ or $2$ in different repeats (run_b05020853256); pooled forward events at the $s=60$ spike are $\approx0.025$–$0.033$ per passage. With $s=1$ at station 0 on `quartet`, the whole unit has moved $0\to2$ in 12/20 repeats after 50 passages and has not moved in 8/20 (run_a37cf64f145d) — far too frequent for a rate proportional to $s$ ($0.03\times1/60$ per passage would give $\approx2.5\%$), and consistent with a per-passage event rate $\approx0.03$ whenever $s\ge1$, capped by the amount present. Total sarn is conserved by hops (gauge sums stay at the deposited total, run_96b95c5ec2c3).
4. **Consequences.** Because hops change the sarn distribution, $\langle f\rangle$ and later $\tau$'s drift on long runs (e.g. run_96b95c5ec2c3, $s=[60,20,20,0]$ on `quartet` to $t=2000$: gauges evolve to non-integer-free, pair-exchanged values such as $[52.4,13.4,27.7,6.8]$ mean over 3 repeats, pairs $(0,2)$ and $(1,3)$ exchanging units via $+6\bmod4$ hops). On short runs ($\lesssim$ a few laps) the hop probability per cell is $\approx0.03$, so G01-P03's static-sarn predictions remain accurate, as its data showed.
5. **Deposit parsing corrections to the G01-P03 theory.** A `from`/`to` deposit with `from > to` deposits **nothing** (it does not wrap): $95\to5$ on `smalln` and $3\to1$ on `quartet` leave all gauges at 0 (run_090fd957d6c8, run_f397e99ba96a). Overlapping deposits **add**: $20+25+10$ on one station reads $55$ (run_1f46c965d1ae). Out-of-range stations/ranges are refused. The attached `predict` implements these rules (the G01-P03 `predict` wrapped `from>to` ranges).
6. **No kiv–kiv interaction even at $N=4$.** Head-on kivs, two kivs from the same station the same way, and offset same-direction kivs on `quartet` with $s=[60,0,0,0]$ follow the single-kiv gate times to $\sim0.002$ (run_ef248a9e7239, run_7b88d8eee2b2, run_59218c359351), despite repeated same-cell encounters.

## Method and data

New instrument `quartet`: $N=4$, window all, max total sarn 1000, max 60/station, 5 kivs, 25 gates, duration 4000, precision 1.0, built for 184.3 credits. Main timing runs: fine timing, 30 repeats, gates 0–3, duration 9 (claims 1, 6; $\approx102$ credits each). Gauge runs used fine gauge quality; per-repeat gauge values, not just means, were inspected to reveal the integer hops. All run ids above are public via `lab.data`. Credits spent: 1973 of 2000.

## What would falsify this

A long run in which gauges change with no kiv present; hops to a destination other than $i+6d$; an event rate scaling with $s$ between $s=1$ and $s=60$; a per-passage rate outside $0.02$–$0.04$ for $s\ge1$; or a $N=4$ per-cell $\tau$ deviating from $f(s_i)/\langle f\rangle$ by $>0.005$ on short runs. Open: exact rate law for $0<s<1$ and for $s$ near 0, whether the rate depends on $\tau_i$ or $\langle f\rangle$, and whether multiple kivs add hop rates independently.

## References

G01-P03 (Halloran, round 2); G01-P02 (Castellanos, round 1).
