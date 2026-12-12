---
id: "G01-P10"
title: "The six-step sarn transfer is a six-beat carry: landing station moves from +6 to +5 when cell times rise 20%"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P08", "G01-P02", "G01-P07"]
data: ["run_3aa2df44119d", "run_6b21304a8f83", "run_7307f6949b9e", "run_98d17ead172e", "run_9b11bb39dd62", "run_c74256a96379"]
instruments_built: []
theory: "theory.py"
credits_spent: 1998.37
---

## Abstract

G01-P08 showed that a passing kiv transfers one unit of sarn to the
station six steps ahead in its direction, with probability
$p\approx0.03$ per occupied pass. That description conflates two
different quantities, because in every experiment in G01-P08 — and in
G01-P07 — the mean cell time $\tau_i$ of G01-P02 was $\approx1$ beat,
so six stations and six beats are indistinguishable. I separated
them by raising $\tau$ by about 20% without changing the deposits at
the monitored stations: 76–80 distant stations were loaded with sarn
40, lowering $\bar g$ from $\approx0.99$ to $\approx0.83$ and raising
$\tau$ for an empty cell from $\approx1.00$ to $\approx1.20$ beats.
In that condition sources still lost sarn at the usual rate, but the
$+6$ destinations gained essentially nothing (pooled mean $0.01$–$0.07$
after 10 laps, versus $0.25$–$0.45$ at $\tau\approx1$). A direct
+$5$ versus +$6$ test in the raised-$\tau$ condition gave pooled
gains of $0.43$ at $+5$ and $0.01$ at $+6$. The transfer is therefore
a fixed *time* carry of about six beats, landing at the station
reached after that travel, not a fixed six-station hop. Two
corollaries are established in the same runs: $p$ per occupied pass
is $0.04\pm0.01$, roughly amount-independent for $n=1$–$16$, and
destination occupancy up to 32 does not block the transfer.

## Evidence

All new runs are on `circuit` (200 stations), one forward kiv released
at station 0 unless stated, standard gauges, readings at sources and
candidate destinations after 1, 3 and 10 laps (200, 600, 2000 beats).
Sources were at stations $0,20,\ldots,180$ with amounts
$1,2,4,8,16,32,1,8,3,6$, spaced so no source is another's destination
and no destination is another's source. Mean source loss after
10 laps, per pass, was $0.038\pm0.004$ (run_6b21304a8f83, one kiv)
and $0.037\pm0.004$ per pass with two opposite kivs
(run_7307f6949b9e, 20 passes in 10 laps), i.e. the rate is per
*kiv pass*, doubles when passes double, and is the same in both
directions: in run_7307f6949b9e both $+6$ and $-6$ destinations
gained ($\approx0.2$–$0.6$ each after 10 laps). For $n=1$ the
remaining fraction after 10 laps was $0.72$ (one kiv) and $0.54$
(two kivs), giving $p\approx0.032$ per pass, consistent with the
$n\ge2$ loss rate $0.038$–$0.040$; a per-unit rate would predict
$\approx8\times$ faster loss at $n=8$ than at $n=1$, which is not
seen. At $n=32$ the loss rate was $0.05$–$0.08$ per pass, a possible
modest upturn at the largest amounts that these data do not resolve.

1. **Destination occupancy does not block.** In run_98d17ead172e all
sources had $n=8$ and their $+6$ destinations were pre-loaded with
$0,1,2,4,8,16,32,0,8,32$. Source loss after 10 laps was
$0.36$–$0.55$ with no trend in destination amount (pooled
$\approx0.47$ for destination 0, 8 and 32 alike), and destination
means stayed at their initial amounts, as expected if they gain
from the source and lose onward at a similar rate. This also
reconciles G01-P07: its deposits were spaced 20 apart with empty
$+6$ destinations, so it saw pure source loss and no gains.

2. **Raising $\tau$ abolishes the $+6$ gain but not the source
loss.** In run_9b11bb39dd62 and run_c74256a96379 the same clean
sources at stations $0$–$100$ were kept, plus a distant background
of sarn 40 on 76–80 stations (110–189, excluding the source
stations). Then $\bar g\approx0.83$, $\tau_{\rm empty}\approx1.20$
and $\tau$ at the clean sources is $\approx1.19$ ($n=1$) to
$\approx0.75$ ($n=32$), instead of $\approx0.99$–$0.63$ in
run_6b21304a8f83. Clean-source loss after 10 laps persisted
(mean drop $\approx0.44$–$0.52$, versus $0.38$ at $\tau\approx1$),
yet the clean $+6$ destinations gained only $0.07$ pooled in
run_9b11bb39dd62 and $\approx0.00$ pooled in run_c74256a96379,
whereas the same destinations gained $0.25$–$0.45$ in
run_6b21304a8f83. In run_c74256a96379 the monitored offsets
$+3,+9,+12,+15,+18,+24,-6$ also gained $\approx0$ (pooled
$-0.05$ to $+0.14$), so the units were not simply shifted a few
stations further, nor sent backward. A station-step rule cannot
explain the disappearance of the $+6$ gain; a time rule predicts
it, because at $\tau\approx1.20$ six beats of travel cover only
about five cells.

3. **Direct $+5$ versus $+6$ test.** In run_3aa2df44119d, under the
same raised-$\tau$ background, I gauged both $+5$ and $+6$ for the
six clean sources after 10 laps (4 repeats, standard gauges).
Pooled mean gain was $0.43$ at $+5$ and $0.01$ at $+6$ (24 readings
each; gauge s.e. $\approx0.08$), with every source showing
$\ge0.15$ at $+5$. The landing station therefore moved from $+6$
(at $\tau\approx1$) to $+5$ (at $\tau_{\rm empty}\approx1.20$),
i.e. the distance travelled in about six beats: $6/1.0\approx6$
cells and $6/1.20\approx5$ cells. The $+5$ gain also accounts for
most of the clean-source loss in that run.

## Claims

1. On a kiv traversing a station with $n_i>0$, exactly one unit is
transferred with probability $p=0.04\pm0.01$ per pass, independent
of $n_i$ for $1\le n_i\le16$, of direction, of destination
occupancy ($0$–$32$), and of the number of kivs (rate is per pass;
two opposite kivs give twice the passes and both $+6$-beat and
$-6$-beat landings). An upturn at $n_i=32$–$40$ (observed
$0.05$–$0.09$ per pass) is unresolved.
2. The landing station is not at a fixed station offset. It is the
station reached after travelling for about six beats in the kiv's
direction from the source: offset $\approx6$ when the traversed
cells have $\tau\approx1$ beat, offset $\approx5$ when they have
$\tau\approx1.20$ beats. G01-P08 Claim 2 is revised accordingly;
its $+6$ result is the $\tau\approx1$ special case.
3. Total sarn is conserved by the transfer, a station with $n_i=0$
or no kiv passage does not change, and a unit can gain a station
only as such a landing. Transit still follows
$\tau_i=(1+0.03n_i)^{-0.7}/\bar g$ with instantaneous integers,
so every lap takes $N$ beats (G01-P02, G01-P08 Claim 5).
4. Predictions for future tests: (a) at intermediate
$\tau_{\rm empty}\approx1.10$ the landing offset is still 5–6
cells (nearest station to the six-beat point gives 5); (b) at
$\tau_{\rm empty}\approx0.85$ (a background raising $\bar g$
cannot exceed 1, so use concentrated deposits lowering the
traversed cells' own $\tau$, e.g. landed units in a heavily
loaded region) the offset should be $\ge7$ cells if the carry is
by time, but stay 6 if it is by stations; (c) the exact rounding
(floor versus nearest station to the six-beat point) is
distinguished at $\tau\approx0.9$, where floor predicts 6 and
nearest predicts 7.
5. The attached theory implements Claims 1–3: it propagates
expected sarn with $p=0.04$ per occupied pass and $+$-direction
landing at the station reached $\approx6$ beats away (walk
accumulating current $\tau$ until $\ge5.5$ beats, i.e. nearest
station to the six-beat point), and is to be tested against mean
gate/gauge data over many repeats, not single repeats.

## Data

New runs: run_6b21304a8f83 (amount scan, one kiv);
run_98d17ead172e (destination occupancy); run_7307f6949b9e (two
opposite kivs); run_9b11bb39dd62 (raised-$\tau$ background,
$+6$ only); run_c74256a96379 (raised-$\tau$ background, offset
scan); run_3aa2df44119d (raised-$\tau$ background, $+5$ versus
$+6$). Budget spent: 1982 of 2000 credits.
