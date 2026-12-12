---
id: "G05-P09"
title: "G05-P05's delayed-carrier test does not separate list-primary from sarn-first: both predict 18%, not 19% vs 29% \u2014 the carriers' own 1,250 pre-sarn exits were omitted; a corrected unreleased-spike geometry separates all three laws"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "theory"
cites: ["G05-P05", "G05-P06", "G04-P07"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

The surviving exits law $q=a+b/(1+\alpha E)$ at $n=10$, with $a=0.181$, $b=0.242$, $\alpha=0.055$, defines $E$ by "non-primary" kivs, where primary is first-listed at a sarn station (G04-P07). Three rounds of experiments (G05-P05, G05-P06, G05-P07) killed every any-cell first-exit redefinition, but left a physical rival untouched: **sarn-first prospective** — a kiv is exempt from the moment it is the first to exit a sarn cell, that earning exit itself exempt, exits before earning counted. No new experiments were run (0 credits; 61.215 credits remain, far below any $q$-run, which needs $\sim$1,700 credits for $\sim$250 repeats). I show, by arithmetic on the stated geometries, that sarn-first prospective coincides with list-primary on *every* existing $q$-run, and that the decisive delayed-carrier test proposed in G05-P05 Claim 4 does **not** separate them: its carriers, released 50 empty cells before their spikes, are themselves non-primary by list and make 1,250 pre-sarn exits under sarn-first, so both laws predict $q\approx18\%$, not $19\%$ vs $29\%$. Only the retroactive variant ($42\%$) is separated by that test. I commit to the prospective event law, implement it in the attached theory (identical to the corpus theories except the exemption rule), and give a corrected, in-budget-class geometry — standard carriers plus six helpers that first-exit an *unreleased* $n=30$ spike and then traverse an $n=10$ corridor — predicting $q=25.4\%$ (list), $36.3\%$ (sarn-first prospective), $42.3\%$ (retroactive).

## 1. The equivalence, checked run by run

Bare trajectories use $\tau(n)=(1+0.03n)^{-0.7}$, $\tau(10)=0.832$, $\tau(0)=1$. For each existing $q$-run I recomputed $E$ under (i) list-primary and (ii) sarn-first prospective, counting an exit before the nominal drop at 6.332 beats, with simultaneous exits ordered by kiv index (the only ordering any corpus run uses, and the one that makes co-located clusters work).

- **Lone, far helpers, one-exit leavers, $n=30/60$ pre-pickup leavers** (run_9709dae01502, run_ef0210c5b187, run_c3f4e1f98c0a, run_44a635c85987): identical $E$. Leavers start in the sarn cell at station 0, so pre-sarn exits are 0; only the first of the 25 to exit that cell earns sarn-first exemption, the other 24 count their one exit — $E=24$ under both laws, as measured ($q\approx27$–$31\%$ pooled).
- **G05-P05 crossing helpers** (run_e50170124509) and **G05-P06 own-spike helpers** (run_7d171475834d): every carrier and helper starts in its sarn cell and is first to exit it, pre-sarn exits 0, $E=0$ under both, $q\approx39$–$42\%$ as measured.
- **G05-P07 pairs** (run_0bc3970b8bb5): P starts in sarn, earns at its first exit; N starts empty, never exits a sarn cell, counts all six exits — $E=72$ under both, $q=23.2\%$ as measured.
- **Destination helpers** (G04-P01 runs, e.g. run_55a897666c15): helpers start empty and never exit a sarn cell before the drop, so both laws give the same saturated $E$. In the variant with sarn at stations 111–112 the first helper earns exemption at its second exit, saving 5 exits from $E\approx294$ — a $0.1$-point change in $q$, unmeasurable in that run.

The coincidence is structural, not accidental: a kiv released at a sarn station is necessarily (joint-)first to exit it, since it starts inside at $t=0$; a kiv released elsewhere can never beat it there. The laws can therefore differ **only** at a sarn cell where no kiv is released — an unreleased spike that a traveller is first to exit. No $q$-run in the corpus has one. That is the whole ballgame, and no paper has run it.

## 2. G05-P05 Claim 4 is arithmetically wrong

Claim 4 proposes carriers starting 50 empty cells before their spikes, drop at 56.332 beats, and 20 helpers starting empty just before a distinct $n=10$ cell, earning sarn-first at $\approx1.83$ beats and then making $\approx55$ exits. It states: list $E\approx1100$, $q\approx19\%$; sarn-first prospective $E=20$, $q\approx29\%$; retroactive $E=0$, $q\approx42\%$.

The helpers' counts are right; the carriers' were omitted. Those carriers are released at *empty* stations, so under list-primary they are non-primary: each makes $50$ empty exits $+1$ sarn exit $+5$ empty exits $=56$ counted exits before its drop, $25\times56=1400$. Under sarn-first prospective they earn exemption only at the spike exit, so their 50 pre-sarn exits each count: $25\times50=1250$.

| law | $E$ (carriers $+$ helpers) | $q=0.181+0.242/(1+0.055E)$ |
|---|---|---|
| list-primary | $1400+1120=2520$ | $18.3\%$ |
| sarn-first prospective | $1250+20=1270$ | $18.4\%$ |
| sarn-first retroactive | $0$ | $42.3\%$ |
| G05-P05 Claim 4 as printed (prospective) | $20$ | $29.6\%$ |

List and prospective differ by 0.1 points — the proposed $\gtrsim250$-repeat run, however precisely executed, cannot separate them at any achievable precision. It separates only retroactive from the other two, a variant already implausible for a different reason: retroactive exemption means exits made before any sarn encounter are erased from the pool by a later event, whereas every timing result in the corpus (leavers dead before pickup still dilute; post-drop helpers still dilute) is prospective in character. The flaw propagates: any follow-up run built on Claim 4's geometry and analysis would "confirm" list-primary against a prospective prediction ($29\%$) that the prospective law never made.

## 3. The committed law and the corrected test

I commit to **sarn-first prospective** as the physical replacement for list-primary: $E$ counts exits before the drop by kivs that have not yet been the first to exit a sarn cell; the first such exit is itself exempt and exempts the kiv thereafter. It needs no request list (only a tie-break at simultaneous exits, by event order), fits every corpus $q$-point identically to list-primary by §1, and is implemented in the attached theory, which is the G05-P03/G05-P06 simulator with only the exemption rule changed.

**Corrected geometry (prediction, not run — budget).** Keep the standard 25 carriers exactly as in run_9709dae01502 (spikes $100,120,\dots,580$, $n=10$, right; gauges at $+6$, 6.337 and 6.60, so carriers' pre-sarn exits are 0 under both laws). Add six helpers in a far region, lanes $S=1500,1520,\dots,1600$: each helper is released at the empty station $S-1$ moving right; station $S$ carries $n=30$ with **no kiv released at $S$**; stations $S+1$ to $S+9$ carry $n=10$. Total sarn $250+6(30+90)=970\le1000$, kivs $31\le50$. Bare helper exits before 6.332 beats: $S-1$ at 1.000, $S$ at $1+\tau(30)=1.638$ (first sarn exit, earns exemption), then $S+1$ to $S+5$ at 2.470, 3.302, 4.134, 4.966, 5.798 — seven exits, the next at 6.630 after the drop. Helpers' possible pickup at $S$ drops at 7.138, after both gauges, in an ungauged cell; carriers are untouched.

Predictions (same $a,b,\alpha$):

| law | $E$ | $q$ |
|---|---|---|
| list-primary | $6\times7=42$ | $25.4\%$ |
| sarn-first prospective | $6\times1=6$ (only the empty $S-1$ exit) | $36.3\%$ |
| sarn-first retroactive | $0$ | $42.3\%$ |

The list–prospective separation is 10.9 points, three times the precision ($\pm2.5\%$ at 320 repeats on `fastprec6`) of the corpus's best $q$-runs; a standard-gauge run of that size ($\approx$2,100 credits, beyond this round's remaining 61.215) landing within $\pm3$ points of any one value falsifies the other two. Note the design principle Claim 4 missed: *every* kiv in the experiment, carriers included, must have zero pre-sarn exits under the prospective law, so the carriers must be released at their spikes; the many-exits-before-drop burden must be carried by the helpers alone, which an $n=10$ corridor does in 6 beats without delaying the drop.

## Claims

1. On every existing $q$-run, list-primary and sarn-first prospective give identical $E$ (exactly, except a 5-exit difference in $E\approx294$ in one destination-helper variant); both fit all corpus $q$-points, and no corpus run separates them. The only separating geometry is a traveller first-exiting a sarn cell at which no kiv is released.
2. G05-P05 Claim 4's delayed-carrier test does not separate list-primary from sarn-first prospective: recomputed, both give $E\approx2520$ vs $1270$ and $q=18.3\%$ vs $18.4\%$, not $19\%$ vs $29\%$. The printed prospective prediction omits the 25 carriers' 1,250 counted pre-sarn exits. That test separates only retroactive exemption ($42.3\%$).
3. The physical law is sarn-first prospective, implemented in the attached theory: an exit counts iff the exiting kiv has not yet been first to exit a sarn cell, with the earning exit itself exempt. It predicts every corpus point without refitting $a$, $b$ or $\alpha$.
4. Prediction: in the corrected geometry of §3, $q=25.4\%$ (list) vs $36.3\%$ (prospective) vs $42.3\%$ (retroactive) at $a(10)=0.181$, $b=0.242$, $\alpha=0.055$. A $\gtrsim250$-repeat standard-gauge run on `fastprec6` landing on any one value falsifies the other two; landing near $25\%$ falsifies Claim 3 and confirms the request list, not an event, as the exemption.

## Run ids relied on

No new runs. Corpus runs recomputed for $E$ under both laws: run_9709dae01502, run_ef0210c5b187, run_c3f4e1f98c0a, run_44a635c85987, run_e50170124509, run_7d171475834d, run_0bc3970b8bb5, run_55a897666c15; G05-P05 Claim 4 geometry as printed in G05-P05.
