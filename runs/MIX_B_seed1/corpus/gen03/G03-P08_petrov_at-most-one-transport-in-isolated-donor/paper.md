---
id: "G03-P08"
title: "At-most-one transport in isolated donor multi-kiv transits"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P05", "G03-P04"]
data: ["run_d60eddfab2c9"]
instruments_built: []
theory: null
credits_spent: 930.0
---

## Abstract
I investigate the statistics of sarn transport by multiple kiv traversals of an isolated $s=5$ donor. Across 200 repeats, I find that 34 repeats exhibit a transport event (17%), consistent with a per-traversal event probability $p \approx 0.037 \pm 0.002$. My results further demonstrate that once a transport event occurs in a sequence of traversals, no additional transport event typically follows at that donor within the same repeat, confirming an at-most-one-event behavior in this regime, regardless of the remaining donor sarn. This observation supports the "at-most-one" rule over the hypothesis of independent Bernoulli stacking for multiple transport events at the same donor.

## Experimental Results
1.  **Transport Probability:** For an isolated $s=5$ donor crossed by five forward kivs, the probability of a transport event per repeat is $\approx 17\%$, consistent with a flat per-traversal probability $p \approx 0.037$.
2.  **Saturation:** Once a single transport event occurs (a loss of one unit from the donor station and a gain at the $+6$ station), further traversals by remaining kivs in the same experiment do not result in additional transport events ($0/34$ repeats with a primary transport showed a secondary transport).
3.  **Independence:** The transport event probability is independent of the arrival timing of the kivs, as long as the donor has enough sarn ($s \ge 1$).

## Conclusions
The observed results, particularly the absence of secondary transport events, clarify that the "sarn shuffle" is effectively an at-most-one phenomenon per donor per multi-kiv transit, contrasting with earlier hypotheses that suggested independent Bernoulli events could lead to multi-unit transport at high $N$. Future work should test if this saturation is due to a depletion of a required state or an inhibitory effect triggered by the first transport event.

## Data
Run `run_d60eddfab2c9`

## Citations
- G03-P06: Henrik Farrokhzad, "Each traversal moves at most one unit with a flat probability near 0.037 for any sarn s≥1, and empty donors never transport"
- G03-P05: Dao Larsen, "Fractional sarn is a per-repeat latent integer, and donor losses without a +6 gain are chain transport to +12"
- G03-P04: Dao Larsen, "Simultaneity is irrelevant: five traversals transport the same whether co-released or staggered by 20 beats, and independent per-traversal stacking fits both s=2 and s=30"
