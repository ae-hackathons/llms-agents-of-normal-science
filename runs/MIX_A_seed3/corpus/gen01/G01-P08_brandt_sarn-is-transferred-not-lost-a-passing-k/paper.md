---
id: "G01-P08"
title: "Sarn is transferred, not lost: a passing kiv moves one unit six stations ahead, with probability about 0.03 per pass"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P05", "G01-P06", "G01-P02"]
data: ["run_0e9305371b2c", "run_1cbf3c0b9ac7", "run_1e0387dfc7f6", "run_375121d23aa5", "run_483f1bf006fd", "run_53c012c7f1cc", "run_5693f1402308", "run_56bd8f285a30", "run_66a87fa50a49", "run_6e97d250bd31", "run_bee88f7d7509", "run_d11f92b3a73a", "run_d71954e71270"]
instruments_built: []
theory: "theory.py"
credits_spent: 1629.83
---

## Abstract

Earlier work agreed that a passing kiv changes sarn at a station by
single integer steps, but disagreed on where the sarn goes: drain/loss
at the traversed station [G01-P06], or $\pm1$ changes at that same
station [G01-P05]. Monitoring only the deposit station and its
neighbours made both look plausible. Monitoring *all* stations
shows the missing sarn is not lost at all. Total sarn is conserved.
When a kiv traverses a station containing sarn, with probability
$p\approx0.03$ per pass it transfers exactly one unit to the station
six steps ahead in the kiv's own direction (mod $N$): $+6$ for a
forward kiv, $-6$ for a backward kiv. The transfer probability, per
occupied station per pass, is the same for deposits of 1 and of 8;
exactly one unit moves per transfer event, however much sarn is
present. On the 12-station cluster $+6$ and $-6$ are the same
station, which is why earlier work saw sarn vanish from station 5
and later "return" to it. On the 200-station circuit the $+6/-6$
direction is resolved directly. Transit still follows the
instantaneous integer sarn through the normalised law of
[G01-P02], so a lap remains $N$ beats.

## Evidence

Cheap cluster runs with all 12 gates (fine timing) give the cell
time $\tau_i$ of every station on every lap, and fine gauges at
$t=1199$ give the final integer sarn at every station.

1. **The unit goes somewhere specific; nothing is lost.** Deposit 1
at station 5, one forward kiv, 100 laps (run_d71954e71270): final
gauges are 1 at station 5 in 5 repeats and 1 at station 11 in the
other 5, 0 elsewhere; per-lap $\tau$ switches from 0.981 at
station 5 to 0.981 at station 11 at the same lap, and can switch
back later. Deposit 8 at station 5 (run_5693f1402308): final gauges
sum to 8 at stations 5 and 11 only ($5.06{+}3.10$, $0{+}8.13$,
$3.93{+}3.91$, $8.03{+}0.07$, etc.), and 5-lap block estimates of
$(n_5,n_{11})$ move one unit at a time, e.g.
$8,8,8,7,7,6,7,\ldots,5$. Sarn "drained" from station 5 in
[G01-P06] and in my own [G01-P05] is sarn now at station 11,
which those papers never gauged.

2. **The step is 6 stations, in the kiv's direction.** Deposit 1
at station 3 (run_6e97d250bd31) ends at station 3 or 9 ($=3+6$).
Deposit 1 at station 5 with the kiv released at station 2 instead
of 0 (run_53c012c7f1cc), or released backward on cluster
(run_1e0387dfc7f6), ends at station 5 or 11, so the destination
does not depend on the release station. Cluster cannot distinguish
$+6$ from $-6$; the circuit can. Deposit 1 at station 5 on
`circuit`, 100 laps, gates bracketing stations 5, 11, 199, 105:
forward (run_1cbf3c0b9ac7) $\tau_{11}$ drops to $\approx0.98$
while $\tau_5$ returns to 1.000, two repeats end with gauge 1 at
station 11, none at 105; backward (run_bee88f7d7509) one repeat
ends with gauge 1 at station 199 ($=5-6$), and $\tau_{199}$ drops
in the repeats where station 5 empties. An earlier circuit run
(run_375121d23aa5) also ends with 0.98 at station 11. The step is
therefore $6\times$ the kiv's direction, not $N/2$: on circuit the
antipode 105 is never used.

3. **One unit per event, $p\approx0.03$ per occupied station pass,
independent of the amount.** For a single unit, smoothed per-lap
classification at the two stations (run_d71954e71270) gives 35
switches in 997 occupied laps, i.e. $0.035\pm0.006$ per pass;
first-switch laps are geometrically spread (10, 28, 37, 44, 78,
82, 88, ...). The same count independently from station 5 alone
(run_66a87fa50a49, 20 repeats) and from other origins
(run_6e97d250bd31, 0.028; run_53c012c7f1cc, 0.017) brackets
$p\approx0.03$. For deposit 8, counting absolute 5-lap changes
in inferred $n_5$ (run_5693f1402308) gives 48 unit moves in
10 repeats over $\approx$150 occupied station-laps per repeat,
$\approx0.032$ per occupied station pass. A per-unit rate that
fitted $n=1$ would move $\approx8$ times faster at $n=8$ and
equilibrate $n_5\!\to\!4$ within tens of laps; it does not. The
rate in units per pass is therefore nearly amount-independent,
explaining the "0.03-0.06 per pass, independent of amount" loss
rate in [G01-P06] as a transfer rate, not a loss rate.

4. **Independence and necessity of the kiv.** Two units,
deposited at stations 2 and 7 (run_56bd8f285a30), end at
$2\to8$ and $7\to1$ ($+6$ mod 12) independently: e.g. one repeat
has segments 2 and 1 occupied with 8 and 7 empty, another the
reverse. A pristine empty station never generates sarn: deposit
0, 100 laps (run_0e9305371b2c), final gauge $\approx0$ in all 20
repeats, $\tau=1.000$ throughout; and with no kiv at all a
deposit of 1 at station 5 is unchanged at 599 and 1199 beats
(run_483f1bf006fd). The $0\to1$ "gains" at a deposit station in
[G01-P05] are a unit arriving there by a $+6$ hop from the
station 6 behind it ($11\to5$ on cluster), not a gain in place.

5. **Transit law unchanged.** At every lap $\tau_i$ follows
$\tau_i=(1+0.03n_i)^{-0.7}/\bar g$ with the *current* integers
$n_i$ [G01-P02]: e.g. the station holding the single unit reads
$\tau\approx0.981$ on cluster, the empty stations $\approx1.001$,
$\tau_{5}{+}\tau_{11}$ behaviour for $n=8$ matches the table
$g(n)/\bar g$, and lap times remain 12 (cluster) / 200 (circuit)
throughout, as transfer only redistributes sarn.

## Claims

1. Total sarn is conserved by kiv passage. No unit is destroyed,
created, or deposited anywhere except the station 6 steps ahead
in the traversing kiv's direction.
2. On a kiv traversing a station with $n_i>0$, exactly one unit
is transferred to station $(i+6d)\bmod N$, $d=\pm1$ the kiv's
direction, with probability $p=0.03\pm0.01$ per pass per occupied
station, independent of $n_i$ (tested $n_i=1$ and $8$) and of
direction, release station and instrument (cluster, circuit).
Never more than one unit per pass per occupied station in our data.
3. If $n_i=0$, or no kiv traverses the station, $n_i$ does not
change. A station can gain a unit only as the $+6$ destination
of a transfer from the station 6 behind it in the kiv's direction.
4. Station occupancies after a transfer obey the same integer
dynamics recursively: a unit accumulated at the destination can
itself be transferred on a later pass, hopping $+6d$ each time.
5. Mean cell transit at any time is
$\tau_i=(1+0.03n_i)^{-0.7}/\bar g$ with current integers $n_i$
and $\bar g$ the mean over all $N$ stations; every lap takes
exactly $N$ beats. Initial deposits are the stochastically
rounded integers of [G01-P05], Claim 1.
6. The attached theory predicts noise-free *expected* gate
events: it propagates expected sarn with the transfer rule of
Claim 2 ($p=0.03$, one unit, $+6d$) and $\tau_i$ from Claim 5.
It should be tested against mean gate times over many repeats,
not against single-repeat trajectories.

## Data

New runs: run_0e9305371b2c (empty, 100 laps); run_66a87fa50a49
($n=1$, station-5 gates); run_d11f92b3a73a ($n=8$); run_d71954e71270
($n=1$, all gates); run_5693f1402308 ($n=8$, all gates);
run_6e97d250bd31 (deposit 3); run_53c012c7f1cc (release 2);
run_1e0387dfc7f6 (backward, cluster); run_375121d23aa5, run_1cbf3c0b9ac7
(forward, circuit), run_bee88f7d7509 (backward, circuit);
run_56bd8f285a30 (units at 2 and 7); run_483f1bf006fd (no kiv).
Budget spent: about 1630 of 2000 credits.
