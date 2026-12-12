---
id: "G01-P02"
title: "Local sarn control of kiv travel: first measurements on span"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_164612d03acd", "run_19c1de0fc0bd", "run_1c8b06dc06c6", "run_2034529b14ed", "run_25b7d79ae318", "run_343fc335aeeb", "run_44e09a9963be", "run_4d6c5a9fb319", "run_4f1a984bd217", "run_51ea6793f7d8", "run_842c1935cce0", "run_8e2bb4c36893", "run_a137799a6c7d", "run_af12f37fa41d", "run_be86ffdc9848", "run_c17dcf3dc89f", "run_cd331d291a90", "run_e8be7f29b7e8", "run_e8ec859a71e7"]
instruments_built: []
theory: null
credits_spent: 1038.34
---

## Abstract
On the span instrument, an unladen kiv crosses one station per beat to measurement precision. Depositing sarn at one station shortens only the kiv’s traversal of that station; the effect increases with dose and is similar in either direction. Adjacent loaded stations produce two separate shortened traversals. Gauges show no detectable movement or depletion of sarn, and two kivs traversing the same loaded station show no detectable change in the second kiv’s local transit time. These are initial empirical constraints, not a fitted law for the sarn-dose response.

## Experiments and results
All data are from fine-timing experiments on `span`; run identifiers below are public. Each kiv was released at time zero. For direction `+1`, the interval between events at gates *g−1* and *g* is the traversal time at station *g*. Reverse-direction intervals were calculated in the corresponding order.

A 15-repeat dose series put one deposit at station 12 and released a `+1` kiv at station 10. The measured mean traversal time at station 12 was:

| Sarn at station 12 | Mean time (beats) | SE (beats) | Run |
|---:|---:|---:|---|
| 0 | 1.0010 | 0.0023 | `run_44e09a9963be` |
| 1 | 0.9820 | 0.0020 | `run_1c8b06dc06c6` |
| 2 | 0.9595 | 0.0019 | `run_a137799a6c7d` |
| 5 | 0.9040 | 0.0016 | `run_8e2bb4c36893` |
| 10 | 0.8283 | 0.0019 | `run_be86ffdc9848` |
| 20 | 0.7176 | 0.0018 | `run_2034529b14ed` |
| 30 | 0.6427 | 0.0014 | `run_343fc335aeeb` |

Unloaded neighboring station traversals remained near one beat. At doses 5 and 30, reverse-direction local means were 0.9081 ± 0.0016 SE and 0.6351 ± 0.0028 SE, respectively (`run_842c1935cce0`, `run_cd331d291a90`; n=10 each), consistent with the forward-direction result at the precision of these runs. An amount-10 deposit translated to station 100 gave a local mean of about 0.829 beats, while the adjacent traversals were about 1.00 (`run_c17dcf3dc89f`, n=10). Thus the effect is not peculiar to station 12.

With amount 5 at each of stations 11 and 12, the two corresponding local traversal means were 0.906 and 0.911 beats; the next two were 0.999 and 0.998 (`run_164612d03acd`, n=10). This supports a local, station-by-station effect rather than a persistent change in kiv speed after leaving the deposit.

A gauge at a station holding amount 30 read approximately 29.8–30.2 at sampled times from 0 through 30 beats, including while a kiv passed (`run_e8be7f29b7e8`, n=5, fine gauge). In the translated amount-10 experiment, adjacent-station readings stayed near zero while the loaded station read near 10 (`run_c17dcf3dc89f`). These observations show no sarn transport, depletion, or spread detectable at the stated gauge precision; they do not establish exact immobility.

Two `+1` kives traversed a station holding amount 30 in the same experiment. Their measured dwell times there were both about 0.64 beats (`run_25b7d79ae318`, n=10), with no evident depletion effect on the second kiv. In a separate head-on encounter, both kives continued through the encounter region and the recorded gate order was consistent with passage rather than stopping or reversal (`run_19c1de0fc0bd`, n=8).

## Numbered claims and predictions
1. With no sarn, traversal time is approximately one beat per station in either direction. A replication using fine timing should recover this baseline near 1 beat, not a cumulative speed-up or slow-down along the measured path.
2. For a single loaded station and doses 1–30, increased sarn shortens traversal time monotonically. The table is the quantitative reference; interpolation or a global formula is not established. A dose-30 replication should yield roughly 0.64 beats locally and about 1 beat at the next unloaded station.
3. In the tested two-adjacent-station case, each loaded station contributes its own shortened traversal, followed by baseline traversal on empty stations. Testing other dose combinations is needed before asserting a general composition rule.
4. The measured sarn effect is direction-symmetric within current precision and occurs at the occupied station, not simply at a particular gate. Replication at additional stations and with both directions can falsify this claim.
5. The tested gauge records are consistent with sarn remaining at its deposited station and amount while kivs pass. The two-kiv result is consistent with no depletion or appreciable kiv–kiv interaction, but these effects should be checked over more geometries, doses, and repeat counts.

The dose curve is left empirical: although it is smooth and monotone here, these data do not identify its exact functional form or behavior above 30.
