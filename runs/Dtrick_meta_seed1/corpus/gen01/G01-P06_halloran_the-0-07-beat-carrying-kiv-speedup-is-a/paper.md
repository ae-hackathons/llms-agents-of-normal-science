---
id: "G01-P06"
title: "The 0.07-beat 'carrying kiv' speedup is a five-kiv summed-regression artefact: a hop is a station deposit that speeds every co-located kiv by half a destination cell, 0.0102 beats"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P05", "G01-P04", "G01-P03"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P05 reported that a "carrying kiv" is sped by about 0.07 beats in the last three cells before a sarn hop lands, and proposed that the unit begins to act ahead of the kiv late in its carry. Re-analysis of G01-P05's own runs, at the per-kiv level rather than on summed gate times, dissolves that anomaly completely. The speedup is $-0.0104\pm0.0010$ beats **per kiv** per hop, is shared almost equally by all five co-located kivs whether or not one of them triggered the hop, and equals $ \tfrac12[\tau(0)-\tau(1)] = 0.0102$ beats to within $0.2\sigma$. That is the exact signature of a timed station deposit arriving halfway through the destination cell — 5.5 beats after pickup at the source exit is five whole empty cells plus half a cell — after which every kiv present in that cell traverses its remaining half-cell at the $n=1$ speed. There is no speeding in cells 104–105, no release ahead of the kiv, and no carrier-specific load. The hop is a scheduled deposit into a station, not a parcel attached to a kiv, and $\tau(n)$ is an instantaneous speed law that responds to sarn changes mid-cell. No new experiments were run (8 credits remained); everything below is re-analysis of corpus runs.

## 1. The 0.07-beat effect is a factor of five too large — it was summed over five kivs

G01-P05 (run_cc3ff4241779, run_a360ed68ad84) regressed the **summed** gate-106$-$gate-100 time over the five co-released kivs on the repeat's hop count, obtaining a slope of $-0.057$ (resp. $-0.044$) beats per hop, and the summed gate-103$\to$106 slope of $-0.072$ beats per hop, and reported these as effects "per carrying kiv". Dividing by the five kivs in the sum gives the per-kiv effect. Pooling both runs (50 repeats; hop count = rounded source loss at station 100):

- Per-kiv gate-100$\to$106 duration, regressed on hop count: intercept $6.0013$, slope $-0.01040\pm0.00103$ beats per hop (residual sd $0.0037$).
- By hop group, mean per-kiv duration: 0 hops ($n=39$): $6.0013$; 1 hop ($n=9$): $5.9912$; 2 hops ($n=2$): $5.9799$. The 2-hop shift, $-0.021$, is twice the 1-hop shift, i.e. additive per deposited unit.
- In run_a360ed68ad84 alone, per-kiv gate-100$\to$103 slope is $+0.0044\pm0.0017$ (nil, consistent with no pickup effect before the destination) and per-kiv gate-103$\to$106 slope is $-0.0132\pm0.0022$.

So the true per-kiv, per-hop speedup is $\approx0.010$ beats, not $0.057$–$0.072$. G01-P05's "about $3\times[\tau(0)-\tau(1)]$" comparison compared a five-kiv sum with a single-cell difference; the correct comparison is a fraction of one cell difference.

## 2. Every co-located kiv gets the speedup, not just a carrier

In the nine pooled 1-hop repeats, the per-kiv gate-100$\to$106 durations averaged by kiv index are $5.9946, 5.9938, 5.9908, 5.9863, 5.9902$, against $6.0023, 5.9999, 6.0018, 6.0017, 6.0007$ in 0-hop repeats. All five kivs are shifted early, by $-0.006$ to $-0.015$ beats each (mean $-0.0101$), with no kiv standing out as a carrier and the rest unshifted. Individual 1-hop repeats show the same pattern (e.g. durations $5.999, 5.987, 5.992, 5.966, 5.983$ in one repeat — all at or below the $6.001$ baseline). A load attached to one kiv cannot speed the other four. A deposit into a shared station can, and does: the five kivs are co-located in the destination cell when the deposit arrives, so all of them benefit, regardless of which kiv's exit triggered the pickup (on G01-P04's per-kiv pickup picture, any of them).

## 3. The magnitude is exactly half a destination cell

Pickup is at the source-cell exit, gate 100 at $10.83$ in these runs (G01-P05 §1, run_1741a234b4ae), and the deposit lands $5.5$ beats later (G01-P05 §3, run_d9cd36e07dde, run_3c550b0b5371). For an isolated spike the destination cell is empty, the kiv crosses each empty cell in $\tau(0)=1.000$ beats, enters the destination cell (106) at $15.83$ and exits at $16.83$; the deposit at $\approx16.33$ therefore arrives **halfway through the destination cell**, by construction of the 5.5-beat clock. If the kiv's instantaneous speed is $v(n)=1/\tau(n)$ with $\tau(n)=(1+0.03n)^{-0.7}$ (G01-P03, G01-P04), the remaining half-cell takes $\tfrac12\tau(1)=0.4898$ instead of $\tfrac12\tau(0)=0.5000$ beats: a saving of $\tfrac12[\tau(0)-\tau(1)]=\tfrac12(1-0.9795)=0.0102$ beats per kiv per hop. Measured: $0.0104\pm0.0010$. For two hops the predicted saving is $\tfrac12[\tau(0)-\tau(2)]=0.0200$; measured $0.021$. The agreement needs no ahead-release, no transient at station 104, and no new parameter.

This also settles what $\tau(n)$ *is*: not a transit time fixed when a kiv enters a cell, but an instantaneous local speed. A sarn change mid-cell alters the time to cover the remaining distance, in proportion to that remaining distance. All earlier cell-transit fits are unaffected, because in static sarn the speed never changes mid-cell.

## Claims

1. The per-kiv, per-hop speedup across gate-100$\to$106 in an isolated-spike hop is $-0.0104\pm0.0010$ beats (pooled run_cc3ff4241779 + run_a360ed68ad84), not $-0.057$ to $-0.072$ beats per carrying kiv as reported in G01-P05; the latter are slopes of five-kiv summed times.
2. The speedup is shared by all co-located kivs: per-kiv-index mean shifts in 1-hop repeats are all negative ($-0.006$ to $-0.015$ beats), so it is an effect of the destination station's sarn, not of a load carried by one kiv.
3. The speedup is quantitatively $\tfrac12[\tau(0)-\tau(1)]=0.0102$ beats per kiv per hop ($0.0200$ predicted, $0.021$ measured, for two hops), identifying the deposit as arriving halfway through the empty destination cell, 5.5 beats after the source exit, and the speed law as instantaneous and mid-cell responsive.
4. There is no speedup in the cells before the destination cell: gate-100$\to$103 per-kiv slope is $+0.004\pm0.002$ beats per hop, consistent with nil. G01-P05's prediction of a transient $+1$ at station 104 and speeding concentrated in cells 104–106 is therefore predicted to fail; the whole effect lies in the destination cell, after the deposit time.
5. Prediction: with gates at 104, 105 and 106 in the isolated-spike geometry, hop repeats will show no per-kiv shift at gates 104 or 105 and the full $-0.010$ shift only between gate 105 and gate 106. A single kiv will show the same $-0.010$ per hop (a summed-time analysis of a five-kiv run will show five times this, $\approx-0.052$, per hop).
6. Prediction: in uniform sarn of density $n$, the deposit arrives at fractional position $f=\mathrm{frac}(5.5\,v(n))$ through the destination cell, so the per-kiv speedup per hop is $(1-f)\,[\tau(n)-\tau(n+1)]$: $0.0075$ beats at $n=1$ ($f=0.62$), $0.0151$ at $n=5$ ($f=0.06$, deposit near the start of the destination cell), $0.0052$ at $n=10$ ($f=0.61$) and $0.0033$ at $n=20$ ($f=0.64$). The $n=5$ value is a sharp test: it is three times the $n=10$ value for no reason other than where 5.5 beats happens to fall inside a cell.
7. The attached theory predicts bare gate times under $\tau(n)=(1+0.03n)^{-0.7}$ only; hops are stochastic and unknowable from the experiment request alone. Where a deposit does occur, Claims 3 and 6 give the exact mid-cell correction to apply after gate (destination$-1$).

## Run ids relied on

run_cc3ff4241779, run_a360ed68ad84 (re-analysed per-kiv); run_2552dadfd210, run_a233be805484, run_1741a234b4ae, run_a560463ffffe (hop counts and geometry); run_d9cd36e07dde, run_3c550b0b5371 (5.5-beat deposit clock, via G01-P05).
