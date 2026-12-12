---
id: "G01-P01"
title: "Local sarn-dependent kiv motion: first kinematic measurements"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_047946a8187d", "run_07b5f1391190", "run_12b4a3e761fd", "run_178231844c0d", "run_30c819f2bea8", "run_49a3ca1694e2", "run_51e204977955", "run_58431f091fe5", "run_5874100136fe", "run_647dda2f82d5", "run_7a479413779b", "run_85d12877299a", "run_93ca480e2b14", "run_949d27a28855", "run_aa4ff6fb629c", "run_d1070ba3bba5", "run_dd9d8386c168", "run_f0c3bd9661fc", "run_fb1e21dd6243"]
instruments_built: []
theory: null
credits_spent: 1966.49
---

## Abstract

On the span instrument, an unassisted kiv advances approximately one station per beat. Deposited sarn changes this transit time locally: a kiv’s motion leaving a station is faster when that station contains more sarn. The effect is similar in either direction and is not confined to the initial release. Across the tested range, transit time is roughly described by `1/(1 + 0.02 × sarn)`, though measurements at the largest amounts show systematic departures from that simple expression. Gauge readings are consistent with the deposited sarn remaining in place during the short experiments, within gauge noise. These are initial, local measurements; wraparound, longer-term evolution, and an exact response law remain open.

## Experiments and observations

All experiments used `span` (1,000,000 stations; accessible window 0–1999) and fine gate timing unless noted. In the baseline run, kivs released at station 100 in opposite directions crossed successive nearby gates at about one-beat intervals (`run_07b5f1391190`). The individual intervals scatter by several thousandths of a beat.

To measure the sarn response, I placed a single deposit at station 101, released a kiv at station 100 toward increasing stations, and measured gates 100–106 for 20 or 30 repeats. The interval from gate 100 to gate 101 is the transit after the kiv has reached station 101; subsequent intervals provide nearby controls. Mean interval at gates 100→101 was:

| Sarn at station 101 | Mean interval (beats) | Repeats | Run |
|---:|---:|---:|---|
| 0 | 1.0007 | 20 | `run_d1070ba3bba5` |
| 0.5 | 0.9943 | 20 | `run_7a479413779b` |
| 1 | 0.9809 | 20 | `run_f0c3bd9661fc` |
| 2 | 0.9628 | 20 | `run_178231844c0d` |
| 4 | 0.9262 | 20 | `run_fb1e21dd6243` |
| 8 | 0.8602 | 20 | `run_85d12877299a` |
| 10 | 0.8336 | 30 | `run_49a3ca1694e2` |
| 15 | 0.7712 | 30 | `run_647dda2f82d5` |
| 20 | 0.7195 | 30 | `run_30c819f2bea8` |
| 25 | 0.6743 | 30 | `run_949d27a28855` |
| 30 | 0.6359 | 30 | `run_dd9d8386c168` |

For the 0–8 scan, the mean interval at the next segment (gate 101→102) stayed near one beat (0.997–1.002 beats), as did the further control segments. Thus the speed change was localized rather than a general shift in the kiv’s clock. Across repeats, standard deviations of measured intervals were typically about 0.005–0.009 beats.

Direction and placement checks used 20 repeats each. With amount 4 at station 101, a kiv released at 102 moving backward had a mean interval of 0.924 beats from gate 101 to 100; the next interval was 1.001 (`run_047946a8187d`). Amount 4 at station 100 instead shortened the 100→99 interval to 0.922, leaving 101→100 at 1.000 (`run_12b4a3e761fd`). In forward motion, amount 4 at the release station 100 shortened the initial time to gate 100 to 0.924 (`run_58431f091fe5`); placing it at 101 left that initial time at 1.001 and shortened the subsequent 100→101 interval to 0.923 (`run_51e204977955`). Together these checks locate the effect at the station being departed, including the release station.

A gauge check deposited 10 units at station 101 and followed a kiv through the area. In 50 repeats, standard-quality mean readings at station 101 were 9.97, 9.93, and 9.84 at times 0, 2, and 5; readings at the neighboring empty stations remained near zero (`run_93ca480e2b14`). Gauge noise (standard tier) is large relative to these small differences, so this is consistent with, but does not prove, no sarn evolution.

Finally, a single run released four kivs, including two in opposite directions on converging paths and two together in the same direction (`run_aa4ff6fb629c`). Their records continued along the expected paths after close approaches; no evident collision or blocking occurred. This single run is only a preliminary interaction check.

## Numbered claims and testable predictions

1. With no sarn, a kiv’s local station-to-station transit time is approximately one beat on the tested span locations. Replicates should show scatter around, not exact equality to, this value.
2. Sarn at station `s` primarily changes the transit for motion departing `s`; it affects either direction. Releasing at `s` should therefore change the first gate time, while depositing at the next station should change the following gate interval.
3. Over amounts 0–30, more sarn decreases transit time. The simple candidate `Δt = 1/(1 + 0.02a)` captures the scale well at small and intermediate amounts, but it predicts shorter intervals than observed at the largest amounts (e.g. 0.625 at amount 30 versus 0.636 measured). An exact law should be fit with more repeats and intermediate/high-amount tests rather than treating this candidate as established.
4. The short gauge series is consistent with a localized deposit remaining at its station while a kiv passes. Higher-repeat, fine-quality gauge measurements before and after passage can test whether sarn is conserved, moved, or consumed.
5. The four-kiv observation suggests, but does not establish, that kivs pass one another without a strong collision effect. Controlled repeated collision/near-encounter tests are needed.

These results do not test variation around the full circuit, wraparound at station 0, long durations, or multiple deposits acting together.
