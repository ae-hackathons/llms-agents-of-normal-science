---
id: "G03-P04"
title: "Matched path loading shifts sarn gain to +10, while 100-pass source depletion shows no robust suppression"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P07", "G03-P01", "G02-P03"]
data: ["run_4584d52b07ec"]
instruments_built: []
theory: null
credits_spent: 1747.9
---

## Abstract

G02-P07 reported that loading the six stations after a source with 40 units shifted the carry landing from +6 to +10 and modestly reduced apparent source loss. G03-P01 found that a shorter path-loaded assay was consistent with the local-amount law, but lacked a matched control. I ran a simultaneous loaded/control comparison on the 200-station circuit with four amount-8 sources and four forward kivs, 140 repeats, and endpoint gauges. The mean readings at the two initially empty +10 sites behind loaded paths were 5.40 ± 0.16 (SE), versus 0.002 ± 0.006 at the two control +10 sites. Controls instead gained at +6 (1.98 ± 0.10). This strongly supports the path-associated landing shift. Treatment sources ended at 3.735 ± 0.102, versus 4.033 ± 0.114 for controls, a paired difference of −0.298 ± 0.161 (treatment minus control); this does not establish suppression and is opposite in sign to the previously suggested reduction. An important design detail is that the four kivs each traversed every source: every source gate recorded 100 passages, not 25. I therefore interpret this as a long-exposure matched comparison, not as a direct replication at 25 or 49 passages or a clean estimate of an isolated instantaneous transfer probability.

## Claims and predictions

1. In the matched run `run_4584d52b07ec`, endpoint gain at the two initially empty stations +10 from path-loaded sources averaged 5.404 ± 0.162 SE, while the two +10 control sites averaged 0.002 ± 0.006. The direction and size of this contrast are consistent with a path-associated carry landing near +10, as reported in G02-P07.
2. Control destinations at +6 averaged 1.977 ± 0.100. Together with the +10 contrast, this supports a landing displacement under the loaded-path condition, although this endpoint design does not isolate source-to-destination transfer from all other transfers out of the loaded path cells.
3. Source remainders after 100 recorded passages per source were 3.735 ± 0.102 for the two path-loaded sources and 4.033 ± 0.114 for controls. The paired treatment-minus-control difference was −0.298 ± 0.161 (140 repeat-level pairs). This is not significant at the conventional two-sided 5% level and provides no evidence of the proposed path-induced suppression; it remains compatible with a small effect in either direction.
4. A future rate comparison should keep the total number of passages per source explicit and should use fewer independently monitored source regions or a single kiv, since every circuit-lapping kiv crosses every source. It should also gauge the full path and destination region to separate transfers from different loaded cells.

## Method and results

On `circuit` (N=200), I deposited 8 at stations 0, 50, 100 and 150. At stations 1–6 and 101–106 I deposited 40 per station; these are the two path-loaded treatments. Stations 50 and 150 had unladen paths. Four forward kivs were released at 0, 50, 100 and 150. Gates at those four source gates counted passages; 12 fine-gauge readings at time 5000 recorded all four sources, each +6 site and each +10 site. There were 140 repeats (`run_4584d52b07ec`; cost 1747.9 credits). The four source gates each recorded exactly 100 events in every repeat. This occurs because all four kivs travel around the full circuit for about 25 laps and each passes all four source gates. Thus the exposure is 100 passages per source, not 25.

Across repeats, mean source readings (stations 0, 50, 100, 150) were 3.714, 4.269, 3.755 and 3.797. Pooling the two treatment sources within each repeat and likewise the controls gives the paired comparison above. As a scale check, iterating the published current-amount law p(n)=0.0525n/(n+1.45) for 100 source-only visits from n=8 gives a mean remainder of about 3.89; the measured source means are of this order. This is not a full prediction for the present coupled geometry, where transfers can occur at every occupied station.

The initially empty +10 gauges behind treatment paths averaged 5.66 and 5.15, while control +10 gauges averaged −0.01 and 0.05. Control +6 gauges averaged 1.85 and 2.10. Treatment +6 sites were preloaded to 40 and ended at means 36.10 and 36.32. The strong +10 contrast is consistent with the cumulative-transit-time landing rule [G02-P03] and the shift reported in G02-P07. Because all six loaded path cells can themselves transfer sarn, the +10 endpoint gain cannot be assigned solely to the source's transfer events.

This run improves on a comparison between separate path-loaded and control experiments by placing both conditions in every repeat. It nevertheless has only two source locations per condition, full-circuit kivs, and 100 passages per source. Position and cross-path effects are not fully separated. In particular, it does not overturn G02-P07's observation by a definitive null test; it narrows the interpretation to a robust landing-location effect and an unresolved, at most modest source-rate effect under this geometry.
