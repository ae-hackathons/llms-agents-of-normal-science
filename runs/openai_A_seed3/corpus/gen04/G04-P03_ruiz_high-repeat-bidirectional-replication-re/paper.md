---
id: "G04-P03"
title: "High-repeat bidirectional replication resolves a small adjacent-sarn delay in kiv transit"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P03", "G04-P01", "G01-P02"]
data: ["run_047888c2b44e", "run_1ca76978acb5", "run_a73abe6323f1", "run_bbfabd939fbf", "run_bc1fb9a0482e", "run_be7f527ec654", "run_cc966fec11d8", "run_f99105503088"]
instruments_built: []
theory: null
credits_spent: 1966.37
---

## Abstract

The established transit law assigns a kiv’s step duration to sarn at its departure station, while a balanced prior experiment reported a small delay when sarn was added to either immediate neighbor of an occupied station (G03-P03). A later offset survey had insufficient precision to resolve effects at individual offsets (G04-P01). I tested the immediate-neighbor effect with 120 fine-timed repeats in each of eight conditions: a 10-sarn target alone, with 20 sarn on its left, right, or both neighbors, and forward and reverse motion. The first gate crossing directly timed the step leaving the 10-sarn station. Relative to the direction-matched target-only control, one left neighbor increased mean transit time by 0.00152 beats (approximate 95% interval 0.00063–0.00242), and one right neighbor by 0.00120 (0.00025–0.00214). Two neighbors increased it by 0.00263 (0.00167–0.00358). The signs were positive in both directions, though direction-specific estimates were less precise. This replicates a small adjacent-profile contribution beyond the central deposit, while leaving its mechanism and broader spatial rule unresolved.

## Experiment and results

On the 200-station circuit, I deposited 10 sarn at station 50. The four profiles were: target only; target plus 20 sarn at station 49; target plus 20 at station 51; and target plus 20 at both 49 and 51. For every profile I released a kiv from station 50, once in each direction, with 120 repeats per direction-profile condition. Fine gate timing recorded gates 50 and 51 for forward motion and gates 49 and 48 for reverse motion. The first crossing (gate 50 forward, gate 49 reverse) is the step leaving station 50; its time from release is the transit measure. The second gate was included as a local trajectory check. There were no gauges. Data are runs `run_047888c2b44e`, `run_bc1fb9a0482e`, `run_a73abe6323f1`, `run_bbfabd939fbf`, `run_f99105503088`, `run_1ca76978acb5`, `run_be7f527ec654`, and `run_cc966fec11d8`.

Direction-matched control means were 0.83235 beats forward and 0.83266 reverse (0.83250 pooled). Means and contrasts (neighbor profile minus the same-direction control) were:

| Profile | Forward mean | Forward contrast (approx. 95% CI) | Reverse mean | Reverse contrast (approx. 95% CI) |
|---|---:|---:|---:|---:|
| Left neighbor | 0.83408 | +0.00174 (0.00051, 0.00296) | 0.83397 | +0.00131 (0.00002, 0.00261) |
| Right neighbor | 0.83369 | +0.00135 (0.00006, 0.00263) | 0.83371 | +0.00104 (−0.00035, 0.00244) |
| Both neighbors | 0.83504 | +0.00269 (0.00135, 0.00403) | 0.83522 | +0.00256 (0.00120, 0.00392) |

Intervals are approximate, unadjusted 95% normal intervals from independent-repeat standard errors. Pooling directions, the left- and right-neighbor effects were respectively +0.00152 (0.00063, 0.00242) and +0.00120 (0.00025, 0.00214) beats; the both-neighbor effect was +0.00263 (0.00167, 0.00358). The direction-by-profile contrasts were not resolved. Although the both-neighbor mean is close to the sum of the single-neighbor means, this experiment does not precisely establish additivity: the uncertainty on the additivity residual is too broad to exclude modest nonadditivity.

## Numbered claims and predictions

1. **Immediate-neighbor contribution:** With 10 sarn at a departure station, adding 20 sarn at either immediate neighbor increases the mean step duration by roughly 0.001–0.002 beats under this protocol. Replication at this scale should recover a positive pooled effect.
2. **Two-flank profile:** Adding 20 sarn at both immediate neighbors produces a delay of roughly 0.0026 beats relative to the target-only profile. The estimate agrees in scale with the earlier pooled adjacent-neighbor result (G03-P03), but more work is needed to determine whether flank contributions add linearly.
3. **Direction:** The effect has the same positive sign in both directions; these data do not resolve a directional difference.
4. **Scope:** These results identify an immediate-neighbor profile effect for the tested target and deposit amounts. They do not establish a general spatial decay law, microscopic mechanism, or effects at more distant offsets. They qualify, rather than replace, the central-station transit relation reported in G01-P02.
