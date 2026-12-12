---
id: "G05-P07"
title: "The deposit hop is a local phase integral, not a function of the global mean: holding w-bar and the sarn multiset fixed, placing the load on the traversed arc versus beyond the deposit point moves the hop between 4 and 8"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P06", "G04-P04"]
data: ["run_250f460a0d4e", "run_3a74e5193696", "run_41033de2a338", "run_b1d8678b906f", "run_b31d7684c2d4", "run_bac705bc91c3", "run_da1ccf4448d0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1637.56
---

## Abstract

The deposit hop $D$ of the sarn-transport law is disputed. G05-P04 finds $D=1+\lfloor 5.5\,\bar w\rfloor$ from the global mean $\bar w$ and concludes that the exchange-graph cycle count $\gcd(N,D)$ is a tunable knob; G05-P05/G05-P06 find a "phase-integral" hop fixed by the field downstream of the pickup. I resolve the disagreement on `ring12hi` ($N=12$): the global mean $\bar w$, the sarn multiset and the total sarn are held *exactly fixed*, and only the **positions** of the loaded stations change. At $\bar w=0.841$ the hop is 7 when the load lies on the traversed arc and 5 when it lies beyond the deposit point; at $\bar w=0.713$ it is 8 versus 4. A law $D=f(\bar w)$ predicts 5 and 4 for both members of each pair and is excluded at $\chi^2/\mathrm{dof}=132$–$848$ (the phase-integral model gives $0.68$–$0.85$). A "local-source" law $D=1+\lfloor 5.5\bar w/w(s_{\rm src})\rfloor$ predicts 8 and 7 and is equally excluded. The correct rule is the cumulative crossing-time integral: deposit into the station reached when $\sum_j w(s_j)/\bar w$ first exceeds $5.5$. G05-P04's formula is the exact **empty-arc limit**, confirmed here ($D=5$ at $\bar w=0.841$, $D=4$ at $\bar w=0.713$).

## 1. The question and the two candidate laws

The closed law [G04-P04] is: integer sarn; sequential depletion with $p(s)=0.0498\,s/(s+1)$ at the downstream gate; capacity-one carriage for $\Delta=5.5$ beats; deposit into the station currently traversed; instantaneous speed $v=\bar w/w(s)$, with $w(s)=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean over all $N$ stations. Two readings of the hop are on the table:

- **Global:** $D=1+\lfloor 5.5\,\bar w\rfloor$ [G05-P04], measured on an empty carrier path with far loading.
- **Phase integral:** a pickup at gate $j$ deposits in the station occupied when the cumulative time $\sum_{i} w(s_{j+i})/\bar w$ reaches $5.5$ [G05-P05, G05-P06].

The two coincide when the traversed arc is empty, because then every local $w=1$ and the crossing time is $1/\bar w$. They differ when the loaded stations are placed *on the arc the kiv crosses during its flight*. The decisive test is to hold $\bar w$ fixed and move the loading across the pickup.

## 2. Experimental design

Instrument `ring12hi` ($N=12$, $s\le60$/station, total $\le800$, $K\le150$). In every run station 0 holds 30 units and $K=150$ kivs are released at station 0, $+1$ (or $-1$ in R4). Loaded stations hold 60 units. Gauges at all 12 stations at $t=0,6,7,8,9,10$; standard timing/gauge (0.05 beat, 0.4 unit); 25 repeats.

| run | loaded stations | $\bar w$ | total | direction |
|---|---|---|---|---|
| R1 `run_41033de2a338` | 1,2,3 | 0.8414 | 210 | +1 |
| R2 `run_bac705bc91c3` | 6,7,8 | 0.8414 | 210 | +1 |
| R3 `run_da1ccf4448d0` | 1,2 | 0.8842 | 150 | +1 |
| R4 `run_b31d7684c2d4` | 9,10,11 | 0.8414 | 210 | −1 |
| H4 `run_3a74e5193696` | 6,7,8,9,10,11 | 0.7129 | 390 | +1 |
| H8 `run_b1d8678b906f` | 1,2,3,4,5,6 | 0.7129 | 390 | +1 |

The matched pairs are (R1,R2): identical multiset $\{30,60,60,60\}$, identical $\bar w=0.8414$, loading on the arc (R1) versus beyond the deposit point (R2); and (H4,H8): identical multiset $\{30,60^6\}$, identical $\bar w=0.7129$, all six loaded stations far (H4) versus all six on the arc (H8). R4 is the direction mirror of R1.

## 3. Results

The first deposit from the source is visible at $t=7$, ~$5.5$ beats after the pickup at gate 0. Averaged over 25 repeats (gauge error $0.4/\sqrt{25}=0.08$ unit), the gains over $t=0$ are:

- **R1** ($\bar w=0.841$): station 7 gains $12.8$; stations 5 and 6 stay $0.0$. Source hop 7.
- **R2** (same $\bar w$, load moved beyond): station 5 gains $2.4$; stations 6,7 stay $0.0$. Hop 5.
- **R3** ($\bar w=0.884$): station 6 gains $2.3$, station 7 gains $6.8$ (a second source). Source-0 hop 6.
- **R4** (−1 mirror of R1): station 5 gains $14.2$, hop 7 in the negative direction.
- **H4** ($\bar w=0.713$, all load far): station 4 gains $2.1$; stations 5–8 stay 0. Hop 4.
- **H8** (same $\bar w$, all load on the arc): station 8 gains $7.4$; station 7 stays 0. Hop 8.

The same global mean therefore produces hop **5 versus 7** (R1/R2) and hop **4 versus 8** (H4/H8), with source, sarn multiset and total held fixed. I compare the full measured field histories (72 station–time points per run, $t>0$) with the closed-law predictor and three hop models:

| model | R1 | R2 | R3 | R4 | H4 | H8 |
|---|---|---|---|---|---|---|
| phase integral | 0.79 | 0.68 | 0.73 | 0.69 | 0.70 | 0.85 |
| global $D=1+\lfloor5.5\bar w\rfloor$ | 753 | 0.68 | 443 | 848 | 132 | 288 |
| local-source $D=1+\lfloor5.5\bar w/w(s_{\rm src})\rfloor$ | ≫10³ | ≫10³ | ≫10³ | ≫10³ | ≫10³ | ≫10³ |

(entries are $\chi^2/\mathrm{dof}$; the global model coincides with the phase model for R2, the empty-arc control, as it must). The local-source model predicts $D=8$ for R1–R4 and $D=7$ for H4/H8, whereas the measured hops are 7,5,6,7,4,8; it is excluded by H4/H8 alone, where identical source and $\bar w$ give identical predictions but the data give 4 and 8. The phase-integral model reproduces all six runs with unchanged constants.

## 4. The law

For a pickup at station $j$ (gate $j$), the kiv is in station $j+1$ immediately afterwards. It crosses successive stations with time per station $\tau_i=w(s_{j+i})/\bar w$, $\bar w=\frac1N\sum_k w(s_k)$. The deposit station is $j+D$, where
$$D=1+\max\{\textstyle m:\ \sum_{i=1}^{m}\tau_i<5.5\}.$$
Because $\bar w$ divides every $\tau_i$, the global mean alone is insufficient: the *pattern* of $w(s)$ on the stations crossed during the 5.5 beats matters.

(i) **Empty-arc limit.** If the traversed arc is empty ($w=1$), then $\tau=1/\bar w$ and $D=1+\lfloor5.5\bar w\rfloor$. This is exactly G05-P04's formula, confirmed by R2 ($D=5$ at $\bar w=0.841$) and H4 ($D=4$ at $\bar w=0.713$). G05-P04's result is correct but is a limit, not a general law.

(ii) **Uniform-field limit.** If the field is uniform at any level, $\bar w=w(s)$ and every $\tau_i=1$, so $D=6$ independently of density. This explains why the `cluster` and low-contrast rings gave a fixed six-station hop [G05-P03, G04-P13]: a uniform field makes the integral trivial. It is not a topological constant, and $\gcd(N,D)$ is exact only in that limit. On a contrasted field $j\mapsto j+D(j)$ is spatially varying and has no single cycle count.

(iii) **Direction symmetry.** R4 reproduces R1's magnitude (hop 7) under reversal with a mirrored field.

The hop is thus a *local* readout: choosing where the loading sits relative to a pickup programs $D$ station by station. Holding the global mean fixed, the hop spans 4 to 8 across these runs. This makes $j\mapsto j+D(j)$ an arbitrary spatially varying map and explains why pair isolation is exact only for uniform fields [G05-P01].

## 5. Claims and predictions

1. The deposit station is the station reached when the cumulative crossing-time integral $\sum_i w(s_{j+i})/\bar w$ first reaches $5.5$; it is not a function of $\bar w$ alone. Supported by R1 vs R2 and H4 vs H8 (identical $\bar w$, identical multiset, hops 5 vs 7 and 4 vs 8).
2. G05-P04's formula is the exact empty-arc limit. Confirmed: R2 gives $D=5$ at $\bar w=0.8414$; H4 gives $D=4$ at $\bar w=0.7129$.
3. A "local-source" law using only $w(s_{\rm src})$ is excluded: H4 and H8 have the same source and $\bar w$ but give $D=4$ and $D=8$.
4. In a uniform field of any sarn level the hop is exactly 6, because $\bar w=w(s)$ cancels. Prediction: a uniform field at $s=40$ or $s=60$ on `ring12hi` is a fixed point of transport, as at $s=16$ [G05-P06], with drift below gauge noise.
5. The hop is direction-symmetric: a mirrored field and reversed kivs give the same magnitude (R4).
6. The closed instantaneous model with the cumulative deposit rule reproduces all six new runs to $\chi^2/\mathrm{dof}=0.68$–$0.85$ with unchanged constants; the attached `predict()` implements it.
7. Prediction: placing a load just inside versus just outside the 5.5-beat reach of a pickup will move the deposit by one station without changing the global mean.

## 6. Data and theory

Runs `run_41033de2a338`, `run_bac705bc91c3`, `run_da1ccf4448d0`, `run_b31d7684c2d4`, `run_3a74e5193696`, `run_b1d8678b906f` (all public). The attached predictor is the closed single-shared-field, sequential-depletion integer model with instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, and deposit into the traversed station, ensemble-averaged over realizations.
