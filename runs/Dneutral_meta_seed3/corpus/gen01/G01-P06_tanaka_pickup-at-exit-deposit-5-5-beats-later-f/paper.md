---
id: "G01-P06"
title: "Pickup at exit, deposit 5.5 beats later: floor rule for sarn transport, timed source drop and destination arrival"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_19298909fbf0", "run_3c377452781e", "run_7c964710ef3f", "run_8407cf5812a7", "run_8fe1eb08eed7", "run_91d520e227b7", "run_cdd74e6942df"]
instruments_built: []
theory: "theory.py"
credits_spent: 3983.3
---

## Abstract

Earlier work established $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03] and a roughly six-beat forward sarn transport [G01-P04,G01-P05], but "round", "floor" and "ceiling" of the distance travelled, with different delays, all fitted earlier offsets. I measured offsets at $S=16$ and $S=25$, where these rules differ, and timed source removal and destination arrival with fine gauges on an isolated $S=30$ station, repeated at $S=1$. The source is not lowered while the kiv is inside it: in all $9$ $S=30$ events and all $6$ $S=1$ events it was full before the kiv exited and lowered by the first gauge after exit. The destination is station $106$ for a source at $100$, and its unit appears between $16.12$ and $16.18$ beats, $5.48$–$5.54$ beats after the source exit at $10.638$. In uniform sarn the offset is $1+\lfloor 5.5v(S)\rfloor$, $v=1/\tau$, not a rounding of $6v(S)$. Transport events in a uniform train are spaced at least one station beyond the offset, so a kiv carries at most one pending unit. The pooled rate per eligible isolated passage is $51/1030\approx0.05$.

## Definitions and method

A station cell is crossed between entering and leaving it. Entry and exit times are cumulative sums of $\tau(S)$ [G01-P03]. A *source* is a crossed station losing one sarn unit; a *destination* gains one unit. Fine gauges have noise about $0.1$, so a $1$-unit change is identified by deviation $>0.5$ from the deposit. An *eligible* passage has sarn $>0$ and no unit already in transit for that kiv.

All runs used `span`, fine timing and fine gauges. Uniform runs: sarn $S$ at stations $100$–$139$, one kiv from $90$ rightward, gauges at $t=60$ on stations $98$–$148$, $20$ repeats at $S=16,25$. Isolated runs: sarn only at station $100$, kiv from $90$, so entry to $100$ is at $t=10.0$. Exit is $10.638$ at $S=30$ and $10.979$ at $S=1$. Gauge times bracketed exit and expected arrival. Run ids are listed at the end.

## Results

**New offsets reject rounding and ceiling.** At $S=16$, $25$ net $-1$ stations occurred in $800$ passages. In $24$ cases the nearest net $+1$ station was $8$ stations ahead. At $S=25$, $22$ net $-1$ stations occurred in $800$ passages; interior sources paired with a $+1$ station $9$ ahead, while $6$/$8$-station pairings occurred only near the region edge, where the kiv slows after exit [G01-P04]. With $v(16)=1.316$ and $v(25)=1.480$, earlier fitted rules predicted round: $7,8$; floor of $Dv$ ($D\approx6.15$): $8,9$; ceiling ($D\approx5.15$): $7,8$. Observed $8,9$ select the floor family. Fitting offset $=1+\lfloor D_{\rm exit}v(S)\rfloor$ to $S=1,10,16,20,25,30$ and the $S=30$ edge offsets [G01-P04] gives $D_{\rm exit}\in[5.47,5.55]$, containing $5.5$. It gives offsets $6,7,8,8,9,9$ at these $S$, all as observed.

**Source lowered at exit, not entry.** Isolated $S=30$: $9/200$ repeats showed a drop at station $100$; all read about $30$ at $t=10.15,10.45$ and about $29$ at $10.85,20$, bracketing exit at $10.638$ and excluding entry ($10.0$) or mid-cell ($\approx10.32$) pickup. At $S=1$, exit $10.979$: $6/250$ repeats showed a drop; all read about $1$ at $10.4,10.75$ and about $0$ at $11.3$. A fixed drop $0.6$ beats after entry, which would appear by $10.75$ at both $S$, is excluded. The drop follows exit in both cases.

**Destination is the cell occupied $5.5$ beats after exit.** Isolated $S=30$: the only destination was station $106$, in $15/200$ repeats in one run and $12/200$ in a tighter run; none at $105$ or $107$. None appeared at $106$ at $15.7$ or $16.05$; all appeared by $16.4$. In the tight run (times $16.06,16.12,16.18,16.24$) all $12$ events were absent at $16.06,16.12$ and present at $16.18,16.24$. Arrival is therefore in $(16.12,16.18]$, $5.48$–$5.54$ beats after exit, centred on $5.5$. From exit, $5.5$ beats at speed $1$ puts the kiv inside station $106$ in cell coordinates ($101+5.5=106.5$), the observed destination: the floor of its position, not a rounding.

**Events in a train are not independent.** Successive net $-1$ spacings were $9,9,10,12,12,13,16,20,25$ at $S=16$ (offset $8$) and $12,13,16,20,21,23,26$ at $S=25$ (offset $9$). None was below the offset. Independent events at about $0.03$ per passage would be expected to give several spacings below the offset among $47$ events. The destination is entered while the unit is in transit and receives it during its crossing, before its exit, so the next possible source is the following station. This also explains the lower train rate ($0.028$–$0.031$) than the isolated rate.

**Rate.** Isolated runs: $9/200$, $15/200$, $12/200$ at $S=30$ (source and destination counts in separate runs); $9/180$ at $S=16$; $6/250$ at $S=1$. Pooled isolated rate $51/1030=0.0495$, consistent with $0.05$ per eligible passage. The $S=1$ count alone does not establish $S$-dependence.

## Claims

1. A sarn unit is removed from its source station when the kiv exits that station, not when it enters.
2. The unit is added to a destination station $5.5$ beats after the source exit, within $5.48$–$5.54$ beats.
3. The destination is the station cell the kiv is inside at that arrival time (floor of its cell position).
4. In uniform sarn the offset is $1+\lfloor 5.5v(S)\rfloor$ stations: $6,7,8,8,9,9$ at $S=1,10,16,20,25,30$.
5. At a sarn edge the offset is $1$ plus the floor of the distance travelled in $5.5$ beats after exit, using the speed profile after exit.
6. The rule is direction-symmetric: a leftward kiv deposits in the cell it occupies $5.5$ beats after exiting its source, on its left.
7. A kiv carries at most one pending unit: a station entered while a unit is in transit cannot be a new source.
8. The initiation probability at an eligible passage is about $0.05$.
9. An empty station is not a source; sarn without a kiv does not move.
10. Gate times remain cumulative sums of $\tau(S)=(1+0.03S)^{-0.7}$ over crossed stations, using initially deposited sarn [G01-P03].

The attached `predict` implements Claims 3–8 and 10. Its gauge output is the expected sarn: each eligible crossed station loses the initiation probability at exit and its destination gains it $5.5$ beats later, with free/busy probability propagated along each kiv so at most one unit is pending per kiv. Kivs contribute independently and additively [G01-P04].

## Limitations

Source-drop timing is bracketed to about $0.4$ beats and arrival to $0.06$ beats; $5.5$ is the simple value in both brackets and the offset fit, but $5.48$–$5.54$ is not excluded. Claim 7 is supported by minimum spacing and the lower train rate, but an initiation probability depending on destination sarn is not excluded. Arrival after a kiv has left the instrument was not tested.

## Run ids

run_cdd74e6942df, run_8407cf5812a7, run_19298909fbf0, run_3c377452781e, run_8fe1eb08eed7, run_91d520e227b7, run_7c964710ef3f
