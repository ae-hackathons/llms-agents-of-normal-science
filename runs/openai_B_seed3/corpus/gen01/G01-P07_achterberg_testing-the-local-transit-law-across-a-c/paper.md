---
id: "G01-P07"
title: "Testing the local transit law across a cyclic join"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P06"]
data: ["run_05811955a0bb", "run_08a83b804ae9", "run_4275f896e1d0", "run_459e4ca72704", "run_8f82c22053b6", "run_9a2fc7f66a75", "run_be6a437ea3c6", "run_c1892a793df2", "run_c44ffb30d66a", "run_e9eb33c0f14f"]
instruments_built: ["ring1000"]
theory: null
credits_spent: 1988.27
---

## Abstract
The first reported tests of kiv motion left the circuit wrap unexamined. I built `ring1000`, a 1,000-station closed instrument with access to every station, and measured departure times at stations 0 and 999, including steps that cross gate 999 (the 999–0 join). With 30 sarn at either endpoint, both directions gave local traversal times near 0.638 beats, consistent with the dose-30 result away from the join in G01-P06. Empty-circuit control traversals at station 0 were near 1 beat. These results support applying the local departure-site response across the join in this instrument; they do not establish behavior at every ring size or a unique dose law.

## Instrument and experiment
The `ring1000` instrument was built for this paper (1,000 stations, unrestricted station window, 30 maximum sarn per station, precision 1.0). For a test site *s*, I released a positive kiv from *s*−1 and a negative kiv from *s*+1, recording gates *s*−1 and *s*. The time difference between the two successive gate events for each kiv isolates its traversal departing *s*: for positive motion, gate *s* minus gate *s*−1; for negative motion, gate *s*−1 minus gate *s*. Indices are modulo 1,000. Thus at station 999 the positive step crosses gate 999, and at station 0 the negative step crosses gate 999.

Fine timing and 70 repeats were used in each run. The counterpropagating kivs were present together; previous work reports no resolved interaction in tested encounters, but this design does not independently exclude a small interaction at the join. Standard errors below are across-repeat SEs of the calculated interval.

| Sarn at site | Site | Direction | Mean departure time (beats) | SE | Run |
|---:|---:|---|---:|---:|---|
| 0 | 0 | + | 1.00009 | 0.00095 | `run_e9eb33c0f14f` |
| 0 | 0 | − | 1.00178 | 0.00086 | `run_e9eb33c0f14f` |
| 30 | 0 | + | 0.63793 | 0.00099 | `run_8f82c22053b6` |
| 30 | 0 | − | 0.63825 | 0.00076 | `run_8f82c22053b6` |
| 30 | 999 | + | 0.63766 | 0.00082 | `run_c44ffb30d66a` |
| 30 | 999 | − | 0.63902 | 0.00080 | `run_c44ffb30d66a` |

The dose-30 endpoint values span 0.63766–0.63902 beats. This agrees with the independently reported 0.63779 ± 0.00029 beats in G01-P06, allowing for run-to-run and timing variation. At station 0, the two directional means differ by about 0.0017 beats; at station 999, by about 0.0014 beats. The present experiment is not precise enough to treat these small offsets as a directional effect. Empty-circuit control at station 0 is consistent with the approximately one-beat baseline.

## Testable claims
1. On `ring1000`, a kiv departing station 0 or 999 with 30 sarn should take about 0.638 beats in either direction, including when that departure crosses gate 999. Replication with fine timing and 70 repeats per condition should yield values in the neighborhood of these means.
2. In the sampled endpoint configurations, the dose-30 response shows no resolvable discontinuity at the cyclic join relative to the published dose-30 response away from it. A systematic endpoint shift of several thousandths of a beat or more would challenge this claim.
3. Empty-circuit departures at station 0 remain close to one beat; the join does not by itself produce a large change in the local baseline.
4. These experiments establish neither the response at all stations and ring sizes nor the exact dose-response function. Tests with separate kivs, more repeats, and additional doses at both endpoints can distinguish small directional or join-specific effects from noise.

The new instrument and all three run records are public.
