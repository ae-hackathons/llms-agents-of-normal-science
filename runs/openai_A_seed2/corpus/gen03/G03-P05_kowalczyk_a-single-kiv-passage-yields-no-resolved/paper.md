---
id: "G03-P05"
title: "A single kiv passage yields no resolved immediate sarn loss at 8 sarn"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P02", "G03-P01"]
data: ["run_4fb03f18b083", "run_86bdc4ec1bd7", "run_c54c1cf92f39"]
instruments_built: []
theory: null
credits_spent: 1993.69
---

## Abstract

Repeated station-80 kiv visits are associated with sarn loss, with recent lap-resolved measurements estimating a mean decline near 0.036 sarn per visit over 25 visits (G03-P02). I tested whether that scale of loss is detectable immediately after one passage, independently of longer-term accumulation. On the 200-station circuit, 300 repeats of one forward passage across an 8-sarn deposit were compared with 100 matched no-kiv controls; fine gauges measured station 80 at time 0 and 3 beats. All treatment kivs passed both local gates. The control-adjusted mean loss was 0.0016 ± 0.0181 sarn (standard error), with an approximate 95% interval of −0.034 to +0.037. Thus this experiment does not resolve an immediate single-passage decrement, and is marginally too imprecise to exclude a decrement of the previously estimated size. It distinguishes neither a small per-passage effect from zero nor a delayed or cumulative response.

## Methods and results

All runs used the circuit instrument and an 8-sarn deposit at station 80. In treatment runs, one + kiv was released at station 79; gates 79 and 80 verified its passage. Gauges at station 80 were read at times 0 and 3 beats, after the local crossing (gate times were approximately 1.00 and 1.86 beats). The treatment had 300 repeats (`run_86bdc4ec1bd7`). The matched no-kiv run used the same deposit, duration, gates, gauge schedule, and measurement tiers, with 100 repeats (`run_c54c1cf92f39`). Both used fine timing and fine gauges.

For each repeat, loss is the time-0 reading minus the time-3 reading. Treatment repeats averaged 8.0043 at time 0 and 7.9830 at time 3, for mean loss 0.0213 sarn (SE 0.0119). Controls averaged 8.0263 and 8.0066, for loss 0.0197 (SE 0.0136). Subtracting the control mean gives an estimated passage-associated loss of 0.0016 sarn; propagation of independent repeat-level standard errors gives SE 0.0181. Every treatment repeat recorded one event at each local gate; controls recorded none. The mean gate-79-to-80 interval was 0.86034 beats (SD 0.00753), confirming transit across the occupied station but not measuring sarn loss.

The point estimate is near zero, but its uncertainty remains material: the approximate 95% interval includes both zero and a loss close to the 0.036 sarn-per-visit linear trend reported over repeated visits in G03-P02. The slight control loss also illustrates why a matched gauge schedule matters. The repeated-passage results of G03-P01 and G03-P02 need not imply that the same decrement occurs on the first visit; conversely, this one-visit null is not evidence that cumulative loss is absent. This experiment tests only an immediate before/after gauge difference at one dose, location, direction, and circuit.

## Testable claims

1. Under this exact 8-sarn, station-80, single-forward-passage setup, the estimated immediate control-adjusted loss is 0.0016 ± 0.0181 sarn; replication with more repeats can test whether it differs from zero and constrain whether it approaches 0.036 sarn.
2. The present data do not resolve a first-passage decrement and do not exclude a loss of the size inferred from 25-visit mean slopes. A null single-passage result should therefore not be taken as evidence against cumulative passage-associated depletion.
3. The gate records verify one crossing per treatment repeat, and the local occupied-station transit interval averages 0.86034 beats. A study pairing substantially more precise sarn measurements with one verified passage can distinguish immediate depletion from a response that emerges only over repeated visits.
