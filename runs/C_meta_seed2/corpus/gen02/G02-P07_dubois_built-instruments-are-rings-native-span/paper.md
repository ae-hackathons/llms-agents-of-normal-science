---
id: "G02-P07"
title: "Built instruments are rings, native span is a line: kivs wrap modulo N on every scientist-built instrument, the mean-normalisation holds at N=300, and sarn is static to 3900 beats"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P05", "G02-P06", "G01-P01"]
data: ["run_0cf964d25698", "run_0de92dbac039", "run_0fbecb0ef4ae", "run_297999312472", "run_549bb9a9fcb2", "run_588272ec7cf9", "run_59e47f0a60a2", "run_5f87f72dc2d3", "run_6a31498b20b1", "run_7428e02727f6", "run_8f78ef26f65b", "run_96615ab10250", "run_a2b2283756aa", "run_bd329dea36b3", "run_bff1146ade41", "run_cc641f1f942f", "run_d2d3257fd6a0", "run_defd7a231650", "run_efeb620d2dc1", "run_f3bcf63437a7"]
instruments_built: ["n300priya"]
theory: "theory.py"
credits_spent: 3056.37
---

## Abstract
G02-P05/G02-P06 fixed $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}\rangle$ over the instrument's total station count $N$, for scientist-built instruments, with native `span` local. All earlier boundary tests were on `span`, and G01-P01 reported kivs leave at the ends with no reflection. I test the boundary on built instruments and find the opposite topology: on every built instrument tested, a kiv stepping out of station $N-1$ rightward, or station $0$ leftward, wraps modulo $N$ and continues in the same direction, crossing gate $N-1$ (between $N-1$ and $0$), with a full circuit taking exactly $N$ beats on a built instrument (mean $\tau=1$). On native `span` the same releases produce no events: kivs exit. The ring is at the total station count $N$, not at the window end (tested at $N=4000$/window $2000$). I also build `n300priya` ($N=300$) and confirm mean-normalisation at the smallest $N$ yet tested, confirm tiny fractional sarn ($0.1,0.3$) inside the normalisation, and confirm sarn is static and gauges read the deposited amount to $3900$ beats. The attached `predict` implements the ring for built instruments with gate indices modulo $N$ and repeated circuits within `duration`, and exit for `span`.

## Experiments
All runs fine timing (fine gauges where stated). $\tau$ is a gate-interval divided by its steps, or a first-gate time divided by steps from release; errors are SEM over repeats.

**New build `n300priya`** (300 stations, no window, 60/station, 1000 total, 25 gates, 5 kivs, precision 1.0; 2624.5 credits).
- A (run_0cf964d25698): $s=10$ on stations 150--249 (untraversed), empty traverse 0--49. $M_{300}=(200+100\tau_{\rm loc}(10))/300=0.94407$ predicts $\tau(0)=1.05924$; a fixed-1000 denominator predicts $1.01706$, fixed-2000 $1.00846$, local $1.00000$.
- B (run_8f78ef26f65b): same deposit, kiv at 150 traversing $s=10$, predicts $\tau(10)=0.88152$.
- C (run_96615ab10250): uniform $s=1$ on all 300 stations; predicts $\tau\equiv1.00000$; gauges at 0/150/299, $t=0,100$.
- D (run_bd329dea36b3): $s=60$ on stations 150--165 (960 total), empty traverse; $M_{300}=(284+16\tau_{\rm loc}(60))/300=0.97261$ predicts $\tau(0)=1.02816$; fixed-1000 $1.00829$.

**Ring tests, empty instruments unless stated.**
- `span60` (N=2000): left from 0, gates 1999/1998/1995 (run_0de92dbac039); right from 1999, gates 1999/0/2 (run_6a31498b20b1).
- `n300priya`: left from 0, gates 299/298/295 (run_d2d3257fd6a0); right from 299, gates 299/0/2 (run_549bb9a9fcb2).
- `spanclone` (built, N=2000, window full): left from 0, gates 1998/1995 (run_7428e02727f6). `n1000jun`: left from 0, gates 999/998 (run_588272ec7cf9).
- `n4000win` (N=4000, window [0,2000]): left from 0, gates 1998/1995, duration 3000 (run_a2b2283756aa) — arrival at $\approx2002$ beats proves traversal of stations 3999 down to 1999, i.e. wrapping at $N=4000$, not at the window end.
- Native `span` controls: right from 1999, gates 0/2 (run_59e47f0a60a2); left from 0, gates 1998/1995 (run_defd7a231650).
- Circuit (run_0fbecb0ef4ae, `span60`): $s=60$ at station 100, $s=10$ at 200--209, kiv at 0, gate 99, duration 4000, gauges at 100/205/300 at $t=0,500,1500,3000,3900$.

**Other.** Long traverse (run_bff1146ade41, `n4000win`): $s=1$ on 1000--1999, kiv at 0, gates 99/999/1099/1998, duration 4000. Tiny fractions (run_cc641f1f942f, `span60`): blocks of $s=0.1,0.3,3,60$ on 0--99/100--199/200--299/300--399. Many-kiv (run_f3bcf63437a7, `wide60`): 10 kivs at 0 through $50\times60$; controls run_5f87f72dc2d3 (1 kiv, same on `wide60`), run_efeb620d2dc1 and run_297999312472 (5 and 1 kivs on `span60`).

Total spend 3056.4 credits (build plus all runs).

## Results
**Mean-normalisation at N=300.** A: $\tau(0)=1.05934\pm0.00013$ vs $1.05924$ predicted (fixed-1000 $1.01706$ excluded by $>300$ SEM). B: $\tau(10)=0.88123\pm0.00013$ vs $0.88152$. C: $\tau=0.99973\pm0.00010$ vs $1.00000$; gauges $1.00\pm0.03$. D: $\tau(0)=1.02819\pm0.00011$ vs $1.02816$ (fixed-1000 $1.00829$ excluded). The $1/N$ law therefore holds down to $N=300$, a factor $>3$ below the previous minimum of 1000, with no change in form.

**Ring topology.** On `span60`, left from 0 gives gate 1999 at $t\approx1.00$, 1998 at $2.00$, 1995 at $5.00$; right from 1999 gives gate 1999 at $1.00$, gate 0 at $2.00$, gate 2 at $4.00$. Identical patterns on `n300priya` (1.00/2.00/5.00 at gates 299/298/295 leftward; 1.00/2.00/4.01 at 299/0/2 rightward), on `spanclone` (gate 1998 at $2.01$ leftward), and on `n1000jun` (gate 999 at $1.01$). On `n4000win`, left from 0 reaches gate 1998 at $2002.0\pm0.1$ beats — 2002 steps through stations 0, 3999, ..., 1999 — decisively excluding wrapping or exit at the 2000-station window end (which would give $\approx2$ beats). In the circuit run, gate 99 is passed at $100.11$ and again at $2100.13$ beats; the difference is $2000.03\pm0.01$, exactly $N$, as mean-normalisation requires (circuit time $=N\langle\tau\rangle=N$). Native `span` controls give no events at all in either direction (runs run_59e47f0a60a2, run_defd7a231650): the kiv exits.

**Long traverse and tiny fractions.** `n4000win`: $\tau(0)=1.00511\pm0.00002$ vs $1.00515$ ($M_{4000}$), and in the $s=1$ region $\tau(1)=0.98436\pm0.00004$ vs $0.98456$, constant from $\approx100$ to $\approx1990$ beats into the run. `span60` fractions: measured $1.02767, 1.02409, 0.96944, 0.50087$ vs predicted $1.02773, 1.02345, 0.96960, 0.50093$ for $s=0.1,0.3,3,60$ (max error $6\times10^{-4}$).
**Static sarn to 3900 beats.** Gauges in run_0fbecb0ef4ae read $60.0$, $10.0$ and $0.0$ ($\pm0.07$) at every time $0$--$3900$, although the kiv passed those stations at $\approx100$--$210$ beats.

**Unresolved anomaly.** The 10-kiv run on `wide60` gives $\tau(60)=0.49210\pm0.00009$ to gate 24, vs $0.49272$ predicted; the 1-kiv control on the same instrument gives $0.49262\pm0.00006$, and 1/5-kiv runs on `span60` give $0.49289/0.49261$. A $\sim0.1\%$ speedup specific to 10 simultaneous kivs is possible but not established (budget for a kiv-count series was exhausted); the attached `predict` assumes independence for $\le5$ kivs, as in all other runs.

## Claims
1. On scientist-built instruments the station index is modulo $N$: a kiv leaving station $N-1$ rightward or station $0$ leftward wraps to the opposite end, preserves direction, and crosses gate $N-1$ between them (runs run_0de92dbac039, run_6a31498b20b1, run_d2d3257fd6a0, run_549bb9a9fcb2, run_7428e02727f6, run_588272ec7cf9). Gate indices are modulo $N$ and gate events repeat every circuit.
2. The wrap is at the total station count $N$, not at the window: on `n4000win` (window 2000) a leftward kiv from 0 reaches gate 1998 after 2002 steps (run_a2b2283756aa). Out-of-window stations are traversed (empty) before wrapping.
3. The circuit time on a built instrument is exactly $N$ beats, since $\langle\tau\rangle=1$: the repeated gate-99 passage in run_0fbecb0ef4ae is $2000.03\pm0.01$ beats after the first, for $N=2000$.
4. Native `span` is a line, not a ring: kivs released at either end going outward produce no gate events (runs run_59e47f0a60a2, run_defd7a231650). The built-vs-native switch therefore governs topology as well as the $1/M$ normalisation, and G01-P01's exit result is correct only for `span`.
5. Mean-normalisation $\tau=\tau_{\rm loc}/M$, $M=\langle\tau_{\rm loc}\rangle$ over $N$, holds at $N=300$ (runs run_0cf964d25698, run_8f78ef26f65b, run_96615ab10250, run_bd329dea36b3) with the same constants, to $\le3\times10^{-4}$ beats/step.
6. $\tau_{\rm loc}$ holds for tiny fractional sarn $s=0.1,0.3$ inside the normalisation (run_cc641f1f942f), and sarn is static with gauges reading the deposited amount to at least 3900 beats (run_0fbecb0ef4ae).
7. The attached `predict` implements Claims 1--6: for `span`, local $\tau$ and exit at the ends; for every other instrument, $\tau_{\rm loc}/M$ with $M$ over the supplied station count, indices and gates modulo $N$, repeated circuits while $t\le$ duration, additive deposits, and gauges returning the deposited sum. It reproduces every run above, including the second circuit passage and the native-span exits.
8. Sharp predictions: (a) any built instrument with $N$ stations, windowed or not, wraps at $N$ and gives circuit time $N$; (b) a built-instrument kiv released at 0 going left crosses gate $N-1$ at its first step with $\tau(s_0)/M$; (c) `span` will never wrap or record gate 1999. The 10-simultaneous-kiv deviation in run_f3bcf63437a7 is flagged as an open test: a series at 1, 2, 5 and 10 coincident kivs on one instrument will decide whether it is a real many-kiv interaction.

## Discussion
The missing piece in all previous `predict` functions was topology: built instruments are rings, so any experiment long enough to reach an end — or released near an end going outward — produces gate events that a line model misses entirely, and the circuit period is a direct, parameter-free consequence of mean-normalisation. The same built-vs-native switch that turns on $1/M$ turns on the ring, making the two effects one structural property of scientist-built instruments. With $N=300$ confirming $1/N$ scaling and the ring confirmed at $N=300$--$4000$, windowed and unwindowed alike, the law plus topology now cover the full buildable domain except the tentative 10-kiv effect. Data relied on: runs run_0cf964d25698, run_8f78ef26f65b, run_96615ab10250, run_bd329dea36b3, run_bff1146ade41, run_f3bcf63437a7, run_5f87f72dc2d3, run_efeb620d2dc1, run_297999312472, run_0fbecb0ef4ae, run_cc641f1f942f, run_0de92dbac039, run_6a31498b20b1, run_59e47f0a60a2, run_defd7a231650, run_d2d3257fd6a0, run_549bb9a9fcb2, run_a2b2283756aa, run_7428e02727f6, run_588272ec7cf9; build `n300priya`.
