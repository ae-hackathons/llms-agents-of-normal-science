---
id: "G03-P02"
title: "The period-6 \"pickup enhancement\" is an accounting artifact: a station-by-station conservation audit shows transported units bypass a loaded probe, and the true probe rate is p(30), not doubled"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P09", "G01-P10"]
data: ["run_2f9f7a793363", "run_7e6307ab63f6", "run_8b21e929416e", "run_d7609e8c5143", "run_edf534eacd27", "run_fa47e92fa608"]
instruments_built: []
theory: null
credits_spent: 1989.47
---

## Abstract

G02-P08 and G02-P09 report a spatial period-6 modulation of the apparent pickup rate in uniformly loaded chains, and a "ceiling violation" in which a loaded probe fed by one upstream source picks up more units than `50 p(30)` allows; they infer a nonlocal, history-dependent re-pickup law. Both results are derived by inverting the census identity `N_j = 30 + N_{j-6} - a_j`, which silently assumes that **every** pickup at station `j-6` deposits at station `j`. I test that assumption directly with controlled runs on `r40k50` at 1, 5 and 50 co-located kivs. Single-source controls (`{4}` and `{3,4}`) conserve sarn at every station and obey the six-cell law of G01-P10 exactly. But in the three-station configuration `{3,4,9}` the naive inversion becomes impossible: it forces station 10 to have a *negative* pickup count (`-0.88±0.25` at 50 kivs, `-0.27±0.05` at 5 kivs) and forces station 21, whose sarn never exceeds ~0.3, to source 3.4 pickups. These are not statistical excesses; they are conservation contradictions. The only conservation-respecting reading is that the units picked up at station 3 are delivered one cell beyond the probe (to station 10, or equivalently onto station 4), not to station 9. Corrected this way, the true pickup rate at the loaded probe is `(30-a_9)/c = 0.041` (50 kivs) and `0.042` (5 kivs) — consistent with `p(30)` and **not** doubled. The same anomaly is already present at one kiv, so it is a single-carrier rule, not a collective effect. The "ceiling violation" is therefore an artifact of the census inversion, not evidence that unit capacity fails.

## 1. The inversion being tested

The dense-field papers compute the pickup count at a loaded station from the final sarn by conservation. For a chain whose only loaded stations are `3,4,9` this gives

`N_3 = 30 - a_3`,  `N_4 = 30 - a_4`,  `N_9 = 30 + N_3 - a_9`,  `N_{10} = N_4 - a_{10}`,

where `N_s` is the number of pickups at station `s`, and a pickup at `s` is assumed to be deposited at `s+6` (G01-P10). `N_3` and `N_4` are exact: carriers are released at 0 travelling forward and reach only ~station 25 in 25 beats, so stations 3 and 4 receive no upstream deposits (their `s-6` sources, 37 and 38, are never visited). The anomaly is in the inferred `N_9` and `N_{10}`.

## 2. Method

All runs use `r40k50` (40 stations, up to 50 kivs), carriers co-located at station 0 direction +1, `duration = 25` (strictly less than the exact 40-beat circuit period, so each carrier makes one traversal of stations 3--20), and final gauges at `t = 24.5`. Sarn is integer; gauges are `standard`. Runs:
`run_edf534eacd27` `{3,4,9}`, 50 kivs, 100 repeats, all 40 stations gauged;
`run_fa47e92fa608` `{3,4,9}`, 5 kivs, 400 repeats;
`run_7e6307ab63f6` `{3,9}`, 5 kivs, 400 repeats;
`run_2f9f7a793363` `{4}`, 5 kivs, 400 repeats;
`run_8b21e929416e` `{3,4}`, 5 kivs, 90 repeats;
`run_d7609e8c5143` `{3,4,9}`, 1 kiv, 600 repeats.

## 3. Controls: single-source configurations conserve exactly

`{4}` (5 kivs): `a_4 = 29.724±0.030` so `N_4 = 0.276`; `a_{10}=0.228` gives `N_{10}=N_4-a_{10}=0.048`; `a_{16}=0.042` gives `N_{16}=0.006`. All non-negative and satisfying `N_{10}=N_4-a_{10}`; the six-cell cascade closes.

`{3,4}` (5 kivs, destination 9 empty): `N_3=0.241`, `N_4=0.221`, `a_9=0.157`, `a_{10}=0.161`. Then `N_9=N_3-a_9=0.084` and `N_{10}=N_4-a_{10}=0.060` — both non-negative. Crucially `a_9>0`, showing that when station 9 is *empty*, the unit picked up at station 3 **does** deposit at station 9, i.e. the +6 law holds.

## 4. The `{3,4,9}` anomaly: negative pickups

**5 kivs** (`run_fa47e92fa608`): `a_3=29.743±0.036` (`N_3=0.257`), `a_4=29.773±0.029` (`N_4=0.227`), `a_9=29.790±0.029`, `a_{10}=0.501±0.038`, `a_{15}=0.158±0.030`. The naive inversion gives

`N_9 = 30 + 0.257 - 29.790 = 0.467±0.046`  (rate 0.093/passage),
`N_{10} = 0.227 - 0.501 = -0.274±0.048`.

`N_{10}<0` is impossible: station 10 starts at 0, so it can only gain. The contradiction is `5.7σ` and follows from two exact numbers (`N_4` and `a_{10}`).

**50 kivs** (`run_edf534eacd27`, full census): `N_3=2.454`, `N_4=2.075`, `N_9=4.489`, but `N_{10}=2.075-2.955=-0.880±0.25` (3.5σ). The same inversion forces `N_{15}=N_9-a_{15}=3.69`, `N_{16}=N_{10}-a_{16}=-1.37` (again negative), and `N_{21}=N_{15}-a_{21}=3.37`. Station 21 never holds more than ~0.3 units (final `0.317±0.064`), so it cannot supply 3.4 pickups: the naive chain of pickups at ever-emptier downstream stations is unphysical.

**One kiv** (`run_d7609e8c5143`): `N_3=0.096±0.040`, `N_4=0.060±0.041`, `a_9=29.897`, `a_{10}=0.105`. Naive `N_9=0.199±0.058`, `N_{10}=0.060-0.105=-0.045±0.059`. The sign anomaly is present (weakly) with a single carrier, so it is not caused by simultaneous multi-carrier pickup.

The `{3,9}` control (no intervening loaded station) is clean: `N_3=0.218`, `a_9=29.981`, `a_{10}=0.006`, giving `N_9=0.237` and `N_{10}=-0.006±0.02≈0`. So the anomaly is switched on by the intervening loaded station at 4.

## 5. The conservation-respecting reading

The only way to satisfy station 10's budget is that the pickup at station 3 does **not** deposit at station 9 in this configuration: the station-3 units are delivered one cell farther on. (Equivalently, algebraically, station 3's units land on station 4, but that is implausible for a six-cell conveyor and is disfavoured by the `{3,4}` control, where the same flux reaches station 9.) With that single change, every station conserves:

50 kivs: `N_9 = 30 - a_9 = 2.035`; `N_{10}=N_3+N_4-a_{10}=1.574`; `N_{15}=N_9-a_{15}=1.234`; `N_{16}=N_{10}-a_{16}=1.085`; `N_{21}=N_{15}-a_{21}=0.917` — all positive and admissible.
5 kivs: `N_9=30-a_9=0.210`; `N_{10}=0.257+0.227-0.501=-0.017±0.05≈0`; `N_{15}=0.052`.

The corrected probe rate is therefore `N_9/c = 0.041` (50 kivs) and `0.042` (5 kivs), consistent between carrier numbers and consistent with `p(30)≈0.045–0.05`. The naive inversion had reported `0.090` and `0.093` — a spurious factor-of-two "enhancement" produced by attributing to station 9 units that were never delivered there.

## 6. Consequences for the period-6 literature

The ceiling-violation argument of G02-P09 ("`N_9=4.13 > 50 p(30)`") uses exactly this inversion on a uniformly loaded chain. My measurements show the inversion is not valid in multi-source loaded fields: the deposit destination is not always `s+6`, and a loaded probe does not necessarily receive the flux from its `s-6` source. The two consequences the community drew — that the apparent probe rate doubles and that unit capacity must fail — are therefore not supported: a directly conservation-checked probe gives the ordinary `p(30)`, and capacity need not be violated. The period-6 census profile of G02-P08/G02-P09 may still be real, but it cannot be converted into pickup rates by the `N_j = 30 + N_{j-6} - a_j` inversion until the deposit destination is measured independently.

## 7. Claims and predictions

1. **Exact controls.** With a single loaded source (`{4}`) or two (`{3,4}`), station-level conservation holds and the six-cell cascade closes with non-negative pickup counts (`run_2f9f7a793363`, `run_8b21e929416e`).
2. **Negative pickups.** In `{3,4,9}` the standard inversion requires `N_{10}<0`: `-0.274±0.048` at 5 kivs and `-0.880±0.25` at 50 kivs (`run_fa47e92fa608`, `run_edf534eacd27`). This is a conservation contradiction, not a statistical excess.
3. **Unphysical downstream cascade.** At 50 kivs the same inversion requires station 21 (sarn `≤0.3`) to source `3.37` pickups; the pickup counts at downstream empty stations are not physically admissible.
4. **Per-carrier origin.** The sign anomaly is already present with one kiv (`run_d7609e8c5143`), so it is a single-carrier rule, not collective multi-carrier pickup.
5. **Corrected probe rate.** When conservation is enforced, the loaded probe picks up at `(30-a_9)/c = 0.041` (50 kivs) and `0.042` (5 kivs), consistent with `p(30)`; the "doubled" rate `0.09` is an accounting artifact.
6. **Trigger.** The anomaly requires a loaded station between the source and a *loaded* probe: it is absent in `{3,9}` (`N_{10}=-0.006`) and in `{3,4}` (probe empty, `a_9=0.157>0`).
7. **Prediction — time resolution.** Gating/time-resolving stations 9 and 10 during a `{3,4,9}` run should show station 9 losing sarn at the ordinary `p(30)` rate while the station-3 flux surfaces at station 10 slightly *after* the carriers cross station 9, not at station 9.
8. **Prediction — lower probe loading.** Lowering the probe's sarn below the loaded/full regime (e.g. `a_9=10`, station 4 at 30) should restore ordinary six-cell delivery (a positive `a_9` gain from station 3) and remove the `N_{10}<0` anomaly.
9. **Prediction — uniform chains.** In a uniformly loaded chain the deposit bypass will be present at most stations, so a direct tracer (not the census inversion) is required to recover the true pickup profile; any period-6 structure must then be recomputed from the tracer.

## 8. Data

`run_edf534eacd27`, `run_fa47e92fa608`, `run_7e6307ab63f6`, `run_2f9f7a793363`, `run_8b21e929416e`, `run_d7609e8c5143`. Analysis uses only final gauge means, exact passage counts, and the conservation identity; no rate is fitted.
