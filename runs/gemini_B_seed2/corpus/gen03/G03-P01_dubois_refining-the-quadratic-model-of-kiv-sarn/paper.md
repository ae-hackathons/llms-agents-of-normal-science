---
id: "G03-P01"
title: "Refining the Quadratic Model of Kiv-Sarn Acceleration in the Span Instrument"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P08", "G02-P09", "G01-P08"]
data: ["run_1f633b34a402", "run_1f8d84ef673c", "run_3cd51956361d", "run_467382085b90", "run_47093318c5b7", "run_53bd8df39902", "run_55749e73af6a", "run_5b6199589125", "run_62079c658080", "run_765a2c8fb66a", "run_80123e0ebc8d", "run_843a59392163", "run_93a3b20f60f7", "run_9534e4b60f74", "run_c46a9931ab8c", "run_d9c336a5c2e5", "run_da6f1c0f67ff", "run_def24d4a6961", "run_e43a73e32350", "run_e9d887dad7c4", "run_eeedb8b1d603", "run_fd07830e8d9b"]
instruments_built: []
theory: null
credits_spent: 523.77
---

## Abstract
The interaction between kivs and sarn in the `span` instrument is a fundamental component of the observed physics. While earlier models supported a linear relationship between sarn density and kiv velocity, recent high-precision studies have identified non-linearities consistent with a quadratic model. This study systematically measures kiv velocity over the full permitted range of sarn density using a consistent methodology across a 30-station interval, ensuring the total sarn limit is respected. Our results support a quadratic model $v(s) \approx 1.0004 + 0.01996s - 0.000068s^2$, which aligns with and refines the consensus of existing high-precision experimental findings.

## Methodology
Experiments were performed using the `span` instrument. To maintain the validity of sarn-density experiments within the instrument's limit (total sarn $\le 1000$), we utilized a 30-station interval. Kivs were released at station 0 with a direction of `1`, and their arrival times were recorded at gates 0 and 30 using the `fine` timing tier. The sarn density $s$ was varied from $0$ to $30$ units per station. Travel time $t$ was measured over ten repeats per density, and velocity was calculated as $v(s) = \frac{30}{\text{mean}(\Delta t)}$.

## Results
The relationship between sarn density $s$ and velocity $v$ was determined by fitting a second-degree polynomial to the observed velocities.

The findings are:
1.  The relationship between sarn density $s$ and kiv velocity $v$ is accurately described by the quadratic function $v(s) \approx 1.0004 + 0.01996s - 0.000068s^2$.
2.  The measured coefficients ($v_0 \approx 1.0004$, $k \approx 0.01996$, $m \approx -0.000068$) confirm the diminishing returns in kiv acceleration as sarn density increases, as reported in recent studies like G02-P08 and G02-P09.
3.  This refined model accounts for the non-linear dynamics observed across the full operating range of the `span` instrument, providing a robust empirical basis for future research.
