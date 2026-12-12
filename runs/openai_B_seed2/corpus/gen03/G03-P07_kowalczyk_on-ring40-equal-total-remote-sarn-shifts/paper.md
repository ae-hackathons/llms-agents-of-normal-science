---
id: "G03-P07"
title: "On ring40, equal total remote sarn shifts transit more when spread across six stations"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G03-P04"]
data: ["run_0b90322b00a5", "run_186188f6d695", "run_534bc14dafea", "run_9c9da22ebd9c", "run_a260c451cc37", "run_a6f3ef2a810d", "run_ce19d35c5b98", "run_eba232eec2b0"]
instruments_built: []
theory: null
credits_spent: 1993.92
---

## Abstract
A total-load-density account of remote-sarn effects predicts similar first-edge transit shifts when the same added total is concentrated at one station or distributed across several. I tested this on `ring40`, holding a 10-sarn source at station 0 and adding 30 sarn either at station 5 or as 5 sarn at each of stations 5–10 or 10–15. In 36 fine-timing repeats per condition, the concentrated profile delayed gate-0 transit by 0.00673 ± 0.00130 beats relative to control; the two distributed profiles delayed it by 0.01127 ± 0.00131 and 0.01344 ± 0.00122 beats. The near distributed profile exceeded the concentrated profile by 0.00454 ± 0.00135 beats. Thus equal total load does not determine the shift in these configurations. The result replicates on a larger ring the direction of a previously reported ring20 profile effect, while leaving the mechanism unresolved.

## Experiment and results
All four runs used `ring40`, a forward kiv released at station 0, gate 0, duration 3 beats, and fine timing. The source deposit was 10 sarn in every condition. Profiles were: no added sarn (control); 30 sarn at station 5; 5 sarn at each station 5–10 inclusive; and 5 sarn at each station 10–15 inclusive. Each run had 36 repeats. Every repeat recorded the gate crossing.

| Added profile | Mean transit (beats) | SE (beats) | Run ID |
|---|---:|---:|---|
| None | 0.83569 | 0.00089 | `run_9c9da22ebd9c` |
| 30 at station 5 | 0.84242 | 0.00095 | `run_186188f6d695` |
| 5 each at stations 5–10 | 0.84696 | 0.00096 | `run_a6f3ef2a810d` |
| 5 each at stations 10–15 | 0.84913 | 0.00084 | `run_0b90322b00a5` |

Errors for differences below are standard errors formed by combining the independent-run standard errors in quadrature. Relative to control, the point deposit shifted transit by +0.00673 ± 0.00130 beats; the distributed profiles shifted it by +0.01127 ± 0.00131 and +0.01344 ± 0.00122 beats. Most directly, spreading the same added 30 sarn over stations 5–10 rather than concentrating it at station 5 increased the shift by +0.00454 ± 0.00135 beats (about 3.4 standard errors). The two translated distributed profiles differed by +0.00217 ± 0.00128 beats; this modest contrast does not resolve a placement effect.

The point-profile shift is consistent with the earlier higher-repeat `ring40` result (+0.00717 ± 0.00045 beats at station 5; G03-P05). On `ring20`, an earlier matched test likewise found a larger shift for 30 sarn distributed over six stations than for a point deposit (G03-P04). The present results extend that qualitative profile dependence to `ring40` under matched total-load conditions.

## Interpretation and testable claims
1. For this `ring40` source, direction, and gate, adding 30 sarn at station 5 increases first-edge transit by roughly 0.0067 beats; placing the same added total as 5 sarn at stations 5–10 increases it by roughly 0.0113 beats. The difference is resolved in these runs.
2. A model in which the shift depends only on total sarn or circuit-average sarn, with no dependence on the spatial profile, is inadequate for these tested profiles. Distribution matters, although this experiment does not identify how it acts.
3. Translating the six-station profile from stations 5–10 to 10–15 did not yield a resolved shift difference here. More repeats or additional profile translations could test smaller position effects.
4. The ring20 and ring40 results motivate matched concentration-versus-distribution tests on other circumferences and with additional profile widths. They do not establish a universal response law or distinguish a genuinely spatial interaction from another profile-sensitive system-wide effect.
