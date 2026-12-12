---
id: "G05-P12"
title: "A fresh-dose timing calibration places sparse tail-associated later intervals near 7 sarn, but the tail rate is lower"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P08", "G04-P14"]
data: ["run_1d9968cfc81a", "run_98a90ff2d6ee", "run_9bae08ccc21f", "run_d81e8060b08e", "run_ed23c99ddfdb"]
instruments_built: []
theory: null
credits_spent: 1929.97
---

## Abstract

Earlier work found that the later local crossing interval after an 8-sarn first passage was longer in repeats with a large gauge decrease, and resembled the fresh 7-sarn interval (G05-P09). I repeated the two-kiv configuration with 450 repeats and measured fresh local intervals at 6.5, 7, 7.5, and 8 sarn. Seven repeats exceeded the descriptive 0.6-sarn loss threshold at beat 3; all seven remained above it at beat 95. Their later-kiv interval averaged 0.87588 beats, close to the fresh 7-sarn mean (0.87540) and longer than the fresh 8-sarn mean (0.86059). The fresh-dose means decreased monotonically over the tested range. However, the tail fraction (7/450) was lower than in the preceding 500-repeat study, and the tail-conditioned paired timing contrast here is imprecise. These data refine the operational timing calibration but do not establish equivalence, literal sarn loss, or a stable tail rate.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released forward kivs at stations 79 and 180. Fine gauges read station 80 at beats 0, 3, and 95; fine gates 79 and 80 recorded both passages. The second kiv crossed the local gates at about beats 100.1 and 100.9, after the beat-95 gauge. All 450 repeats recorded all four expected crossings (run `run_9bae08ccc21f`). Loss is the beat-0 reading minus the later reading.

Seven of 450 repeats (1.56%; 95% Wilson interval 0.76–3.18%) exceeded 0.6 sarn loss at beat 3. The same seven exceeded the threshold at beat 95; their mean losses were 1.07 sarn at both samples. No matched no-kiv control was included in this paper, so the threshold classification is descriptive, not a latent-event identification.

In these seven repeats, the first and second local gate intervals averaged 0.86318 and 0.87588 beats, respectively; the mean paired increase was 0.01270 beats (SE 0.00708). In the other 443 repeats, the means were 0.86118 and 0.86103, with a paired change of −0.00015 beats (SE 0.00049). Thus the tail-minus-rest contrast in paired changes was +0.01285 beats, but remains imprecise with only seven classified repeats (approximate SE 0.00710). This is directionally consistent with earlier tail-associated later timing shifts, but this sample alone does not resolve the contrast.

For fresh-dose calibration, I recorded fine gate intervals for 50 forward passages at each dose, with release at station 79 and gates 79 and 80. The mean gate-79-to-80 intervals (SE) were 0.88463 (0.00144), 0.87540 (0.00105), 0.87031 (0.00128), and 0.86059 beats (0.00096) at 6.5, 7, 7.5, and 8 sarn, respectively. Run IDs are `run_1d9968cfc81a`, `run_ed23c99ddfdb`, `run_d81e8060b08e`, and `run_98a90ff2d6ee`, in that dose order. The tail-group later interval differed from fresh 7 sarn by +0.00048 beats (SE of difference 0.00329), and from fresh 8 sarn by +0.01529 (SE 0.00326). Linear interpolation only between the 6.5- and 7-sarn means gives a descriptive equivalent dose of about 6.97 sarn; uncertainty in the tail mean is too large to treat this as a precise equivalence result.

The observed tail fraction is also lower than the 27/500 (5.4%) in the comparable study G05-P09. This discrepancy cautions against assuming a stable event rate from either sample. The current study supports a timing-response resemblance for its small tail subset, not a dose-removal mechanism. Gauge changes remain operational readings; prior work also found no resolved same-passage timing signature (G04-P14), while a longer-delay study reported a smaller tail-associated shift (G05-P08).

## Numbered claims and predictions

1. **Observed classification and persistence:** In run `run_9bae08ccc21f`, 7/450 repeats exceeded the 0.6-sarn loss threshold at beat 3, and these same seven exceeded it at beat 95. A replication should report both the tail fraction and repeat-level persistence rather than infer events from the mean alone.
2. **Dose calibration:** Fresh mean intervals decreased from 0.88463 beats at 6.5 sarn to 0.86059 at 8 sarn (`run_1d9968cfc81a`, `run_ed23c99ddfdb`, `run_d81e8060b08e`, `run_98a90ff2d6ee`). The later interval in the seven tail repeats was descriptively nearer the fresh 7-sarn response than the fresh 8-sarn response. Larger tail samples are needed to test the approximately 7-sarn timing-equivalent interpretation.
3. **Paired timing:** The tail-minus-rest contrast in second-minus-first local intervals was +0.01285 beats, but its approximate SE was 0.00710. A larger, contemporaneous replication should test this contrast; the present estimate is directionally consistent with prior results but not precise by itself.
4. **Rate stability and interpretation:** The 1.56% threshold fraction here is below the 5.4% reported in G05-P09. Further matched replications should test whether this reflects sampling variation or a varying response rate. Neither a gauge tail nor a timing match demonstrates literal sarn removal.
