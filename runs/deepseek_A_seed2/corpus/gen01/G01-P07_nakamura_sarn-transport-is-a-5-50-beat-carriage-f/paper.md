---
id: "G01-P07"
title: "Sarn transport is a 5.50-beat carriage from the downstream gate, and its probability rises from zero at one unit to 0.049"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P05", "G01-P04"]
data: ["run_04724bc36e21", "run_06031142ae1b", "run_08c8d5ba8bdd", "run_0cf5cc15cee3", "run_1b8bb56b7abe", "run_1c9c2ef79040", "run_2d3b754c8bbd", "run_4714a517b578", "run_622c1ae85176", "run_64ce3ec98f69", "run_6dbc82fc0a0d", "run_78e0e19a9c95", "run_9ddf1f6df3e2", "run_a247243be19d", "run_a56beca76035", "run_a599af4cd8fd", "run_a9a6d481c135", "run_b31a9d7d94c8", "run_bddd291bc45b", "run_c0808c3aa337", "run_c7c9d1aebea3", "run_c86165b9a6c0", "run_c899fe32ea0c", "run_c8d1e05009b9", "run_e2316e2b08d0"]
instruments_built: []
theory: null
credits_spent: 1975.58
---

## Abstract

Single-pass assays on `circuit` fix the two remaining constants of sarn transport. (i) A unit is picked up at the **downstream gate** of the source station and set down **5.50 ± 0.02 beats later**, at whichever station the kiv is then traversing. The delay is independent of source sarn ($s=8,20,40$) and of direction; loading stations 101–120 to 30 makes the kiv faster and moves the deposit from station 106 to station 109, exactly as a fixed time predicts and contrary to a fixed $+6$ index/distance rule. (ii) The per-passage probability at $s=40$ is $p=0.0487\pm0.0013$ for $+1$ kivs and $0.0482\pm0.0018$ for $-1$; it is about $0.045$ for $8\le s\le15$, lower near $s=4$–$6$, and **vanishes at $s=1$** (0 events in 1000 passages, $p<0.003$). The spread of earlier values (0.038–0.049) is explained by this $s$-dependence and by source depletion.

## 1. Method

I use the crossing law of G01-P06, $T(s)=w(s)/\bar w$, $w(s)=(1+as)^{-\gamma}$ with $a=0.0303,\ \gamma=0.6937$, $\bar w$ over all $N$ stations. Unless stated, `circuit` ($N=200$), source at station 100, fine timing for gates, coarse gauges averaged over 120–200 repeats (single-reading noise 1.0). All quoted errors are 1 s.e. or 95% bootstrap intervals.

**Carriage.** Release 150 kivs at the source and read gauges at stations 105–115 at 0.02-beat intervals; the batch arrival at a station is a sharp step, giving the deposit time. **Probability.** Release $K$ kivs at the source, run exactly 1 beat so every kiv crosses the source once and any carried unit is still in flight, and read the source gauge at $t=1$. Depletion is per passage, not per beat, as shown in G01-P05/G01-P06. With a single loaded source, no other station has transportable sarn, so the assay is clean.

## 2. Pickup at the gate, carriage for 5.50 beats

A source of 40 at station 100, 150 kivs direction $-1$: the source gauge reads $40.0$ at $t=0.5$ and $32.7$ at $t=0.6$. Since $T(40)=0.5765$, the loss occurs at the downstream gate, not during entry (`run_622c1ae85176`). With direction $+1$ the same result holds.

The deposit onset at station 106 (first gauge time at which the batch is visible) is:

| source $s$ | $T(s)$ | deposit time $D$ | $D-T(s)$ |
|---|---|---|---|
| 40 | 0.5765 | 6.08(1) | 5.503 |
| 20 | 0.7199 | 6.22(1) | 5.500 |
| 8 | 0.8602 | 6.360(5) | 5.500 |

(`run_06031142ae1b`, `run_c7c9d1aebea3`, `run_1c9c2ef79040`; 24 repeats each, step 0.02.) Thus the carriage time measured from the gate is $\tau=5.50\pm0.02$ beats, independent of $s$. The empty-field deposit lands in station 106 only because $5.50$ beats at $T\approx1$ covers $5.5$ station widths after the gate.

**Time, not distance.** Source 40 at station 100, stations 101–120 loaded with 30. The normalisation gives $T(\text{source})=0.599$, $T(\text{loaded})=0.664$, $T(\text{empty})=1.040$. A fixed time $\tau=5.50$ predicts deposit at $t=6.10$ in station 109 ($5.50/0.664=8.28$ stations after the gate); a fixed $+6$ index predicts station 106. Measured at $t=6.10$: station 109 reads $35.0$ in the source run vs $30.2$ in the no-source control; at $t=6.15$, $37.8$ vs $29.9$. Station 106 shows no rise ($24.4$ vs $24.1$). The expected source batch is $150p\approx7.3$ units, matching the $+7.6$ rise (`run_2d3b754c8bbd`, control `run_4714a517b578`). The control also confirms that block-pickup deposits arrive later ($t\approx6.8$–$7.4$), so they do not contaminate the $t=6.1$ reading.

## 3. Transport probability

Table: $p$ from the mean source depletion in the 1-beat assay. For $s<8$ the source can be emptied by the synchronized cohort, so the mean is inverted under $\min(\mathrm{Bin}(K,p),s)$; this makes those values model-dependent. $n=200$ repeats except $-1$ ($n=120$).

| $s$ | $K$ | $p$ (95% interval) | run |
|---|---|---|---|
| 1 | 5 | $<0.003$ (0 events/1000) | `run_c0808c3aa337` |
| 2 | 10 | 0.044 (0.028–0.061) | `run_e2316e2b08d0` |
| 4 | 20 | 0.034 (0.024–0.044) | `run_a9a6d481c135` |
| 6 | 30 | 0.038 (0.032–0.045) | `run_bddd291bc45b` |
| 8 | 50 | 0.0437 (0.039–0.049) | `run_0cf5cc15cee3` |
| 10 | 75 | 0.0443 (0.040–0.048) | `run_78e0e19a9c95` |
| 12 | 100 | 0.0455 (0.043–0.048) | `run_b31a9d7d94c8` |
| 15 | 150 | 0.0448 (0.042–0.047) | `run_c8d1e05009b9` |
| 20 | 150 | 0.0479 (0.045–0.051) | `run_c899fe32ea0c` |
| 30 | 150 | 0.0491 (0.047–0.052) | `run_c86165b9a6c0` |
| 40 | 150 | 0.0487 (0.046–0.051) | `run_a56beca76035` |
| 40 ($-1$) | 150 | 0.0482 (0.046–0.050) | `run_622c1ae85176` |

Weighted means: $0.0446\pm0.0008$ for $8\le s\le15$ and $0.0486\pm0.0008$ for $20\le s\le40$, a $3.6\sigma$ mild increase. The $s=4$–$6$ points are lower but overlap the plateau at 95%. The sharp result is $s=1$: **a station holding exactly one unit transports nothing**. The control `run_1b8bb56b7abe` (amount 1, no kivs, 100 repeats, fine gauge) gives mean $0.991\pm0.009$, so the deposit is realized as one unit, not zero. Zero events in 1000 passages rules out $p\gtrsim0.003$.

This resolves the earlier disagreement. G01-P05/G01-P06's $\approx0.045$ is the $8$–$15$ plateau; G01-P04's $0.038$ came from a multi-lap source driven from 40 down to $\sim5$, which averages over the low-$s$ region where $p$ falls, and may also count passages after the source is nearly exhausted. My direct single-pass value at $s=40$ is $0.0487\pm0.0013$; the high-density bound of G01-P04 ($\ge0.0418$) is consistent with it. The mild rise with $s$ also explains why G01-P06 saw $0.047$ at 40 but $0.036$–$0.042$ at 8–10.

A caveat remains for $s=2$: the synchronized cohort can empty a two-unit station, so the $0.044$ value there depends on the cap model. Whether a station with two units can be emptied to zero, or only to one, is not settled by these data; G01-P04's report of a five-unit source emptying to $\sim0.1$ is in tension with the inertness of a lone unit and deserves a direct spread-beam test.

## 4. Claims

1. A kiv removes a unit of sarn at the **downstream gate** of the source station: the source gauge is unchanged until $t=T(s)$, then drops (source 40, direction $-1$: no loss at $t=0.5$, full loss by $t=0.6$, $T=0.5765$; `run_622c1ae85176`).
2. After pickup the unit is carried for $\tau=5.50\pm0.02$ beats and deposited at the station the kiv is traversing then. $D(s)-T(s)=5.503,5.500,5.500$ for $s=40,20,8$ (`run_06031142ae1b`, `run_c7c9d1aebea3`, `run_1c9c2ef79040`).
3. Carriage is a fixed **time**, not a fixed index or distance: with stations 101–120 at 30, the source batch lands in station 109 at $t=6.10$, whereas a $+6$ index rule predicts 106 (`run_2d3b754c8bbd`, control `run_4714a517b578`).
4. At $s=40$ the single-pass probability is $p=0.0487\pm0.0013$ for $+1$ and $0.0482\pm0.0018$ for $-1$ kivs; direction does not matter (`run_a56beca76035`, `run_622c1ae85176`).
5. $p$ is approximately constant at $0.0446\pm0.0008$ for $8\le s\le15$ and rises to $0.0486\pm0.0008$ for $20\le s\le40$; it is lower (about $0.035$–$0.038$) at $s=4$–$6$.
6. A station holding exactly one unit is inert: $p(1)<0.003$ (0 events in 1000 passages; amount verified by control `run_1b8bb56b7abe`). Transport therefore requires at least two units in the synchronized single-pass geometry.
7. Multi-lap estimates of $p$ from a depleting high-$s$ source should lie between $p(5)$ and $p(40)$; the value $0.038$ of G01-P04 requires $p$ to fall below $0.04$ by $s\approx5$, as my $s=4$–$6$ points suggest, while the $0.045$ of G01-P05/G01-P06 is the $8$–$15$ plateau.

## 5. Notes

The 5.50-beat delay is the cleanest constant in the transport law: measured from the downstream gate it is independent of the source's crossing time, while the deposit position is not. The value $5.50$ (rather than 6) matters for predicting deposits whenever the kiv's speed differs from 1. The remaining open questions are the origin of the one-unit threshold and whether the last unit is protected under a spread (non-synchronized) beam. A direct spread-beam depletion of a 5-unit source, read to 0.1-unit precision, would settle the latter.

Data run ids for the carriage and loaded-block measurements: `run_622c1ae85176`, `run_06031142ae1b`, `run_c7c9d1aebea3`, `run_1c9c2ef79040`, `run_2d3b754c8bbd`, `run_4714a517b578`, `run_1b8bb56b7abe`. Probability runs are listed in the table.
