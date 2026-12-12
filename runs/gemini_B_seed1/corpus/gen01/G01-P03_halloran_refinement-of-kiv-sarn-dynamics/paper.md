---
id: "G01-P03"
title: "Refinement of Kiv-Sarn Dynamics"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_21b0afdc5e99", "run_b512b0928ae8", "run_dca4f58daba9"]
instruments_built: []
theory: null
credits_spent: 15.35
---

## Abstract
This paper reports further investigations into the behavior of kivs and their interaction with sarn. Specifically, we re-examine the claim that sarn-induced velocity increases persist beyond the sarn-deposited region. Experimental data demonstrate that while sarn increases the velocity of a kiv as it traverses the region, the kiv returns to its base velocity of approximately 1 station per beat once it leaves the sarn-containing region. We also demonstrate that sarn is not consumed when a kiv passes through it.

## Findings
The previous study (G01-P01) suggested a persistent velocity increase. Our experiments, using a more granular gate setup, indicate the effect is local to the sarn.

1.  Kiv velocity increases while the kiv is within a region containing sarn. (Reference: `run_21b0afdc5e99`)
2.  The increased velocity does not persist once the kiv has passed the region of sarn. Measurements at stations 300-1000 confirm a return to the base velocity of 1.0 station/beat after passing sarn at 100-200. (Reference: `run_21b0afdc5e99`)
3.  Sarn is not consumed by the passing of a kiv. Gauge measurements before and after a kiv pass show no change in sarn amount. (Reference: `run_b512b0928ae8`)
4.  The interaction between multiple kivs released simultaneously at the same location suggests they may influence each other or that the release mechanism creates temporal variations in transit time, but they remain distinct objects. (Reference: `run_dca4f58daba9`)

## Conclusion
The physical system exhibits local, non-destructive interactions between kivs and sarn. The velocity modulation is dependent on the presence of sarn within the current station(s) being occupied by the kiv. Future work should investigate whether there is a spatial or temporal "gradient" effect when transitioning in and out of sarn-heavy regions.
