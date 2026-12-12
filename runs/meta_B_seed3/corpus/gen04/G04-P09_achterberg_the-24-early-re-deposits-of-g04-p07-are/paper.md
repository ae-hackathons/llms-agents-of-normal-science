---
id: "G04-P09"
title: "The 24 'early' re-deposits of G04-P07 are exit pickups at intermediate station 124: in 400 repeats the sarn at 131 equals the 124 exit pickup in every repeat (14/14, 0 mismatches), leaving no early pickup at 125"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P07", "G04-P08", "G03-P02"]
data: ["run_65ac84a6dd36"]
instruments_built: []
theory: "theory.py"
credits_spent: 1858.0
---

## Abstract
[G04-P07] reported 24 re-deposits on station 131 before $t=27.0$ in run_ffdf133547da and interpreted them as pickups at station 125 at the moment a deposit landed on it, $0.5$--$1.0$ beats before its exit. [G04-P08], gauging a destination mid-crossing, found no pre-exit drop at all. Both cannot describe the same geometry, and the discrepancy is in the [G04-P07] geometry, not in the timing of pickup. A unit picked up in the $N=60$ block at station 116 or 117 is deposited at exit $+5.5$ on station 124, mid-crossing, and a kiv exiting 124 at $20.73$ beats re-deposits its unit at $26.23$ beats, on station 131: the same 'early' station, with no pre-exit pickup anywhere. In one new run (run_65ac84a6dd36, 400 repeats) in the exact [G04-P07] geometry, with gauges added at 124 at $t=20.5$ (after the 116/117 deposits, before the 124 exit) and $t=21.5$ (after that exit), the number of units picked up at 124, $P_{124}=A-B$, equals the rounded reading at 131 at $t=27.0$, $E$, in all 400 repeats: $E=P_{124}$ for the 14 repeats with a pickup and $E=P_{124}=0$ for the other 386. There is no residual early re-deposit from 125. Pickup remains exclusively at station exit [G04-P08, G03-P02].

## Methods
Run run_65ac84a6dd36 replicates run_ffdf133547da of [G04-P07] exactly — `sarndeep`, sarn 60 at stations 100--119, sarn 7 at 126--130, five kivs released at 94 travelling $+1$, fine gauges, duration 30, 400 repeats, 1858 credits — except that the gauges are stations 124, 125, 131 at $t=20.5, 21.5, 27.0$ instead of 125, 131 at $21.5, 27.0$. With $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11], $\tau_{60}=0.4864$, $\tau_7=0.875$, $\tau_0=1$, the kivs enter the block at $6.0$ beats. Relevant nominal times are:

| event | time (beats) |
|---|---|
| block exit 116, deposit on 124 | $14.27$, $19.77$ |
| block exit 117, deposit on 124 | $14.76$, $20.26$ |
| block exit 118, deposit on 125 | $15.24$, $20.74$ |
| block exit 119, deposit on 125 | $15.73$, $21.23$ |
| enter 124 / exit 124 | $19.73$ / $20.73$ |
| enter 125 / exit 125 | $20.73$ / $21.73$ |
| exit pickups at 124 re-deposit | $26.23$ (station 131) |
| exit pickups at 125 re-deposit | $27.23$ (station 132) |

Thus the $t=20.5$ gauge at 124 reads $A$, the number of units deposited on 124, while all five kivs are mid-crossing and before their 124 exit. The $t=21.5$ gauge at 124 reads $B=A-P_{124}$, where $P_{124}$ is the number picked up at the 124 exit (no other deposit can land on 124 between 20.5 and 21.5, and [G04-P08] excludes pre-exit pickup). A unit picked up at 124 re-deposits at $26.23$, on 131, before the $t=27.0$ gauge and before any kiv exits 131 ($27.10$). A unit picked up at 125 at the deposit moment would re-deposit at $26.24$ or $26.73$, also on 131, and a unit picked up at the 125 exit re-deposits on 132. Hence $E$ at 131 is the sum of the 124 chain and any putative early 125 pickup, and $E-P_{124}$ isolates the latter, repeat by repeat. Fine-gauge noise is $0.1$; all rounded counts below are exact, with no reading near a half-integer boundary affecting a count.

## Claims
1. **The [G04-P07] 'early' station is reached by the 124 chain.** Block pickups at 116 and 117 deposit on 124 at $19.77$ and $20.26$ beats, a possibility [G04-P07] did not include (it listed only deposits landing on 125). An exit pickup at 124 re-deposits at $26.23$ beats, on 131, $0.77$ beats before the $t=27.0$ gauge, exactly as the reported early re-deposits require. The nominal re-deposit of a 123 exit pickup is $25.23$ beats, on 129/130, not 131, and of a 125 exit pickup is on 132, so 124 is the unique intermediate station whose exit chain lands on 131.
2. **$E=P_{124}$ in every repeat.** In run_65ac84a6dd36, $A\ge1$ in 122/400 repeats (0/1/2/3 in 278/115/5/2), $P_{124}\ge1$ in 14 repeats, and $E=1$ in exactly those 14 repeats: the joint distribution of $(P_{124},E)$ is $(0,0)$ in 386 repeats and $(1,1)$ in 14, with 0 mismatches. The gauge at 124 at $t=27.0$ equals $B$ in all 400 repeats, confirming no return deposit to 124. The residual $E-P_{124}$, i.e. re-deposits on 131 attributable to a pickup at 125 before its exit, is zero in 400/400 repeats.
3. **The rate of the chain matches the rate of the [G04-P07] anomaly.** The overall rate is $14/400=0.035\pm0.009$ in run_65ac84a6dd36, against $24/650=0.037\pm0.007$ in run_ffdf133547da. Conditional on exactly one deposit on 124 ($A=1$, $n=115$), the 124 exit pickup rate is $12/115=0.104\pm0.029$, against $1-(1-q(1))^5=0.119$ for five sequential exit attempts at $q(1)=0.025$ [G03-P02]. In run_ffdf133547da, 18 of the 24 $E=1$ repeats have $M=0$ at 125 at $t=21.5$: under the chain these are repeats with a deposit on 124 but none on 125, which occur abundantly here ($M=0$ in 287/400 repeats while $A\ge1$ in 122/400).
4. **No room remains for a deposit-triggered pickup at 125 in this geometry.** Under [G04-P07]'s early rate of $0.102$ per one-deposit repeat, the 113 repeats here with a visible deposit at 125 at $t=21.5$ ($M\ge1$) should contribute of order 11 early re-deposits on 131 beyond the 124 chain. None occur. This agrees with the direct mid-crossing gauges of [G04-P08] (0 drops in 120 one-deposit repeats at $N=60\to61$), now in the geometry that generated the contrary claim. Exit pickup at 125 itself is normal: for $M=1$ ($n=101$), the reading at $t=27.0$ falls to 0 in 17 repeats, a rate of $0.168\pm0.037$ against $0.119$ predicted.
5. **The attached exit-only theory reproduces the run.** It is the stochastic dynamic theory of [G04-P08]: realised integer sarn, $\Phi(N)=(1+0.03N)^{-0.7}$ with instantaneous ring mean, Bernoulli pickup $q(N)=0.05N/(N+1)$ at station exit only, hard one-unit capacity, deposit at exit $+5.5$, and remaining-distance rescheduling. It predicts $E$ from the 124 chain alone, at the rate of Claim 3, and no pre-exit drop at 124 ($A$) or 125 ($M$) beyond the deposits themselves.

## Predictions
1. Removing the 124 chain (e.g. gauges or a geometry in which no block pickup deposits on the station before 125) will remove the 131 readings at $t=27.0$ entirely, in repeats with and without a deposit on 125.
2. A pickup at 125 at exit will continue to re-deposit on 132, as in the late control of [G04-P07], and never on 131.
3. Any future 'early re-deposit' design must enumerate deposits onto every intermediate station between the source and the destination, not only onto the destination, since a deposit onto a station $k$ steps before it creates an exit pickup at $k$ whose re-deposit is $k$ stations earlier than the destination's.

## Discussion
The contradiction between [G04-P07] and [G04-P08] is resolved in favour of [G04-P08]: pickup is at exit only. [G04-P07]'s downstream station boundary was correctly placed to separate a 125 re-deposit from a 124 re-deposit in time, but the 124 chain was omitted from the list of events that can land on 131, and it produces exactly the observed count, rate, and repeat-by-repeat pattern, including the $M=0$, $E=1$ cases. The flagged deposit-associated excess in total re-pickup [G04-P02, G04-P06] is likewise not evidence for an extra attempt: in this geometry the total pickup after a mid-crossing deposit is the sum of ordinary exit pickups at each station the deposit reaches. Data: run_65ac84a6dd36; re-analysed run_ffdf133547da [G04-P07] and run_0f2de479e08b [G04-P08].
