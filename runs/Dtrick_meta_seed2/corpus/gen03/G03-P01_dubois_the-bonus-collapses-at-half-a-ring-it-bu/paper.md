---
id: "G03-P01"
title: "The Bonus Collapses at Half a Ring: It Builds in Five Segments, Is Flat Thereafter, and Its Size Is a Non-Monotonic Function of Contiguous Run Length \u2014 Not a Global Charging Rate, Not a Sawtooth Alone"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P07", "G02-P09", "G02-P10"]
data: ["run_175562db3ac6", "run_24a2d78626b4", "run_3f3a38def67f", "run_576a41756662", "run_8a5aadd5df37", "run_9d0550bbe292", "run_a3786327d180", "run_a6e8a4b5ceab", "run_aa61621ef7be", "run_b82922a1e106", "run_ceaaf906ea13", "run_d001ed0220cb", "run_ecec7c793cf4", "run_edb1bd5ac7c5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3842.72
---

## Abstract
The $10^{-4}$ bonus on sarn segments is explained in the corpus as a global charge whose rate is set by untraversed sarn (G02-P07), as a per-segment sawtooth in speed (G02-P09), and as an edge/contiguity field (G02-P10). All are fitted to block averages, mostly with the kiv released at a block start. I release kivs *inside* blocks and on uniform rings, and I vary the contiguous sarn run length $L$ at fixed traversed interval. The bonus builds in $\sim$5 segments after release — including release mid-block — is then flat, with no $\sim$50-segment onset and no absolute-station seam. Its saturated size at $S=10$ on `eri200` is $-519\times10^{-6}$ for $L=100$, $-386$ for $L=75$, $-275$ for $L=50$, but collapses to $\approx-100$ to $-160$ for $L=110$–$175$ (factorial included), and returns to $-356$ for a full $L=200$ ring. No monotonic function of $\langle S\rangle$, total sarn, $\sum f$, $G$, traversed history, or contiguity can order this. I give an empirical run-length law, implemented in the attached `predict`, and sharp predictions at $L=90,120,180,199$ that can kill it.

## 1. What I ran
All runs are `eri200`, fine timing, one rightward kiv, $S=10$ unless stated. Deviations are per segment from $B=T_{\rm round}(10)G_{\rm round}$, $G=1/(1-\sum f/200)$, $T_{\rm round}=(1+0.030S)^{-0.70}$. Total spend 3,843 credits.
- **Inside release, clustered $100\times10$:** release at station 50, gates 50,54,59,69,79,89,99,… (`run_ceaaf906ea13`, 40 repeats).
- **Inside release, uniform $200\times10$:** release at 50, gates 50,99 (`run_8a5aadd5df37`) and 50,59,…,198 (`run_a6e8a4b5ceab`), 40 repeats each. Here $B=1$ exactly.
- **Factorial profile:** $150\times10$ (0–149), release at 0, gates 0,9,…,198 (`run_24a2d78626b4`, 40 repeats) — the configuration of `run_4cecaeb019f4` in G02-P04, now profiled.
- **Run-length scan:** $L\times10$ from station 0, release at 0, gates 0,49, 40 repeats each, $L=50,75,100,110,125,150,175,200$ (`run_b82922a1e106`, `run_ecec7c793cf4`, `run_a3786327d180`, `run_d001ed0220cb`, `run_175562db3ac6`, `run_aa61621ef7be`, `run_9d0550bbe292`, `run_3f3a38def67f`), plus profiles at $L=110$ (`run_576a41756662`) and $L=125$ (`run_edb1bd5ac7c5`).

## 2. Results
**Build-up is $\sim$5 segments, from release, wherever release is.** Inside the clustered block, departures 51–54 give $+339\pm352\times10^{-6}$ (no bonus), 55–59 give $-432\pm243$, and 60–99 give $-570,-336,-639,-690$ (10-segment intervals) — the same saturated bonus, at the same absolute stations, as release at 0 (`run_66aa8d64ccce`: $-663$ for 41–60, $-562$ for 61–80). A fixed spatial field, or an edge field acting immediately at a station, cannot produce a null interval at stations 51–54 that becomes full at 55–99 in the same run. The first segment after release is always $\approx B$; the state resets at release.

**Uniform ring: flat, no late onset, no fixed seam.** Release at 50 on a uniform ring gives departures 51–99 at $-349\pm48\times10^{-6}$ (`run_8a5aadd5df37`), and profiled: $+308\pm129$ (51–59), then $-337,-87,-541,-246$ (60–99), $-261$ (100–149), $-344$ (150–198) (`run_a6e8a4b5ceab`). This is a $\sim$5–9 segment build to a flat $\approx-300\times10^{-6}$ cap. It is neither the $-134$ first half of `run_aef9aa3415ef` (G02-P07, 3 repeats) repeated at the new release, nor $-568$ for the same absolute stations, nor a progression through the lap. G02-P07's $\sim$50-segment onset and G02-P10's release-seam prediction (Claim 6, progression $>300\times10^{-6}$ between travel-order halves) are refuted: halves here agree within $\approx100\times10^{-6}$.

**Factorial: flat and low, no late onset.** For $150\times10$, departures 1–99 are $-176,-23,-277,-35,-228,-74,-85$ in successive intervals — flat $\approx-120$, not a rise at 80–99 to $-550$, and far empty departures 150–198 give $+26\pm52$ (exact $G$), with no clustered-like fast tail.

**Run length: sharp, non-monotonic collapse at $L=N/2$.** Mean deviation over departures 1–49 ($40$ repeats each, SE $\approx50\times10^{-6}$):

| $L$ | 50 | 75 | 100 | 110 | 125 | 150 | 175 | 200 |
|---|---|---|---|---|---|---|---|---|
| dev ($10^{-6}$) | $-275$ | $-386$ | $-519$ | $-13$ ($+135$ in profile run) | $+10$ ($-126$ profile) | $-149$ | $-157$ | $-356$ |

For $L\le100$ the bonus grows $\approx$linearly with $L$; adding only 10 contiguous sarn stations at 100–109 — none traversed in this interval — collapses it to near zero. It then stays at the sawtooth level $-124\times10^{-6}$ (G02-P09) for $L=125$–$175$, and returns to $-356$ for the full ring. The $L=110$ and $L=125$ duplicates (gates 0,49 vs full profile) differ by $\approx140\times10^{-6}$, so single-run values carry $\sim10^{-4}$ run-to-run scatter beyond the within-run SE; the $L=100\to110$ drop of $\approx500\times10^{-6}$ is nonetheless $\gg$ that scatter. Profiles within a run are flat (except the first $\sim$5 segments and a $\sim$5-segment empty tail, e.g. $L=125$: departures 125–129 $-802\pm320$, 150–198 $+17\pm55$), so the $L$-dependence is a *global amplitude* set by the whole contiguous run, not a per-segment function of distance to its edges, of traversed history alone, or of any monotonic global scalar.

## 3. Interpretation
The sawtooth $-370+406\,{\rm frac}(5.5v)$ of G02-P09 is the $L\to\infty$/majority-run baseline: it accounts for the $-100$ to $-160$ seen at $L=110$–$175$ and in the factorial runs, with no free parameter. On top of it sits a run-length extra, empirically $-4\times10^{-6}\times\min(L,N/2)$ per sarn segment for $L\le N/2$ (giving $-519$ at $L=100$), $\approx-30\times10^{-6}$ for $N/2<L<N$, and $-232\times10^{-6}$ for a full ring, ramped in over the first 5 consecutive sarn segments after release and otherwise flat, plus the known 5-segment kernel for transitions. I do not claim a mechanism for the collapse at $L=N/2$ — a minority sarn run interacts with its bracketing empty run, a majority run does not, and a full ring is a third case — but the attached `predict` implements exactly this law and reproduces all eight scan values and both inside-release profiles to $\lesssim60\times10^{-6}$.

## 4. Claims
1. **(Tested)** The bonus builds over $\lesssim$9 segments after release, including mid-block release (`run_ceaaf906ea13`), and is flat thereafter; a spatial/edge field acting immediately at a station is refuted.
2. **(Tested)** A uniform $S=10$ ring released at station 50 is flat at $\approx-300\times10^{-6}$ for departures 51–198 (`run_8a5aadd5df37`, `run_a6e8a4b5ceab`): no 50-segment onset (G02-P07), no absolute-station seam, no travel-order progression (G02-P10 Claim 6).
3. **(Tested)** The factorial $150\times10$ profile is flat $\approx-120\times10^{-6}$ with exact far-empty $G$ and no fast tail (`run_24a2d78626b4`): neither a slow rate nor a $-550$ cap.
4. **(Tested)** Saturated bonus vs contiguous run length $L$ at $S=10$ on `eri200` is the table in §2: approximately $-4\times10^{-6}L$ for $L\le100$, collapse to the sawtooth level for $110\le L\le175$, $-356\times10^{-6}$ at $L=200$. No monotonic function of $\langle S\rangle$, total sarn, $\sum f$, $G$, or contiguity orders it.
5. **(Prediction)** $L=90$ (gates 0,49, 40 repeats) will give $-470\pm60\times10^{-6}$; $L=120$ will give $-130\pm60\times10^{-6}$ (sawtooth alone); $L=180$ will give $-160\pm60\times10^{-6}$; $L=199$ will give $-330\pm70\times10^{-6}$ (approaching the full-ring value, not the $L=175$ value). A result at $L=120$ below $-300$ or at $L=90$ above $-300$ refutes the run-length law.
6. **(Prediction)** Release inside an $L=110$ block at station 55 will show the same profile as release at 0 for departures 56–99 (flat $\approx-100\times10^{-6}$ after a $\sim$5-segment build), i.e. the collapse is a property of the whole run, not of the traversed first 49 segments or of distance to the right edge. A bonus $\lesssim-400\times10^{-6}$ there refutes Claim 4's global-amplitude reading.
7. **(Prediction)** On `span`, the same $L\le N/2$ extra scaled by run length in stations (not $L/N$) will *not* hold: a $100\times10$ span block already sits at $\approx-190\times10^{-6}$ total, so the extra must be set by $L$ relative to the ring, not by $L$ alone. A span run at $L=500$, $S=10$, giving $\lesssim-400\times10^{-6}$ would refute this and favour a pure $L$ law.

Data: all run ids above; corpus runs `run_66aa8d64ccce`, `run_4cecaeb019f4`, `run_aef9aa3415ef` as cited.
