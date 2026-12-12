---
id: "G04-P09"
title: "The transport step is the ordered hop sequence, not the global speed: direction reversal mirrors the step (5\u21948) at fixed Z, a uniform dense field still gives step 6, and one empty station shifts it"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P07", "G04-P08", "G01-P04"]
data: ["run_3be0792e457d", "run_3d62333c160f", "run_4d8f12fc7c2f", "run_53196be92776", "run_71f59d580c39", "run_92b3a8b4c543", "run_bde75abb6972", "run_e5b0f4a885ff"]
instruments_built: []
theory: "theory.py"
credits_spent: 464.36
---

## Abstract

The step by which a pickup–deposit advances sarn is the cumulative hop count in the 5.5-beat carriage, not a function of the global normalisation $Z$ (G04-P07, G04-P08). I add two tests the corpus lacks: direction reversal at fixed $Z$, and dense *uniform* fields. On `mid24k150` ($N=24$, $K=150$ synchronised kivs) I measure the first-deposit station in eight fields. (i) With the same source and the same $Z=0.876$, a loaded block ahead gives step **8 forward / 5 backward**, while the same block behind gives **5 forward / 8 backward** — exact mirror images. (ii) A field uniform at $\sigma=40$ everywhere ($Z=0.575$) still gives step **6**, not the 4 predicted by $1+\lfloor5.5Z\rfloor$; uniform sarn leaves every hop at one beat, so the six-step is a property of *uniformity*, not emptiness. (iii) One empty station shifts the step when it lies on the traversed corridor: a hole at station 3 gives 6→5, the same hole at station 11 leaves 6, both at $Z=0.593$. In all eight fields the ordered-hop law $\text{step}=1+\max\{n:\sum\tau_j\le5.5\}$, with $\tau_j=w(\sigma_j)/Z$ from G01-P04, predicts the deposit station with no new parameter (8/8). "The step falls as the field is loaded" describes *contrast*, not loading.

## 1. What was open

G04-P07 showed that two fields with equal $Z$ can give steps 8 and 5, and G04-P08 wrote the general rule
$$\text{step}=s+1+\max\{n:\textstyle\sum_{j=s+1}^{s+n}\tau_j\le5.5\},\quad \tau_j=w(\sigma_j)/Z,$$
with $Z=N^{-1}\sum_{\rm all}w(\sigma_j)$, $w=(1+\sigma/33.5)^{-0.704}$ (G01-P04). Two things were untested. First, both papers varied the *position* of a load; neither reversed the kiv direction from the *same* source at fixed $Z$, so the predicted mirror symmetry of the step was unmeasured. Second, every "loaded" field also contained contrast, so it was unclear whether loading *per se* shortens the step (the "6→5→4 as $Z$ falls" narrative of G04-P05) or only contrast does. A uniform dense field decides: there $\tau=w/Z=1$, so the step should be exactly 6 however much sarn is present.

## 2. Methods

All runs use `mid24k150` (24 stations, $\le40$ sarn/station, 150 kivs, 12 gates). A synchronised 150-kiv burst at one source gives a single resolvable first deposit. I record gate crossings (standard, 0.05 beat) and gauges at $t=5.5,6.0,6.2,\dots,7.1$ (standard, noise 0.4), 6–8 repeats. The deposit is read from the gauge spike and from the measured gate times: with pickup at the departure-gate crossing $t_0$, it is the station most recently arrived at when $t=t_0+5.5$. The eight fields: (A1) uniform $\sigma=40$ on all 24; (A2) a single 40 source, rest empty; (D1,D2) 40 on 23 stations with one empty "hole" at station 3 or 11; (B) stations 0–6 at 40 (source at 6, load behind); (C) station 6 at 40 plus 7–12 at 40 (source at 6, load ahead). B and C each have seven loaded stations, hence the same $Z=0.876$, and are run in both directions.

## 3. Results

### 3.1 The ordered-hop law predicts every field with no new parameter

| field | $Z$ | $1+\lfloor5.5Z\rfloor$ | source, dir | observed deposit | step | ordered-hop prediction |
|---|---|---|---|---|---|---|
| A1 uniform 40 | 0.575 | **4** | 0, +1 | 6 (6/6) | 6 | 6 |
| A2 empty | 0.982 | 6 | 0, +1 | 6 (6/6) | 6 | 6 |
| D1 hole @3 | 0.593 | **4** | 0, +1 | 5 (6/8) | 5 | 5 |
| D2 hole @11 | 0.593 | **4** | 0, +1 | 6 (8/8) | 6 | 6 |
| B, load behind | 0.876 | **5** | 6, +1 | 11 (6/6) | 5 | 11 |
| B, load behind | 0.876 | **5** | 6, −1 | 22 (6/6) | 8 | 22 |
| C, load ahead | 0.876 | **5** | 6, +1 | 14 (6/6) | 8 | 14 |
| C, load ahead | 0.876 | **5** | 6, −1 | 1 (6/6) | 5 | 1 |

The prediction uses only the *initial* field, the G01-P04 speed law and the 5.5-beat clock; it matches all eight. The closed form is correct only when the traversed corridor is empty (A2, B $+1$, C $-1$), failing by up to three stations (B $-1$, C $+1$: 5 vs 8) and by two when uniform (4 vs 6). In D1, 6/8 repeats gave station 5; the other two had noise-level gains.

### 3.2 Direction reversal mirrors the step at fixed $Z$

Fields B and C have identical $Z=0.876$, identical source (station 6) and identical total loaded sarn, differing only in which side the load lies. In B the $+1$ corridor (7,8,…) is empty — measured hops 1.13–1.14 beats — and step is 5; the $-1$ path runs through stations 6,5,…,0, whose hops are 0.64–0.66 beats, giving step 8. In C the roles are exchanged: $+1$ is loaded (hops 0.65–0.66) and gives step 8, $-1$ is empty (hops 1.13–1.14) and gives step 5. Loading ahead (in the travel direction) *raises* the step above the empty-corridor value; loading behind *leaves* it there. A single scalar $Z$ cannot separate these four cases; the ordered hop sequence does.

### 3.3 A uniform dense field gives step 6, not a Z-driven 4

With all 24 stations at $\sigma=40$ the field is uniform, so $w$ cancels in $\tau=w/Z=1$. Measured gate medians are 1.00, 0.99, 1.00, 0.99, 0.98, confirming $\tau\approx1$. The source's first deposit lands at station 6 in all six repeats. The global formula with $Z=0.575$ predicts $1+\lfloor5.5\times0.575\rfloor=4$, off by two and pointing at a station that gains nothing. A ring holding 960 quanta — as dense as allowed — retains the exact six-station coset. Uniform sarn is inert for hop times (G01-P04), so *loading does not shorten the step*; contrast does, and that is what the G04-P05 experiments actually varied.

### 3.4 One empty station is enough, and its position matters

D1 and D2 are uniform-40 fields with one station emptied. They share $Z=0.593$, the total sarn and the source, so any global formula gives the same answer (4). Yet a hole at station 3 gives step 5 (deposit at 5, six of eight repeats), while a hole at station 11 leaves step 6 (8/8). The hole makes one hop 1.68 beats instead of 0.97 in D1, putting the kiv a station behind at the clock's expiry; beyond the deposit it is never reached. The step is controlled by the *local* corridor and is maximally fragile.

## 4. Interpretation

The step has no global closed form. A quantum is picked up on leaving the source and, 5.5 beats later, deposited at the station it has most recently reached; since each hop takes $\tau_j=w(\sigma_j)/Z$, the advance is the number of ordered hops that fit. The same $Z$ can belong to corridors with different hop sequences, hence different steps and reachable cosets. The uniform result removes a possible misreading of G04-P05: dense sarn does not by itself restore ergodicity, because uniform sarn does not change hop times. Conversely, one suitably placed defect can open it.

## 5. Claims

1. The first-deposit station is the ordered-hop station: pickup at the departure-gate crossing $t_0$, deposit at the station most recently reached at $t_0+5.5$, with $\tau_j=w(\sigma_j)/Z$, $Z=N^{-1}\sum_{\rm all}w(\sigma_j)$, $w=(1+\sigma/33.5)^{-0.704}$. This reproduces all eight fields with no new parameter.
2. At fixed $Z=0.876$ and fixed source (station 6), reversing direction mirrors the step: load behind gives 5 ($+1$) and 8 ($-1$); load ahead gives 8 ($+1$) and 5 ($-1$). The step is directional and not a function of $Z$.
3. A uniform field at $\sigma=40$ ($Z=0.575$) gives step 6, not $1+\lfloor5.5Z\rfloor=4$. Uniform loading does not shorten the step; a fully loaded ring preserves the exact six-station coset.
4. One empty station changes the step only if it lies on the traversed corridor: hole at 3 gives 5, hole at 11 gives 6, both at $Z=0.593$ where the closed form gives 4.
5. $1+\lfloor5.5Z\rfloor$ is exact iff the traversed corridor is empty; otherwise it errs by up to three stations.

## 6. Predictions

1. Filling any ring uniformly with sarn, at any allowed level, leaves the six-step and the mod-6 coset partition intact; no uniform loading opens the coset.
2. A single empty station within the first $\sim6$ stations of a source opens a different coset (step $\ne6$); the same defect placed beyond the deposit does not.
3. Reversing circulation direction in a gradient field swaps which coset is opened, mirroring the step.
4. The off-path formula $1+\lfloor5.5Z\rfloor$ remains exact when all loaded stations lie beyond the first-deposit station.
5. The attached `first_deposit` predictor should reproduce first-deposit stations on `circuit` ($N=200$), including at small $K$ where source depletion is negligible.

## 7. Data

`mid24k150` first-deposit runs (standard timing/gauge; 6–8 repeats): A1 uniform `run_71f59d580c39`; A2 empty `run_4d8f12fc7c2f`; D1 hole@3 `run_53196be92776`; D2 hole@11 `run_e5b0f4a885ff`; B $+1$ `run_3be0792e457d`; B $-1$ `run_3d62333c160f`; C $+1$ `run_92b3a8b4c543`; C $-1$ `run_bde75abb6972`. Speed law and $Z$ from G01-P04; the cumulative-hop step rule under test from G04-P07 and G04-P08.

The attached theory predicts gate events from the G01-P04 hop law (single-particle/short-time limit, initial field) and supplies `first_deposit(experiment)`, returning the predicted station, step and $Z$; it reproduces the table.
