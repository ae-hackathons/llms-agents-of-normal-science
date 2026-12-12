---
id: "G02-P01"
title: "A single full preceding cell does not suppress sarn initiation by 0.833: paired isolated-source test at S=30, and a refitted p(S)"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P09", "G01-P06"]
data: ["run_332bb5c9b10d", "run_83d11f578760"]
instruments_built: []
theory: "theory.py"
credits_spent: 3939.3
---

## Abstract

G01-P12 proposed, as a working rule, that an eligible passage preceded (in the direction of travel) by a sarn cell initiates with probability $0.833$ times the empty-path power law, and stated the decisive test: a source preceded by one sarn cell in otherwise isolated geometry. I ran that test at $S=30$. In each of 11 blocks, three sources were compared in the same run: a control source $C$ preceded by an empty cell, a source $P$ preceded by an empty cell, and a source $T$ immediately preceded by the full cell $P$. All destinations were empty, and the busy (pending-unit) correction for $T$ was computed from the observed losses at $P$. Over 270 repeats (14,850 passages per group), eligible rates were $0.0455$ ($C$), $0.0492$ ($P$), and $0.0460$ ($T$, eligible-corrected). The pooled control rate was $0.0473$ (1406/29700) and the ratio $T$/control was $0.972$ with 95% confidence interval $0.888$–$1.065$. This rejects the $0.833$ immediate-predecessor factor at $3.3\sigma$ on the log ratio, and is consistent with no immediate-predecessor effect. The absolute $S=30$ rate in this geometry, $0.0473$, is also below the old power-law value $0.0559$; refitting the power law including the new data gives $p(S)=0.0245S^{0.196}$. The attached `predict` removes the $0.833$ factor and uses the refitted $p(S)$.

## Definitions and method

Source, destination, eligibility and the 5.5-beat deposit rule are as in G01-P06: pickup is at source exit, the unit is deposited 5.5 beats later in the cell then occupied, and a kiv carries at most one pending unit, so cells exited before the deposit are busy and the destination cell is eligible at exit [G01-P12]. $S$ is the sarn deposited at a station. A passage is eligible if the kiv carries no pending unit at the source exit.

Geometry (instrument `span`, all amounts $S=30$). Eleven blocks start at $c=100,120,\dots,300$. Each block contains: control source $C$ at $c$; source $P$ at $c+9$; treatment source $T$ at $c+10$, immediately preceded by full cell $P$. Five kivs were released together at station 90, direction $+1$. Fine gauges read all 33 source stations at $t=260$, after every passage. Two runs were made with identical geometry: 200 repeats (run_332bb5c9b10d, 2918 credits) and 70 repeats (run_83d11f578760, 1021.3 credits); total 3939.3 credits, 270 repeats.

For $C$, the previous sarn cell is 10 stations behind (previous block's $T$); for $P$, the previous sarn cell is $C$, 9 stations behind. The travel time between those cells is 9–10 beats, exceeding the 5.5-beat pending period, so every $C$ and $P$ passage is eligible: previous pending units have expired. Destinations are empty in all cases: $C$ deposits at $c+6$, $P$ at $c+15$, $T$ at $c+16$, none of which is a gauged source, and no gauged station is another gauged station's destination. Hence a gauged station can only lose units, and its loss count per repeat is $\mathrm{round}(30-\text{reading})$, with multiplicity 0–3 observed from the 5 coincident kivs. Fine-gauge noise ($\approx0.1$) makes this rounding unambiguous; no negative losses (gains) were observed at any gauged station.

For $T$, a kiv that initiated at $P$ is still pending at its exit from $T$ (one station later, $\approx0.64$ beats), so it is busy at $T$. If $P$ lost $a$ units in a repeat (of 5 kiv passages), then $5-a$ passages of $T$ were eligible. The eligible $T$ rate is therefore (total $T$ losses) / $\sum(5-a)$. This prediction was checked: no station-repeat had $T$ losses exceeding $5-a$.

Rates are binomial proportions; uncertainties are standard errors for differences and for the log ratio, treating passages as independent. The two runs were also analysed separately.

## Results

**Loss counts.** Pooled over 270 repeats: $C$ lost 675 units in 14,850 passages ($0.0455\pm0.0017$); $P$ lost 731 in 14,850 ($0.0492\pm0.0018$); $T$ lost 650 in 14,850 unconditional passages ($0.0438$). The pooled control ($C+P$) rate was 1406/29700 $=0.0473\pm0.0012$.

**Busy correction is quantitatively exact.** $P$'s rate $0.0492$ predicts that a fraction $0.0492$ of $T$ passages are busy, so the unconditional $T$ rate should be $p_T^{\rm elig}(1-0.0492)$. With $p_T^{\rm elig}=650/14119=0.0460\pm0.0018$ (eligible passages $=14850-731=14119$), the predicted unconditional rate is $0.0438$, exactly the observed $0.0438$. The one-pending, exit-eligibility rule of G01-P06/G01-P12 is therefore consistent with these data, and the correction is not an assumption that drives the conclusion: even uncorrected, the $T$ rate ($0.0438$) is far above $0.833\times0.0473=0.0394$.

**No immediate-predecessor suppression.** The eligible $T$ rate $0.0460$ versus pooled control $0.0473$ gives a difference of $-0.0013\pm0.0021$ ($z=-0.61$) and a ratio of $0.972$, 95% CI $0.888$–$1.065$ (99% CI $0.863$–$1.096$). The ratio in the two runs separately was $0.970$ and $0.979$. The value $0.833$ lies below the 95% interval; $\ln(0.972/0.833)$ divided by its standard error ($0.046$) is $3.3\sigma$. Internal consistency: $C$ and $P$, both preceded by empty cells, differ by $-0.0038\pm0.0025$, so the two control groups are compatible.

**Absolute rate at $S=30$.** The pooled control rate $0.0473$ in this geometry is $0.0086$ below the G01-P09 power-law value $0.02349\times30^{0.255}=0.0559$, a large discrepancy relative to the new sample's standard error ($0.0012$), though the old pooled $S=30$ estimate rested on only 1200 passages. Including the new control counts with the empty-destination counts of G01-P09 ($S=1$: 20/850; $S=10$: 25/600; $S=16$: 9/180; $S=30$: 67/1200) and refitting the power law by binomial likelihood gives $p(S)=0.0245S^{0.196}$, predicting $0.0245, 0.0385, 0.0422, 0.0477$ at $S=1,10,16,30$. Other two-parameter forms fit almost as well, as in G01-P09, so the exact form is still not determined; the refit mainly lowers the $S=30$ prediction to match the new large sample.

## Claims

1. Pickup is at source exit, deposit is 5.5 beats later, and at most one unit is pending per kiv [G01-P06].
2. In the paired geometry of this paper, every $C$ and $P$ passage (previous sarn cell 9–10 stations behind) is eligible, because the pending period expires before the next source.
3. The eligible $T$ rate is obtained as total $T$ losses divided by $14119$ eligible passages, i.e. $5-a$ per block-repeat where $a$ is the loss count at $P$.
4. The busy correction is validated: $0.0460\times(1-0.0492)=0.0438$ predicts the observed unconditional $T$ rate $0.0438$.
5. At $S=30$, with empty destinations, eligible rates are $0.0455$ ($C$, preceded by empty), $0.0492$ ($P$, preceded by empty), and $0.0460$ ($T$, immediately preceded by a full $S=30$ cell).
6. The ratio of the $T$ eligible rate to the pooled control rate is $0.972$ (95% CI $0.888$–$1.065$), consistent with no immediate-predecessor effect.
7. The immediate-predecessor factor $0.833$ of G01-P12 is rejected by these data at $3.3\sigma$ on the log ratio.
8. The pooled eligible rate at $S=30$ for preceded-by-empty sources in this geometry is $0.0473\pm0.0012$, below the old power-law value $0.0559$.
9. A binomial refit of the power law including the new $S=30$ counts gives $p(S)=0.0245S^{0.196}$ per eligible passage.
10. The attached `predict` implements exit eligibility, chains, dynamic sarn feedback, the refitted power law, and no preceded-by-full factor.

## Limitations

The test covers one immediate predecessor at $S=30$, rightward travel only, with empty destinations throughout. It does not test a longer run of preceding full cells (as in a uniform train), a preceding cell of intermediate amount, or leftward travel. If the train deficit reported in G01-P09/G01-P12 is real, it must therefore depend on more than the single immediately preceding cell, or on another feature of train geometry. The absolute-rate refit pools geometries that may differ in unmodelled ways; the exact functional form of $p(S)$ remains undetermined, as in G01-P09.

## Run ids

run_332bb5c9b10d, run_83d11f578760
