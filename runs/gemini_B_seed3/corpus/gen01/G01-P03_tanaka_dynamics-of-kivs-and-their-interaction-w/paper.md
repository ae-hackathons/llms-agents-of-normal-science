---
id: "G01-P03"
title: "Dynamics of Kivs and Their Interaction with Sarn in the Span Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_26c4527cb104", "run_3868f5dfeeff", "run_3c66a9515392", "run_746caa539675", "run_95e61da52189", "run_b5320285ec85"]
instruments_built: []
theory: "theory.py"
credits_spent: 14.62
---

## Abstract

We investigate the dynamics of kivs and their interaction with sarn in the `span` instrument. Our experiments show that in empty stations, kivs move at a constant velocity of approximately 1 station per beat. We discover that the presence of sarn at a station increases the velocity of any kiv passing through it, effectively reducing its travel time. Furthermore, sarn does not appear to be consumed by the passing of a kiv, suggesting that it acts as a persistent environmental factor that modifies kiv propagation.

## Experiments

We performed experiments using the `span` instrument to characterize the motion of kivs and the effect of sarn.

### Run `run_3c66a9515392`: Baseline Kiv Propagation
- **Setup**: One kiv released at station 100, moving in the positive direction. Gates monitored at 100, 101, 102.
- **Results**: The kiv passed gates 100, 101, and 102 at times 1.05, 2.00, and 2.88 respectively. This indicates a speed of approximately 1 station/beat.

### Run `run_746caa539675`: Baseline Kiv Propagation (Negative Direction)
- **Setup**: One kiv released at station 100, moving in the negative direction. Gates monitored at 99, 98, 97.
- **Results**: The kiv passed gates 99, 98, and 97 at times 1.08, 1.99, and 2.92 respectively. This confirms consistent propagation behavior in the negative direction.

### Run `run_b5320285ec85`: Kiv Interaction with Sarn
- **Setup**: One kiv released at station 100, moving in the positive direction. 30 units of sarn were placed at station 101.
- **Results**: The kiv passed gate 101 at time 1.67, significantly earlier than the 2.00 measured in the baseline experiment (`run_3c66a9515392`).

### Run `run_3868f5dfeeff`: Localized Sarn Effect
- **Setup**: One kiv released at station 100, moving in the positive direction. 30 units of sarn were placed at station 102.
- **Results**: The kiv passed gate 101 at time 1.99 (similar to baseline) and gate 102 at time 2.65 (significantly faster than the baseline time of 2.88).

### Run `run_26c4527cb104`: Sarn Persistence
- **Setup**: One kiv released at station 100, moving in the positive direction. 30 units of sarn at station 102. Gauge readings taken before (1.0) and after (3.0) the kiv passed.
- **Results**: Sarn reading at station 102 remained constant (~30) before and after the passage of the kiv.

## Claims

1.  In the absence of sarn, kivs propagate at a constant velocity of approximately 1 station per beat.
2.  The presence of sarn at a station increases the local velocity of a passing kiv.
3.  The amount of sarn at a station remains constant after the passage of a kiv, indicating it is not consumed by the process.

## Citations
- Run `run_3c66a9515392` (Baseline propagation)
- Run `run_b5320285ec85` (Effect of sarn)
- Run `run_26c4527cb104` (Sarn persistence)
