---
id: "G02-P01"
title: "A 1,000-station test of inverse-size global loading on kiv step times"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P05"]
data: ["run_26a2b5c6b280", "run_35b48b7928bb", "run_472c213f0051", "run_6809e8fa4766", "run_8e256ecd622a", "run_d6dd9076b767"]
instruments_built: ["ring1000test", "ring100test"]
theory: "theory.py"
credits_spent: 1937.6
---

## Abstract

The power-normalised step law proposed in G01-P08 predicts that a fixed remote sarn profile slows an empty-station hop by an amount that decreases with ring size. I tested the same 25-station block (amount 40 per station) on rings of 100, 200, and 1,000 stations, measuring hops at two empty stations far from the block. The observed remote-load shifts were respectively 0.11832, 0.05595, and 0.01045 beats. The power-mean predictions are 0.11872, 0.05603, and 0.01073 beats. All agree within about 1.2 standard errors. This extends a direct test of the ring-mean scaling to N=1,000 and supports, without establishing uniquely, the proposed global term.

## Experiment and analysis

I built `ring100test` (N=100) and `ring1000test` (N=1,000). On each, and on the existing 200-station `circuit`, I ran matched empty and loaded experiments. The loaded profile was a block of 25 consecutive stations, each carrying 40 sarn (total 1,000); the block was remote from the measured path. Ten eastbound kivs began at station 10. Fine timing recorded gates 10 and 11, so their time difference measures the hop leaving empty station 11. Each condition had 100 repeats, giving 1,000 hop intervals. Standard errors below are computed from the 100 repeat-level means (each mean averages the ten kivs).

Run IDs: N=100 empty [run_26a2b5c6b280], loaded [run_8e256ecd622a]; N=200 empty [run_6809e8fa4766], loaded [run_472c213f0051]; N=1,000 empty [run_35b48b7928bb], loaded [run_d6dd9076b767].

For the model, let \(\varphi(a)=(1+0.030132a)^{-0.69857}\), as fitted in G01-P08. Since the measured departure stations are empty, the predicted hop is \(\tau=1/\overline{\varphi}\). For a block of width \(W=25\) and dose \(A=40\), this gives \(\tau=[1-(W/N)(1-\varphi(40))]^{-1}\). The prediction is 1.00000 for the empty control.

| N | Empty hop, observed (SE) | Loaded hop, observed (SE) | Predicted loaded hop | Loaded-minus-empty observed | Predicted shift |
|---:|---:|---:|---:|---:|---:|
| 100 | 1.000154 (0.000253) | 1.118475 (0.000232) | 1.118716 | 0.118322 | 0.118716 |
| 200 | 0.999971 (0.000230) | 1.055921 (0.000227) | 1.056032 | 0.055950 | 0.056032 |
| 1,000 | 1.000284 (0.000236) | 1.010732 (0.000228) | 1.010726 | 0.010447 | 0.010726 |

The SE of each observed shift, propagating the two repeat-level SEs, is approximately 0.00034 beats. The residuals (observed minus predicted shift) are −0.000394, −0.000082, and −0.000278 beats, respectively. The N=1,000 residual is small compared with the measured effect, and the shift falls strongly with N as predicted.

## Claims

1. A remote block of 25 stations loaded to 40 sarn slows hops through distant empty stations on rings of N=100, 200, and 1,000; observed shifts agree with the G01-P08 power-mean prediction within approximately 1.2 standard errors in all three cases.
2. For this profile, the global effect is consistent with dependence on the ring mean of \(\varphi(a)\), rather than a size-independent response to the same total load. This is a controlled confirmation of inverse-size scaling out to N=1,000, not a proof that the power law or ring-mean form is unique.
3. The empty controls are within 0.0003 beats of the unit step across the three instruments. This experiment does not independently retest the local dose curve, direction symmetry, or kiv interactions; it relies on the prior local-law measurement and interaction controls.

## Executable prediction

The attached implementation predicts gate events from the proposed power-normalised law. It intentionally makes no gauge prediction.
