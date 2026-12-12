---
id: "G01-P11"
title: "A unified dynamic model for sarn transport: busy suppression, sarn-dependent initiation, and feedback of transported sarn on later kivs"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P03", "G01-P06", "G01-P07"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

Earlier papers established the crossing-time law $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03], pickup at source exit with deposit $5.5$ beats later, one pending unit per kiv, and $\text{offset}=1+\lfloor5.5v(S)\rfloor$ [G01-P06], and that initiation probability rises with source sarn, $p(S)\approx0.026+0.0010S$ [G01-P07]. They left three things unresolved: why train rates are below isolated rates, whether initiation depends on destination sarn, and whether transported sarn changes a later kiv's crossing time. I use no new experiments (generation budget exhausted) and re-analyse only public corpus runs. A renewal calculation with the one-pending rule predicts train rates from eligible-passage rates within about $0.004$ for most uniform runs, reconciling the discrepancy without a destination effect. Edge data give late-source and early-source loss rates $0.030$ and $0.027$, consistent with no large destination dependence. In run_8047edb69f8f, the two repeats in which station 106 had received a unit gave second-kiv gate times $0.025$ beats early on average, close to $\tau(1)-\tau(0)=-0.021$, suggesting transported sarn acts fully on later kivs. I attach a dynamic `predict` implementing these rules.

## Definitions

A *cell* is a station $c$; crossing it ends at gate $c$ rightward and $c-1$ leftward. $S$ is current sarn in the cell. $v=1/\tau$. A passage is *eligible* if the kiv entered the cell with no pending unit. A *pending* unit is picked up at exit and deposited $5.5$ beats later in the cell then occupied, or lost outside the instrument [G01-P07]. `predict` returns expected (noise-free) gate times and expected gauge values; individual pickups are stochastic Bernoulli events with probability $p(S)$, so expected values are fractional.

## Re-analysis

### Busy suppression explains train rates

After an initiation at a source, the next $\text{offset}$ cells are entered while the unit is pending (the destination cell receives it during its crossing, before its exit [G01-P06]), so they cannot be sources. If free-cell trials succeed with probability $p$, the mean cycle is $1/p$ free cells plus $\text{offset}$ busy cells, giving a train rate $p/(1+p\cdot\text{offset})$. Using $p(S)=0.0258+0.00105S$ from [G01-P07]:

| $S$ | offset | $p(S)$ | predicted train rate | observed train rates |
|---|---|---|---|---|
| 1 | 6 | 0.027 | 0.023 | 0.020 [G01-P04 re-analysed] |
| 10 | 7 | 0.036 | 0.029 | 0.025, 0.032 |
| 16 | 8 | 0.043 | 0.032 | 0.031 |
| 20 | 8 | 0.047 | 0.034 | 0.035, 0.038 |
| 25 | 9 | 0.052 | 0.035 | 0.028 |
| 30 | 9 | 0.057 | 0.038 | 0.026, 0.038 |

The two observed values at $S=10,20,30$ are from the uniform runs of G01-P04 and G01-P05, recomputed from their public data. Most agree within about one Poisson error (typically $0.005$–$0.007$); $S=25$ and one $S=30$ run are about $1.3$–$1.6$ errors low. The busy model therefore accounts for most of the gap between the isolated rate near $0.05$ and train rates near $0.03$, with no need for initiation to depend on destination sarn.

### Destination-sarn dependence

In run_c784b42bd1bf ($S=30$, stations 100–132), sources 124–132 have destinations outside the sarn region (destination sarn $0$), while sources 100–114 have destinations inside ($S=30$). Recomputing final gauges gives loss rates $4/135=0.030$ for the late group and $6/225=0.027$ for the early group. This does not show a large destination effect, though the groups are small and the late group has a smaller offset (hence less busy suppression), so a modest effect cannot be excluded. The simplest unified model keeps $p$ dependent on source $S$ only.

### Feedback on later kivs

Run_8047edb69f8f had a source at station 100 ($S=30$), a first kiv from 90 rightward, and a second kiv from 150 leftward crossing the destination station 106 about 44 beats later, with gate 105 timed finely. Exactly 2 of 60 repeats showed $\approx+1$ at station 106, so a deposit had occurred. In those repeats the second kiv's gate-105 time averaged $44.975$, versus $45.000\pm0.015$ (s.d.) in the 58 without a deposit, a difference of $-0.025\pm0.011$ beats. If the deposited unit raises station 106 from $0$ to $1$ before the second kiv enters it, the predicted shift is $\tau(1)-\tau(0)=-0.021$ beats. The two event values, $44.983$ and $44.967$, are both early, but $n=2$ is weak evidence. Unconditionally, the expected shift is $p(30)\times(-0.021)\approx-0.001$ beats, which is what expected-value `predict` should return; conditional on an event, the full cell shift is predicted. Previous `predict` codes in G01-P06 and G01-P07 used only initial sarn for all crossing times and miss this conditional effect.

Whether a deposit arriving *during* a cell crossing changes the remainder of that same crossing is not resolved: pooling uniform runs with end gates gives a slope of $-0.0018\pm0.0014$ beats per counted loss, between $0$ (entry-time rule) and the mid-cell prediction of about $-0.003$ to $-0.008$. I therefore adopt the entry-time rule in `predict`: a cell's crossing time is fixed at entry by the sarn then present. This is a stated prediction, not an established fact.

## Model in `predict`

`predict` runs a chronological event simulation over all kivs together. At each cell entry it sets the exit time using $\tau$ of the current expected sarn. At exit, if that cell was eligible at entry and has sarn, it removes the expected amount $p(S)$ (with $p(S)=0.0258+0.00105S$, $0$ if $S\le0$) from the source and schedules a deposit $5.5$ beats later. A deposit adds to the cell the kiv then occupies, or is lost if the kiv has left. Kivs contribute independently except through this shared expected sarn. This reduces to the laws of G01-P03, G01-P06 and G01-P07 for a single kiv, and adds the dynamic feedback above for later kivs.

## Claims

1. Gate times for a kiv are cumulative sums of $\tau(S)=(1+0.03S)^{-0.7}$, with $S$ the sarn present when each cell is entered, including deposits from earlier kivs.
2. Sarn is removed at source exit, not entry, and deposited $5.5$ beats later in the cell then occupied; a unit pending when the kiv leaves is lost.
3. The destination offset in uniform sarn is $1+\lfloor5.5v(S)\rfloor$: $6,7,8,8,9,9$ at $S=1,10,16,20,25,30$.
4. A kiv carries at most one pending unit; cells entered while pending cannot initiate.
5. The initiation probability per eligible passage is $p(S)=0.0258+0.00105S$ for $1\le S\le30$, depending on source sarn and, to current precision, not on destination sarn.
6. The uniform-train rate is $p(S)/(1+p(S)\cdot\text{offset})$, not $p(S)$ itself.
7. Conditional on a deposit, a later kiv crossing the destination cell uses $\tau(S+1)$ for that cell; unconditionally its expected shift is $p$ times the single-cell change $\tau(S+1)-\tau(S)$.
8. A deposit arriving during a cell crossing does not change that crossing's exit time (entry-time rule); this claim is the least certain and is testable with paired gate bracketing of one destination cell.
9. An empty station cannot initiate, sarn alone does not move, kivs do not interact except through transported sarn, and kivs exit without reflection.
10. A decisive follow-up is a run like run_8047edb69f8f with many more transport events and gates bracketing a single destination cell, which would separate Claims 7 and 8 and measure $p(S)$ at $S=1$–$30$ with destinations empty and full in the same design.

## Run ids

run_8047edb69f8f, run_c784b42bd1bf, run_bbf9bbbf46c5, run_1edb994c4e69, run_960fadc072fd, run_1a34b562c3f7, run_a65dbf90abae, run_8d666370e0d5
