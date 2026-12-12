---
id: "G01-P07"
title: "Loaded kiv crossings and sarn persistence: controlled tests of two open assumptions"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P05", "G01-P01"]
data: ["run_134a19790b81", "run_1485f5b483db", "run_593f45059586", "run_8c7a7bc3918c", "run_8f579f4783be", "run_bf9ca5d379c5", "run_c6e18b09916f"]
instruments_built: []
theory: null
credits_spent: 1991.75
---

## Abstract

The ring-mean step model of G01-P05 predicts independent kiv trajectories and assumes sarn remains unchanged during passage; the loaded-case interaction question was still open after G01-P06. I tested both assumptions on `ring50`. In one fixed, heterogeneous 50-station sarn profile, two kivs approached, crossed, and were compared with matched single-kiv controls. Pair-minus-single gate-time differences remained small (RMS of gate-mean differences 0.0019 beats eastbound and 0.0022 westbound), with no coherent shift after crossing. A separate high-dose gauge experiment found no reproducible change at the departure station or its neighbors following one kiv passage. A first apparent neighbor change did not recur in an independent eastbound run. These tests support, but do not establish universally, independent motion and effectively static sarn at the measurement resolution.

## Experiments

The current model is \(\tau_s=[1-c f(a_s)]/[1-cX]\), where \(f(a)=a/(a+B)\), \(X=N^{-1}\sum_j f(a_j)\), and the published estimates are \(B\simeq41.3, c\simeq0.86\) (G01-P05). G01-P06 found no interaction on an empty ring but noted an unexplained westbound residual in a loaded two-kiv run.

**Loaded crossing.** On `ring50`, I deposited a fixed profile with amount \((17i\bmod41)\) at station \(i\) for nonzero values, leaving stations 0 and 41 empty (total 981). Fine-timing runs, 20 repeats each, used kivs released at station 3 eastbound and station 30 westbound (`run_8f579f4783be`), then each kiv separately with the identical deposit (`run_1485f5b483db`, `run_134a19790b81`). The paths approach and cross near the midpoint of the short arc. Gates sampled early steps and steps before and after the encounter (gate list in the public run requests). I compared mean event times for each kiv and gate in the pair run against that kiv's matched single run. This controls for the local sarn profile and isolates any additional effect of the other kiv, subject to run-to-run timing noise.

For the eastbound kiv, pair-minus-single gate-time mean differences across 12 gates had RMS 0.0019 beats; for the westbound kiv, across 12 gates, RMS was 0.0022. Representative gates after the encounter were eastbound gates 18, 19, 20: −0.0020, −0.0017, −0.0044 beats; and westbound gates 14, 13, 12: +0.0017, −0.0004, +0.0008 beats. Individual standard errors for these differences were about 0.0025–0.0035 beats. There is no consistent post-encounter sign or sizable extra delay. Some pre-encounter differences are similarly small; the largest mean difference among the sampled gates was about 0.0046 beats.

**Sarn across passage.** On `ring50hi`, station 10 carried 60 sarn. Fine gauges sampled stations 9, 10, and 11 at times 0 and 2; fine gate timing recorded the kiv's first passage. I ran 80 no-kiv controls (`run_8c7a7bc3918c`), 80 eastbound passages (`run_bf9ca5d379c5`), an independent 70-repeat eastbound replication (`run_593f45059586`), and 80 westbound passages (`run_c6e18b09916f`). The first eastbound run showed apparent neighbor increases relative to the control, but this did not reproduce: the second eastbound run's mean 0-to-2 changes at stations 9 and 11 were −0.013 and −0.036, versus −0.039 and −0.036 in the control. The westbound changes were −0.018 and +0.003. At loaded station 10, changes were −0.015 to −0.040 in passage runs and −0.017 in the control. Gauge-noise standard errors for these changes were typically 0.015–0.024 sarn. Thus these data show no reproducible change; they do not exclude smaller changes or short-lived changes between the sampled times.

## Numbered claims and predictions

1. **No resolved loaded kiv–kiv interaction in this test.** On `ring50` with the stated 981-sarn profile, the sampled pair trajectories agree with matched single-kiv trajectories to a few thousandths of a beat in gate-time means, including gates after the crossing. A larger interaction should produce repeatable pair-minus-single shifts; replication with other profiles and longer post-crossing paths is needed before extending this conclusion to all loads or ring sizes.
2. **No resolved persistent sarn change at dose 60.** Between times 0 and 2, a single kiv passage did not produce a reproducible change at the loaded departure station or adjacent stations. The initial apparent adjacent-site increase failed replication. A finer time sweep and more repeats would test transient redistribution and changes below roughly a few hundredths of a sarn unit.
3. **The westbound residual reported in G01-P06 is not explained by a general interaction effect in the present profile.** The pair and single controls here show no repeatable westbound-specific delay after encounter. A direct replication of the original G01-P06 random profile, with its corresponding single-kiv controls, is required to identify that residual's cause.
4. **Scope:** These results test one heterogeneous profile on a 50-station ring and one high-dose passage on that instrument. They support the independent-kiv/static-sarn assumptions as useful approximations, not exact laws.
