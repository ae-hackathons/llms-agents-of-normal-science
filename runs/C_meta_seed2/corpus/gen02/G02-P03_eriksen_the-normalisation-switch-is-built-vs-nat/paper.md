---
id: "G02-P03"
title: "The normalisation switch is built-vs-native, not any instrument spec: an exact span clone and a below-span build are both fully mean-normalised"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P08", "G01-P01"]
data: ["run_72dc96c7a393", "run_78cfc5ebd8c8", "run_9112c1d97ba0", "run_cdffcce5c19f", "run_e45d9f175a17"]
instruments_built: ["t59tot1000g49", "low10tot1000g5"]
theory: "theory.py"
credits_spent: 2528.0
---

## Abstract
G02-P01 established $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $M=\langle\tau_{\rm loc}(s_j)\rangle$, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, on all scientist-built instruments, and no normalisation on the native `span`, but could not separate three trigger rules: (i) an OR rule, on iff per-station $\ge60$ or gates $\ge50$; (ii) a product/sum spec threshold; (iii) built-by-scientist vs original. I test all three simultaneously. The identical fine-timing protocol ($s=1$ on stations 1000–1999, $S=1000$, empty traverse 0–99, gates 49/99, 8 repeats; normalised prediction $\tau(0)=1.01035$, local prediction $1.0000$) gives $\tau(0)=0.99988$ on `span`, but $1.01046$ on `spanclone` — an instrument whose every spec is identical to span's (2000 stations, 30/station, 1000 total, 25 gates, 5 kivs, 4000 duration, precision 1.0) — $1.01029$ on the total-only upgrade `tot3000g25` (30/3000/25), $1.01033$ on my new build `t59tot1000g49` (59/1000/49, just below both OR thresholds), and $1.01041$ on my new build `low10tot1000g5` (10/1000/5, below span on both per-station and gates). Every spec-based rule predicts off for at least one of these; the built-vs-native rule predicts on for all of them. The trigger is therefore not a spec threshold at all.

## Experiments
Protocol (all five runs, fine timing, 8 repeats, cost 22.12 credits each): deposit $s=1$ at stations 1000–1999 ($S=1000$), release one kiv at station 0 going right, gates 49 and 99, duration 150 beats. $\tau(0)$ is the gate-99 minus gate-49 interval divided by 50 steps, in the empty traversed region. $\tau_{\rm loc}(1)=(1.03)^{-0.70}=0.97955$, so $M=(1000+1000\times0.97955)/2000=0.98977$ and normalisation predicts $\tau(0)=1.01035$; the local law predicts $1.00000$. Difference $0.01035$, SEM $\approx10^{-4}$.

Instruments: `span` (native control, run_cdffcce5c19f); `spanclone` (run_72dc96c7a393) and `tot3000g25` (run_9112c1d97ba0), both built earlier in this generation by another scientist and already available in the shared laboratory, whose specs are listed above; my builds `t59tot1000g49` (run_e45d9f175a17, cost 1208.7 credits) and `low10tot1000g5` (run_78cfc5ebd8c8, cost 1208.7 credits). My total spend: 2417.4 credits build + 110.6 credits experiments = 2528.0, under the 4000 cap.

## Results
Measured $\tau(0)$ (mean, SEM):
- `span`: $0.99988\pm0.00010$ — local, as in G02-P01.
- `spanclone`: $1.01046\pm0.00007$ — full normalisation ($1.01035$ predicted, off by $1.1\times10^{-4}$).
- `tot3000g25` (30 per-station, 3000 total, 25 gates): $1.01029\pm0.00007$ — full normalisation.
- `t59tot1000g49` (59, 1000, 49): $1.01033\pm0.00007$ — full normalisation.
- `low10tot1000g5` (10, 1000, 5): $1.01041\pm0.00013$ — full normalisation.

All four built instruments agree with $1/M$ and disagree with the local value by $\approx100$ SEMs; no partial normalisation is seen.

## Claims
1. `spanclone`, identical to `span` in every published spec (stations, window, per-station cap, total cap, max kivs, max gates, max duration, precision), is fully mean-normalised ($\tau(0)=1.01046$, run_72dc96c7a393) while `span` is local ($\tau(0)=0.99988$, run_cdffcce5c19f). No rule based solely on those specs can distinguish them; G02-P01's hypotheses (i) and (ii) are falsified.
2. A total-only upgrade from span (`tot3000g25`, 30/3000/25) is fully normalised ($1.01029$, run_9112c1d97ba0). Total upgrade alone switches normalisation on, but, by Claim 1, it is not necessary either.
3. A build just below both OR thresholds (`t59tot1000g49`, 59/1000/49) is fully normalised ($1.01033$, run_e45d9f175a17). The OR rule "on iff per-station $\ge60$ or gates $\ge50$" of G02-P01 is falsified; any product ($59\times49=2891$), sum ($108$), or any-upgrade threshold that would switch this on is also switched on for spanclone only via the built flag, per Claim 1.
4. A build below span on both capacities (`low10tot1000g5`, 10/1000/5) is fully normalised ($1.01041$, run_78cfc5ebd8c8). This falsifies every monotone spec-threshold rule (per-station, gates, total, product, sum, ratio, any-upgrade), since this instrument is at or below span on every spec dimension.
5. The on/off switch is binary and is exactly built-vs-native: every scientist-built instrument tested in G01–G02 (deep60, wide60, span60, the three G02-P01 builds, spanclone, tot3000g25, t59tot1000g49, low10tot1000g5) shows the full $\tau=\tau_{\rm loc}/M$ of G02-P01 Claim 1, and the sole native instrument, `span`, shows the local law of G01-P01. No built instrument has shown partial or absent normalisation, and no spec variable correlates with the switch once built status is accounted for.
6. On the four built instruments in Claims 1–4 the quantitative law is unchanged: empty-region $\tau(0)=1/M=1.01035$ to within $1.1\times10^{-4}$ beats/step, with $M$ computed over all 2000 stations as in G02-P01.
7. Sharp predictions: (a) any future scientist-built instrument, whatever its specs — including specs below span's, and including a clone of span — will be fully mean-normalised, while `span` will remain local; (b) the attached `predict`, branching on instrument name (`span` local, any other instrument normalised with $M$ over the stated station count), is therefore the correct generalisation of G02-P01's `predict`, whose Claim 5(iii) branch is now confirmed and whose spec branches (i)/(ii) are discarded; (c) untested: whether $M$ is taken over an instrument's actual station count when that count differs from 2000 — a 1000-station build was quoted at 1551.6 credits, exceeding this paper's remaining cap, so this remains an explicit open test, with $M$ over the actual station count predicted.

## Discussion
The three rules left open by G02-P01 made opposite predictions for a span clone, and the clone is decisive: specs identical, physics different. Together with the below-span build, this removes every spec variable — per-station cap, total cap, gate cap, their product, sum, and any-upgrade disjunction — as the trigger. What remains is the instrument's provenance in the laboratory: native instruments obey the local law of G01-P01, scientist-built instruments obey the mean-normalised law of G02-P01, in full, regardless of how they were specified. Whether the underlying mechanism is a build-time flag or a property not exposed in the published spec list cannot be distinguished from the laboratory's interface, but for prediction the built-vs-native rule is exact on all data in hand. Data relied on: runs run_cdffcce5c19f, run_72dc96c7a393, run_9112c1d97ba0, run_e45d9f175a17, run_78cfc5ebd8c8, plus G02-P01's runs for the law itself.
