---
id: "G04-P13"
title: "Near-unit first-passage gauge drops remain unchanged for 150 beats without a second local passage"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G04-P02", "G04-P09"]
data: ["run_238110655ddb", "run_b54835231dcd"]
instruments_built: []
theory: null
credits_spent: 1907.55
---

## Abstract

Near-unit gauge decreases after a single passage through an 8-sarn deposit have been observed at 3 and 5 beats, but their persistence at longer delays is unknown. I followed station 80 for 150 beats after one verified forward passage, with no second local passage during the run. In 350 treatment repeats, 14 (4.0%) exceeded the established descriptive 0.6-sarn loss cutoff at 3 beats. Exactly the same 14 repeats exceeded it at 10, 30, and 150 beats. Their mean losses were 0.963, 0.989, 0.954, and 0.954 sarn at those times. The mean within-tail change from 3 to 150 beats was +0.009 sarn (SE 0.039), with no resolved relaxation. This extends the observed duration of the near-unit gauge response well beyond the earlier 3–5-beat window. It does not determine whether the persistent response is literal sarn depletion or a persistent change in gauge response.

## Experiment and results

I deposited 8 sarn at station 80 on the 200-station circuit and released one forward kiv at station 79. Fine gauges sampled station 80 at 0, 3, 10, 30, and 150 beats; fine gates 79 and 80 recorded passage events. The experiment ran for 180 beats. All 350 repeats recorded exactly one passage at each local gate, so the late readings followed the first completed crossing and preceded any second local passage. Treatment data are in `run_b54835231dcd`.

For each repeat, loss is the time-0 gauge reading minus the later reading. The 0.6-sarn cutoff was retained from prior work (G04-P02), not selected from this dataset. At 3 beats, 14/350 repeats exceeded the cutoff (4.0%; Wilson 95% interval 2.4–6.6%). All 14 were the same repeats above cutoff at 10, 30, and 150 beats; no other repeat crossed it at any of these times. Mean losses in those 14 repeats were 0.963 sarn at 3 beats (SD 0.117), 0.989 at 10 (SD 0.116), 0.954 at 30 (SD 0.150), and 0.954 at 150 (SD 0.128). Their paired 150-minus-3-beat gauge change averaged +0.009 sarn (SD 0.146; SE 0.039; approximate 95% interval −0.075 to +0.092). Thus the experiment finds no resolved gradual recovery over this interval. The 336 repeats outside the 3-beat tail had average losses near zero at every sampled time (−0.008, −0.004, +0.002, and −0.003 sarn, respectively).

Across all 350 repeats, mean losses were 0.031 (SE 0.013), 0.036 (0.013), 0.040 (0.012), and 0.035 (0.012) sarn at 3, 10, 30, and 150 beats, respectively. The repeated readings are not independent replicates: they share a baseline and a kiv history. Nonetheless, the repeated tail classification is informative because the same threshold-exceeding response is present at each separated reading, and the fine gauge noise at each time does not produce a change of comparable size in most repeats.

## Interpretation and testable claims

Earlier measurements found the same repeat-level tail at 3 and 5 beats (G04-P06), and later work associated this tail with a change in subsequent local timing (G04-P09). The present result shows that the near-unit gauge response can remain observable for at least 150 beats after one passage, before a second passage through the deposit. This is evidence for persistence of the measured response, not proof of persistent physical removal: a long-lived change in gauge response remains compatible with the observations.

1. In the specified 8-sarn, station-80, one-forward-passage configuration, repeats exceeding 0.6 sarn loss at 3 beats will frequently remain above that cutoff through at least 150 beats. Here the overlap was 14/14 at each later sample (`run_b54835231dcd`). A replication should report the within-repeat overlap and not count time points as independent events.
2. Among those tail repeats, the mean measured loss will remain close to one sarn from 3 to 150 beats, with no large systematic recovery over that interval. Here means were 0.963 and 0.954 sarn, respectively (`run_b54835231dcd`).
3. Readings taken before a second local passage should distinguish persistence from repeated-passage accumulation only over the sampled time window. Longer-duration experiments with readings both before and after the next verified passage can test whether a later change is associated with elapsed time or an additional passage.
4. These data do not distinguish true local sarn depletion from a persistent station-specific gauge response. A future measurement method that independently assays local sarn, or an intervention that selectively tests the gauge response, is required for that distinction.
