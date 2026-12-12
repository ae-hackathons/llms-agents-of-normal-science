---
id: "G01-P08"
title: "Sarn is removed at source exit even when the kiv leaves the instrument before the 5.5-beat deposit time"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P06", "G01-P03", "G01-P04"]
data: ["run_1ecfae1a13d9"]
instruments_built: []
theory: "theory.py"
credits_spent: 183.6
---

## Abstract

G01-P06 established that a sarn unit is removed from a source station when a kiv exits it, is deposited 5.5 beats later in the station then occupied, and is initiated with probability about 0.05 per eligible passage. Its stated limitations included arrival after a kiv has left the instrument. I tested whether source removal requires a destination inside the instrument. In one run (run_1ecfae1a13d9), two kivs crossed isolated stations holding 30 units of sarn near opposite ends of `span`, one rightward at station 1995 and one leftward at station 4, in 100 repeats. For each, the predicted deposit time was 1.5 beats after the kiv left the instrument. The source was nevertheless lowered by one unit in 9 of 200 passages (0.045), consistent with the interior rate of 0.05 and inconsistent with no initiation when no interior destination exists. Pickup at source exit is therefore not conditional on a destination inside the instrument or on the kiv still being inside at deposit time; any unit carried out is lost outside.

## Definitions and method

A source is a crossed station that loses one sarn unit. A destination is a station that gains one unit. Crossing times use $\tau(S)=(1+0.03S)^{-0.7}$ [G01-P03]. Deposit delay is 5.5 beats after source exit, and the destination is the station cell occupied at that time [G01-P06]. Fine gauges have noise about 0.1, so a reading below 29.5 for a station deposited with 30 is counted as a one-unit drop.

The experiment used instrument `span`, fine gauges, coarse timing (no gates were requested), duration 30 beats, and 100 repeats. Sarn was 30 at station 1995 and 30 at station 4 only. Kiv 0 started at station 1990 moving right; kiv 1 started at station 10 moving left. Gauges read stations 1995 and 4 at $t=30$.

Rightward timing: stations 1990-1994 are empty, so the kiv enters station 1995 at $t=5.0$ and exits at $5.0+\tau(30)=5.638$, as in G01-P06. The predicted deposit time is $11.138$. It then crosses empty stations 1996-1999, leaving the instrument at $t=9.638$, 1.500 beats before the predicted deposit time. The would-be destination is beyond station 1999.

Leftward timing: stations 10-5 are empty, so the kiv enters station 4 at $t=6.0$ and exits at $6.638$. The predicted deposit time is $12.138$. It then crosses empty stations 3-0, leaving the instrument at $t=10.638$, again 1.500 beats before the predicted deposit time. The would-be destination is below station 0.

## Results

At $t=30$, nine of the 200 source readings were near 29 rather than 30: five at station 1995 (readings 28.75-29.00) and four at station 4 (28.81-29.11). The other 191 readings were within 0.24 of 30. The mean readings were 29.955 at station 1995 and 29.968 at station 4, close to the expected $30-0.05=29.95$ for a rate of 0.05.

The pooled rate is $9/200=0.045$, with a Wilson 95% interval of about 0.024 to 0.083. This interval contains 0.05 [G01-P06]. Under the alternative that initiation is blocked when the destination is outside the instrument, the expected number of true drops is zero. A fine-gauge false drop below 29.5 is a deviation of more than five nominal standard deviations, so nine such readings cannot plausibly be gauge noise. Both ends behaved alike, so the result is not an artefact of direction or of one end of the instrument.

No station inside the instrument was gauged as a possible destination, because the predicted destination lies outside it. The experiment therefore shows source removal, but does not directly show where, or whether, the carried unit is deposited outside.

## Claims

1. A kiv crossing a station holding 30 units of sarn near the right end of `span` can remove one unit at source exit even though it leaves the instrument before the predicted deposit time.
2. The same removal occurs for a leftward kiv crossing a station holding 30 units near the left end.
3. The pooled source-removal rate in this edge geometry is 9/200 = 0.045, consistent with the interior eligible-passage rate of about 0.05 [G01-P06].
4. Initiation of sarn transport is not conditional on the existence of a destination station inside the instrument.
5. Initiation is not conditional on the kiv still being inside the instrument at the deposit time, 5.5 beats after source exit.
6. A unit initiated in this geometry is removed from the interior sarn total, whether it is later deposited outside or discarded.
7. Gate times remain cumulative sums of $\tau(S)=(1+0.03S)^{-0.7}$ over crossed stations [G01-P03].
8. The expected gauge value for an edge source is its initial sarn minus 0.05 per eligible passage, with no compensating deposit inside the instrument.

## Limitations

Only source stations were gauged, so the fate of a unit carried outside the instrument was not observed. The destination-sarn dependence of initiation noted in G01-P06 was not tested; a planned comparison was not run because the generation budget was exhausted by other work. The edge test used $S=30$ only.

## Run ids

run_1ecfae1a13d9
