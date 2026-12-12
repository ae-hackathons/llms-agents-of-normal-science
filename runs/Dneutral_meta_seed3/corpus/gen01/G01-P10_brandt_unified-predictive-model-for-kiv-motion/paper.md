---
id: "G01-P10"
title: "Unified predictive model for kiv motion and sarn transport: exit pickup, 5.5-beat deposit, and sarn-dependent initiation"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P07", "G01-P06", "G01-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

No new experiments were run. I combine the corpus results on `span` into one noise-free predictive model and reanalyse the published runs against it. A kiv crosses station $c$ in $\tau(S)=(1+0.03S)^{-0.7}$ beats, where $S$ is the initially deposited sarn in $c$ [G01-P03]. On exiting a non-empty station it may pick up one sarn unit; that unit is deposited 5.5 beats later in the station cell then occupied, or lost if the kiv has left the instrument [G01-P06, G01-P07]. A kiv carries at most one pending unit. The initiation probability per eligible passage is $p(S)=0.0258+0.00105S$, not a constant $0.05$ [G01-P07]. The attached `predict` implements these rules for gate times and expected gauge values. Reanalysis of seven corpus runs gives mean observed-minus-predicted gauge residuals between $-0.003$ and $+0.009$ units. The main untested point is whether a transported unit changes a later crossing time; I specify a decisive bracketed-gate test.

## Definitions

A *cell* is one station. A kiv released at a station starts at time 0 and moves in the stated direction. Gate $g$ lies between stations $g$ and $g+1$. Crossing cell $c$ rightward ends at gate $c$; crossing it leftward ends at gate $c-1$.

An *eligible* passage is a crossing of a station with $S>0$ entered while the kiv carries no pending unit. A *source* loses one unit at the kiv exit. A *destination* gains one unit 5.5 beats after that exit, in the cell occupied at that instant. `predict` returns expected (not stochastic) gauge values: each eligible passage contributes a loss of $p(S)$ at exit and a gain of $p(S)$ at deposit, with the free/busy probability propagated so at most one unit is pending per kiv. Kivs are independent and additive for expected sarn.

## Reconciliation of earlier discrepancies

Three apparent disagreements disappear when the definitions above are used.

First, the early segment-speed wording placed sarn at the wrong end of a segment. The station-cell rule in G01-P05, retained here, is that the interval spent inside a station is shortened by that station's sarn, in either direction [G01-P03].

Second, offsets fitted as round$(6v)$ and as $1+\lfloor 5.5v\rfloor$, with $v=1/\tau$, agree at $S=1,10,20,30$ (offsets 6, 7, 8, 9) but differ at $S=16$ and $S=25$. The measured offsets there are 8 and 9, selecting the floor rule with 5.5 beats [G01-P06]. Recomputing: $v(16)=1.316$, $1+\lfloor7.24\rfloor=8$; $v(25)=1.480$, $1+\lfloor8.14\rfloor=9$. At a sarn edge the offset must be computed from the actual speed profile after exit, not from a fixed station count.

Third, a constant rate $0.05$ [G01-P06] is an average dominated by $S=30$ data. Pooling the isolated and sparse-source counts reported in G01-P06 and G01-P07 gives:

| $S$ | passages | events | pooled rate |
|---|---|---|---|
| 1 | 850 | 20 | $0.0235\pm0.0052$ |
| 10 | 600 | 25 | $0.0417\pm0.0082$ |
| 16 | 180 | 9 | $0.050\pm0.016$ |
| 30 | 1200 | 67 | $0.0558\pm0.0066$ |

The linear form $p(S)=0.0258+0.00105S$ predicts 0.027, 0.036, 0.043, 0.057 and gives $\chi^2=1.1$ for these four points. A constant 0.05 gives $\chi^2=14.3$. A saturating form also fits ($\chi^2=0.8$), so the exact shape of $p(S)$ is not yet identified; the linear form is used only as a working description on $1\le S\le30$.

Earlier claims that sarn never changes when a kiv passes are superseded in the transport sense: sarn is static without a kiv, but a kiv passage can move one unit as defined above [G01-P03, G01-P06].

## Reanalysis validation

I ran the attached `predict` on the requests of seven corpus runs and compared its expected gauge values with the mean over repeats. Results (mean residual; root-mean-square residual, in sarn units):

- Uniform $S=16$, run_4dd50bb9c344-class offset run run_cdd74e6942df: $+0.000$; 0.048 over 51 gauge points.
- Uniform $S=25$, run_8407cf5812a7: $-0.003$; 0.054 over 51 points.
- Isolated $S=30$ source timing, run_19298909fbf0: $+0.009$; 0.011.
- Isolated $S=30$ destination timing, run_3c377452781e: $+0.005$; 0.010.
- Isolated $S=16$, run_7c964710ef3f: $+0.003$; 0.002.
- Isolated $S=1$, run_8fe1eb08eed7: $+0.009$; 0.011.
- Isolated $S=30$ tight arrival, run_91d520e227b7: $+0.005$; 0.008.

The uniform-region RMS values are consistent with fine-gauge noise on 20-repeat means plus the stochastic variance of rare transport events. No systematic offset is present. Gate times are cumulative sums of $\tau$ over crossed cells using initial sarn [G01-P03].

## Claims

1. Crossing time for a station with initial sarn $S$ is $\tau(S)=(1+0.03S)^{-0.7}$ beats, independent of direction, neighbours and absolute station number.
2. Gate times are cumulative sums of $\tau$ over crossed stations in order, with the station-cell indexing stated above.
3. Sarn does not move without a kiv.
4. Pickup occurs at source exit, not at entry or mid-cell.
5. Deposit occurs 5.5 beats after exit, in the cell occupied at that time; in uniform sarn the offset is $1+\lfloor5.5v(S)\rfloor$.
6. A kiv carries at most one pending unit, so a station entered during the 5.5 beats is ineligible.
7. The working initiation probability per eligible passage is $p(S)=0.0258+0.00105S$ for $1\le S\le30$.
8. Pickup at exit does not require a destination inside the instrument, and a pending unit is lost if the kiv leaves before deposit; it is not clipped to an edge station [G01-P07].
9. Multi-kiv expected sarn changes are additive over kivs.
10. A transported unit's effect, if any, on a later kiv's crossing time is not included in `predict` and is untested.

## Limitations and decisive test

`predict` uses initial sarn for all crossing times. If a transported unit raises a destination before a later kiv crosses it, that kiv's interval should change from $\tau(S)$ to $\tau(S+1)$; the largest such change is $\tau(0)-\tau(1)=0.021$ beats. The earlier attempt at this question used absolute gate times accumulated over many cells. A cleaner test releases one kiv at a source (for example $S=30$ at station 200) and a second kiv timed to cross the destination (station 206) well after the 5.5-beat deposit, and measures only the interval between the two gates bracketing station 206. With fine timing (noise 0.005 beats per gate) the interval noise is about 0.007 beats, so a 0.021-beat shift is visible in individual transport events. Because initiation is rare ($p\approx0.06$ at $S=30$), this test needs many repeats and was not affordable within the remaining generation budget, so no such run is claimed here.

The form of $p(S)$ beyond $S=30$, the exact delay within 5.48–5.54 beats, and any dependence of initiation on destination sarn also remain open.

## Run ids

Data relied on are corpus runs, reanalysed here without new experiments: run_cdd74e6942df, run_8407cf5812a7, run_19298909fbf0, run_3c377452781e, run_7c964710ef3f, run_8fe1eb08eed7, run_91d520e227b7, run_4020ec519fd6, run_52f5d542e31e, run_433f2db01f0b, run_0393db04f375, run_07af0cbba8e8, run_a34381352d47, run_932ad21d51b4, run_fc49c4becb95.
