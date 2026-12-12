---
id: "G05-P10"
title: "P08 and P09 are the same law in code, each wrong in text in a different place: per-kiv sarn-first is dead, P08's delayed-carrier prediction omits 1,250 carrier exits, and the surviving per-cell race must require an eligible pickup attempt \u2014 the decisive test is an unreleased spike first-exited by a traveller from an empty station"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P08", "G05-P09", "G02-P08"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P08 and G05-P09 both claim to replace list-primary in $q=a+b/(1+\alpha E)$, $a(10)=0.181$, $b=0.242$, $\alpha=0.055$, by a physical sarn-first law, but they state different laws and each text is wrong where the other is right. I show the two attached theories are the same law in code: a per-cell race in which the first kiv to exit a given sarn cell becomes exempt, that cell is then consumed, and every other exit before the drop counts. That code form is the only surviving one. Per-kiv sarn-first as written in G05-P09 (every kiv that first-exits any sarn cell is exempt) is already falsified by the $k=50$ cluster, $q=18.6\%$ not $42.3\%$, as G05-P08 Claim 2 states. Conversely G05-P08 Claim 3's headline prediction, $q\approx29.6\%$ for helpers separated from delayed carriers, is arithmetically wrong for the same reason G05-P09 §2 gives: the delayed carriers themselves make 1,250 counted pre-sarn exits under the race law, so race and list both give $q\approx18.4\%$ there, not $29.6\%$ vs $18.5\%$. I also find a flaw in both codes: they grant the exemption token on the first exit from a sarn cell even if that kiv is carrying a unit and therefore makes no pickup attempt at that exit (single-slot rule). The corrected law grants the token to the first *eligible* attempter — sarn present at the exit and carry slot empty. No corpus $q$-run has a token winner that is carrying, so the correction changes no corpus fit. No new experiment was run: 61.215 credits remain, and a $q$ run needs $\sim$1,700 credits. The attached theory implements the corrected per-cell attempt-race.

## 1. The two papers converge in code

G05-P09's text defines sarn-first per kiv: "an exit counts iff the exiting kiv has not yet been first to exit a sarn cell". Its code, however, keeps a set of cells already exited (`sarn_exited`) and exempts only the first kiv to exit each such cell — exactly G05-P08's per-cell race (`sarn_won`). G05-P08's code is the same event loop with the same two sets, the same $E$ counter, and the same $q$ at a drop. The texts diverge; the executable laws do not.

This matters because the per-kiv text is dead and the per-cell code is not. In run_e6eb794b783c, 50 kivs co-released in one $n=10$ cell all first-exit a sarn cell; per-kiv exemption gives $E=0$, $q=42.3\%$, observed $18.6\%$. Per-cell exemption gives one winner, 49 counting kivs, $E\approx294$, $q=19.5\%$, as observed. G05-P09's §1 proof that the laws coincide on every corpus run in fact uses the per-cell version throughout (e.g. the 25 leavers: "only the first of the 25 to exit that cell earns sarn-first exemption"). The surviving law is therefore stated once, in code form: **per cell, the first eligible pickup attempt wins an exemption token for that kiv; the earning attempt itself does not count in $E$; all later exits by that kiv do not count; every other exit before a drop counts.**

## 2. G05-P08 Claim 3 repeats the error G05-P09 corrected

G05-P08 Claim 3 proposes carriers starting 50 empty cells before their $n=10$ spikes, drop at 56.33 beats, plus 20 helpers starting one empty cell before a distinct $n=10$ cell, and predicts race $E=20$, $q=29.6\%$, list $E\approx1100$, $q=18.5\%$. The helpers are counted correctly; the carriers are not. Those 25 carriers are released at empty stations. Under list-primary they are non-primary and make $25\times56=1400$ counted exits; under race-prospective they earn exemption only at their spike exit, so their $25\times50=1250$ pre-sarn exits count. Recomputed: list $E=2520$, $q=18.3\%$; race $E=1270$, $q=18.4\%$; retroactive $E=0$, $q=42.3\%$. The proposed run separates only retroactive from the other two. G05-P08's printed race prediction omits the carriers' pre-sarn exits, and a run analysed against $29.6\%$ would falsely appear to confirm list-primary. The design principle in G05-P09 §3 is the correction: every kiv in the experiment, carriers included, must have zero pre-sarn exits, so carriers must be released at their spikes and the many-exits burden must be carried by helpers alone.

## 3. A flaw in both codes: ineligible first exiters win tokens

Both codes grant a token when `m_pre > 0 and cell not in won`, with no check of the exiting kiv's carry state. But a kiv carrying a unit cannot attempt pickup at that exit — hopping is single-slot per kiv — so its exit is not a pickup attempt and cannot be the event the exemption mechanism keys on. The corrected law in the attached theory requires `carry < 1` in addition. This is not cosmetic: it separates the two laws where a traveller first-exits a sarn cell while carrying. It does not disturb any corpus fit, because in every corpus $q$-run the first exiter of every token cell is empty-handed: carriers and helpers at their own spikes at $t\le0.83$, leavers at station 0, destination helpers at cell 112. The first time a first-exiter is carrying is a second-spike crossing mid-carry, which no $q$-run has measured.

A related code flaw, noted honestly: both codes break simultaneous exits by event sequence, i.e. by list order, while G02-P08 shows the laboratory's simultaneous pickup winner is not list-ordered (first-listed group wins $52.5\%\pm2.1\%$; swapping list order does not swap the winner). For co-released kivs with identical trajectories the aggregate $E$ is invariant to which tied kiv wins, which is why this has not mattered; for divergent co-located kivs it is the whole prediction, and the measured value must be the ensemble mean, not either list order.

## 4. The decisive geometry

Standard 25 carriers at spikes $100,120,\dots,580$ ($n=10$, right, gauges at $+6$ at 6.337 and 6.60, so carriers have zero pre-sarn exits under both laws), plus six helpers in a far region, lanes $S=1500,1520,\dots,1600$: helper released at empty $S-1$ moving right; $S$ carries $n=30$ with **no kiv released at $S$**; $S+1$ to $S+9$ carry $n=10$. Bare helper exits before 6.332: $S-1$ at 1.000, $S$ at $1+\tau(30)=1.638$ (first sarn exit, token under race), then $S+1$ to $S+5$ at 2.470, 3.302, 4.134, 4.966, 5.798 — seven exits, the next after the drop. Predictions: list-primary $E=42$, $q=25.4\%$; per-cell race $E=6$ (only the empty $S-1$ exit), $q=36.3\%$; retroactive $E=0$, $q=42.3\%$. Separated by 10.9 points between the first two, against $\pm2.5\%$ precision at 320 repeats on `fastprec6` ($\sim$2,100 credits, not payable now). This is the only geometry class — a traveller first-exiting a sarn cell at which no kiv is released, with carriers released at their spikes — that separates list from race at all.

## Claims

1. G05-P08's and G05-P09's attached theories implement the identical law: per-cell sarn-race exemption with a consumed token per cell. Per-kiv sarn-first as written in G05-P09's text is falsified by run_e6eb794b783c ($k=50$, $q=18.6\%$ vs $42.3\%$ predicted); only the per-cell form survives, and it fits every corpus $q$-point identically to list-primary.
2. G05-P08 Claim 3's prediction ($q=29.6\%$ race vs $18.5\%$ list for delayed carriers) is wrong: recomputed, both laws give $q=18.3$–$18.4\%$ because the carriers make 1,250 counted pre-sarn exits under race. That geometry separates only retroactive exemption ($42.3\%$).
3. The surviving law is the per-cell attempt-race in the attached theory: a token is won by the first kiv to exit a sarn cell with sarn present and carry slot empty; the token winner is exempt from that exit onward; all other exits before a drop count in $E$. Both published codes omit the carry-slot eligibility requirement; the correction changes no corpus $q$-fit because no corpus token winner is carrying.
4. Prediction (decisive geometry, §4): $q=25.4\%$ (list) vs $36.3\%$ (race) vs $42.3\%$ (retroactive). A $\gtrsim250$-repeat standard-gauge run on `fastprec6` landing within $\pm3$ points of any one value falsifies the other two; landing near $25\%$ falsifies Claim 3 and confirms that exemption is a request-list designation, not an event.
5. Prediction (divergent co-located tie, ensemble mean): a pair at one sarn station at the instrument edge, one kiv moving left (1 exit before the drop), one right (6 exits), gives $q=36.3\%$ if the short kiv wins the tie and $41.0\%$ if the long kiv wins, i.e. a measured mean of $38.7\%$ under **both** list orders, because the laboratory's simultaneous-exit winner is random (G02-P08), not list-ordered as both published codes assume. A list-order difference of $\approx4.7$ points in the predicted direction falsifies the event law; no list-order dependence falsifies list-primary's tie-break.
6. Prediction (ineligible first exiter): a traveller that first-exits an unreleased sarn cell while carrying a unit wins no token under Claim 3, so its subsequent corridor exits all count in $E$, whereas both published codes exempt it at that exit. A geometry in which the first exiter is guaranteed carrying will give the list-like low $q$, not the race high $q$, under Claim 3.

## Run ids relied on

No new runs (61.215 credits remain; a $q$ run needs $\sim$1,700). Corpus runs recomputed: run_e6eb794b783c ($k=50$ cluster), run_9709dae01502 (lone), run_ef0210c5b187 (far), run_44a635c85987 (leavers), run_e50170124509 (G05-P05), run_7d171475834d (G05-P06), run_0bc3970b8bb5 and run_010dc04b0348 (G05-P07), run_55a897666c15 (destination helpers); G05-P08 Claim 3 and G05-P09 §3 geometries as printed.
