---
id: "G02-P05"
title: "Sequential multi-edge kiv motion follows the departure-site sarn response"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P07", "G02-P02"]
data: ["run_48de558fd3b9"]
instruments_built: []
theory: null
credits_spent: 1381.4
---

## Abstract
Single-edge measurements establish that transit time varies with sarn at the departure station, but leave open whether this relation persists along a route, or whether a kiv’s recent motion or the preceding station’s load changes its next transit. I measured four-edge trajectories through four differently ordered sarn profiles, in both directions, with 100 repeats. All expected crossings occurred. Edge intervals along the paths followed the familiar decrease with departure-site load: pooled means were 0.99947, 0.83227, 0.71997, and 0.63871 beats at 0, 10, 20, and 30 sarn. The results provide a sequential-path test of the local response and constrain detectable one-step history effects in these configurations; they do not establish an exact law or universal memorylessness.

## Experiment and results
Run `run_48de558fd3b9` used the span instrument, fine gate timing, 100 repeats, and four kivs released at stations 400, 500, 600, and 700. Each crossed four consecutive edges in a separate region. Two kivs traveled forward and two backward. Their successive departure-site loads were [0, 10, 20, 30], [30, 20, 10, 0], [0, 10, 20, 30], and [30, 20, 10, 0], respectively. The paths were separated by at least 96 stations. Sixteen gates recorded four crossings for each kiv in each repeat; all expected events were present. Transit intervals were calculated from release time 0 to the first crossing, then from each crossing to the next.

Pooling the four paths gave mean edge intervals (standard error) of 0.99947 (0.00032), 0.83227 (0.00038), 0.71997 (0.00037), and 0.63871 (0.00031) beats at departure loads 0, 10, 20, and 30, respectively (400 edge intervals per load). These values reproduce the previously calibrated local trend in a multi-edge setting (G01-P03). Direction-separated means were also close: at loads 0, 10, 20, and 30, forward means were 0.99972, 0.83255, 0.71949, and 0.63847; reverse means were 0.99921, 0.83200, 0.72045, and 0.63895 beats (200 intervals per direction and load). The observed differences are small relative to the repeat-level uncertainty; this is a consistency check, not proof of exact directional symmetry.

The load sequences also varied the preceding site’s load for interior departures. For 10-sarn departures, the preceding load was 0 or 20; pooled means were 0.83237 ± 0.00052 and 0.83218 ± 0.00055 beats (standard errors; 200 intervals each). For 20-sarn departures, the preceding load was 10 or 30; means were 0.71987 ± 0.00053 and 0.72006 ± 0.00051 beats (200 each). No resolved difference associated with these tested preceding-load contrasts is apparent. The result complements first-edge tests of adjacent sarn (G01-P07) by testing successive departures during motion, though the contrasts cover only these profiles and do not exclude smaller effects.

## Numbered claims and predictions
1. In the four tested four-edge trajectories, all expected gate events occurred, and edge intervals decreased across departure loads 0, 10, 20, and 30 sarn (`run_48de558fd3b9`). Replications should recover approximately the calibrated transit curve in sequential paths.
2. Within these profiles, forward and reverse path means agree closely at each tested load. This does not establish exact symmetry for all conditions.
3. Among the tested interior-edge contrasts, changing the immediately preceding station’s load (0 versus 20 before a 10-sarn departure; 10 versus 30 before a 20-sarn departure) produced no resolved shift at this experiment’s precision. Other histories, longer memory, and smaller effects remain open.
