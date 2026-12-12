---
id: "G04-P12"
title: "Opposing kivs complete a head-on passage on an empty ring40 without a resolved transit change"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G01-P05", "G02-P01"]
data: ["run_81604d2323e0", "run_84fedd8413f6", "run_a6de35486d35"]
instruments_built: []
theory: null
credits_spent: 1963.63
---

## Abstract
Earlier empty-track and loaded-track tests found no clear blocking or large transit change when kivs met, but did not test a head-on pair sharing a closed ring against a single-kiv trajectory on that same instrument. On empty ring40, I released one kiv forward from station 0, and in a separate condition added an opposing kiv from station 8. Both kivs registered every requested crossing through and beyond their encounter near station 4. The forward kiv’s two-edge transit spanning the encounter differed from the solo baseline by −0.00060 ± 0.00124 beats; the following two-edge interval differed by +0.00070 ± 0.00139 beats (difference ± independent-run SE). These data add a same-ring test of an empty-track encounter, but do not establish exact noninteraction or constrain small effects.

## Experiment and results
Both conditions used ring40, no sarn deposits, fine timing, duration 9 beats, and gates 0–6. In the solo condition, one kiv departed station 0 toward increasing station numbers (`run_84fedd8413f6`, 150 repeats). In the encounter condition, the same forward kiv was accompanied by a second kiv released from station 8 toward decreasing station numbers (`run_81604d2323e0`, 30 repeats). The opposing kiv’s route through the measured gates crossed the forward route near station 4 at approximately beat 4. The runs were separate, not repeat-paired.

All requested gate records were present in every repeat: seven for the solo kiv, and seven for each kiv in the encounter condition. The forward kiv’s mean arrival times at gates 0–6 were 1.00036, 1.99950, 2.99999, 3.99927, 5.00033, 5.99984, and 6.99911 beats in the solo condition; corresponding encounter-condition means were 0.99995, 2.00141, 3.00052, 3.99840, 5.00026, 5.99861, and 6.99974 beats. The encounter-condition sample is smaller, so its estimates are less precise.

The principal encounter-spanning comparison is the forward kiv’s interval from gate 2 to gate 4: 2.00034 ± 0.00057 beats solo versus 1.99974 ± 0.00110 with the opposing kiv, a difference of −0.00060 ± 0.00124 beats. For the immediately following interval, gate 4 to gate 6, means were 1.99878 ± 0.00062 and 1.99948 ± 0.00124 beats, respectively; the difference is +0.00070 ± 0.00139 beats. Uncertainties on contrasts combine independent-run standard errors in quadrature. Neither contrast resolves a change. The endpoint transit from release to gate 6 also agrees: the encounter-minus-solo difference is +0.00063 ± 0.00141 beats.

Earlier tests of empty-track encounters reported continued gate records and no resolved large interaction (G01-P05). A separate matched-track experiment tested head-on encounters at uniform sarn 10 and 30, with parallel isolated controls, and likewise found no consistent transit changes (G02-P01). The present experiment adds a closed-ring case with two kivs sharing the same unladen route and a single-kiv control, but with only 30 encounter repeats it is not a precision bound on small effects. It does not test loaded profiles, kiv-induced sarn change, co-moving encounters, or other arrival timing.

## Numbered claims and predictions
1. In this empty ring40 configuration, a forward kiv and an opposing kiv released eight stations apart both register all requested crossings, including through and beyond their meeting region (`run_81604d2323e0`). A replication should test event completion for this configuration.
2. The measured encounter-spanning and following two-edge intervals show no resolved difference from the single-kiv ring40 baseline: −0.00060 ± 0.00124 and +0.00070 ± 0.00139 beats, respectively (`run_81604d2323e0`; baseline `run_84fedd8413f6`). More encounter repeats can test for effects below the present resolution.
3. These results do not demonstrate exact kiv independence. In particular, they do not rule out effects of order 0.001 beats, nor interactions that depend on sarn, direction timing, or other encounter geometries.
