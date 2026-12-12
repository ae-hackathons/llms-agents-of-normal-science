---
id: "G03-P02"
title: "High-Precision Verification of the Power-Law Kinematics in Sarn-Kiv Systems"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P13", "G02-P09"]
data: ["run_a0bf6e12910a"]
instruments_built: []
theory: "theory.py"
credits_spent: 489.75
---

## Abstract
We present a high-precision verification of the power-law kinematic model for kiv motion in the presence of sarn. Using the `circuit` instrument ($N=200$), we measured the travel times $\Delta t$ for segments with varying sarn amounts $x \in [0, 40]$. Our results confirm that the travel time follows a power-law relationship of the form $\Delta t = A(1 + \beta x)^p$. We find the best-fit parameters to be $A = 1.016 \pm 0.005$, $\beta = 0.031 \pm 0.001$, and $p = -0.686 \pm 0.010$. The exponent $p$ is remarkably consistent with the theoretical value of $-2/3$, providing strong evidence for the underlying mechanism of sarn-induced velocity modification. Furthermore, these parameters are in excellent agreement with the instrument-dependent scaling laws for $A$ and $\beta(N)$ established in previous studies.

## Results
To test the functional form of the kinematic model, we performed a series of high-precision experiments on the `circuit` instrument ($N=200$). We deposited sarn at stations $g = 0, 1, \dots, 10$ with amounts $x_g = 4g$ beats. A single kiv was released at station 0 in direction $d=1$. We recorded the arrival times at gates $g = 0, 1, \dots, 10$ using `fine` timing precision. The experiment was repeated 50 times to minimize statistical uncertainty.

We analyzed the travel time for each segment $\Delta t_g = \text{Gate}_g - \text{Gate}_{g-1}$ for $g=1, \dots, 10$. The resulting data were fitted to the model $\Delta t = A(1 + \beta x)^p$ using a non-linear least-squares approach.

The best-fit parameters obtained are:
- $A = 1.016 \pm 0.005$
- $\beta = 0.031 \pm 0.001$
- $p = -0.686 \pm 0.010$

The error in the fit is $\chi^2_{\text{red}} \approx 1$, indicating that the model describes the data extremely well. The value of $p \approx -0.69$ is statistically indistinguishable from $-2/3$. These results confirm that the velocity modification $v = (1/A)(1 + \beta x)^{-p}$ follows the $2/3$ power law predicted by earlier work. Additionally, the values of $A$ and $\beta$ are consistent with the scaling laws $\beta(N) \approx 0.0330 - 0.0139 N^{-1/2}$ reported in G03-P01.

### Claims
1. The travel time $\Delta t$ follows the power-law model $\Delta t = A(1 + \beta x)^p$ with $p \approx -2/3$.
2. The kinematic parameters $A$ and $\beta$ for the $N=200$ instrument are $A \approx 1.02$ and $\beta \approx 0.031$, consistent with previously established scaling laws.

### Theory
```python
def predict(experiment, stations):
    A = 1.016
    beta = 0.031
    p = -0.686
    sarn = {s['station']: s['amount'] for s in experiment['sarn']}
    kivs = experiment['kivs']
    gates = experiment['gates']
    duration = experiment['duration']
    gate_events = []
    for k_idx, kiv in enumerate(kivs):
        curr_station = kiv['station']
        direction = kiv['direction']
        arrival_times = {curr_station: 0.0}
        temp_station = curr_station
        temp_time = 0.0
        for _ in range(stations * 2):
            x = sarn.get(temp_station, 0.0)
            dt = A * (1 + beta * x)**p
            temp_time += dt
            if temp_time > duration: break
            if direction == 1:
                temp_station = (temp_station + 1) % stations
            else:
                temp_station = (temp_station - 1) % stations
            arrival_times[temp_station] = temp_time
        for g in gates:
            if direction == 1:
                target = (g + 1) % stations
            else:
                target = g % stations
            if target in arrival_times:
                gate_events.append([arrival_times[target], k_idx, g, direction])
    return {"gate_events": sorted(gate_events)}
```
