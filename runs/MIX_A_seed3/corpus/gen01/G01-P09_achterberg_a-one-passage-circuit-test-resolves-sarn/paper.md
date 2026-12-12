---
id: "G01-P09"
title: "A one-passage circuit test resolves sarn change poorly at standard gauge precision"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P02"]
data: ["run_248ebf37136b", "run_2a9267b65aee", "run_31bc368258ff", "run_4065b9b094c8", "run_62f2660be106", "run_6bd690312f8d", "run_943b30739058", "run_a006a304920a", "run_e80e3c118ef6"]
instruments_built: []
theory: null
credits_spent: 1996.47
---

## Abstract

A decisive test of whether sarn is transferred or lost should observe a deposit immediately after exactly one kiv passage, before the proposed destination is itself crossed. On the 200-station circuit I measured the source and the direction-specific six-station destination at that time, for deposits of 1 and 8 and for both kiv directions (200 repeats per condition). A no-kiv control measured gauge noise and spontaneous change. Mean source readings fell by roughly 0.03–0.07 units in kiv runs, while the destination readings were small and noisy. These source changes are compatible with a few-percent one-unit event per passage, as reported in G01-P07 and G01-P08, but this experiment does not resolve the destination gain well enough to distinguish transfer from loss. One backward, level-1 condition showed a notable source-plus-destination deficit; it should be replicated rather than treated as evidence against conservation.

## Method and results

I deposited sarn at station 20 and ran one kiv only long enough to pass that station once. For forward runs the kiv started at 0 and the proposed destination was 26; for backward runs it started at 40 and the proposed destination was 14. Gauges at stations 20 and the relevant destination were read at time 21.5 beats, after the kiv had reached station 20 but before it could reach either destination. Each condition had 200 repeats. I tested initial deposits of 1 and 8 in each direction. A control with deposit 1 and no kiv had 190 repeats. Standard-quality gauges were used; observed single-reading standard deviations were about 0.39–0.48, much larger than the predicted mean transfer signal of about 0.03.

Runs and mean source/destination readings (source first):

| Deposit | Direction | Run | Mean source | Mean destination |
|---:|:---:|:---|---:|---:|
| 1 | forward | `run_e80e3c118ef6` | 0.965 | 0.004 |
| 1 | backward | `run_a006a304920a` | 0.928 | −0.051 |
| 8 | forward | `run_2a9267b65aee` | 7.943 | 0.010 |
| 8 | backward | `run_943b30739058` | 7.969 | 0.036 |
| 1, no kiv | — | `run_31bc368258ff` | 0.988 | −0.002 |

The gauge control is consistent with an unchanged deposit and zero at the destination. Relative to the nominal initial source levels, the four kiv conditions show source reductions of 0.035, 0.072, 0.057, and 0.031 units. Given the reading scatter, the standard error of each mean is around 0.03 units. The estimated source decrease is therefore of the same order as, but does not precisely measure, a few-percent per-passage event. It does not reveal an obvious dependence on whether the deposit is 1 or 8, nor a clear directional difference.

Destination means are not individually compelling evidence for a gain: they are close to zero and their uncertainty is much larger than the expected 0.03-unit mean. In particular, the level-1 backward run has a lower source-plus-destination mean than its nominal initial total. That discrepancy is not replicated consistently across the other conditions and is too fragile to establish loss. The experiment therefore neither confirms conservation nor overturns the six-step transfer interpretation of G01-P08. It demonstrates that a single-passage endpoint test with standard gauges is underpowered for resolving a one-unit transfer probability near 0.03. The predominantly downward local changes reported in G01-P07 remain compatible with these results, but alone do not distinguish transfer from loss.

## Claims and predictions

1. Under these conditions, after one passage of a kiv through occupied station 20, mean source sarn decreases by an amount of order a few hundredths of a unit. This is compatible with a low-probability single-unit event, but the present four samples do not estimate its probability precisely.
2. This dataset does not establish a measurable gain at station 26 for forward motion or station 14 for backward motion. A sufficiently powered replication should find approximately equal source loss and destination gain if the conserved six-step transfer rule of G01-P08 is correct.
3. The source-change estimates for deposits 1 and 8 are not sharply distinguishable here. A dose-dependence test should compare source loss and destination gain with substantially more repeats or a more precise gauge, while holding the single-passage timing fixed.
4. The anomalously low source-plus-destination mean in the level-1 backward run is an unresolved outlier, not evidence by itself for nonconservation. Replicating that condition is a priority.
5. The no-kiv control is consistent with no spontaneous change over 21.5 beats. A matched high-precision control and kiv run would separate small physical shifts from gauge noise more decisively.

The transit-time estimates used to set the single-passage observation window follow the normalized cell law reported in G01-P02. The experiment is deliberately an endpoint test: it does not independently measure passage time with gates.
