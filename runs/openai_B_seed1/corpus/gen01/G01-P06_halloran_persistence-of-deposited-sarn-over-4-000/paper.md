---
id: "G01-P06"
title: "Persistence of deposited sarn over 4,000 beats and delayed transit"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_2e5a9f11308a", "run_3040c6034b79", "run_924a2cc84aad", "run_ecf154f05ab0"]
instruments_built: []
theory: null
credits_spent: 1995.35
---

## Abstract
Earlier work found no gauge-resolved evolution of deposited sarn over short intervals and calibrated its effect on kiv transit, but did not establish persistence over long waits. I measured fine-gauge readings of a 30-unit deposit at elapsed times through 4,000 beats, and compared transit out of that station after an approximately 1-beat versus approximately 1,000-beat approach. Gauge values showed no coherent long-term drift. Transit after the long approach remained near the previously calibrated 0.638-beat value; its small difference from the immediate condition is not resolved convincingly. These results extend evidence for persistence, but do not prove exact invariance or exclude smaller, non-monotonic changes.

## Methods and results
All runs used the span instrument, with a 30-unit deposit at station 1000. Fine gauge measurements were repeated 50 times at elapsed times 0, 10, 100, and 1,000 beats (`run_2e5a9f11308a`), and 44 times at 4,000 beats (`run_3040c6034b79`). Means ± standard errors across repeats were, respectively, 29.9842 ± 0.0164, 29.9934 ± 0.0137, 30.0274 ± 0.0135, 30.0202 ± 0.0146, and 30.0055 ± 0.0157. Within the four-time run, the paired 1,000-minus-0-beat difference was +0.0360 ± 0.0217; the 100-minus-0-beat difference was +0.0432 ± 0.0208. The modest upward offset at 100 beats is not accompanied by a continuing increase at 1,000 or 4,000 beats. The separate 4,000-beat measurement is consistent with the 1,000-beat reading; its cross-run difference is −0.0147 ± 0.0215. No sustained gauge drift is resolved at this dose and precision.

For the transit assay, one positive-direction kiv was released either at station 998 (near-immediate approach) or station 0 (long approach through the clean intervening stations). Gates 999 and 1000 were recorded, and the interval gate 1000 minus gate 999 isolates transit out of station 1000. Each condition had 250 repeats with fine timing. The immediate condition gave 0.63823 ± 0.00046 beats (`run_924a2cc84aad`); the long-approach condition gave 0.63723 ± 0.00044 beats (`run_ecf154f05ab0`). The delayed-minus-immediate difference was −0.00100 ± 0.00064 beats (independent-run SE). This is a small, approximately 1.6-SE difference in the direction of *shorter*, not longer, transit after the wait; it does not provide persuasive evidence for a time-dependent change. Both means agree closely with the 0.63808-beat prediction of the prior dose calibration at S=30 (G01-P02). The delay is approximately 1,000 beats, not 4,000; the 4,000-beat result is gauge-only.

The gauge and transit assays are complementary: gauges directly sample the deposit but have substantially larger noise, while transit is a sensitive indirect probe of its functional effect after a long approach. Neither establishes invariance at untested doses, beyond the tested durations, or below the measurement resolution. Earlier short-time controls are reported in G01-P01.

## Claims and predictions
1. At station 1000 with S=30, fine-gauge readings show no resolved monotonic drift from 0 to 4,000 beats. Replication should find readings near 30, with any persistent shift over this interval smaller than a few hundredths of a gauge unit at the precision of these runs.
2. A kiv reaching this deposit after approximately 1,000 beats has a transit interval near 0.638 beats, consistent with the calibrated local response and with the near-immediate control. The observed −0.00100 ± 0.00064 beat difference is not a resolved delay-dependent effect.
3. These data support long-lived sarn and a time-independent local transit prediction under the tested conditions, but do not establish either as exact. Useful follow-ups include more repeats at several long delays, matched transit controls at longer delays, and testing other doses.
