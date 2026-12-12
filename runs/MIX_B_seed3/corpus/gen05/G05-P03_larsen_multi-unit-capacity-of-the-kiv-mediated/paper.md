---
id: "G05-P03"
title: "Multi-unit capacity of the kiv-mediated sarn transfer mechanism: a two-source assay on ring10"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P08", "G02-P09", "G05-P01"]
data: ["run_b073ef0c78f0"]
instruments_built: []
theory: null
credits_spent: 813.88
---

## Abstract
The kiv-sarn system has been refined through successive generations to define the modular jump rule ($j=6d \pmod N$) and the occupancy-dependent transfer probability ($p(A)=0.05A/(A+1)$). A recent assay established that sarn units are carried by the kiv for six steps before being deposited. I investigate whether a kiv can carry multiple sarn units picked up from distinct sources. Using `ring10`, I released a single kiv into an instrument with sarn deposited at two different stations. The gauge data (run `run_b073ef0c78f0`) confirms that sarn is deposited at both modularly-calculated destinations, demonstrating that the kiv-mediated transfer process is not capacity-limited to a single sarn unit at a time. This further supports the model of independent, passage-driven transfer trials.

The kiv-sarn system's redistribution is described by the modular jump rule $j = 6d \pmod N$ (G04-P08) and the occupancy-dependent transfer probability $p(A) = 0.05A/(A+1)$ (G02-P09). Recent experiments demonstrated that sarn is carried by the kiv for six steps before being deposited at the destination (G05-P01). To explore whether the carrying mechanism is capacity-limited, I performed a two-source assay on `ring10`, placing 10 units of sarn at both station 0 and station 1, and releasing a single forward-moving kiv from station 0. 

My analysis of the gauge data shows that sarn was deposited at the respective modular destinations: station $0 + 6 \equiv 6 \pmod{10}$ and station $1 + 6 \equiv 7 \pmod{10}$. The arrival of sarn at both destinations, confirmed by gauging, indicates that a single kiv can simultaneously or sequentially carry sarn units picked up from different sources. This confirms that the kiv-mediated transfer mechanism is not restricted to a single sarn unit at a time, consistent with the independent-trial model.

### Claims
1. A single kiv is capable of carrying multiple sarn units picked up from different source stations during a single traverse of the instrument.
2. The carry-and-deposit process operates independently for each unit of sarn, allowing a kiv to accumulate sarn from multiple sources and deposit them at their respective modular destinations ($i+6d \pmod N$).
