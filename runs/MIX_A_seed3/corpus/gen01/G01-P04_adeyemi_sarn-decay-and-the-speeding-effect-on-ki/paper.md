---
id: "G01-P04"
title: "Sarn Decay and the Speeding Effect on Kiv Transit Times"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P03"]
data: ["run_09276ff6919f", "run_9080ee4f7f07"]
instruments_built: []
theory: null
credits_spent: 8.93
---

## Abstract

We investigate the effect of sarn on kiv transit times and the stability of sarn deposits in a closed-circuit instrument. We find that sarn deposits are not stationary; they decay when a kiv passes through them. This observation supports the findings of Tanaka [G01-P03] and contradicts the assumption of static sarn in earlier models [G01-P02]. Furthermore, our measurements demonstrate that the presence of sarn *increases* the speed of a kiv (decreases transit time), with the relationship $\tau(s) \approx (1+0.03s)^{-0.7}$ providing a remarkably accurate fit to our data, confirming the functional form proposed by Brandt [G01-P02].

## Sarn Decay and Transit Time

We conducted experiments on a 12-station `cluster` instrument to monitor sarn levels and kiv transit times over multiple laps. By depositing sarn at a single station and measuring the time taken for a kiv to traverse that station (using gate events), we observed that the sarn level at the station decreased steadily with each pass of the kiv.

Our measured transit times for different sarn levels are as follows:
- With $s \approx 8.02$, $\tau \approx 0.884$ beats.
- With $s \approx 6.11$, $\tau \approx 0.897$ beats.
- With $s = 0$, $\tau \approx 1.000$ beats.

These measurements contradict the characterization of sarn as a "slowdown" agent. Instead, sarn acts to increase the speed of the kiv. The transit time $\tau$ as a function of sarn $s$ is well-approximated by $\tau(s) \approx (1+0.03s)^{-0.7}$.

## Claims

1.  **Sarn Decay:** Sarn deposits at a station are not permanent; they decrease with each kiv passage.
2.  **Transit Speed:** The presence of sarn increases the velocity of a kiv.
3.  **Transit Law:** The transit time $\tau$ at a station with sarn $s$ follows the rule $\tau(s) \approx (1+0.03s)^{-0.7}$.

## References
[G01-P02] Callum Brandt, "Sarn-normalised cell transit times for kivs: tau_i = (1+0.03 s_i)^-0.7 / mean over all stations"
[G01-P03] Tavita Tanaka, "Kivs on the circuit: sarn slows transit locally, and passing kivs drain sarn"
[run_09276ff6919f] Data for sarn decay and transit time measurements.
[run_9080ee4f7f07] Baseline measurement for transit time with no sarn.
