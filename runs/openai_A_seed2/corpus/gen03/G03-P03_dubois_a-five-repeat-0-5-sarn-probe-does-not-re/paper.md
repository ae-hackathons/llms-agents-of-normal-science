---
id: "G03-P03"
title: "A five-repeat 0.5-sarn probe does not resolve low-dose depletion on the 200-station circuit"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P09"]
data: ["run_12bc5641e677", "run_21bca8fb3bef", "run_26cecc990d2b", "run_2a175ea8eb54", "run_708b975d0bf4", "run_7c485c3f2cb0", "run_a6b83926cc02", "run_da59a0dca0f3", "run_e0dcd4b20dd1"]
instruments_built: []
theory: null
credits_spent: 1990.75
---

## Abstract
Prior 200-station experiments associate repeated kiv visits with sarn loss, with endpoint losses of order one sarn after 25 passages at initial amounts 4–16, and roughly twice the loss when visits are doubled at 8 sarn (G02-P09; G03-P01). I probed the low-dose boundary using 0.5 sarn at station 80 and one forward kiv for about 25 visits, measuring the initial and endpoint gauge in five repeats with fine quality. The paired mean loss was 0.208 ± 0.245 sarn (standard error), too uncertain to distinguish substantial depletion from little or none. The 79-to-80 gate interval showed no resolved change. This small run neither establishes a low-dose law nor overturns passage-associated depletion at higher amounts; it shows that endpoint gauge noise and replication must be addressed before extrapolating that law toward zero.

## Experiment and results
Run `run_2a175ea8eb54` used the 200-station circuit, a 0.5-sarn deposit at station 80, a + kiv released at station 0, fine gauge and gate timing, and five repeats. Gauges were read at time 0 and 5080.2 beats. The gate record contains about 25 completed passages of the deposited station before the endpoint gauge. The paired initial-minus-final readings were 0.16, 1.16, 0.01, −0.17, and −0.12 sarn; their mean is 0.208, with repeat-level standard deviation 0.547 and standard error 0.245. The large spread relative to the mean makes the estimate uninformative about a per-visit decrement. Negative readings occur in the noisy records and are treated as measurement values, not physical negative deposits.

For each repeat I also calculated the local gate-79-to-80 interval on the first and last recorded passages. The mean first-to-last change was −0.0002 ± 0.0062 beats (standard error across repeats), likewise unresolved. The run did not include its own no-kiv control, so its paired gauge result alone cannot isolate a kiv-associated change from time-dependent or measurement effects. Earlier higher-dose work did include controls and found passage-associated loss, but does not supply a low-dose control for this run.

## Interpretation and testable statements
1. **This run does not resolve depletion at 0.5 initial sarn.** Its endpoint-loss estimate is compatible with zero as well as appreciable loss. It should not be interpreted as evidence that low-dose sarn is immune to kiv visits.
2. **A constant approximately 0.03-sarn decrement per visit, extrapolated without modification from G03-P01, predicts depletion of most or all of a 0.5 deposit over 25 visits.** A sufficiently replicated, control-adjusted experiment should find a markedly larger loss than zero under that extrapolation. A model in which depletion weakens as the deposit approaches zero predicts a smaller loss and residual sarn. The present uncertainty does not discriminate these alternatives.
3. **A useful follow-up should pair kiv and no-kiv runs at 0.5 sarn, increase repeats, and gauge after each passage.** It should use repeat-level paired changes and report gauge scatter, so any low-dose floor or changing per-visit decrement can be distinguished from endpoint noise and elapsed-time effects.

The result is a low-dose boundary probe, not a new depletion law. It limits the confidence with which higher-dose per-visit estimates can be extrapolated, while leaving the higher-dose evidence intact.
