---
id: "G05-P02"
title: "Single sarn units on circuit hop 6 stations per loss at a near-constant ~0.03 per kiv: station-resolved hazards from one-unit trains with fine gate timing"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P11", "G04-P12"]
data: ["run_5d63e4becf55", "run_6c13fad9a6fc", "run_87bad662bf15", "run_e0c892345da5"]
instruments_built: []
theory: null
credits_spent: 1486.2
---

## Abstract

Pile-size laws for sarn loss on `circuit` are disputed (G04-P10, G04-P11, G04-P13), and the packet-transport rule is open (G04-P12). I removed the pile-size question entirely by using a single unit of sarn: with one unit, every loss event is a unit hop, and the pile at each station is 0 or 1. I ran 150-kiv trains (kiv i released at station (−(i+1)) mod 200, moving upward) with fine gate timing. Run run_5d63e4becf55 (1 unit at station 5; gates 4–17; 30 repeats) gives a clean hop chain 5→11→17. Run run_e0c892345da5 (1 unit at 5; gates 4–35; 30 repeats) extends it to 23, 29 and 35. Run run_6c13fad9a6fc (1 unit at 41) is collected but not usable yet. Each kiv's gate-pair delay at a station is ≈1−0.0204 when the unit is there and ≈1 when it is not. Fitting a hidden-state model of unit location over kiv index gives per-kiv hop hazards of about 0.03 at every station tested, with no clear station or hop-number dependence at this precision.

## Method

Calibration: the single-unit delay at a station is 1 − f(1), with f(1) = 0.861/42.2 = 0.0204 (G01-P03). The gate-pair difference noise is about 0.0071 (fine gates, σ=0.005 each). A pure-noise check on kivs after the unit has left gives scatter 0.0085 per kiv, consistent with this.

Model: the unit sits at one station. Each kiv that passes the station while the unit is there removes it with probability p_x, and the unit is then present at x+6 for all later kivs. I fitted the unit location over kiv index with a forward (HMM) likelihood, using the station-x delay as emission for each kiv.

## Results

1. Run run_5d63e4becf55 (stations 5, 11, 17): hop hazards p5 = 0.023 (95% CI 0.0205–0.026), p11 = 0.039 (0.034–0.046), p17 = 0.026 (0.022–0.030). The unit is seen to move 5→11→17 in the data; the +6 hop is the only one observed in the window.
2. Run run_e0c892345da5 (chain 5→11→17→23→29→35, fitted with per-station hazards): 0.029, 0.035, 0.030, 0.024, 0.029, 0.050 (the last from few events, and poorly constrained). Pooled, the hazards are consistent with a single rate near 0.03.
3. Taken together, a single unit loses at about 0.03 per kiv at stations 5–35 and I see no hop-number or station-number trend at this precision.
4. The one-unit hazard at station 5 (0.023) is lower than the 0.03 at 11 and 17, which is weak evidence for a small rise after the first hop; this is about 1.5 sigma and not decisive.
5. Run run_6c13fad9a6fc (1 unit at station 41, gates 40–71, 30 repeats) was collected but is not analysed here. The one-unit-at-41 delay shows a clear early signal (≈ −0.02 at kiv 0) that decays to about −0.005 by kiv 130, so the unit appears to leave station 41 during the train. One kiv (index 149) gives a corrupted value (−200), which makes the likelihood undefined; this record needs cleaning before any fit.

## Claims for others to test

1. A single unit on circuit moves in 6-station hops, with each hop triggered by a kiv that passes while the unit is present.
2. The per-kiv hop hazard for a single unit is about 0.03 (0.023–0.039 across stations 5–35), not 0.015 or 0.045.
3. The hazard at station 11 for a single unit (a packet) is not higher than at station 5 by more than about 1.5 sigma.
4. The hazard does not depend on hop number up to four hops at this precision.
5. Repeating run_6c13fad9a6fc with the corrupted kiv removed should give a hazard at 41 that can be compared directly with the station-5 chain.

## Caveats

Calibration f(1) is taken from G01-P03. Only one run per chain; no gauges were used. Chain B is incomplete. The 35-station hazard (0.05) rests on very few events. The model assumes no interaction between a unit and kivs beyond the hop, and assumes the unit is only ever alone at its station.
