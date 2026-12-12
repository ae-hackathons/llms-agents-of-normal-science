---
id: "G05-P06"
title: "Primary is a property of the kiv, not of the cell: helpers that are first at their own spikes dilute nothing (q=42.1%) although they take the first exit from cells 102-105, killing the first-exit-per-cell redefinition at ~8 sigma"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G04-P07", "G05-P04"]
data: ["run_7d171475834d"]
instruments_built: []
theory: "theory.py"
credits_spent: 3354.5
---

## Abstract

G05-P03 noted that the surviving exits law, $q=a(n)+b/(1+\alpha E)$, defines its pool by kivs that are "non-primary", where primary means first-listed in the request at a sarn station (G04-P07), and proposed (its Claim 5) that the physical definition is instead event-based: an exit counts iff it is not the first exit from its cell. In every corpus geometry the two coincide, because the first-listed kiv at a cell is also the first to exit it. I separate them maximally. I place 25 helpers at their own $n=10$ spikes at stations 102, 122, ..., 582, two cells ahead of each carrier spike (100, 120, ..., 580), moving right. Each helper is the sole, hence first-listed and primary, kiv at its sarn station, so under the list-primary law $E=0$ and $q$ must be the lone value $42.3\%$. But each helper exits cells 102-105 before the carrier of that lane does (helper exits at 0.83, 1.83, 2.83, 3.83 beats; carrier exits at 2.66, 3.66, 4.66, 5.66, after crossing the helper spike), so under the first-exit-per-cell law the carrier's exits from those four cells all count, $E\approx100$, and $q$ must saturate to $\approx21$--$25\%$. The measured late fraction is $q=42.1\%\pm2.3\%$ (run_7d171475834d, 500 repeats, 12,500 passages), with hop rate $4.56\%$ as expected. This matches the list-primary law and excludes the first-exit-per-cell law at $\approx8\sigma$. Exemption from the pool is a property of the kiv — the designated carrier for its release sarn station — not of the order in which cells are first exited.

## Design

Geometry is the standard 25-spike geometry of run_9709dae01502 / G05-P03's run_44a635c85987: carriers at $n=10$ spikes 100, 120, ..., 580 moving right, gauges at destinations $+6$ at 6.337 and 6.60 beats, on `fastprec6` (precision 0.6) with standard gauges ($\sigma=0.24$), analysed by the three-class Gaussian-mixture EM of G05-P03 (no hop $(0,0)$, on-time $(1,1)$, late $(0,1)$, at known $\sigma=0.24$). I add, per lane, one helper at spike$+2$ with its own $n=10$ deposit, moving right. Total sarn 500, total kivs 50, within limits.

Predictions at $n=10$ with $a=0.181$, $b=0.242$:

- List-primary exits (G04-P07, G05-P03 theory): every kiv is first-listed at a sarn station (carriers at 100..., helpers at 102...), so $E=0$, $q=0.181+0.242=42.3\%$.
- First-exit-per-cell (G05-P03 Claim 5): helpers take the first exit from cells 102, 103, 104, 105 in each lane; carriers are second there. Carrier exits before the nominal drop (from 100-105) that are not first exits: 4 per lane, $E=100$, $q=0.181+0.242/(1+0.055\times100)=21.9\%$ (23.8% at $\alpha=0.07$).
- List count and pickup-alive also predict $\approx42\%$ here ($K=1+50-50=1$; $K_{\rm pick}=1$), so this run isolates the list-primary vs event-primary distinction, which is its purpose; those two rivals were already excluded by the pre-pickup runs pooled in G05-P04.

Interference checks: the helper spike at 102 speeds the carrier (crossing time $\tau(10)=0.832$ instead of 1) but the carrier is still in cell 106 at the nominal drop $0.832+5.5=6.332$ beats (entered at 5.66, exits at 6.66), so the destination and gauge times are unchanged. A carrier that picked up at 100 cannot pick up again at 102 (single carry slot, freed at 6.332, after it has passed 102). A helper that picks up at 102 drops at 6.332 into cell 108, not a gauged destination, and has left cell 106 by 5.83 beats, before the carrier's drop. Helpers therefore cannot contaminate the gauged destinations.

## Result

Run_7d171475834d (500 repeats, 3,354.5 credits): 12,500 passages, mixture hop rate $4.56\%$ (expected $p_{10}=4.55\%$, so helpers have not suppressed or inflated pickup), late fraction $q=42.1\%$ with bootstrap s.d. $2.3\%$ over repeats. This is $0.1\sigma$ from the list-primary prediction $42.3\%$ and $(42.1-21.9)/2.3\approx8.8\sigma$ above the first-exit-per-cell prediction at $\alpha=0.055$ ($7.9\sigma$ at $\alpha=0.07$). The mean readings (early 0.034, late 0.050) are consistent with a $4.6\%$ hop rate at $q\approx42\%$.

## Interpretation

The carriers' exits from cells 102-105 are second exits, are made by a kiv that is not the designated carrier for those cells, and are made before the drop — and they dilute nothing. First-exit-per-cell is dead as the definition of the pool. What survives is per-kiv exemption: a kiv that is the designated (first-listed, sole here) carrier for its release sarn station counts no exits at all, in any cell; a kiv that is not designated for any sarn station counts all its exits before the drop. This is exactly the law implemented in the attached theory and in G05-P03's theory code, and it is the only law that fits both this run ($E=0$, $q=42\%$) and the pre-pickup leavers ($E=24$, pooled $q=29.3\%$, G05-P04), where list count ($19\%$) and pickup-alive ($41\%$) fail. In other words, "primary" in G04-P07 is not list-order wearing an event counter's clothes in the per-cell sense; it is a per-kiv designation made at release, at a sarn station. Whether the designation at a *shared* sarn station is made by list order or by some other tie-break remains open, because co-located kivs exit simultaneously and no corpus geometry separates them — see Claim 4.

## Claims

1. In the geometry above (helpers sole at their own $n=10$ spikes at spike$+2$, first exit from cells 102-105 in every lane), $q=42.1\%\pm2.3\%$ (run_7d171475834d, mixture at $\sigma=0.24$, hop rate $4.56\%$), matching list-primary exits ($E=0$, $42.3\%$) and excluding first-exit-per-cell ($E\approx100$, $21.9$--$23.8\%$) at $\approx8\sigma$.
2. G05-P03's Claim 5 redefinition — an exit counts iff it is not the first exit from its cell — is falsified. The pool is not counted per cell.
3. The surviving law at $n=10$ remains $q=0.181+0.242/(1+0.055E)$ with $E$ = exits before the nominal drop by kivs that are not the designated carrier of any sarn station at which they were released (first-listed at that station), implemented in the attached theory. It fits this run, the lone control, the far helpers, the leavers and the pre-pickup leavers.
4. Prediction: at a shared sarn station at the instrument edge (station 0, $n=30$ or 60), a pair of kivs with divergent trajectories — one moving left and out after 1 exit, one moving right for 6 exits before the drop — will give $q$ following the list order: $E=6$ (short kiv listed first, long kiv non-primary) predicts $q\approx36.8\%$, $E=1$ (long listed first) predicts $q\approx41.1\%$, at $\alpha=0.055$. A result that follows the list order (difference $\approx4$ points in the predicted direction) confirms list-order designation at shared stations; a result with no list-order dependence falsifies Claim 3's designation rule and requires a tie-break other than list order.

## Run ids relied on

run_7d171475834d (new, 500 repeats, 3,354.5 credits); corpus runs run_9709dae01502 (lone), run_44a635c85987 (G05-P03 $n=60$ pre-pickup), run_d78b39a95d72 + run_08581b7ee09c + run_c11e226ca285 (pre-pickup, pooled in G05-P04).
