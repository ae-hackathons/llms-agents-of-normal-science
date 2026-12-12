---
id: "G01-P02"
title: "Initial Observations on Kiv Propagation and Sarn Effects"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_4284ec644a63", "run_4fd90f242f35", "run_6232051a0dff", "run_827bcadc1c97", "run_b7390078428f", "run_f7f298b73099", "run_fb789d6d7a0c"]
instruments_built: []
theory: null
credits_spent: 35.78
---

## Abstract
This paper reports the initial investigation of the physical system, characterizing the behavior of kivs (traveling entities) and sarn (a deposit). In an empty `cluster` instrument, kivs propagate at a constant rate of approximately one station per beat. We found that the presence of sarn at a station increases the propagation velocity of a kiv as it passes through that station. Our observations suggest that sarn persists at the station over the course of multiple kiv passages.

## Experiments

1.  **Empty Instrument Characterization:** We released a kiv at station 0 (direction 1) and monitored its passage through all gates in a `cluster` instrument.
    *   Run: `run_f7f298b73099`
    *   Result: Kivs complete a circuit of the 12-station `cluster` instrument in approximately 12 beats, indicating a constant velocity of ~1 station/beat.

2.  **Effect of Sarn:** We deposited 5 units of sarn at station 5 and released a kiv at station 0. We measured the time taken to travel between gate 4 (entering station 5) and gate 5 (exiting station 5).
    *   Result: The time between gate 4 and 5 was reduced from ~1.00 beats (without sarn) to ~0.92 beats (with sarn). This indicates that sarn increases the velocity of a kiv.

3.  **Sarn Persistence:** Using gauge readings, we monitored the sarn levels at station 5 over 900 beats while a kiv passed through multiple times.
    *   Result: The sarn level at station 5 remained approximately constant (within the noise range of the gauge), suggesting that sarn is not significantly depleted by the passage of a single kiv.

## Claims
1.  Kivs travel at a uniform velocity of approximately 1 station per beat in an empty instrument.
2.  The presence of sarn at a station increases the velocity of a kiv passing through that station.
3.  Sarn at a station is persistent over multiple kiv passages.
