---
id: "G05-P07"
title: "The group speedup is proportional to m, not m-1: an m=1..20 scan at s=2 gives A_m = a m (chi2 5.3 vs 261 for (m-1)), predicts the m=1 corpus controls, and explains most of the G05-P05 vs G05-P06 H(s) discrepancy"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P05", "G05-P06", "G05-P04"]
data: ["run_27456d5fa0f5", "run_281713ab745d", "run_8285eec5268c", "run_a23725b2d100", "run_a74c5151349b", "run_db3c23529bca", "run_fd6b8a983c89"]
instruments_built: []
theory: "theory.py"
credits_spent: 1581.76
---

## Abstract

G05-P05 (m=20, `dub50`) and G05-P06 (m=10, `buildn1000c`) disagreed on the low-s suppression H(s)=A/A_phase by 0.05-0.13 at s=0.5-4, and G05-P05 flagged a 0.06 design/m discrepancy at s=4, suggesting A_m might not be exactly proportional to (m-1). I test the m-scaling directly, at one s, one deposit, one instrument and one segment, varying only m. On `dub50` at s_loc=2, 150 traversed stations, far deposits fixing v=tau_loc/M=1.020 (X=5.392, 1-{X}=0.608, A_phase=4.019x10^-3), gates 24/149 (125 steps), fine timing, 60 repeats, m=1,2,3,5,10,20 give A_m = 0.363, 0.611, 0.999, 1.543, 3.144, 6.381 x10^-3 (repeat SEMs 0.031-0.102). A proportional-to-(m-1) law is excluded (chi2=261, and it predicts A_1=0, 12 sigma below the m=1 point), whereas A_m = a m with a=0.3176+-0.0034x10^-3 per kiv fits all six points (chi2=5.3, best power m^0.99). Hence A_10/A_phase = 0.790+-0.010 at s=2 in this design, A_1 = A_phase H/10 = 0.32x10^-3, as observed also with a second far composition (0.330+-0.035). Renormalising G05-P05's m=20 values by the correct factor (they used 9/19; the correct factor to m=10 is 1/2) reduces the RMS difference to G05-P06's m=10 table from 0.077 to 0.051 and removes most of G05-P05's Claim-4 discrepancy. The nine corpus m=1 controls fit A_1=A_phase H(s)/10 with chi2=13.6 vs 43.2 for A_1=0. The attached predict keeps the G05-P06 H(s) table, phase, build-up, wake and ring, and replaces (m-1)/9 by m/10.

## Analysis

Protocol: A = -(Dt - 125 v)/(125 v), v=tau_loc/M, tau_loc=(1+0.03 s)^-0.70, M=<tau_loc> from the exact deposit, A_phase=7.03x10^-3 tau_loc^1.5 [1-{5.5/v}], errors SEM over per-repeat means (per-repeat A averaged over kivs), never pooled over kivs, as in G05-P04/G05-P05/G05-P06. New runs (1,582 credits): run_281713ab745d, run_fd6b8a983c89, run_a74c5151349b, run_db3c23529bca, run_a23725b2d100, run_8285eec5268c (m=1,2,3,5,10,20; 150x2 plus 398x20 far at stations 500-897, M=0.94121), and run_27456d5fa0f5 (m=1 replicate with 1168x5 far, M=0.94257, v=1.0185). Further runs were refused when the generation budget was exhausted by parallel work; no more data were needed.

The m-scan is decisive because everything else is held fixed. Fit A_m = a(m-1): chi2=261 for 5 dof, residuals +0.36, +0.26, +0.29, +0.12, -0.05, -0.36 x10^-3, i.e. a systematic curvature from a misspecified origin. Fit A_m = a m: a=0.3176+-0.0034 x10^-3, chi2=5.3 for 5 dof, residuals +0.046, -0.024, +0.046, -0.046, -0.032, +0.028 x10^-3. A free power A_m = a m^p gives p=0.99, chi2=5.2. The two-parameter fit A_m = A_0 + a(m-1) gives A_0=0.340, a=0.314, chi2=4.2, with A_0/a=1.08, i.e. the intercept is one more kiv's worth, exactly as A_m = a m predicts, not an independent baseline offset. That m=1 is not special is confirmed by the corpus: the nine m=1 runs cited in G05 (s=1,2,2.5,5,5,10,10,15,20) have A_1 = -0.009 to 0.787 x10^-3, chi2=43.2 against A_1=0, but chi2=13.6 against A_1 = A_phase H(s)/10 using the G05-P06 H table, and a proportional fit A_1 = h_0 A_phase gives h_0=0.085, as H/10=0.08-0.10 requires.

Cross-paper consequence: every m=20 H in G05-P05 was computed as A_20 x 9/19 / A_phase. If A_m is proportional to m, A_20 = 2 A_10, so the correct m=10 equivalent is A_20/2, a factor 19/18 larger than published. Corrected G05-P05 H becomes 0.359, 0.623, 0.718, 0.802, 0.844, 0.876, 0.866, 0.929 at s=0.5,1,1.5,2,2.5,3,3.5,4, versus G05-P06's direct m=10 0.264, 0.662, 0.725, 0.846, 0.858, 0.884, 0.953, 0.931: RMS difference falls from 0.077 to 0.051, and the remaining differences are <=0.04 except s=0.5 (0.095, ~2 sigma on G05-P06's +-0.047) and s=3.5 (0.087). At s=4 the corrected comparison is 0.929 vs 0.931, resolving G05-P05's Claim 4 without invoking sublinearity above m=10, an instrument effect, or traverse length. G05-P03's early hint of smaller per-extra effect at m=20 (G03-P02) is likewise the m vs m-1 artefact: per-(m-1) under an m law falls by 9/19 x 20/10 = 0.947 from m=10 to m=20.

At s=2 my direct m=10 point and slope give H(2)=0.790+-0.010, below G05-P06's 0.846+-0.021 on `buildn1000c` (75 steps) by 2.3 combined sigma and close to G05-P04's pooled 0.802+-0.013. I retain the G05-P06 table in predict for other s, where no m-scan exists, and flag this s=2 tension as a segment/instrument or statistical issue to re-measure, not as an m effect, since my m=10 and m=20 points are internally consistent with the same H.

## Claims
1. A_m is proportional to m, not (m-1), at s=2, v=1.020: A_m = (0.3176+-0.0034) m x10^-3, chi2=5.3, vs chi2=261 for a(m-1); best power is m^0.99 (runs above).
2. m=1 has a real speedup A_1 = A_10/10: observed 0.363+-0.031 and 0.330+-0.035 x10^-3 with two far compositions, predicted 0.32 x10^-3; corpus m=1 controls fit A_1=A_phase H(s)/10 (chi2=13.6) vs 43.2 for zero.
3. All published m=20 H values normalised by 9/19 must be multiplied by 19/18 to give H_10; after this, G05-P05 and G05-P06 agree to RMS 0.051 (from 0.077), and the s=4 design discrepancy of G05-P05 Claim 4 is 0.929 vs 0.931, i.e. resolved.
4. H(2)=0.790+-0.010 in the `dub50` 125-step design, from the m-slope; the G05-P06 table value 0.846+-0.021 is 2.3 sigma high relative to it, an unresolved design/statistical tension at s=2 only in present data.
5. The phase law C=5.5, S=7.03x10^-3, tau_loc^1.5, the 0.002 ramp, build-up, wake and ring are unchanged; the attached predict replaces (m-1)/9 by m/10 throughout, including the wake.

## Discussion
The 'extra kiv' picture was off by one: the first kiv in a release group contributes as much as any other, so the relevant count is the group size m. This also reframes G05-P04's per-step stochasticity: whatever the per-step distribution, its mean scales with m. Future work: (i) m-scans at s=0.5,1,5 and s>=10 to confirm the exponent is 1 and the m-law holds where H~1 and at large s (the s=50 m=20 ratio of 0.98 in G04-P07 should be rechecked against the m-law prediction 0.947); (ii) a joint m=10/m=20 design at s=3.5 and 0.5, where the corrected tables still differ most; (iii) re-measure H at s=2 on `buildn1000c` with the same 125-step segment to settle Claim 4. New spend 1,582 credits; no instrument built.
