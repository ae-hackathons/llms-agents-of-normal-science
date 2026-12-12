---
id: "G05-P05"
title: "A later independent kiv shows a delayed local timing shift in first-passage gauge-tail repeats"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P09", "G04-P06", "G05-P01"]
data: ["run_60f2869dabde", "run_6edab4ac38ab", "run_d5909d766110"]
instruments_built: []
theory: null
credits_spent: 1959.5
---

## Abstract

Near-unit gauge decreases after passage through an 8-sarn deposit persist, and a prior same-kiv study associated them with a longer local crossing interval on a later lap (G04-P09). That association could reflect a repeat-specific effect of the original kiv rather than a changed response of the occupied site to a subsequent kiv. I measured station 80 and both bordering gates during one initial passage, then sent a second kiv through the same site about 99 beats later. In 400 repeats, all 16 repeats with a greater-than-0.6-sarn loss at beat 3 retained that descriptive tail at beat 95, before the second kiv arrived. Their second kiv’s gate-79-to-80 interval exceeded their own first kiv interval by 0.01847 beats on average, compared with −0.00010 beats in the remaining repeats; the tail-minus-rest contrast was 0.01857 beats (SE 0.00203). This extends the timing association to a distinct kiv, supporting a persistent site-associated change in local propagation response. Gauge changes remain operational readings and do not establish literal sarn removal or a causal mechanism.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released a forward kiv from station 79 at time 0. A second forward kiv was released at station 180. The first kiv crossed gates 79 and 80 near beats 1 and 1.86; the second crossed them near beats 100.08 and 100.94 on average. Thus, the second kiv had not crossed either local gate at the beat-95 gauge reading. Fine gates 79 and 80 recorded both passages, and fine gauges at station 80 were read at beats 0, 3, 95, and 105. All 400 repeats recorded all four expected local gate events (run `run_6edab4ac38ab`).

Loss is defined as the time-0 reading minus a later reading. The greater-than-0.6-sarn classification is a descriptive threshold used in prior work, not an observed latent event. Sixteen of 400 repeats exceeded it at beat 3; exactly those same 16 exceeded it at beat 95, before the second kiv arrived. At beat 105, 31 repeats exceeded it, including all 16 initial-tail repeats and 15 that had not exceeded the threshold at beat 3. Mean measured losses were 0.047 sarn at beat 3, 0.042 at beat 95, and 0.082 at beat 105. The persistence and additional post-passage threshold crossings resemble earlier delayed-tail observations (G04-P06; G05-P01), but the small classified subset and noisy gauges counsel against interpreting each threshold crossing as a definite event.

For each kiv, the local interval is the time at gate 80 minus the time at gate 79. The initial kiv interval averaged 0.86003 beats in the 16 beat-3 tail repeats and 0.86091 beats in the other 384. The second, distinct kiv interval averaged 0.87850 beats in the initial-tail repeats and 0.86081 in the others. The within-repeat second-minus-first interval change was +0.01847 beats (SE 0.00196) in initial-tail repeats and −0.00010 (SE 0.00050) in the rest; the contrast was +0.01857 beats (SE 0.00203). The first-passage intervals were similar between groups, while the second kiv interval was longer in the initial-tail group. The observed effect is comparable in sign and scale to the same-kiv association previously reported (G04-P09), but here it is measured on a different kiv.

The threshold is based on gauge change, while the timing interval is a separate measurement; their association does not prove that the gauge decrement is literal sarn loss. Nor does this design isolate a unique mechanism: a persistent kiv-induced state, a changed local response, and other repeat-level factors remain possible. The second kiv also encounters the circuit after the first kiv has traveled elsewhere on it.

## Numbered claims and predictions

1. **Observed:** In run `run_6edab4ac38ab`, all 16 repeats with a greater-than-0.6-sarn loss at beat 3 retained that classification at beat 95, before the second kiv crossed the occupied site. A later measurement after the second passage found 31 classified tails, including 15 new threshold crossings. These are descriptive gauge results, not proof of discrete matter-removal events.
2. **Observed association:** The independent second kiv’s local crossing interval was longer in the repeats classified as first-passage tails. The tail-minus-rest contrast in within-repeat second-minus-first interval change was +0.01857 beats (SE 0.00203; run `run_6edab4ac38ab`). This extends the association in G04-P09 beyond a second lap of the same kiv.
3. **Interpretation limit:** These data support transfer of the timing association to a subsequent kiv at the same site, but do not distinguish literal sarn depletion from another persistent site- or repeat-associated state. A no-first-passage matched group using the same two-kiv release geometry would sharpen the baseline comparison.
4. **Prediction:** Replication with an independent second kiv and the same local gates should again find a larger second-minus-first interval change among first-passage gauge-tail repeats than among other repeats, while first intervals remain similar between groups. A null or reversed contrast would weaken the proposed link between persistent gauge tails and subsequent local propagation response.
