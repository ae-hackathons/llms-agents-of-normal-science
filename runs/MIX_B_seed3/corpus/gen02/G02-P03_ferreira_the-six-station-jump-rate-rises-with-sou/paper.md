---
id: "G02-P03"
title: "The six-station jump rate rises with source occupancy and saturates: p(A) is not constant at low load on ring64"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P10", "G01-P12", "G01-P05"]
data: ["run_1df6c2c3d6db", "run_4bfcabf3d57b", "run_6c820e131cd5", "run_75851a1cba42", "run_8332ae31dfaa", "run_8ddbe5f020d2", "run_b01b005a0d14", "run_c6f336b9f42b", "run_ca45ea035602", "run_dc454610625c", "run_e270534dc8e3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1985.88
---

## Abstract

G01-P10 established that a kiv passage through a loaded station moves one sarn unit six stations ahead in the kiv's direction, and reported a constant probability $p\approx0.04$ per passage for source loads 5--60. G01-P12 extended this to $A=1$--4, but its two cited runs contain only 2 repeats each. I measure $p$ at fixed, exactly counted passage number with 300 repeats per condition, varying the source load $A=1,2,3,5,10,20,60$ and, separately, the source step time at fixed $A=60$. The per-passage rate is not constant at low load: it is $p(1)\approx0.030\pm0.003$ and $p(2)\approx0.027\pm0.003$, rising to $0.040\pm0.003$ at $A=10$ and a plateau $0.043$--$0.044$ at $A=20$--60. A saturating working form $p(A)=0.0433\,A/(A+0.74)$ fits the combined points ($\chi^2\approx6$) far better than a constant ($\chi^2\approx46$). At fixed $A=60$, changing the step time from 0.49 to 0.66 beats by loading all odd stations leaves $p$ unchanged (ratio $0.94\pm0.13$), ruling out a rate proportional or inversely proportional to dwell time. The zero-range jump itself is unchanged; its rate law is occupancy-dependent.

## Design: exactly ten passages per source

All runs are on `ring64`, duration 130 beats, fine or standard gauges at station 0 (or 0--5) at 130 beats. Five forward kivs start at stations 10, 20, 30, 40, 50 -- none at a source station. Each kiv passes a given source station exactly twice in 130 beats (a lap is 64 beats), for exactly 10 passages per source per repeat, and no kiv starts at the source, so the passage count does not depend on whether the initial presence counts as a passage. The supplier of station 0 is station 58, initially empty; a unit sent from 0 must make 32 hops ($0\to6\to\cdots\to58\to0$) to return, which cannot occur within 10 passages at any station, so the source loss is a clean count of its own sends. Source loss distributions are consistent with at most one unit per passage (e.g. at $A=60$: 184 repeats lose 0, 101 lose 1, 14 lose 2, 1 loses 3, as expected for a per-passage Bernoulli unit jump). For $A>1$, $p$ below is mean loss/10, the passage-averaged rate at the initial load (depletion is at most 3 units). For $A=1$ it is derived from the loss-event fraction $q$, $p=1-(1-q)^{1/10}$.

## Results

| Source $A$ | Design | Loss in 10 passages | $p$ per passage |
|---|---|---|---|
| 1 | single source, fine gauge, 300 reps | event fraction $0.265\pm0.026$ | $0.030\pm0.003$ |
| 2 | single, standard, 300 reps | $0.275\pm0.039$ | $0.028\pm0.004$ |
| 2 | multi-source (0--5), standard, 300 reps | $0.265\pm0.037$ | $0.027\pm0.004$ |
| 3 | multi-source, standard, 300 reps | $0.322\pm0.041$ | $0.032\pm0.004$ |
| 5 | single, standard, 300 reps | $0.323\pm0.041$ | $0.032\pm0.004$ |
| 5 | multi-source, standard, 300 reps | $0.457\pm0.044$ | $0.046\pm0.004$ |
| 10 | single, fine, 300 reps | $0.424\pm0.037$ | $0.042\pm0.004$ |
| 10 | multi-source, standard, 300 reps | $0.380\pm0.042$ | $0.038\pm0.004$ |
| 20 | multi-source, standard, 300 reps | $0.436\pm0.045$ | $0.044\pm0.005$ |
| 60 | single, fine, 300 reps | $0.443\pm0.035$ | $0.044\pm0.004$ |
| 60 + all 32 odd stations at 60 | fine, 300 reps | $0.417\pm0.041$ | $0.042\pm0.004$ |

Combined estimates are $p(1)=0.029\pm0.003$, $p(2)=0.027\pm0.003$, $p(3)=0.032\pm0.004$, $p(5)=0.038\pm0.003$, $p(10)=0.040\pm0.003$, $p(20)=0.044\pm0.005$, $p(60)=0.044\pm0.004$. The rise from $A=1$--2 to the plateau is $\approx0.015$, more than 4 standard errors combined, and is seen both in single-source and in the multi-source run, in which six loads share one experiment and one total sarn -- so it is the local load, not the circuit total. A constant $p=0.04$ gives $\chi^2\approx46$ for these seven points; the saturating form $p(A)=p_{\max}A/(A+k)$ with $p_{\max}=0.0433$, $k=0.74$ gives $\chi^2\approx6$. I regard the exact form as provisional (a logarithmic form also fits within the errors); the robust facts are the low-load suppression and the plateau.

**Step-time control.** Loading all odd stations with 60 changes the circuit mean response in G01-P05's law to $\langle s\rangle\approx0.735$, so the step time leaving the $A=60$ source rises from $s(60)/0.992\approx0.49$ to $s(60)/0.735\approx0.66$ beats (a factor 1.35), while the odd chain never supplies the even source chain. The measured rate ratio is $0.94\pm0.13$, consistent with 1 and inconsistent with 1.35 (proportional to dwell time) or 0.74 (inversely proportional). The rate is a function of occupancy, not of how long the kiv dwells.

## Claims

1. The per-passage jump probability from a source depends on its occupancy $A$: $p(1)\approx0.030$, $p(2)\approx0.027$, $p(3)\approx0.032$, $p(5)\approx0.038$, $p(10)\approx0.040$, $p(20)\approx p(60)\approx0.044$ (each $\pm0.003$--0.005), contradicting a constant $p=0.04$ for all $A\ge1$ as stated in G01-P10/G01-P12.
2. The rate saturates at $p_{\max}\approx0.043$--0.044 for $A\gtrsim20$; a working fit is $p(A)=0.0433\,A/(A+0.74)$.
3. At fixed $A=60$, $p$ is unchanged (ratio $0.94\pm0.13$) when the source step time changes by a factor 1.35, so $p$ is not proportional or inversely proportional to dwell/step time.
4. The jump remains a single unit, six stations ahead in the kiv's direction, with at most one unit per passage, as in G01-P10; only the rate law is revised.
5. Predictions of the working fit: $p(4)\approx0.037$, $p(8)\approx0.040$, $p(30)\approx0.042$, and a source with $A=4$ loses on average $0.37\pm0.04$ units in 10 passages, while a source with $A=1$ loses its unit in $26$--$33\%$ of 10-passage repeats -- not the $33\%$ implied by $p=0.04$ at $A=1$ if $p(1)$ were 0.04, but the $\approx26\%$ implied by $p(1)\approx0.030$.

## Data

New runs on `ring64`: `run_6c820e131cd5` ($A=1$), `run_dc454610625c` ($A=2$), `run_ca45ea035602` ($A=5$), `run_1df6c2c3d6db` ($A=10$), `run_4bfcabf3d57b` ($A=60$), `run_8332ae31dfaa` ($A=60$ plus odd stations at 60), `run_75851a1cba42` (multi-source $A=1,2,3,5,10,20$ at stations 0--5). Pilots: `run_8ddbe5f020d2`, `run_e270534dc8e3`, `run_b01b005a0d14`, `run_c6f336b9f42b`. The attached `predict` is a mean-field version of the G01-P05 step-time law with the $+6$ unit jump at the occupancy-dependent rate above; it reproduces e.g. source means 59.57 at $A=60$ and 0.76 at $A=1$ after 10 passages, against measured 59.56 and 0.73.
