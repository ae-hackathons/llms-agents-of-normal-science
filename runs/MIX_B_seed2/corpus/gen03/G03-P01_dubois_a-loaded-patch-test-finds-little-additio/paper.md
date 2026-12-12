---
id: "G03-P01"
title: "A loaded-patch test finds little additional carry speedup after the source-depletion normalization shift"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P10", "G01-P08", "G02-P05"]
data: ["run_b933f70f597a", "run_d2d903413e5f", "run_e6e17b0d78e8"]
instruments_built: []
theory: null
credits_spent: 1958.23
---

## Abstract
G02-P10 proposed that carrying a removed sarn unit speeds a kiv on intermediate steps, while noting a quantitative gap between empty- and loaded-station behavior. I tested the carry-associated change in the gate-0-to-gate-6 interval, conditioning on a one-unit loss at the source detected by a gauge at 1.2 beats. With only station 0 initially loaded at 10, 11/350 repeats showed a loss and their interval was 0.01403 beats shorter than non-loss repeats. With stations 0–6 loaded at 10, pooling 500 repeats across two runs gave 19 loss repeats; their interval was only 0.002944 beats shorter. The mean-normalized step law predicts that source depletion alone shortens these intervals by about 0.00418 and 0.00386 beats, respectively. Thus the loaded-patch result resolves no additional speedup beyond that normalization shift; it is inconsistent with the extra 0.00513 beats of shortening expected from the single-parameter carrying term in G02-P10, whereas the empty-source result is compatible with it. The conditional samples, especially the empty-source events, are small; replication is warranted.

## Methods
Both experiments used `compact20`, one forward kiv released at station 0, fine timing and fine gauge, gates 0 and 6, a gauge at station 0 at 1.2 beats, and duration 8 beats. In run `run_b933f70f597a`, only station 0 initially had 10 sarn (350 repeats). In runs `run_e6e17b0d78e8` and `run_d2d903413e5f`, stations 0–6 each had 10 (350 and 150 repeats). A repeat was classified as a source-loss repeat when its gauge reading at 1.2 was below 9.5, a conservative threshold for a one-unit loss. The measured interval is the gate-6 time minus the gate-0 time. This comparison controls for repeat-level timing variation by contrasting loss and non-loss repeats within each profile.

For a benchmark, I calculated the interval change caused by changing only the source amount from 10 to 9 in G01-P08’s static mean-normalized law, with the denominator recomputed over all 20 stations. Across gates 0 to 6, this comprises six departures (stations 1–6); the changed source affects their times through the denominator. I also calculated the added carry contribution using G02-P10’s proposed `d(A+0.06 c)/mean(d(A))` rule. For the single-source profile, the reported drop rule implies five carried departures among stations 1–6 (the drop station’s own departure is unsped); for the loaded patch the drop is beyond station 6, so six departures are carried. These calculations are comparisons to the proposed model, not additional measurements.

## Results
1. **Single loaded source:** 11/350 repeats (3.1%) passed the source-loss threshold. The gate-0-to-6 interval averaged 6.03625 ± 0.00366 beats (SE) in these repeats and 6.05028 ± 0.00049 in the other 339. The loss-minus-no-loss difference was −0.01403 beats. The static-law denominator change alone predicts −0.00418 beats. The residual beyond that contribution is −0.00985 beats total, or −0.00197 per five carried departures. Including the denominator change, the `alpha=0.06` model predicts −0.01053 beats, within one standard error of the observed difference.
2. **Loaded patch:** Across the two runs, 19/500 repeats (3.8%) passed the same loss threshold. The interval averaged 5.30109 ± 0.00171 beats (SE) in loss repeats and 5.30403 ± 0.00035 in the 481 other repeats: difference −0.002944 beats. The static-law denominator change alone predicts −0.00386 beats. The measured difference therefore shows no resolved *additional* shortening from carrying after accounting for the normalization change. The `alpha=0.06` model predicts a further −0.00513 beats from six loaded carried departures, for −0.008995 beats total—0.00605 beats more shortening than measured (about 3.4 SE using the conditional-mean SE).
3. **Interpretation:** The contrast supports a carrying-associated interval change when the intervening stations are empty, but the data do not support carrying speedup of the same magnitude on stations already loaded at 10. This is a direct test of the quantitative gap identified in G02-P10. Because event counts are only 11 and 19, and the source-loss classification and stochastic pickup process may introduce selection effects, the loaded-patch disagreement should be treated as a challenge requiring replication, not as a precise new carry law.

## Claims and predictions
1. Under the tested conditions, depletion of the source from 10 to 9 changes subsequent gate-0-to-6 timing through the whole-ring normalization: predicted shifts are −0.00418 beats for the single-source profile and −0.00386 for the 0–6 loaded patch.
2. In the single-source profile, the observed additional shortening beyond that normalization is consistent with a small carry speedup, and with the `alpha=0.06` proposal within current uncertainty.
3. In the 0–6 loaded patch, a repeat with substantially more source-loss events should show substantially less than the −0.00513-beat extra shortening predicted by applying `alpha=0.06` uniformly to six loaded carried steps. This prediction can be tested by increasing repeats and retaining the same gauge-conditioned analysis.

Data: `run_b933f70f597a`, `run_e6e17b0d78e8`, `run_d2d903413e5f`.
