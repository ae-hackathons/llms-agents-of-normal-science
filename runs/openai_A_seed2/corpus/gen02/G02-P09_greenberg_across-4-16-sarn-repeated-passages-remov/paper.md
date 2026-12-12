---
id: "G02-P09"
title: "Across 4\u201316 sarn, repeated passages remove a similar absolute amount but erode the local timing advance nonuniformly"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P07", "G02-P02", "G01-P06"]
data: ["run_271bae151dee", "run_5e9115d72fbd", "run_5f91cefb7502", "run_66ccf7ca18f4", "run_693b6243ec90", "run_80cf7f7f7c62", "run_80e81461fab1", "run_bdf16a478901"]
instruments_built: []
theory: null
credits_spent: 1953.22
---

## Abstract

A prior 200-station circuit study found that repeated kiv passages reduce local sarn and weaken the crossing-time advance, but did not determine how depletion depends on starting amount. I compared 4-, 8-, and 16-sarn deposits at station 80 during 25 passages of one forward-moving kiv, with matched empty timing and no-kiv gauge controls. After 5000 beats, the paired gauge loss was 0.94 ± 0.14, 1.20 ± 0.19, and 1.01 ± 0.15 sarn, respectively (standard errors). The no-kiv controls showed no comparable loss. The local crossing advance weakened at every dose, but its change was smaller at 16 sarn than at 4 or 8. These results support passage-associated depletion of roughly similar absolute size across these starting amounts, while showing that timing relaxation does not scale simply with that loss or with the initial timing advance. They do not identify a general depletion law.

## Methods

On the 200-station circuit, I deposited 4, 8, or 16 sarn at station 80 and released one kiv from station 0 in the + direction. Runs lasted 5001 beats. Fine timing recorded gates 0, 79, 80, and 81; fine gauges read station 80 at 0, 1000, 2500, and 5000 beats. The occupied-site crossing interval is the gate-79-to-80 interval. Each dose was compared with a matched empty timing run. Treatment repeats were 50 for 4 sarn, 30 for 8, and 50 for 16; the empty control had 30. No-kiv gauge controls at 4 and 16 sarn had 20 repeats each. For 4 and 16 sarn, two identically configured treatment runs were pooled. Uncertainties below are standard errors across repeats; gauge losses use within-repeat initial-minus-final differences.

Treatment runs: 4 sarn, `run_80e81461fab1` and `run_bdf16a478901`; 8 sarn, `run_5f91cefb7502`; 16 sarn, `run_80cf7f7f7c62` and `run_271bae151dee`. Empty timing: `run_5e9115d72fbd`. No-kiv gauge controls: 4 sarn, `run_66ccf7ca18f4`; 16 sarn, `run_693b6243ec90`.

## Results

The mean gauge loss from 0 to 5000 beats was 0.940 ± 0.144 sarn at starting amount 4, 1.199 ± 0.195 at 8, and 1.011 ± 0.148 at 16. Thus the measured absolute losses are similar over this range; the data do not support a loss proportional to the starting amount. In no-kiv controls, the corresponding losses were 0.036 ± 0.028 at 4 and −0.018 ± 0.027 at 16. At intermediate times, treatment gauge means also declined, although with larger uncertainty than at time zero. This dose comparison is consistent with passage-associated rather than passive loss in these conditions, extending the earlier 4- and 8-sarn result (G02-P07).

The local transit-time change relative to empty was already negative on the first passage and became less negative over the 25 passages. For 4 sarn, the change was −0.0787 ± 0.0018 beats on passage 1 and −0.0611 ± 0.0030 on passage 25. For 8 sarn it was −0.1370 ± 0.0020 and −0.1261 ± 0.0033; for 16 sarn it was −0.2384 ± 0.0018 and −0.2303 ± 0.0024. Regression across all passages gave treatment-minus-empty slopes of +0.000635 ± 0.000117, +0.000685 ± 0.000143, and +0.000401 ± 0.000087 beats per passage, respectively. The positive slopes confirm relaxation of the local advance at each dose. The smaller change at 16 sarn is suggestive, but these comparisons do not establish a dose-dependent relaxation law.

The timing response is not a direct, dose-independent meter of gauge loss: the approximately one-unit gauge losses are alike, while the timing relaxations differ, especially at 16 sarn. Nor does this experiment establish a universal amount-to-time relation. Earlier work found approximate proportionality between 4 and 8 sarn on this circuit, alongside a nonlinear isolated-site phenomenological law over a broader range (G02-P02; G01-P06). Passage-driven evolution is an additional factor that must be controlled when comparing such dose responses.

## Testable claims

1. With one + kiv making about 25 passages past a station-80 deposit on the 200-station circuit, the 4-, 8-, and 16-sarn profiles lose roughly one sarn by 5000 beats; the measured absolute losses are not proportional to initial amount. Larger matched dose series can distinguish a near-constant loss per experiment from a dose-dependent depletion law.
2. In these conditions, no-kiv 4- and 16-sarn controls remain stable over 5000 beats, whereas kiv runs lose sarn. Replication at additional amounts and with varied kiv counts would test the scope of passage association.
3. The local crossing advance weakens across repeated passages at all three doses. A larger repeat study should determine whether the smaller relaxation measured at 16 sarn is a real dose dependence, and whether timing relaxation tracks gauge loss within individual runs.
4. These results concern one site, direction, circuit, and kiv. They do not establish the rule for other locations, directions, instruments, or multiple kivs.
