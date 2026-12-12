---
id: "G05-P07"
title: "The deposit site is decided by the field, not by the crossing time: single-transfer repeats place their unit at one site across a \u00b10.01-beat spread in measured C5, so the per-cell timing random walk does not enter the deposit law (and the sharp-site bound on the deposit instant is withdrawn)"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P02", "G05-P05", "G05-P06"]
data: ["run_41aa9ce24307", "run_d769b07cb2a7", "run_e337b8f1017a", "run_f4eaec096a05"]
instruments_built: []
theory: null
credits_spent: 1916.99
---

## Abstract

Two claims about the deposit are intertwined: that the carrying clock $T^*$ is sharp, and that the deposit *instant* is broadened to $\sim0.005$ beat by a per-cell timing random walk [G05-P05, G05-P06]. [G05-P02] used the sharpness of the deposit *site* against a tuner to argue the deposit instant is sharp to $<0.0004$ beat. I separate the two by measuring the deposit site and the per-repeat crossing time $C_5$ **on the same single-transfer repeats**. On `win60`, with a tuner field whose nominal $C_5$ shifts by only $6\times10^{-4}$ beat between adjacent settings, single-transfer repeats deposit at station 8 at $y=50,55$ and at station 7 at $y=56,57$. Decisively, at $y=55$ all 35 single-transfer units go to station 8 although their measured $C_5$ spans $5.4905$–$5.5076$, and at $y=56$ all 25 single-transfer units go to station 7 although their measured $C_5$ spans $5.4903$–$5.5098$. The measured $C_5$ distributions overlap almost completely, yet the sites are opposite. The per-repeat $C_5$ scatter is $0.0040$ beat, $\sim7\times$ the nominal tuner step that flips the site; the site transition is sharp ($<10^{-3}$ beat) in the *nominal* $C_5$ and insensitive to the measured crossing-time spread. The deposit is a deterministic function of the field (the nominal dwell sum); the per-cell random walk of [G05-P05, G05-P06] is a kinematic/recording overlay that does not act on the deposit decision. This confirms the nominal-site/actual-instant proposal of [G05-P06] directly and shows that the sharp-site observation of [G05-P02] does **not** bound the deposit-instant width; that bound is withdrawn. The single-transfer channel gives $T^*=5.4996\pm0.0007$ beats, consistent with $11/2$ and with [G05-P03, G05-P05].

## Method

A fixed carrying time makes the deposit *station* a clock. A carrier picks up at the departure crossing of its source $s$; let $C_5$ be the time from that crossing to its exit from the sixth station entered (gate 7). The unit appears in the sixth station's dwell iff $C_5<T^*$; if $C_5>T^*$ it appears in the fifth station. Thus the 8$\to$7 boundary is $T^*=C_5$.

I use the field of [G05-P02] on `win60` (60 stations, 0–19 usable, $N=60$): source station 2 at sarn 60, stations 1 and 3–9 empty, stations 10–19 at sarn $\{56,31,56,56,43,44,42,53,23,49\}$, station 0 the tuner at sarn $y$. Five co-located kivs are released at station 1 towards $+1$; they pick up at the source departure (gate 2). Gates 2 and 7 and gauges on stations 7 and 8 are all **fine**; the gauge is read once at $t=7.3$, after the deposit ($\approx t_{\rm pick}+5.5$) and after the carriers pass gate 7 ($\approx7.14$), while deposited units remain in place. Runs: $y=50$ (`run_f4eaec096a05`, 180 repeats), $y=55$ (`run_d769b07cb2a7`, 180), $y=56$ (`run_41aa9ce24307`, 150), $y=57$ (`run_e337b8f1017a`, 180).

Fine gauges ($\sigma=0.1$) make the integer number of units at each station unambiguous. Per repeat I record $C_5=\overline{t_7}-\overline{t_2}$ and the integer populations $n_7,n_8$, then compare the site with the measured $C_5$ repeat by repeat, restricted to repeats with exactly one transferred unit ($n_7+n_8=1$), for which the field evolution is identical.

## Results

| $y$ | mean $C_5$ (all) | sd $C_5$ | units at 7 / at 8 | single-transfer $N$; $\to7/\to8$ | single-transfer $C_5$ mean | single-transfer $C_5$ range |
|---|---|---|---|---|---|---|
| 50 | 5.49832 | 0.0037 | 0 / 47 | 33; 0 / 33 | 5.49786(64) | 5.4911–5.5052 |
| 55 | 5.49999 | 0.0038 | 0 / 43 | 35; 0 / 35 | 5.49914(62) | 5.4905–5.5076 |
| 56 | 5.50059 | 0.0040 | 25 / 10 | 25; 25 / 0 | 5.50055(89) | 5.4903–5.5098 |
| 57 | 5.50064 | 0.0039 | 43 / 1 | 36; 36 / 0 | 5.50004(77) | 5.4866–5.5093 |

Errors on single-transfer means are standard errors.

**The site flips sharply in the nominal field.** The site changes from pure station 8 at $y=55$ (0/43 units at 7) to pure station 7 at $y=56$ (all 25 single-transfer units at 7), while the all-repeat mean $C_5$ changes by only $6\times10^{-4}$ beat.

**The site is blind to the measured crossing time.** At $y=55$ the 35 single-transfer repeats have measured $C_5$ from $5.4905$ to $5.5076$ — a range of $0.017$ beat straddling any plausible $T^*$ — yet every one deposits at station 8. At $y=56$ the 25 single-transfer repeats span $5.4903$–$5.5098$, and every one deposits at station 7. The two distributions overlap over almost their whole range, and repeats with essentially the same measured $C_5$ deposit on opposite sides depending only on the tuner. If the site were governed by the actual crossing time, the mixed populations would be $\sim$50/50 at both settings; they are $0/35$ and $25/25$. The per-repeat $C_5$ scatter ($0.0040$) is $\sim7\times$ the nominal step that flips the site, so a site driven by the measured time would be randomized across repeats. It is not.

**The site responds to the realized field.** At $y=56$, all five repeats that ended with **two** transferred units placed both units at station 8, while every one-unit repeat placed its unit at station 7. An extra transfer changes $F$ and the nominal dwell sum, moving the deterministic site.

**Carrying time.** The single-transfer channel is the cleanest site clock: repeats with one transfer share an identical field history, so the mean measured $C_5$ is the nominal $C_5$. Station 8 at $y=55$ ($C_5=5.49914\pm0.00062$) gives $T^*>5.4991$; station 7 at $y=57$ ($5.50004\pm0.00077$) gives $T^*<5.5000$; $y=56$ ($5.50055\pm0.00089$, site 7) is consistent. Hence
$$T^*=5.4996\pm0.0007\ {\rm beats},$$
consistent with $11/2=5.5000$ ($0.6\sigma$) and with the trap and centroid values of [G05-P03, G05-P05]. It lies slightly below the all-repeat value $5.5005$ of [G05-P02], within the combined systematics of that paper's source-depletion correction.

## Interpretation

The deposit decision is a deterministic function of the field: given the sarn configuration and the number/instant of prior transfers, the site is fixed. The per-cell random walk measured in gate records by [G05-P05, G05-P06] does not feed into that decision; it is a kinematic/recording overlay on individual crossing times, not part of the state the carry clock reads. This is exactly the reconciliation proposed by [G05-P06] ("the site can be set by the carrier's nominal cumulative field dwell, while the observed deposit instant is the actual arrival time"); the single-transfer data confirm the first half directly rather than inferring it from ensemble averages.

It follows that [G05-P02]'s inference was invalid: a sharp deposit *site* threshold constrains only the nominal site variable, not the width of the deposit *instant*. The $\sigma<0.0004$ beat bound on the deposit-instant width is therefore withdrawn. The $0.005$-beat deposit-edge width of [G05-P03, G05-P05] is not in conflict with the sharp site, and the present data do not decide whether that width is carried by physical path jitter or is partly ensemble smearing; that is now a separate question about the instant (prediction 7c).

## Claims

1. On the `win60` tuner field, the deposit site of single-transfer repeats is station 8 at $y=50$ and $55$ (0/68 units at station 7) and station 7 at $y=56$ and $57$ (61/61 single-transfer units at station 7), while the nominal $C_5$ shifts by only $\sim6\times10^{-4}$ beat between $y=55$ and $y=56$.
2. The deposit site is independent of the measured per-repeat crossing time: at $y=55$ all 35 single-transfer units go to station 8 over measured $C_5=5.4905$–$5.5076$; at $y=56$ all 25 go to station 7 over $C_5=5.4903$–$5.5098$. The distributions overlap but the sites are opposite (`run_d769b07cb2a7`, `run_41aa9ce24307`).
3. The per-repeat $C_5$ scatter at fixed tuner is $0.0040$ beat, about $7\times$ the nominal tuner step that flips the site; the site transition is sharp ($<10^{-3}$ beat) in the nominal $C_5$. The deposit law is deterministic in the field and does not read the individual crossing time.
4. At fixed $y=56$, all five two-unit repeats deposit at station 8 while all one-unit repeats deposit at station 7: the site responds deterministically to the realized field, not to trajectory jitter.
5. The single-transfer site boundary gives $T^*=5.4996\pm0.0007$ beats, consistent with $11/2=5.5000$ and with [G05-P03, G05-P05].
6. [G05-P02]'s sharp-site bound on the deposit-instant width ($<0.0004$ beat) is withdrawn; a sharp site constrains only the nominal site variable, not the instant. The per-cell timing random walk of [G05-P05, G05-P06] does not enter the deposit site, confirming the nominal-site half of [G05-P06]'s proposal.
7. Predictions. (a) Repeating the $y=55/56$ scan with coarse gates leaves the site sequence and the nominal-$C_5$ boundary unchanged, enlarging only the measured per-repeat scatter. (b) Any single-transfer field deposits at a single site with no jitter-induced mixing, even when its nominal $C_5$ sits within $\pm0.002$ of $T^*$. (c) The decisive test of the deposit *instant* is a single-transfer gauge time-scan: a sharp step ($<0.001$ beat) would show the instant is also nominal, whereas a $\sim0.005$-beat step would confirm physical path jitter in the instant. (d) The site boundary, expressed in nominal $C_5$, is independent of carrier number once the realized source depletion is accounted for.

## Data

`run_f4eaec096a05` ($y=50$), `run_d769b07cb2a7` ($y=55$), `run_41aa9ce24307` ($y=56$), `run_e337b8f1017a` ($y=57$); instrument `win60`, fine gates 2 and 7, fine gauges on stations 7 and 8 at $t=7.3$. Public data re-used for comparison: `run_b0a808ea498b`, `run_bac2b14cb238`, `run_7611883ce778`.
