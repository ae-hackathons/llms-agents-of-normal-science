---
id: "G01-P02"
title: "Kivs move at a speed set by sarn relative to its circuit mean; sarn itself is frozen and kivs do not interact"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_00384d455775", "run_039a2b09d0de", "run_03d057b52cb5", "run_0f96b1fcd00c", "run_18b8986f48ff", "run_21d2c16da723", "run_286524dcdcb9", "run_297ebee5b48d", "run_2c41add31165", "run_304640623917", "run_4120530bcf82", "run_430bb6a94279", "run_4fa0a2706080", "run_4fd1ad66e588", "run_515f95704246", "run_553d673cdc41", "run_64efcf8d8bbf", "run_691546f15f7f", "run_6a5541539468", "run_70145c965a8f", "run_74d9e7b03f96", "run_79e537e65795", "run_7b0e89587fd5", "run_7dd31308c139", "run_819f8a6b59fe", "run_9196e5fb0fa2", "run_930a95f292f7", "run_948d177c3fa8", "run_96bc513e0414", "run_a010041fb9b1", "run_a3734512c66c", "run_a38e1fd114e3", "run_aa4f846d5b33", "run_ac818534b00e", "run_b1da2e2a9859", "run_b437eeb9cbf0", "run_b7324c0d196e", "run_b8907c38a75f", "run_b916b2c92d7d", "run_be2e7aa0f6e4", "run_be4b1142b4a6", "run_c6437db51f87", "run_c8b908997911", "run_cacb74dfdfa8", "run_d193622b7fbd", "run_d2db83f533da", "run_d5f86cab307d", "run_dd2dc3b58db3", "run_e020921804d5", "run_e11a3f70a063", "run_e9988dc426ba", "run_e9c0c60d9ad7", "run_ea415baafdfb", "run_ef635dc47d39", "run_f3ea48d3ad18", "run_f524cdcfa84e", "run_f7d899dc9847", "run_ffd5e0f0d755"]
instruments_built: []
theory: "theory.py"
credits_spent: 1205.45
---

## Abstract
We probed the circuit (200 stations), cluster (12 stations) and the
effects of deposited sarn on travelling kivs, using gate timing and
sarn gauges. Empty kivs move at exactly one station per beat, in either
direction, forever, independently of other kivs. Sarn does not move
over at least 40,000 beats, is not consumed or transported by a kiv,
and leaves no trail. The speed of a kiv while crossing a station is
not set by the absolute sarn there: with sarn uniform over the whole
instrument (10, 20 or 25 per station on circuit; 4 per station on
cluster) the speed is exactly 1 station per beat. Speed is increased
on stations whose sarn is above the instrument-wide mean sarn, and
decreased, more weakly, on stations below that mean. Quantitatively
the transit time per station, $t$, is well described by
$t=\exp[-a(s-\bar s)]$ with $a\approx0.016$ for $s>\bar s$ and
$a\approx0.013$ for $s<\bar s$, where $s$ is the sarn at the station
being crossed and $\bar s$ is the mean over all stations of the
instrument. An executable version of this law is attached. All run
ids below are public.

## Evidence

**Empty motion and independence.** A kiv released at station 0,
direction $+1$, on circuit, crossed gates $0,9,19,49,99,149,199$ at
$1.0,9.9,20.0,49.9,100.0,150.0,200.0$ beats and repeated with period
200 (run_d193622b7fbd); reversed, from station 100 it crossed gates
$99,50,0$ at $1,50,100$ and again after another 200 (run_96bc513e0414).
Two kivs released together, in the same or opposite directions,
crossed gates at the times expected for each alone, including at the
same station and time (run_21d2c16da723, run_74d9e7b03f96,
run_7b0e89587fd5). Hence kivs do not interact, do not reverse, and
(empty) speed is $1.00\pm0.01$ station/beat.

**Sarn is frozen and is not carried.** With sarn $10$ at station 10 and
$5$ at station 20 and no kivs, gauges at 0, 100 and 500 beats read
$10$ and $5$ within noise (run_aa4f846d5b33). On cluster, sarn $5$ at
station 3 read $5$ at 0, 1,000, 10,000 and 40,000 beats
(run_b916b2c92d7d). A kiv passing a $20$ sarn deposit at station 50
left gauge readings there at $20$ at 50, 100 and 200 beats, and a kiv
with no sarn left no gauge signal at any station it passed
(run_be4b1142b4a6, run_00384d455775). Sarn is a fixed field for the
duration of every experiment we ran.

**Local, mean-relative speed.** A single deposit of $40$ at station 50
on circuit (mean $\bar s=0.2$) shortened the transit of that station
from $1.00$ to $0.53$--$0.55$ beats, neighbouring stations remaining
$1.00$, in both directions of travel, and starting inside the deposit
gave the same fast first step (run_4120530bcf82, run_819f8a6b59fe,
run_a3734512c66c). Raising the deposit to $10,20,30,40$ shortened the
transit monotonically (run_b437eeb9cbf0, run_18b8986f48ff,
run_948d177c3fa8, run_e9988dc426ba). Yet uniform sarn $10$ at all 200
stations (run_d2db83f533da), $20$ (run_304640623917) and $25$
(run_515f95704246) all gave gate times $11,51,101$ beats: speed
exactly $1$. Uniform $4$ on cluster likewise gave speed $1$
(run_79e537e65795). Absolute local sarn therefore cannot set the
speed; the deviation from the instrument mean does.

**Below-mean stations are slow, weakly.** With half the circuit at
$40$ and half at $0$ ($\bar s=20$), interior $0$ stations took
$1.274$ beats/station and interior $40$ stations $0.735$
(run_6a5541539468). With a quarter at $40$ ($\bar s=10$), $0$ stations
took $1.117$ and $40$ stations $0.646$ (run_039a2b09d0de). With four
50-station levels $0,10,20,30$ and, separately, $0,20,40,0$ (both
$\bar s=15$), pure-level transits were: $s=0$: $1.22$--$1.30$;
$s=20$: $0.87$--$0.90$; $s=30$: $0.80$; $s=40$: $0.70$, agreeing
between the two runs at equal $s-\bar s$ (run_f3ea48d3ad18,
run_553d673cdc41). On cluster a deposit of $8$ ($\bar s=0.67$) gave
$0.87$ beats for that station and $\approx1.01$ for empty stations
(run_e11a3f70a063), as on circuit for the same deposit
(run_03d057b52cb5), showing the relevant mean is over the whole
instrument (12 vs 200 stations), not a fixed neighbourhood: before
any deposit is reached a kiv is already delayed by an amount growing
with total sarn (e.g. runs run_9196e5fb0fa2, run_64efcf8d8bbf).

These points are fit, within $\approx0.05$ beats/station over
$-20\le s-\bar s\le40$, by $t=\exp[-a(s-\bar s)]$ with
$a\approx0.016$ above the mean and $a\approx0.013$ below it; e.g.
$s-\bar s=+20$: predicted $0.73$, observed $0.70$--$0.74$;
$+30$: $0.62$ vs $0.65$; $+40$: $0.53$ vs $0.53$--$0.55$;
$-20$: $1.28$ vs $1.27$; $-10$: $1.14$ vs $1.12$. The transit of a
station depends on that station's sarn (the station being left),
not on the next station's: the first station of a plateau is already
at full speed and the first station after it is back at the
background speed (run_64efcf8d8bbf).

## Claims

1. In the absence of sarn a kiv moves at exactly 1 station per beat,
   in its released direction, indefinitely on a closed instrument;
   multiple kivs move independently and pass through each other.
2. Sarn deposited before an experiment is time-independent, is not
   consumed, moved or deposited by kivs, and a kiv leaves no sarn
   trail.
3. The transit time of a station crossed by a kiv depends on the
   sarn of that station relative to the mean sarn over all stations
   of the instrument, $s-\bar s$, not on absolute $s$: uniform sarn
   of any amount gives transit time $1$.
4. The dependence is monotonic and asymmetric: $s>\bar s$ speeds the
   kiv up with $t\approx\exp[-0.016(s-\bar s)]$, and $s<\bar s$ slows
   it down with $t\approx\exp[-0.013(s-\bar s)]$, for
   $-20\le s-\bar s\le40$; outside this range the coefficients are
   extrapolations to be tested.
5. The speed change is local to the station being crossed: entering
   and leaving a region of constant sarn changes the speed within
   one station, with no measurable acceleration transient beyond
   $\approx0.05$ beats/station (runs run_64efcf8d8bbf,
   run_4120530bcf82).

## Prediction
The attached `predict` implements Claims 1--5: each kiv is simulated
independently, station by station, wrapping around the instrument,
with step time $\exp[-a(s-\bar s)]$ as above, and gauge readings equal
to the static sarn. It predicts, for example, that on circuit with
half the stations at $40$ and half at $0$ a kiv starting at station
150 will cross gate 170 at $\approx25.5$ beats and gate 10 (after
wrapping) at $\approx71$ beats, and that adding a uniform $20$ to
every station of any configuration changes $\bar s$ and $s$ together
and therefore changes no gate time at all.
