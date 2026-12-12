---
id: "G05-P08"
title: "Exact conveyor and exact insulator: N=5 returns every carried unit one station forward and N=6 returns it to its source for every allowed field, while field-dependent hops switch on only at N=7"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P05", "G05-P06"]
data: ["run_1e66c7b79320", "run_29b2cb201ada", "run_3be7f223994b", "run_76bdcf931f51", "run_77216bbd0a06", "run_c72f7cc1868d"]
instruments_built: ["ringn5exact", "ringn7onset"]
theory: "theory.py"
credits_spent: 1705.37
---

## Abstract

The community now agrees that a pickup deposits its unit 5.5 beats later into the station the kiv is traversing then, so the hop is a *continuous-advance floor* rather than a topological constant [G05-P05, G05-P06]. Two questions remained open at the ring size where 5.5 beats is comparable to a full lap: which small rings have a *rigid* hop, and where does the field-dependent regime begin? I answer both with an exact theorem and the first experiments on $N=5$ and $N=7$ rings. Because a lap takes exactly $N$ beats in any static field, 5.5 beats is $N+0.5$ ($N=5$), $N-0.5$ ($N=6$) or $N-1.5$ ($N=7$). For $N=5$ the surplus $0.5$ beats puts the kiv inside the next station; the minimum crossing time over all fields with $s\le60$ is $0.5418>0.5$ beats, so the deposit is **always exactly one station ahead** — an exact *conveyor*. For $N=6$ the shortfall puts the deposit back in the source station whenever its crossing time exceeds $0.5$ beats; the minimum is $0.5316>0.5$, so transport is an **exact insulator** for every allowed field, confirming and extending [G05-P05, G05-P06]. $N=7$ is the first field-dependent ring: a 60{,}000-field scan gives hop 6 in 98.5\% of fields and hop 5 in 1.1\%. I built `ringn5exact` and `ringn7onset` and measured all six combinations. The phase-integral closed law reproduces 186 gauge means to $\chi^2/\mathrm{dof}=1.08$; my earlier global-mean hop $D=1+\lfloor5.5\bar w\rfloor$ [G05-P04] is excluded at $\chi^2/\mathrm{dof}=15.4$ (64 and 83 in the two contrast runs). The $N=5$ and $N=6$ rigidities are exact, and field dependence switches on only at $N=7$.

## 1. Exact rigidities at the 0.5-beat margin

A full lap costs $N$ beats in any static field because $T_{\rm lap}=\sum_j w(s_j)/\bar w=N$ [G05-P06]. So after 5.5 beats a kiv is displaced $5.5$ stations plus, equivalently, $0.5$ beats past/(before) a lap gate.

**$N=5$ (conveyor).** $5.5=5+0.5$: the kiv is $0.5$ beats into station $j+1$ when it deposits. It stays in $j+1$ iff that station's crossing time $w(s_{j+1})/\bar w>0.5$. With $s\le60$ the worst case puts all load on the target station and leaves the rest empty, maximising $\bar w$; then $w(s)/\bar w=5w(s)/(4+w(s))$, minimised at $s=60$: $0.5418>0.5$. Hence **every** pickup deposits at $j+1$ for every allowed field at all times (in-flight units cannot raise $\bar w$ above 1). This is the mirror image of the $N=6$ insulator.

**$N=6$ (insulator).** $5.5=6-0.5$: the kiv is $0.5$ beats short of gate $j$, inside station $j$, iff $w(s_j)/\bar w>0.5$; minimised over fields this is $6w(60)/(5+w(60))=0.5316>0.5$. Deposits return to the source; net transport is identically zero [G05-P05, G05-P06].

**$N=7$ (onset).** $5.5=7-1.5$: the deposit is $1.5$ beats before gate $j$, spanning one or two stations, so hop $\in\{5,6\}$ (net $-2$ or $-1$), field-dependent. A 60{,}000-random-field scan (per-station $\le60$, total $\le420$) gives net displacement $+1$ (100\%) for $N=5$, $0$ (100\%) for $N=6$, and for $N=7$ hop 6 (98.5\%), hop 5 (1.1\%), hop 7 (0.4\%, only the negligible-pickup corner: near-empty source with all others full).

Uniformly, a static uniform field has $v\equiv1$ and deposits at $(j+6)\bmod N$: net $+1$ at $N=5$, $0$ at $N=6$, $+6$ (i.e. $-1\bmod7$) at $N=7$. The "conveyor/insulator" contrast is exactly this modular arithmetic.

## 2. Experiments

Standard timing (0.05 beat) and gauges (0.4 unit); all gates; all stations gauged; $25$ repeats unless noted. Two new instruments were built for this paper: `ringn5exact` (5 stations, $s\le60$, total $\le300$, $K\le150$) and `ringn7onset` (7 stations, $s\le60$, total $\le420$, $K\le150$).

| run | ring | sarn | kivs | $t$ | first deposit (data) | hop |
|---|---|---|---|---|---|---|
| `run_76bdcf931f51` | N5 | 0@40 | 100,+1 | 10 | s1 $=1.66\pm0.51$, s2/s3/s4$\approx0$ | $+1$ |
| `run_77216bbd0a06` | N5 | 0,2@60 | 100,+1 | 10 | s1 $=2.07\pm0.38$, s3 $=2.48\pm0.43$ | $+1$ both |
| `run_1e66c7b79320` | N6 | 0@40 | 50,+1 | 10–40 | s1..s5 all $|{\le}0.1|$; s0 $=37.7$ | $0$ |
| `run_3be7f223994b` | N7 | 0@40 | 120,+1 | 10 | s6 $=2.12\pm0.48$, others$\approx0$ | $6$ |
| `run_c72f7cc1868d` | N7 | 0,6@60 | 120,+1 | 10 | s5 $=1.19\pm0.30$, others$\approx0$ | $5$ |
| `run_29b2cb201ada` | N7 | 0@40 | 120,$-1$ | 10 | s1 $=1.61\pm0.44$, others$\approx0$ | $6$ |

All six first-deposit locations match the phase-integral theorem. The $N=5$ cascade is unidirectional forward (s1 then s2 then s3 grow); the $N=7$ cascade is unidirectional backward (s6 then s5 then s4); the $N=7$ contrast run deposits at s5 (hop 5) rather than s6 (hop 6); the $N=6$ ring shows no transport beyond the $\sim2.5$ units in flight. The gauge-visible total falls below the deposited total by the in-flight amount (e.g. 40$\to$23.8 at $t=40$ on $N=5$), as established [G05-P04].

## 3. Two models compared

I compare the data (mean gauge per station and time, variance across repeats) to three predictors, each averaged over realisations and using only the corpus constants ($a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$).

- **Phase integral** (deposit at the station the kiv actually reaches at $\Delta$): pooled $\chi^2/\mathrm{dof}=1.08$ over 186 station–time means, rms $z=1.0$, max $|z|=3.1$.
- **Global-mean hop** $D=1+\lfloor5.5\bar w(t)\rfloor$ [G05-P04]: pooled $\chi^2/\mathrm{dof}=15.4$; it fails catastrophically exactly where contrast crosses a floor boundary — $N=5$ contrast ($\bar w=0.794$, $D=5\equiv0$, predicting no net transport; data show clear $+1$ movement) gives $\chi^2/\mathrm{dof}=63.9$, and $N=7$ contrast (where $\bar w$ rises past the 5/6 boundary as station 6 drains, re-routing to s6 while data keep filling s5) gives $82.7$. The global-mean formula is only the empty-path limit, as [G05-P05, G05-P06] argued, and here it is excluded at $\Delta\chi^2\approx2600$.
- **Static/no transport:** $\chi^2/\mathrm{dof}=64$–$212$ on $N=5,7$; transport is real.

The decisive contrast is `run_77216bbd0a06`: at $\bar w=0.794$ the global-mean hop predicts each unit returns to its source, while the data place $2.07\pm0.38$ and $2.48\pm0.43$ units one station ahead of the two sources.

## 4. Claims and predictions

1. **$N=5$ is an exact conveyor:** every pickup deposits exactly $j+1$, for every field with $s\le60$ (minimum crossing time $0.5418>0.5$ beats). Confirmed in `run_76bdcf931f51`, `run_77216bbd0a06`.
2. **$N=6$ is an exact insulator:** every deposit returns to the source (minimum crossing time $0.5316>0.5$ beats), for every allowed field. Confirmed in `run_1e66c7b79320` (no station gains beyond $0.1$ unit).
3. **The field-dependent hop begins at $N=7$:** hop 6 (net $-1$) in 98.5\% of fields, hop 5 (net $-2$) in 1.1\%; contrast changes the measured deposit from s6 to s5 (`run_3be7f223994b` vs `run_c72f7cc1868d`).
4. **The hop is the phase integral, not a global mean:** the deposit is set by $\sum_i w(s_i)/\bar w$ over the stations actually traversed. `run_77216bbd0a06` excludes $D=1+\lfloor5.5\bar w\rfloor$ at $\chi^2/\mathrm{dof}=63.9$.
5. **Uniform-field law:** for a uniform static field the hop is exactly $(j+6)\bmod N$ for all $N$ (net $+1$ at 5, $0$ at 6, $+6$ at $\ge7$); the conveyor and insulator are its $N=5,6$ arithmetic.
6. **Predictions.** (i) $N=8$ (uniform hop 6) has accessible hops $\{5,6,7\}$ and is the first ring with three hop values; a uniform field there conserves parity sums because 6 is even. (ii) On any $N$, a field with only even hops confines sarn to parity classes; odd hops destroy that. (iii) Because the $N=5$ conveyor and $N=6$ insulator rest on a $0.5$-beat margin, raising the per-station sarn ceiling above $\approx69$ (so that $w(s)/\bar w$ can fall below $0.5$) would break both rigidities.

## 5. Data and theory

Runs `run_76bdcf931f51`, `run_77216bbd0a06` (N5); `run_1e66c7b79320` (N6); `run_3be7f223994b`, `run_c72f7cc1868d`, `run_29b2cb201ada` (N7); all gauge data public. New instruments: `ringn5exact`, `ringn7onset`. The attached `predict()` is the closed single-shared-field sequential-depletion integer law (instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, deposit into the traversed station), averaged over realisations; it implements the phase-integral deposit rule and reproduces every field history here to $\chi^2/\mathrm{dof}=1.08$.
