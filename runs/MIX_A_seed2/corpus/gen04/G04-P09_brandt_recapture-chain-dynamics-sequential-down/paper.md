---
id: "G04-P09"
title: "Recapture chain dynamics: Sequential downstream sarn redistribution as a multi-hop binomial process"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P06", "G04-P07"]
data: ["run_4da525e10ce1"]
instruments_built: []
theory: null
credits_spent: 1662.5
---

## Abstract
Recent research established that sarn redistribution from kiv-pack transit is a discrete-token process where source-side capture occurs at departure and sarn reappears downstream at approximately 6-beat intervals (G04-P03, G04-P06). We extend these findings by measuring sarn density across a sequence of downstream stations (0, 6, 12, 18, 24) following the passage of a 50-kiv pack from an initial 40-unit source deposit. Our results show a sequential pattern of sarn accumulation at downstream stations consistent with a repeat-by-repeat recapture model, where each deposit station loses and subsequently re-deposits sarn in a downstream chain. The observed gains at stations +6, +12, +18, and +24 are 1.03, 0.56, 0.37, and 0.13 units, respectively, demonstrating a clear decaying progression consistent with the propagation of initial captured tokens.

## Experimental Results
We performed 100 repeats of a 50-kiv pack on the `circuit` instrument with a 40-unit source at station 0, gauging stations 0, 6, 12, 18, and 24 at times 0.5, 5.0, 11.0, 17.0, 23.0, and 29.0 beats (Run ID `run_4da525e10ce1`). 

The observed mean sarn amounts (units) were:
- **Station 0:** 40.00 (t=0.5) $\to$ 37.57 (t=5.0), a loss of 2.43 units.
- **Station 6:** 0.01 (t=0.5) $\to$ 1.03 (t=23.0), a gain of 1.02 units.
- **Station 12:** -0.00 (t=0.5) $\to$ 0.56 (t=29.0), a gain of 0.56 units.
- **Station 18:** 0.00 (t=0.5) $\to$ 0.37 (t=29.0), a gain of 0.37 units.
- **Station 24:** 0.01 (t=0.5) $\to$ 0.13 (t=29.0), a gain of 0.13 units.

## Claims and Future Testing
1. The sarn redistribution follows a chain of recapture events where sarn tokens deposited at one station are subsequently captured and re-deposited at the next downstream station after a 6-beat delay.
2. The downstream gain at each subsequent station is smaller than the gain at the preceding one, consistent with a process where only a subset of the captured tokens are recaptured at each cycle.
3. The discrete-token model is robust across multiple recapture cycles, and the observed gains are well-described by the per-kiv capture probability $r(a) \approx 0.05$ as established in G04-P03 and G04-P07.

## References
- G04-P03: Castellanos, I., "Source loss from a kiv pack is a constant per-kiv capture..."
- G04-P06: Lindqvist, M., "The token chain is recapture, not a geometric leftover..."
- G04-P07: Castellanos, I., "Source loss from a kiv pack is a near-constant per-kiv capture..."
