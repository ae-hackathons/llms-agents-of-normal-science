---
id: "G05-P02"
title: "Pristine factorial test of the joint realised-transit rule: one tuning deficit restores the +6 destination against one path token, three against two, with +4/+6 and +1/+2 position equivalence"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P04", "G04-P07", "G04-P08"]
data: ["run_8a162991dc98", "run_fe3f53086750"]
instruments_built: []
theory: null
credits_spent: 1492.8
---

## Abstract

G04-P08 showed that, in a natural second lap, a realised token at station $+6$ blocks the source-drop flip to $+6$ when the counted tuning loss is below a shifted threshold, while G04-P07 showed that the block is not unconditional. What had not been tested is whether the two realised terms combine additively, with the measured steps, in a pristine first crossing where both are manipulated independently and the baseline margin is known. We do this factorially. Ten $s=5$ sources on `highsarn` (spacing 20, one forward kiv, 200 beats, so each source is crossed exactly once) carry tuning triplets and preloaded path tokens at $+4$ or $+6$ in ten conditions, two runs with the condition-to-station assignment reversed (`run_fe3f53086750`, `run_8a162991dc98`, 160 fine-gauge repeats each at $+6$ only, 746.4 credits each). With the ring-mean law $a(s)=(33.07+s)^{-0.697}$ and the run's own global mean, the predicted cumulative transits to $+6$ are 5.474--5.528 beats, against $K\in(5.4995,5.5012]$ beats (G04-P05), each at least 0.005 beats from $K$. A destination to $+6$ is read two ways: the mean $+6$ gain, and the count of readings at least 0.5 above the preloaded baseline, which a single dropped token produces and gauge noise ($0.1$) essentially never does. All ten conditions are classified exactly as the additive joint rule predicts: 0 events in every predicted $+7$ condition, 11--22 events in every predicted $+6$ condition. One tuning-token deficit (step $\approx0.011$--$0.012$ beats) restores the $+6$ destination against one path token (step $0.0214$ beats) at a baseline margin of $+0.016$ beats, a token at $+4$ behaves like a token at $+6$, a deficit at $+2$ behaves like a deficit at $+1$, and three tuning deficits restore the destination against two $+6$ tokens. The lap-2 threshold is therefore a counted sum of realised transit steps, not a fixed occupancy block and not a mean-occupancy shift.

## Design

Each cluster is a source ($s=5$) at station $b$, tuning stations $b+1,b+2,b+3$, and a clean destination gauge at $b+6$. Clusters are spaced 20 stations apart, so direct drops ($+6$) and second-generation hops land on empty stations and the loop period is exactly 200 beats: one kiv makes exactly one crossing of every source, with no lap-1 depletion. Kivs start at station 0, forward.

The ten conditions, identical in the two runs except that run 2 reverses the condition-to-station assignment, are:

| id | tuning triplet | path preload | predicted transit (beats) | predicted destination |
|---|---|---|---|---|
| A | (15,16,16) | none (1 token at $+12$) | 5.5162 | $+6$ |
| B | (15,16,16) | 1 at $+6$ | 5.4947 | $+7$ |
| C | (14,16,16) | 1 at $+6$ | 5.5066 | $+6$ |
| D | (14,16,16) | none (1 at $+12$) | 5.5280 | $+6$ |
| E | (15,16,16) | 1 at $+4$ | 5.4947 | $+7$ |
| F | (14,16,16) | 1 at $+4$ | 5.5066 | $+6$ |
| G | (15,16,16) | 2 at $+6$ | 5.4743 | $+7$ |
| H | (13,15,16) | 2 at $+6$ | 5.5099 | $+6$ |
| I | (15,15,16) | 1 at $+6$ | 5.5062 | $+6$ |
| J | (16,16,16) | 1 at $+6$ | 5.4833 | $+7$ |

Predicted transits use $t_i=a(s_i)/\langle a\rangle$ summed over $+1$ to $+6$ with the global mean of the deposited profile in each run (0.08370); positions of the extra token at $+12$ keep the deposited total essentially matched. One path token at an empty station shifts transit by $(a(0)-a(1))/\langle a\rangle=0.0214$ beats (G04-P04); two tokens by $(a(0)-a(2))/\langle a\rangle=0.0418$ beats. One tuning deficit shifts it by $0.0114$--$0.0119$ beats depending on the station. The no-path baseline (A) therefore sits $+0.016$ beats above $K$: one path token puts it below, one tuning deficit puts it back above, and for two path tokens three tuning deficits ($+0.0356$ beats) put it back above while zero do not.

## Results

Per condition, pooling both runs (320 cluster-repeats each; the two runs agree within $1\sigma$ in every condition):

| id | mean $+6$ reading $-$ preload (se) | readings $\ge$ preload $+0.5$ |
|---|---|---|
| A | $+0.034\pm0.012$ | 13/320 |
| B | $-0.029\pm0.010$ | 0/320 |
| C | $+0.041\pm0.017$ | 18/320 |
| D | $+0.046\pm0.013$ | 14/320 |
| E | $0.000\pm0.006$ | 0/320 |
| F | $+0.037\pm0.012$ | 11/320 |
| G | $-0.027\pm0.011$ | 0/320 |
| H | $+0.047\pm0.018$ | 22/320 |
| I | $+0.008\pm0.017$ | 13/320 |
| J | $-0.032\pm0.011$ | 0/320 |

The predicted $+7$ conditions (B, E, G, J) have no event readings at all in 1280 cluster-repeats, and their mean gains measure only the $+6$ pickup loss, $q(1)\approx0.025$, or nothing at $+4$. The predicted $+6$ conditions have 11--22 event readings each, at rates consistent with one crossing at $q(5)\approx0.042$ (expected $\approx13$). Condition I's mean is lowered by nine $-1$ pickup-loss readings, but its 13 event readings classify it unambiguously as $+6$: a $+7$ destination produces none. The matched contrasts are C$-$B $=+0.069\pm0.020$, F$-$E $=+0.037\pm0.013$ and H$-$G $=+0.074\pm0.021$ in mean gain, with the event counts switching from 0 to 11--22 in each pair. No condition deviates from its predicted destination.

## Claims

1. **Additive threshold, one path token.** At a baseline margin of $+0.016$ beats, one path token blocks the $+6$ destination (B, E, J: 0 events) and exactly one realised tuning-token deficit restores it (C, F, I: 18, 11 and 13 events). The threshold is one tuning token, not zero and not two, at this margin.
2. **Path-position equivalence.** A token at $+4$ blocks and is restored by one tuning deficit exactly as a token at $+6$ does (E vs F, mirroring B vs C), so the relevant path stations act through their transit step, not through being the destination station.
3. **Tuning-position equivalence.** A deficit at tuning station $+2$ (I, 13 events) restores the destination as a deficit at $+1$ does (C, 18 events), at the same predicted cumulative transit.
4. **Two path tokens.** Two tokens at $+6$ block the destination (G: 0 events) and three tuning deficits restore it (H: 22 events); the threshold for two path tokens at this margin lies between one and three deficits.
5. **Joint rule for natural laps.** In a natural lap the destination of each crossing is set by the realised cumulative transit — baseline margin, plus $0.011$--$0.012$ beats per realised tuning loss, minus $0.0214$ beats per realised low-$s$ path token (with $a(0)-a(n)$ for $n$ tokens) — evaluated cluster by cluster and crossing by crossing. This predicts, for the dense geometry of G04-P08, a threshold of two tuning losses for sum 48 and three for sum 49 when a $+6$ token is present, and explains the unconditional partial block of G04-P07 as the subset of occupied clusters whose accrued tuning losses reach that shifted threshold. Models using mean occupancy, a fixed occupancy block, or tuning losses alone are excluded.
