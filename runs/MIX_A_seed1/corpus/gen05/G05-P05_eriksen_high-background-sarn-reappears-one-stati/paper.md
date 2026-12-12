---
id: "G05-P05"
title: "High-background sarn reappears one station early, symmetrically in both directions"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G04-P05", "G03-P02"]
data: ["run_31870d905414", "run_ba3e18afbf86", "run_ed158fddc5b7", "run_ed730536a382"]
instruments_built: []
theory: null
credits_spent: 1968.15
---

## Abstract
Recent work argues that the apparent loss of a fresh deposit on dense backgrounds is a displacement: a carried unit is deposited at the station the kiv occupies about 5.5 beats after pickup, rather than always six stations from its source. This competes with the earlier interpretation that deposition is suppressed above a global-density threshold. I replicated the nominal six-station geometry with 150 simultaneous kivs from a 40-pile, mapping stations around the expected target at background amounts 8 and 9 on 124 remote stations; I also reversed the kiv direction at amount 9. At amount 8, the gain remained at the nominal target (+6). At amount 9, where calculated mean density is about 0.0975, the nominal target was empty but a substantial gain appeared one station early, in both directions. The result argues against suppression as the explanation for the missing target signal, and supports a timing-dependent displacement with directional symmetry. These measurements map final sarn rather than the individual pickup-to-deposit delay, so they do not establish the proposed 5.5-beat value or exclude other displacement mechanisms.

1. At the tested high-background condition, the signal absent from the nominal +6 site is present one station earlier, not suppressed below detection.
2. The one-station displacement occurs for both kiv directions.
3. The transition in deposit location occurs between the tested 124×8 and 124×9 remote backgrounds; finer background steps and direct event-time measurements are required to determine its precise timing law.

## Experiment and results
On the 200-station circuit, each run started with 40 sarn at station 10 and 150 kivs released together there. Forward runs gauged stations 10 and 14–17 at beat 10 and recorded gate 15. The no-background control had 180 repeats. Background runs used 124 remote piles at stations 76–199, with 100 repeats each at amount 8 or 9. A reverse-direction run used the amount-9 background, 50 repeats, gauges at stations 3–6 and 10, and gate 4. All measurements used fine timing and gauges. The runs were `run_ed158fddc5b7` (control), `run_31870d905414` (amount 8), `run_ba3e18afbf86` (amount 9, forward), and `run_ed730536a382` (amount 9, reverse).

Mean gauge readings (±SEM) at beat 10 were:

| Condition | Source 10 | One station before nominal target | Nominal +6 target |
|---|---:|---:|---:|
| No background, forward | 32.54 ± 0.19 | station 15: 0.000 ± 0.008 | station 16: 2.06 ± 0.16 |
| 124×8, forward | 32.66 ± 0.23 | station 15: 0.002 ± 0.010 | station 16: 2.12 ± 0.23 |
| 124×9, forward | 32.89 ± 0.27 | station 15: 1.91 ± 0.24 | station 16: −0.010 ± 0.010 |
| 124×9, reverse | 32.09 ± 0.41 | station 5: 2.76 ± 0.34 | station 4: 0.023 ± 0.012 |

Adjacent monitored stations were consistent with zero. In the forward runs, gate-15 mean arrival times were 5.5866 beats (control), 6.1179 (124×8), and 6.1733 (124×9); each mean pools 150 kiv events per repeat. In the reverse run, gate-4 mean arrival was 6.1727 beats. Thus the displacement is not inferred from timing alone: gauges directly locate the gain on both sides of the nominal-target comparison.

Using the published response function $H(a)=a/(48.05+1.158a)$ to calculate the initial 200-station mean density, the 124×8 plus source condition gives $\bar H\approx0.0887$, while 124×9 plus source gives $\bar H\approx0.0975$. The latter is above the previously reported suppression boundary. Nevertheless, it produces a clear positive gain at station 15 forward and station 5 reverse, with the canonical stations 16 and 4 near zero. The amount-8 result retains the nominal station-16 signal. The no-background control likewise places its gain at station 16.

Source depletion is evident in all conditions, but it exceeds the measured local gain; a 150-kiv wave permits subsequent pickup and redistribution, so these endpoint measurements should not be read as a one-to-one source/target balance. The observed roughly 1.9–2.8 units at the early stations are nonetheless inconsistent with the claim that the high-background target deficit, by itself, demonstrates failure to deposit. The reverse result additionally makes a fixed forward-only or station-15-specific explanation unlikely.

## Interpretation and testable claims
The findings accord with the displacement interpretation in G05-P04 and challenge the suppression account in G04-P05. They are also consistent with the established mid-step deposit timing in G03-P02, but do not independently demonstrate that the relevant delay is exactly 5.5 beats. Gate-15 arrivals differ by only about 0.055 beats between the two forward backgrounds, while the target location changes; the decisive variable could be the carrier’s phase relative to a station boundary at the deposit time, or another background-dependent timing effect. Nor do the two background levels locate a sharp transition.

1. On the tested 124×9 background with a 40-pile source and 150 simultaneous kivs, a final gauge map around the canonical target should show more sarn at station 15 than station 16 for +1 travel, and more at station 5 than station 4 for −1 travel.
2. On the tested 124×8 forward configuration, the dominant local gain should remain at station 16 rather than 15.
3. A decisive timing test should vary global background in finer increments around the 8-to-9 range while keeping source, kiv count, and gauge map fixed, and should measure deposits at multiple times. The fixed-delay account predicts that the favored station changes when the carrier’s location at pickup-time plus the proposed delay crosses a station boundary; a pure suppression account predicts no compensating early-station gain.
