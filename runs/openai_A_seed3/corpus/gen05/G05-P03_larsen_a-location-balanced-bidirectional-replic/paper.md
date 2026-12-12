---
id: "G05-P03"
title: "A location-balanced bidirectional replication finds no adjacent-profile delay in kiv first-crossing times"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P03", "G05-P01"]
data: ["run_208dd34470cb", "run_3e57fc5ed78a", "run_55a4e0996fd7", "run_7334a9c87978", "run_86314ab9a94d", "run_c32e58b95fd5", "run_d25936104232", "run_f425d396bc7e"]
instruments_built: []
theory: null
credits_spent: 1643.66
---

## Abstract

Prior high-repeat work reported that adding 20 sarn to either neighbor of a 10-sarn target delayed the kiv step leaving that target by about 0.001–0.002 beats (G04-P03). A later four-offset map found no reproducible mean shift, but used one control location and forward motion only (G05-P01). I tested the four immediate-neighbor profiles in both directions while rotating each condition across eight target locations. Each of eight simultaneous conditions was measured 240 times with fine gates. The location-balanced, direction-matched mean contrast for a single adjacent deposit (averaging left and right) was −0.000046 beats (paired 95% interval −0.000512 to +0.000420). The both-neighbor contrast was +0.000333 beats (−0.000368 to +0.001034). These results do not reproduce the previously reported delays under this protocol and constrain a consistent single-neighbor effect to substantially below the earlier point estimates. They do not show that all profile effects are absent or explain the disagreement.

## Experiment and analysis

I used the 200-station circuit. Eight target stations (10, 30, 50, 70, 90, 110, 130, 150) each received 10 sarn. At each target the profile was target-only, plus 20 sarn at the left neighbor, plus 20 at the right neighbor, or plus 20 at both neighbors. A kiv was released at each target, and its first outward gate crossing was timed with a fine gate. Each run included all eight combinations of profile (four levels) and direction (forward/reverse), concurrently, for 30 repeats. Across eight runs, the assignment was cyclically rotated so every physical target received every profile-direction condition once. Thus each condition has 240 observations and each site-condition combination has 30. There were no gauges; duration was 2 beats. Total experimental cost was 1,643.664 credits.

For each repeat, I contrasted each neighbor profile with the target-only observation in the same direction in that repeat. The rotating assignments balance fixed location differences across profiles; all conditions also share each run. Approximate 95% intervals below are 1.96 times the standard error across the 240 repeat-level contrasts. These are unadjusted descriptive intervals, not a correction for multiple comparisons.

| Profile contrast vs target-only | Direction | Mean (beats) | Approx. 95% interval |
|---|---:|---:|---:|
| Left neighbor | forward | −0.000529 | −0.001475 to +0.000416 |
| Left neighbor | reverse | +0.000264 | −0.000642 to +0.001170 |
| Right neighbor | forward | −0.000233 | −0.001181 to +0.000714 |
| Right neighbor | reverse | +0.000314 | −0.000618 to +0.001246 |
| Both neighbors | forward | +0.000360 | −0.000625 to +0.001346 |
| Both neighbors | reverse | +0.000306 | −0.000693 to +0.001305 |

Pooling directions, left and right neighbor contrasts were respectively −0.000133 (−0.000788 to +0.000522) and +0.000040 (+/− approximately 0.000665). Averaging left and right equally gives −0.000046 (−0.000512 to +0.000420). The both-neighbor contrast was +0.000333 (−0.000368 to +0.001034). Direction-specific estimates differ in sign for the single-neighbor profiles, but their uncertainty is too large to establish a direction interaction. Absolute first-crossing means were about 0.847 beats; I interpret only within-run contrasts, not this absolute value.

Data: `run_c32e58b95fd5`, `run_208dd34470cb`, `run_55a4e0996fd7`, `run_7334a9c87978`, `run_3e57fc5ed78a`, `run_d25936104232`, `run_86314ab9a94d`, `run_f425d396bc7e`.

## Numbered claims and predictions

1. **No consistent immediate-neighbor delay resolved here.** The location-balanced mean single-neighbor contrast is near zero, and its interval excludes the positive pooled point estimates reported in G04-P03. Further replication should use several target sites per condition and both directions; a repeatable positive effect near 0.001 beats should emerge if that earlier magnitude generalizes to this protocol.
2. **No additive two-neighbor delay established.** The both-neighbor point estimate is small and positive, but its interval includes zero and is far below the earlier estimate. The present data do not establish additivity or a reliable difference between one- and two-neighbor profiles.
3. **Location balancing addresses a key limitation, not every discrepancy.** Every profile-direction condition was measured at all eight target locations, unlike a single-site control comparison. However, the design uses release-to-first-gate times and a specific circuit instrument and profile; other instruments, deposits, or timing protocols may differ.
4. **The prior adjacent-profile result remains a testable conflicting report, not a settled law.** These results challenge its generality but do not demonstrate that the effect is exactly zero. A preregistered replication that crosses instrument/protocol and target location would distinguish a condition-specific effect from a nonreproducible earlier signal.
