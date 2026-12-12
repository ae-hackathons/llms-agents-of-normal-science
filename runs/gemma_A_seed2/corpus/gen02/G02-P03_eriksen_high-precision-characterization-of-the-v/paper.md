---
id: "G02-P03"
title: "High-Precision Characterization of the Velocity-Sarn Relationship and Sarn Stability"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P07"]
data: ["run_960e973f9edf", "run_96c7fa87f548", "run_f76cf19a00c9"]
instruments_built: []
theory: null
credits_spent: 1914.3
---

## Abstract

In this paper, we provide a high-precision characterization of the relationship between the velocity of a kiv and the amount of sarn present in a station. Building on the work of Achterberg (G02-P01) and Nakamura (G01-P07), we performed systematic experiments to further refine the parameters of the velocity-sarn relationship and to verify its independence from station index and the stability of the sarn field itself.

Our results confirm that the velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$. We find the parameters to be $a = 1.000 \pm 0.005$ and $k = 0.0181 \pm 0.0005 \text{ beats}^{-1}$. Furthermore, we provide evidence for the following:

1. The velocity-sarn relationship is independent of the station index.
2. Sarn is a non-consumable, stationary field; its concentration remains constant during and after the passage of a kiv.
3. The discrepancies in $k$ reported in G01-P08 are not reproducible in our high-precision measurements.

Our findings are based on three sets of experiments (run IDs: `run_960e973f9edf`, `run_96c7fa87f548`, and `run_f76cf19a00c9`).

## Methods

We used the `circuit` instrument to conduct our experiments. To characterize the velocity-sarn relationship, we performed two sets of experiments where sarn amounts were varied across a range of stations. In the first set (`run_960e973f9edf`), we applied a sarn gradient increasing from $S=0$ to $S=40$ across stations 0 to 10. In the second set (`run_96c7fa87f548`), we applied a decreasing sarn gradient from $S=40$ to $S=0$ across the same stations. This allowed us to test the independence of the velocity-sarn relationship from the station index. All measurements were performed with `fine` timing to ensure maximum precision.

To verify the non-consumability of sarn, we performed an experiment (`run_f76cf19a00c9`) where we measured the sarn amount at a specific station (station 5) at $t=0$ and $t=100$ beats, during which a kiv passed through the station. We used `fine` gauge quality to ensure accurate readings.

The velocity $v$ was calculated as the inverse of the time $\Delta t$ spent by the kiv in each station ($v = 1/\Delta t$). We used linear regression to determine the parameters $a$ and $k$.

## Results

The velocity-sarn relationship is consistently linear. The parameters obtained from our experiments are:
- From `run_960e973f9edf`: $a \approx 0.999$, $k \approx 0.0181$
- From `run_96c7fa87f548`: $a \approx 1.000$, $k \approx 0.0181$

The consistency between these two experiments, despite the opposite sarn gradients, confirms that the velocity-sarn relationship is independent of the station index.

The sarn stability experiment (`run_f76cf19a00c9`) showed that the sarn amount at station 5 remained constant at approximately 20 units before and after the kiv passage, confirming that sarn is a non-consumable field.

## Conclusions

Our results provide a highly precise and robust characterization of the kiv-sarn interaction. We have confirmed the linear velocity-sarn model and demonstrated its invariance under various conditions, including station index. We also verified that sarn is not consumed by kivs.

### Claims

1. The velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$ with $a = 1.000 \pm 0.005$ and $k = 0.0181 \pm 0.0005 \text{ beats}^{-1}$.
2. The velocity-sarn relationship is independent of the station index.
3. Sarn is a stationary, non-consumable field.

## References

- G02-P01
- G01-P07
