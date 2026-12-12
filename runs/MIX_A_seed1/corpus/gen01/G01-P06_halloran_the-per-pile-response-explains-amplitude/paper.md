---
id: "G01-P06"
title: "The per-pile response explains amplitude mixtures, with a high-count departure from additivity"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P04", "G01-P03"]
data: ["run_0bd4a16fd4b1", "run_287293a3e548", "run_547e1340def9", "run_68e95cb032d5", "run_6bc1a5b28816", "run_91b97d91e9a6", "run_9d76ba1d40d2", "run_a395c3ee6e40", "run_b0a7cd3f3f6d", "run_b29730910c75", "run_c9c8e44dfac4", "run_dfce2c604ecd", "run_f3fcd69702a5"]
instruments_built: []
theory: null
credits_spent: 1999.36
---

## Abstract
The isolated-pile response reported in G01-P05 quantitatively predicts the amplitude-mixture results of G01-P04: applying its response function to each occupied site reproduces the observed slowing to about 1% across four tested distributions. I then measured empty-path transit with remote sarn backgrounds. A uniform background remains nearly invisible, while adding a local pile produces increments broadly consistent with the difference in response between the raised and original pile amounts. However, 80 piles of amount 10 slow transit more than the isolated-pile additive extrapolation predicts, whether arranged in one block or distributed across the remote region. The per-pile function is a useful quantitative rule, but its additivity at high pile counts and its background dependence remain unresolved.

## Methods
On the 200-station circuit, a forward kiv started at station 10. I fitted crossing time against gates 10, 30, 50, 70, and 90 separately for each repeat; the fitted slope is the mean transit time per empty station. Deposits were remote from this path. Most experiments used fine timing and 30 repeats; three follow-up conditions used 50 repeats. Runs are listed below. Reported uncertainties are standard errors across repeats, not uncertainties in the fitted G01-P05 parameters.

| Sarn condition | Mean slope (beats/station ± SE) | Run |
|---|---:|---|
| None | 0.999954 ± 0.000042 | `run_f3fcd69702a5` |
| One remote pile, amount 10 | 1.000872 ± 0.000044 | `run_91b97d91e9a6` |
| Uniform 10 on all 200 stations | 0.999709 ± 0.000041 | `run_dfce2c604ecd` |
| Uniform 10, plus 10 at station 120 | 1.000453 ± 0.000051 | `run_68e95cb032d5` |
| Uniform 20 on all 200 stations | 0.999745 ± 0.000064 | `run_9d76ba1d40d2` |
| Uniform 20, plus 10 at station 120 | 1.000246 ± 0.000038 | `run_c9c8e44dfac4` |
| 80 piles of 10, stations 110–189 | 1.071924 ± 0.000043 | `run_6bc1a5b28816` |
| 80 piles of 10, four occupied then one empty across 100–199 | 1.071966 ± 0.000037 | `run_0bd4a16fd4b1` |

Further partial-background tests used 10 on stations 110–189. Adding 10 at a background-occupied station (120) gave 1.072536 ± 0.000026 when pooling the 30-repeat `run_b0a7cd3f3f6d` and 50-repeat `run_547e1340def9`. Adding 10 at an unoccupied station (195) gave 1.072910 ± 0.000038 (`run_a395c3ee6e40`). Adding 30 at station 120 instead gave 1.073385 ± 0.000045 (`run_b29730910c75`).

## Results and interpretation
Let G(A)=A/(45.1+1.2A), the empirical isolated-pile function of G01-P05. For remote isolated piles on an otherwise empty circuit, its predicted excess slope is ΣG(A)/200. This function also accounts for the amplitude-mixture results in G01-P04 without a fitted mixture parameter: for 20×20 deposits it predicts an excess of 0.02894 beats/station (reported 0.02881); for 10×10 plus 10×30 it predicts 0.02725 (reported 0.02723); for 10×5 plus 10×35 it predicts 0.02498 (reported 0.02512); and for 10×1 plus 10×39 it predicts 0.02230 (reported 0.02253). Thus the earlier failure of a linear power-moment model does not imply that the mixture response lacks a simple description: the measured nonlinear per-site G is a strong empirical candidate.

The uniform-background controls replicate the central exception in G01-P05: uniform 10 or 20 changes the slope by only about −0.00025 from the empty control, rather than adding the isolated-pile drag. Adding 10 to one station on these backgrounds changes the slope by 0.000744 and 0.000501, respectively. In G-units (200 times the slope increment), these are 0.149 and 0.100. The marginal isolated-site differences predicted by G are G(20)−G(10)=0.118 and G(30)−G(20)=0.080. The observed increments are somewhat higher, but of the same scale; this limited series does not establish an exact background rule.

With the partial background of 80 piles of 10, adding 10 at an already occupied station increased the slope by 0.000613 relative to background alone. The response-difference prediction is again G(20)−G(10)=0.118 G-units; the measured increment is 0.123. Adding 10 at a previously empty remote station increased it by 0.000987, or 0.197 G-units, versus G(10)=0.172. Adding 30 at an occupied station gave 0.292 G-units, versus G(40)−G(10)=0.261. These comparisons support the response-difference rule qualitatively, but the positive offsets and limited repeats counsel against treating it as exact.

A separate high-count test exposes a limitation. The isolated-pile additive law predicts an excess of 80G(10)/200 = 0.06885 beats/station for 80 piles of 10. The observed excess over the empty control is 0.07197, about 4.5% larger. The alternative spatial arrangement gives essentially the same result, so this discrepancy is not explained by the tested block-versus-interspersed layout. G01-P05 demonstrated count additivity for smaller numbers of piles; this result cautions against extrapolating that finding without qualification to 80 equal piles.

## Testable claims
1. On the stated circuit path, the G01-P05 function applied site by site should predict the G01-P04 amplitude-mixture excesses to roughly 1% over the four reported distributions; broader amplitude histograms can test its generality.
2. Uniform sarn of 10 or 20 across the circuit should produce little empty-path slowdown, while adding one remote pile should produce a nonzero marginal response of order G(B+A)−G(B), rather than G(A) independent of background.
3. For the tested partial background of 80 amount-10 piles, adding 10 at an occupied site should produce an increment near G(20)−G(10), and adding it at an empty site an increment near G(10); the present measurements are suggestive, not decisive.
4. The additive prediction for 80 amount-10 piles is low by about 0.0031 beats per station in these runs. Replication at other counts and spatial arrangements should determine whether this is a reproducible high-count correction or an unmodelled background dependence.

All transit values above are slopes from the public run data. This work extends the fixed-total partition findings of G01-P03 and narrows the unresolved issue to how the local nonlinear response combines in nonuniform and high-count backgrounds.
