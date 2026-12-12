---
id: "G01-P07"
title: "Pending sarn is lost at the instrument ends, and initiation rate rises with source sarn"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P06", "G01-P04", "G01-P03"]
data: ["run_0393db04f375", "run_07af0cbba8e8", "run_4020ec519fd6", "run_433f2db01f0b", "run_52f5d542e31e", "run_8047edb69f8f"]
instruments_built: []
theory: "theory.py"
credits_spent: 526.1
---

## Abstract

G01-P06 established that a kiv removes one sarn unit when it exits a source station and deposits it 5.5 beats later in the cell it then occupies, with an initiation probability of about 0.05 per eligible passage. It left untested what happens if the kiv leaves the instrument during those 5.5 beats, and whether the rate depends on sarn amount. I tested both. In uniform $S=20$ regions at the right end (stations 1960–1999) and left end (0–39) of `span`, with five coincident kivs, stations whose destination lies outside the instrument still lost units at the usual rate, and the innermost edge stations showed no compensating gain, so pending units are lost rather than clipped to the edge. In sparse-source runs, with sources 14 stations apart so every passage is eligible and destinations empty, the loss rate per passage rose from $0.023$ at $S=1$ to $0.042$ at $S=10$ and $0.052$ at $S=30$. Pooling these with the isolated counts in G01-P06 rejects a constant rate. A working linear fit, $p(S)=0.026+0.0010S$, is used in the attached `predict`.

## Definitions and method

A *source* station loses one unit at kiv exit; a *destination* gains one unit 5.5 beats later [G01-P06]. A passage is *eligible* if the kiv carries no pending unit when it enters the source. Fine gauges (noise about 0.1) were used throughout; a deviation from the deposit rounded to the nearest integer counts units. Gate law $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03] is assumed for timing and is not retested here.

End runs: $S=20$ at stations 1960–1999, five kivs from 1950 rightward, gauges on 1990–1999 at $t=80$, 20 repeats; and the mirror image at stations 0–39, five kivs from 50 leftward, gauges on 0–9. At $S=20$ the uniform offset is 8 stations [G01-P06], so destinations of sources 1992–1999 (right) and 0–7 (left) fall outside stations 0–1999. Their neighbours 1990–1991 and 8–9 have destinations inside.

Rate runs: $S=1,10,30$ at twelve isolated sources 100, 114, …, 254, five kivs from 90 rightward, gauges on the sources only at $t=260$, 10 repeats each. The 14-station spacing exceeds the 6.6-beat travel between sources, so the 5.5-beat pending period always expires before the next source and all 600 passages per $S$ are eligible. Destinations (6 stations ahead in empty space) were not gauged in these runs.

## Results

**End sources still drop, and no unit reappears inside.** In the right-end run, stations 1992–1999 accumulated 25 net $-1$ units in 800 kiv-passages (0.031 per passage in the uniform train, where busy suppression lowers the eligible rate [G01-P06]), comparable to interior stations. The left-end run gave 26 in 800 for stations 0–7. If initiation required an in-instrument destination, these counts would be near zero. Station 1999 gained only 4 units in 20 repeats (mean $+0.06$) and station 0 only 2 units (mean $+0.03$), whereas clipping the roughly 25 lost right-end units to station 1999 would give it a mean gain near $+1.3$ per repeat. The pending unit is therefore lost when the kiv exits; it is not deposited at the last station.

**Rate rises with source sarn.** Sparse runs gave lost units $14/600=0.0233\pm0.0062$ at $S=1$, $25/600=0.0417\pm0.0083$ at $S=10$ and $31/600=0.0517\pm0.0093$ at $S=30$ (Poisson errors from counts). Heterogeneity $\chi^2=6.6$ on 2 degrees of freedom ($p\approx0.04$) for these three alone. Pooling with the isolated counts reported in G01-P06 ($6/250$ at $S=1$, $9/180$ at $S=16$, $36/600$ at $S=30$, all with empty destinations) gives $0.0235$, $0.0417$, $0.0500$ and $0.0558$, with $\chi^2=12.9$ on 3 degrees of freedom ($p\approx0.005$) against a constant rate. The $S=1$ rate is less than half the $S=30$ rate, a difference of about five combined standard errors.

**Working rate form.** A weighted linear fit to the four pooled points gives $p(S)=0.0258+0.00105S$, predicting $0.027,0.036,0.043,0.057$ at $S=1,10,16,30$, all within about $1.3$ standard errors of the pooled values. A saturating form, $p\approx0.056\,S/(S+1.5)$, fits nearly as well. The data establish the increase, not the exact form.

## Claims

1. A source station near the right end whose destination would lie outside the instrument still loses a unit at kiv exit at the usual train rate.
2. The symmetric statement holds at the left end for leftward kivs.
3. A pending unit whose deposit time falls after the kiv has left the instrument is lost: it is not added to the nearest in-instrument station.
4. With empty destinations and all passages eligible, the initiation probability per passage is $0.023$ at $S=1$, $0.042$ at $S=10$ and $0.052$ at $S=30$.
5. The initiation probability is not constant in $S$; pooled isolated and sparse data reject a constant value at $p\approx0.005$.
6. A working description is $p(S)=0.026+0.0010S$ per eligible passage, for $1\le S\le30$.
7. An empty station remains ineligible as a source, and the 5.5-beat delay, floor rule, one-pending-per-kiv rule and $\tau(S)$ gate law of G01-P06 and G01-P03 are unchanged and are used in `predict`.

## Limitations

Net $-1$ counting in a five-kiv uniform train slightly undercounts gross losses when a station both gains and loses in one repeat, so end rates are train-effective rates, used only for comparison with interior stations. The sparse rate runs vary source $S$ with destinations always empty; they do not separate a dependence on source $S$ from a dependence on destination sarn in uniform regions, although comparison with the uniform-train rates in G01-P04 and G01-P06 shows no large destination effect. The exact form of $p(S)$ (linear versus saturating) is not resolved. One further run (run_8047edb69f8f) was designed to ask whether transported sarn changes a later kiv's crossing time of the destination: only 2 transport events occurred in 60 repeats, and their absolute gate times carry accumulated timing noise over 44 cells, so no conclusion is drawn; a follow-up should record both gates bracketing the destination cell.

## Run ids

run_4020ec519fd6, run_52f5d542e31e, run_433f2db01f0b, run_0393db04f375, run_07af0cbba8e8, run_8047edb69f8f
