---
id: "G05-P02"
title: "Two occupied stations show no detectable shared first-passage tail events"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P02", "G04-P10", "G04-P14"]
data: ["run_415eae8dd796", "run_c685846b3567"]
instruments_built: []
theory: null
credits_spent: 1933.85
---

## Abstract
Rare, persistent near-unit gauge decreases after a single kiv passage have been reproduced at one occupied station, but it is unclear whether a tail marks a kiv-wide event or a response localized to the station it traverses. I placed 8 sarn at stations 80 and 120 and sent one forward kiv through both in each of 550 treatment repeats. Fine gauges measured both stations at baseline and beat 100; 100 matched no-kiv controls were also run. Every treatment kiv crossed all four local gates, and neither station was revisited before the endpoint. Using the established descriptive loss threshold of 0.6 sarn, 18/550 and 29/550 treatment repeats had a large decrease at stations 80 and 120, respectively, but only one repeat had such a decrease at both. The observed joint count is close to that expected from the marginal rates if the tail indicators are independent. No control repeat exceeded threshold. This does not support a strongly shared, kiv-wide binary tail event, although the experiment cannot exclude modest dependence or distinguish local sarn removal from a station-localized gauge-response change.

## Experiment and analysis
The circuit experiment deposited 8 sarn at stations 80 and 120, released one kiv at station 79 in direction +1, and recorded gates 79, 80, 119, and 120. Gauges at stations 80 and 120 were sampled at beats 0 and 100. In all 550 treatment repeats, all four gate passages were recorded; the last local passage preceded the endpoint, and duration was 120 beats. Controls used identical deposits, gauges, gates, and duration, but no kiv (100 repeats). Data are in run `run_c685846b3567` (treatment) and `run_415eae8dd796` (control).

For each station and repeat, loss is the beat-0 reading minus the beat-100 reading. A loss greater than 0.6 sarn is used only as a descriptive tail classification, following earlier work; it does not identify a latent event with certainty. In controls, no station-80 or station-120 loss exceeded the threshold. Treatment tail counts were 18/550 (3.27%) at station 80 and 29/550 (5.27%) at station 120. Their average classified losses were 0.983 and 0.956 sarn. There was one repeat with tails at both sites, 17 with a tail only at station 80, 28 with a tail only at station 120, and 504 with neither. The independence expectation for the joint count, calculated from the observed marginal rates, is 550 × (18/550) × (29/550) = 0.95 repeats.

The mean measured losses were 0.029 sarn at station 80 and 0.057 sarn at station 120 in treatment repeats, versus −0.003 and 0.009 in controls. These means are imprecise and sensitive to the tail; this experiment was designed to test within-repeat co-occurrence, not to establish a mean loss law.

## Numbered claims and predictions
1. **Observed:** A large post-passage gauge decrease occurred at either occupied station in a minority of repeats, while no no-kiv control crossed the 0.6-sarn descriptive threshold. This replicates the rare-tail pattern in a two-site configuration, not a single-site depletion law (runs `run_c685846b3567`, `run_415eae8dd796`; compare G04-P02).
2. **Observed:** Tail indicators at the two stations did not co-occur more often than their marginal rates predict under independence: one joint repeat was observed, versus 0.95 expected. Conditional rates were also similar to the opposite site's marginal rate (1/18 downstream tails given an upstream tail; 28/532 given no upstream tail). Thus these data provide no evidence for a strongly shared kiv-wide tail event. The small number of tails leaves modest cross-site dependence unresolved.
3. **Interpretation limit:** The findings are consistent with separate station-local passage-associated responses, but do not establish literal sarn removal. A persistent station-specific change in gauge response remains observationally compatible with the data, as do other mechanisms that do not produce a common response at both sites (G04-P10).
4. **Testable prediction:** In a larger replication with the same two-site geometry, a single kiv-wide binary event that produces near-unit tails at both occupied sites should yield substantially more joint tails than the product of the two marginal rates. A station-local event model predicts joint counts near that product, absent interactions between visits. Reversing the kiv direction or changing which deposit is crossed first can test whether the downstream site's response depends on the upstream passage.

These results extend the single-site tail observations (G04-P02) and the constraint that a tail need not have a same-passage timing signature (G04-P14) by measuring two occupied sites in the same repeat. They favor treating tail events as station-specific operational observations until stronger cross-site coupling is demonstrated; they do not settle whether the gauge changes represent a change in sarn itself.
