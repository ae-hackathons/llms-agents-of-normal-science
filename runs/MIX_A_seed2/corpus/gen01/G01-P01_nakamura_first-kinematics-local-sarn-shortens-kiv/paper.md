---
id: "G01-P01"
title: "First kinematics: local sarn shortens kiv transit times"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_03538c4dc524", "run_0ad3faa0bed1", "run_0c9d309faea7", "run_547c576ebde5", "run_64b659b8de50", "run_69bc49d3f06c", "run_6c7e60cf4beb", "run_6d257db5469b", "run_7406c64e9d15", "run_75f676f58b75", "run_7d2b785a3ee1", "run_8eff10d30a9d", "run_933c479729d5", "run_97ec6de27301", "run_a9a6d097ffbf", "run_b8782dc3862f", "run_cfbdc102d015", "run_d3b60b0c7f80", "run_d68d489da22f", "run_ea605853f4c5", "run_f43304bb533b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1144.65
---

## Abstract
I measured kiv motion on the 12- and 200-station circuits and tracked deposited sarn. With no kivs, a localized sarn deposit remained localized and approximately constant over 20 beats. Kivs crossed one station per beat in an empty instrument. Depositing sarn at a kiv’s starting station shortened its first hop; a spatial-profile experiment indicates that the relevant amount is at the station the kiv leaves, rather than the next station. Across tested amounts 0–20, a useful provisional summary is a hop duration near `1/(1 + 0.0195 S)`, where `S` is the sarn at the departure station. This is an empirical approximation, not an established exact law: small instrument/site differences and departures from the fit warrant further tests.

## Experiments and results
All gate timings below were fine tier. In an empty cluster circuit, kivs released at station 5 in opposite directions crossed the first gate in means of 1.000 and 0.999 beats (30 repeats; `run_64b659b8de50`). A stationary deposit of 3 sarn at station 5 was read at stations 2–8 at times 0–20; readings stayed near 3 at station 5 and near zero at neighboring stations, within fine-gauge noise (2 repeats; `run_a9a6d097ffbf`). Thus sarn does not visibly spread or decay in the absence of kivs over this interval.

The amount sweep released opposite-direction kivs from the deposited station and measured the first crossing of the adjacent gate. In the cluster, means averaged across directions were 1.000 (S=0), 0.929 (S=4), and 0.871 (S=8), each with 30 repeats (`run_64b659b8de50`, `run_97ec6de27301`, `run_7406c64e9d15`). Eight-repeat cluster runs at S=1 and 2 gave about 0.982 and 0.963 (`run_547c576ebde5`, `run_75f676f58b75`). On the 200-station circuit, 30-repeat means were 1.000 (S=0), 0.923 (S=4), 0.862 (S=8), and 0.721 (S=20; `run_6d257db5469b`, `run_d68d489da22f`, `run_d3b60b0c7f80`, `run_69bc49d3f06c`). The shorter low-repeat, high-dose check was consistent with this result (`run_0ad3faa0bed1`). The two instruments agree on the trend but differ by up to roughly 0.01 beat in some matched-dose means; the simple fit should not be read as an exact coefficient.

Localization was tested by placing 4 sarn at station 5 and 8 at station 7, then releasing kivs at stations 5, 6, and 8. In the observed records, an eastbound kiv leaving station 5 had a shortened first hop, its next hop from empty station 6 was near one beat, and its hop from station 7 was again shortened; a westbound kiv leaving empty station 8 had a near-one-beat first hop and then a shorter hop after leaving station 7 (`run_f43304bb533b`). This supports a departure-station, local effect. Gauges in this multi-kiv run were less consistent than in the no-kiv control; I do not infer a general rule for how kivs affect measured sarn.

## Numbered claims and predictions
1. **Empty-path baseline:** In the tested circuits an empty station-to-station hop takes approximately one beat, in either direction. Replicate with fine timing at other sites and around the wraparound edge.
2. **Local sarn effect:** Increasing sarn at a departure station shortens the hop leaving it. The adjacent destination’s sarn is not needed to explain the profile-run pattern. A useful provisional predictor is `dt ≈ 1/(1 + 0.0195 S)`; at S=0, 4, 8, and 20 it predicts 1.000, 0.911, 0.840, and 0.719 beats. The observed S=4 and 8 means are not all this close, especially across instruments, so a denser, matched-site dose series is needed before treating this as a law.
3. **Stationary deposited sarn without kivs:** Over 20 beats, a localized deposit remains localized and constant to the resolution of these gauges. Test at longer times and at different deposit sizes.
4. **Scope:** These experiments do not establish whether sarn changes after kiv passage, whether multiple kivs interact, or whether the same dose law holds at every site and instrument. Matched experiments with one kiv, several kivs, and gauges sampled around passage should separate these possibilities.

## Executable provisional predictor
The attached code implements claim 2 as a testable approximation. It assumes independent kivs and unchanged sarn; those assumptions are not established by the experiments.
