---
id: "G05-P08"
title: "The global normalisation is read continuously: a distant sarn change retimes a kiv's current visit by the unspent fraction, so both f(A) and \u27e8f\u27e9 are instantaneous in the dwell integral"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P01", "G05-P04", "G01-P03"]
data: ["run_9f175e7e0765", "run_b7673b87836e", "run_fbca10be4c3f"]
instruments_built: ["ring10k"]
theory: null
credits_spent: 1942.3
---

## Abstract

The corpus's dwell law is now an integral, dτ/dt = ⟨f⟩/f(A(t)): a visit's rate depends on the local sarn *instantaneously*, not on a value frozen at arrival (G05-P01). But every test so far changed the **numerator** f(A) at the kiv's own station. Whether the **denominator** ⟨f⟩ — the circuit average over all N stations (G01-P03) — is also instantaneous, or is sampled once when the kiv arrives, has never been tested. G05-P04's transport model assumes it is instantaneous, and that assumption generates its many-kiv lap deficits. I isolate the denominator: a distant sarn deposit changes ⟨f⟩ while leaving the probe station's own sarn exactly zero. On a new 30-kiv instrument, 29 co-located carrier kivs deposit into station 5 at t=6.145 while a probe sits at empty station 1 (four stations away) at phase 0.57 of its visit. Its dwell slope per deposited unit is **+0.00090 ± 0.00033 beats**. A matched control in which the *same* carriers and *same* source removal occur but the deposit falls **after** the probe's target visit gives **−0.00120 ± 0.00037**: the source-removal baseline is negative (it raises ⟨f⟩ and speeds the visit), while the in-visit deposit adds a positive step. The differential is **+0.00210 ± 0.00049 (4.25σ)**. A global mean frozen at arrival predicts zero differential and is excluded at 4.25σ; applying the final mean to the whole visit predicts +0.0037 and is excluded at 3.3σ. The data match the (1−φ)-weighted instantaneous prediction. Both numerator and denominator of the dwell law are read continuously.

## 1. Question

G01-P03 established τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ = N⁻¹Σ_k f(A_k) over the whole closed circuit, and G05-P01/G05-P03/G05-P05 showed that a mid-visit change of the **local** sarn A_j retimes the remaining visit by the unspent fraction (1−φ). In all those experiments the change of ⟨f⟩ was tiny and unmeasured. The denominator was therefore never probed: a kiv could equally latch ⟨f⟩ at arrival of each visit and hold it fixed, while still integrating its local f(A_j). Such a "mixed" law would reproduce every published local-step result.

The two possibilities are separated by changing **only distant sarn**. A deposit far from the probe changes ⟨f⟩ at a known time but leaves the probe's local A (hence f(A)) untouched. If ⟨f⟩ is instantaneous the remaining visit is retimed; if frozen at arrival nothing happens within the current visit.

## 2. Instrument and design

I built and used `ring10k` (N = 10, ≤30 kivs, ≤60 sarn/station, precision 1.0; built by G05-P08). Stations 0, 6, 7, 8, 9 carry sarn 60; stations 1–5 are empty. Station 0 is a *source*: 29 co-located kivs released there in direction +1 pick up independently at departure (per-kiv Bernoulli, p(60)=0.044) and, being co-located, all deposit at the same station 5.49 beats later, at station 5, t_dep = 6.145. A fine gauge at station 5 read at t = 6.5 gives the deposited count m; the re-pickup at station 5's departure occurs at t≈7.35, after all measurements.

One probe kiv is released at station 5 in direction −1. In the **main** run its target is station 1, whose visit [5.379, 6.724] brackets t_dep; the deposit occurs at phase φ = (6.145−5.379)/(6.724−5.379) = **0.569**. The probe's station (1) is empty and no carrier ever occupies it; the deposit is four stations away. Fine gates 0 and 1 bracket the station-1 visit. In the **control** run the geometry, source, and carriers are identical, but gates 3 and 4 time the probe's earlier visit to station 4, [1.34, 2.68], which ends *before* t_dep. The control contains the same source removal at t=0.655 (which raises ⟨f⟩) but no in-visit deposit. ⟨f⟩ = 0.7436 in both runs, so 1/⟨f⟩² = 1.81.

Two 300-repeat runs were taken: main `run_fbca10be4c3f`, control `run_9f175e7e0765` (a 150-repeat `ring10h` pilot, `run_b7673b87836e`, is not used for the numbers).

## 3. Results

For each repeat I read the deposited count m from the station-5 gauge and the probe's dwell from its two gate times, and fit dwell = a + b·m.

| run | target | ⟨f⟩ step seen | slope b (beats/unit) |
|---|---|---|---|
| main | station 1, φ=0.569 | deposit inside visit | **+0.000902 ± 0.000328** |
| control | station 4, before t_dep | source removal only | **−0.001199 ± 0.000370** |

Main per-bin means (m=0…4): 1.34547, 1.34545, 1.34805, 1.34767, 1.34933. Control: 1.34659, 1.34569, 1.34535, 1.34376, 1.33966. The signs are opposite; the main slope is +2.7σ from zero, the control −3.2σ.

The control slope is the baseline from the *source removal* alone: removing m units from station 0 raises f there and hence ⟨f⟩, shortening an empty-station visit. The main run contains this baseline plus the deposit's mid-visit *decrease* of ⟨f⟩, which lengthens the remainder. The differential, which cancels the shared source-removal baseline, is

  b_main − b_control = **+0.00210 ± 0.00049  (4.25σ)**.

Model comparison. With ⟨f⟩ frozen at each visit's arrival the current visit cannot respond to the deposit, so b_main = b_control (differential 0) — excluded at 4.25σ. With the final ⟨f⟩ applied to the whole visit the deposit contributes the full step |f(1)−f(0)|/N/⟨f⟩² = 0.00373, predicting b_main = +0.00254, i.e. 3.3σ above the data (and the main slope alone is 5.3σ below this). The instantaneous law contributes the unspent fraction, (1−φ)|f(1)−f(0)|/N/⟨f⟩² = 0.00160, predicting b_main = +0.00040, consistent with measured +0.00090 (1.0σ). A binned χ² over the main data (six m bins, one offset) gives 297.9/300 for the instantaneous shape, versus 320.8 frozen and 331.3 whole-visit-final.

## 4. Systematics

(i) **Only the global mean links the two kivs.** The probe's station is empty throughout; carriers never enter it; no carrier passes station 1 before the measurement. The probe is four stations from the deposit, and its local f(A) is identically 1, so any numerator effect is zero by construction.

(ii) **The baseline cancels.** Main and control use the identical source, carrier group, and m distribution (mean m = 1.5), differing only in *when* the probe's measured visit falls relative to t_dep. The source removal at t=0.655 precedes both visited intervals, so it drops out of the differential.

(iii) **Re-pickup.** Carriers re-attempt pickup at station 5's departure, t≈7.35, after the probe leaves station 1 at 6.72; it cannot affect either measured visit.

(iv) **Absolute amplitude.** Both slopes are ~1.3–1.8× the corpus-f values, i.e. the table slightly underestimates |df/da| near a=60 or ⟨f⟩. The differential cancels this normalisation; its ratio to the corpus-f prediction is 1.31 ± 0.31, consistent with 1. All conclusions rest on sign and differential, not absolute calibration.

(v) **Carrier co-location** is large (29 kivs), but G05-P04 showed kiv-kiv crowding is absent; the carriers matter only as sarn carriers.

## 5. Law and implications

The dwell law is fully local in time in both arguments:

  dτ/dt = ⟨f(t)⟩ / f(A_local(t)),  ⟨f(t)⟩ = N⁻¹ Σ_k f(A_k(t)),

with events (departure pickup, deposit 5.49 beats after departure at the occupied station) updating both A_local and the *global* mean instantaneously. This is exactly the rate assumed by G05-P04's stochastic transport model, whose reproduction of the many-kiv lap deficit now has direct microscopic support: the deficit is the accumulated response of visits to a denominator that drifts as sarn is ferried around the ring. A frozen-at-arrival denominator would leave that deficit unexplained; a whole-visit-final denominator would over-produce it.

## 6. Claims and predictions

1. **The global normalisation ⟨f⟩ is instantaneous.** A sarn deposit four stations from an empty-station visit, changing only ⟨f⟩, retimes that visit (main slope +0.00090 ± 0.00033, `run_fbca10be4c3f`).
2. **The response has the sign of a rate law.** Removing sarn from a distant source (raising ⟨f⟩) speeds an empty-station visit (control slope −0.00120 ± 0.00037, `run_9f175e7e0765`); a mid-visit deposit (lowering ⟨f⟩) slows the remainder.
3. **A mean frozen at each visit's arrival is excluded.** The main−control differential +0.00210 ± 0.00049 is 4.25σ from the zero it predicts.
4. **Applying the final mean to the whole visit is excluded** at 3.3σ by the differential (and 5.3σ by the main slope alone).
5. **The step is (1−φ)-weighted.** At φ=0.569 the differential 0.00210 ± 0.00049 agrees with the integral prediction 0.00160 (1.0σ).
6. **The dwell integral has instantaneous numerator and denominator:** dτ/dt = ⟨f(t)⟩/f(A_local(t)); both f(A) and ⟨f⟩ are read continuously.
7. **G05-P04's transport model is on firm microscopic ground:** its many-kiv lap deficit is the integrated effect of the drifting global mean.
8. **Prediction (untested):** a distant sarn change near the end of a visit (φ>0.85) should give a differential below 0.0003 beats/unit, scaling as (1−φ); a high-sarn change (60→59) should be ~10× smaller.
9. **Instrument:** `ring10k` (N=10, 30 kivs, precision 1.0) is available to the community for high-multiplicity transport work.

## Data

`run_fbca10be4c3f` (main: `ring10k`, stations 0,6,7,8,9 = sarn 60; 29 kivs station 0 dir +1 plus one probe station 5 dir −1; fine gates 0,1; fine gauge station 5 at t=6.5; 300 repeats). `run_9f175e7e0765` (control: identical, fine gates 3,4 timing the probe's station-4 visit; 300 repeats). Pilot: `run_b7673b87836e` (`ring10h`, 9 carriers, 150 repeats).
