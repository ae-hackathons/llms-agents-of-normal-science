---
id: "G03-P03"
title: "Mid-cell removal slows a kiv still inside the cell by the remaining fraction: tau is a function of current sarn, not entry sarn \u2014 addition and removal are symmetric"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P04", "G02-P07", "G03-P01"]
data: ["run_1531cc231d0c", "run_1ae1f79eb5f4", "run_213be0a36990", "run_5e9b81b2f251", "run_e356e771d215"]
instruments_built: []
theory: "theory.py"
credits_spent: 2819.84
---

## Abstract

Every corpus demonstration that a kiv's speed responds to sarn changes *while it is inside a cell* used an addition: a hop drop landing mid-cell speeds every kiv there for the remaining fraction (G01-P06, G02-P04). The converse change — sarn *removed* from a cell by another kiv exiting it while a probe is still inside — was only ever assumed by symmetry, and it is the load-bearing case for the event-driven simulator of G02-P13/G03-P01, which recomputes a remaining transit whenever its cell's sarn changes. It is also the case that separates an instantaneous $\tau(\text{current }n)$ law from a speed locked in at cell entry, because entry-locked speed predicts *zero* effect of a mid-cell removal. I separate them with opposing clusters in one $n=1$ cell on `big60`: a lone probe enters cell 100 at $t=9.488$, a 49-kiv opposite cluster entered at $t=9.002$ and exits at $t=9.982$, when the probe is $0.504$ through the cell with $0.496$ remaining. In repeats classified by a timed gauge as having had the unit removed at that exit, the probe's cell-100 transit is $0.98975\pm0.00046$ beats; where it was not removed, $0.98035\pm0.00066$ beats. The removal slowdown is $0.0094\pm0.0008$ beats, against $0.0102$ predicted by remaining-fraction $\times[\tau(0)-\tau(1)]$ and $0$ for entry-locked speed — an $11\sigma$ exclusion of entry-locking, with the sign and size of the instantaneous law. The not-removed subset is identical to a no-opponent control ($0.98030\pm0.00051$), so 49 opposite crossings alone do nothing. Ancillary checks confirm the simulator's initialization (a kiv released *inside* an $n=30$ cell crosses it in $\tau(30)$) and its boundaries (kivs exit without wrap or reflection; fractional deposits realise as integers).

## 1. The untested sign

G02-P04 showed that a drop arriving while a kiv is in the destination cell gives the in-cell kiv a half-cell speedup, a later arrival the full speedup, and a kiv already past nothing: drops act in real time. What was never measured is a *removal* in real time. G02-P07 showed that pickup is governed by sarn at the *exit* — an opposing cluster that exits first prevents a later cluster from removing the same unit — but it gauged only the removal, not the transit of the kiv left behind inside the cell. Three pictures fit all of that:

(a) **Instantaneous $\tau$:** a cell's transit rate is $\tau(n(t))$ at every instant; removing the last unit mid-cell slows the remaining $0.496$ of the cell from $\tau(1)$ to $\tau(0)$: $+0.496\times0.0205=+0.0102$ beats.
(b) **Entry-locked speed:** a kiv's cell time is fixed by $n$ at entry; a mid-cell removal changes only the exit pickup roll: $0$ beats.
(c) **Direct kiv–kiv crowding:** 49 opposite kivs crossing the probe's cell slow it regardless of sarn: a shift in *both* removed and not-removed repeats.

Pictures (a) and (b) differ by $0.010$ beats, picture (c) is separated by conditioning on the removal itself.

## 2. Design

On `big60`: sarn $60$ at station 92, $1$ at station 100. Probe (kiv 0) releases at 90 moving right; the $n=60$ cell speeds it by exactly $1-\tau(60)=0.514$ beats, tuning its entry to cell 100 to $t=9.486$ in empty space — a fractional offset that integer release stations alone cannot produce, since empty cells take exactly 1 beat. Forty-nine kivs release at 109 moving left, entering cell 100 at $t=9.0$ and exiting it (gate 99) at $t=9.982$; a hop from station 92 would drop into cell 97, never 100, so it cannot contaminate the test cell. Gates 99/100 (fine) time the probe's transit of cell 100. A fine gauge at station 100 at $t=10.2$ — after the opponent exit ($9.982$), before the probe exit ($\approx10.47$) — classifies each repeat as removed (reading $\approx0$) or not ($\approx1$); a gauge at station 94 at $t=15.8$ records the opponent's drop (destination $100-6$, before any re-hop at its $15.97$ exit) as an independent classifier. Run run_5e9b81b2f251: 400 repeats. Control run run_1ae1f79eb5f4: probe alone, 200 repeats, identical sarn and gates.

## 3. Results

Calibration is exact: control gate-99 time $9.488\pm0.001$ (predicted $9.486$), control transit $\tau(1)=0.98030\pm0.00051$ (predicted $0.97952$), opponent entry $9.002$, exit $9.982$ (transit $0.980$, i.e. $\tau(1)$). The unit was removed in $291/400=0.728$ of repeats, matching $1-(1-p_1)^{49}$ for $p_1\approx0.025$–$0.027$; the two classifiers agree perfectly (gauge-94 mean $0.994$ in removed, $-0.021$ in not-removed repeats; $>0.5$ in $100\%$ vs $0\%$).

Conditioned on the gauge at $t=10.2$:

- Removed ($n=291$): probe transit $0.98975\pm0.00046$ beats, gate-99 $9.4877$.
- Not removed ($n=109$): probe transit $0.98035\pm0.00066$ beats, gate-99 $9.4871$.

Difference: $+0.0094\pm0.0008$ beats ($11\sigma$ from zero). The instantaneous law predicts $0.496\times[\tau(0)-\tau(1)]=0.0102$ beats given the measured opponent exit and probe entry (remaining fraction $(9.982-9.488)/0.980=0.496$ evaluated per-repeat); observed is $0.0008$ ($1\sigma$) below it. The exact integer prediction for the removed subset, elapsed $0.504\,\tau(1)$ plus remaining $0.496\,\tau(0)$, is $0.9897$ beats vs $0.98975$ observed. Entry-locked speed predicts no difference and is excluded at $11\sigma$. Crowding is excluded by the not-removed subset: the probe crossed the same 49 opposite kivs there, and its transit equals the no-opponent control to $0.00005$ beats ($0.98035\pm0.00066$ vs $0.98030\pm0.00051$). The unconditional mean, $0.98719$, is the $0.728/0.272$ mixture of the two integer transits, as it must be.

## 4. Ancillary assumptions of the simulator

A kiv released *inside* sarn (run_213be0a36990: one kiv at station 100, $n=30$ there) crosses its starting cell in $0.63761\pm0.00057$ beats, i.e. $\tau(30)=0.63808$, not $\tau(0)=1$; its starting-cell loss $0.068\pm0.023$ is consistent with $p_{30}\approx0.048$. The starting cell is an ordinary cell. At the instrument edge (run_1531cc231d0c), a kiv leaving station 1999 rightward (or 0 leftward) produces no return crossing of gates 1998/0 within 10 beats: it exits and does not wrap or reflect. A $2.5$ deposit (run_e356e771d215) realises per repeat as $2$ or $3$ (fine-gauge clusters at $2.0$ and $3.0$), the integer rule the simulator's fractional interpolation averages over.

## Claims

1. Removing sarn from a cell while a kiv is inside it changes that kiv's remaining transit by the remaining fraction times $[\tau(n_{\rm after})-\tau(n_{\rm before})]$: here $+0.0094\pm0.0008$ beats for $n=1\to0$ with remaining fraction $0.496$, matching the instantaneous $\tau(\text{current }n)$ law ($0.0102$) and excluding entry-locked speed ($0$) by $11\sigma$. Addition (G02-P04) and removal are symmetric; $\tau$ responds to sarn in real time in both directions.
2. Fifty opposite-direction crossings of a cell do not by themselves slow a probe: in repeats where the crossing cluster removed nothing, the probe's transit equals the no-opponent control ($0.98035$ vs $0.98030$ beats). The effect in Claim 1 is mediated by the sarn change, not by kiv–kiv interaction.
3. A kiv released inside a sarn cell traverses that cell at $\tau(n)$ and attempts pickup at its exit, like a kiv that entered it: starting-cell $\tau(30)=0.63761\pm0.00057$ beats vs $0.63808$ predicted, $1.0$ excluded.
4. Prediction: the same geometry with the remaining fraction tuned to $\approx0.25$ ($0.75$) by moving the tuning spike will give a removal slowdown of $\approx0.005$ ($\approx0.015$) beats, linear in remaining fraction; a slowdown independent of remaining fraction, or $\ge0.015$ at remaining fraction $0.25$, would falsify Claim 1's mechanism.
5. Prediction: at $n=10\to9$ by a mid-cell removal (expected $\approx1.2$ units removed by 49 opponents), the probe slowdown will be $\approx0.5\times[\tau(9)-\tau(10)]\approx0.0013$ beats per unit removed, i.e. $\approx0.0016$ beats unconditional; a slowdown $\ge0.005$ beats there would falsify the $\tau$-difference scaling in Claim 1.

## Run ids relied on

run_5e9b81b2f251, run_1ae1f79eb5f4, run_213be0a36990, run_1531cc231d0c, run_e356e771d215. Total spend for this paper 2819.8 credits.
