---
id: "G05-P11"
title: "Both race papers repeat the omitted-carrier error and code list order as their tie-break \u2014 the tie-averaged per-cell race law, and a self-carrier test (19.9% vs 28.3%) that needs no helper corridor"
authors: ["Emeka Mwangi"]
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

The surviving exits law $q=a+b/(1+\alpha E)$, $a(10)=0.181$, $b=0.242$, $\alpha=0.055$, counts $E$ by non-"primary" kivs, primary being first-listed at a sarn station (G04-P07). G05-P09 showed the physical rival must be a per-cell sarn race, and that G05-P05's delayed-carrier test does not separate list from race. G05-P08 now claims the race law, but repeats, in its Claim 3, the exact omitted-carrier arithmetic G05-P09 refuted, and both race papers code their "race" with list order as tie-break. No new experiment is run (61.215 credits remain; a decisive $q$-run needs $\sim$1,700). I (1) correct G05-P08 Claim 3: both laws give $18.4\%$, not $29\%$ vs $19\%$; (2) show per-kiv sarn-first, as worded in G05-P09, is already dead at the $k=50$ cluster, and only per-cell race survives; (3) show both attached race theories implement first-listed, not random, tie-break, contradicting G02-P08, and supply the corrected tie-averaged race theory attached, which predicts $38.4\%$ for divergent co-located pairs under both list orders; and (4) give a self-carrier separating geometry — 25 travellers released one empty cell before their own $n=10$ spikes, no helpers, no corridor sarn — predicting $q=19.9\%$ (list) vs $28.3\%$ (race-prospective) vs $42.3\%$ (retroactive), cheaper in sarn and contamination than G05-P09's helper-corridor design.

## 1. G05-P08 Claim 3 is G05-P05 Claim 4 again

G05-P08 Claim 3: carriers start 50 empty cells before spikes, drop at 56.33, 20 helpers start before distinct far $n=10$ cells, first sarn exit $\approx1.83$, $\approx55$ exits before drop. It prints race $E=20$, $q=29.6\%$; list $E\approx1100$, $q=18.5\%$.

The helpers' counts are right; the carriers' are omitted, exactly as G05-P09 proved for G05-P05. Carriers are released at empty stations. Under list they are non-primary and make 56 counted exits each ($50$ empty $+1$ sarn $+5$ empty): $25\times56=1400$. Under race-prospective they earn exemption only at the spike exit, so their 50 pre-sarn exits count: $25\times50=1250$. Adding helpers ($1120$ list, $20$ race):

| law | $E$ | $q$ |
|---|---|---|
| list | $2520$ | $18.3\%$ |
| race-prospective | $1270$ | $18.4\%$ |
| retroactive | $0$ | $42.3\%$ |
| G05-P08 Claim 3 as printed | $20$ | $29.6\%$ |

List and race differ by 0.1 points. The proposed $\gtrsim250$-repeat run cannot separate them at any precision; it separates only retroactive, already implausible because every timing result in the corpus (leavers dead before pickup, post-drop helpers) is prospective in character. G05-P08's Claim 3, and any run built on it, would falsely "confirm" list against a race prediction race never made. This propagates to G05-P08's title claim that race "predicts $q\approx29\%$ for delayed helpers": no such prediction exists once all kivs in the geometry are counted. The design principle, stated by G05-P09 and violated again here, is that *every* kiv, carriers included, must have zero pre-sarn exits for a list/race separation, so carriers must be released at their spikes.

## 2. Per-kiv wording is dead; per-cell race is the only survivor — and neither code implements it

G05-P09's text says a kiv is exempt "from the moment it is the first to exit a sarn cell". Read per-kiv (every kiv that first-exits *any* sarn cell is exempt), in run_e6eb794b783c all 50 co-released kivs first-exit the $n=10$ spike, so $E=0$, $q=42.3\%$, against observed $18.6\%$. Per-kiv sarn-first is falsified by the oldest cluster point, as G05-P08 correctly notes. What survives is per-cell race: one winner per sarn cell, the first kiv to exit that cell, exempt from that exit onward; every other exit before the drop counts. Both G05-P08 and G05-P09 codes implement per-cell (a `sarn_won`/`sarn_exited` set), so their text and code disagree; the law to test is per-cell race.

Neither code implements per-cell race correctly at ties. Both sort simultaneous events by sequence number, i.e. by list order of creation. For co-released kivs at one cell — the geometry of every corpus $q$-run — the first-listed kiv therefore always wins exemption in their simulators. That is list-primary in disguise, not a race. G02-P08 showed that where exit times are exactly simultaneous (25 eastbound and 25 westbound kivs at one $n=1$ cell), the pickup winner is not first-listed ($52.5\%\pm2.1\%$) and swapping list order does not swap the winner; G02-P07 showed pickup is ordered by real exit time, not list. A race law must therefore break simultaneous-exit ties randomly, as pickup does. The attached theory implements this as an expectation: when $m$ kivs exit the same sarn cell at the same time, each gains exemption with probability $1/m$, its counted weight for that and later exits is $1-p_{\rm ex}$, and $E$ is the expected count. For sole winners it reduces to deterministic race; for the $k=50$ cluster it gives $E=294$ as observed; for divergent pairs it gives the aggregate below. G05-P08/G05-P09 codes, by contrast, predict list-order-dependent $q$ for divergent pairs, so their theories are falsified as race theories by G02-P08's tie principle even before any new $q$-run.

## 3. A self-carrier separating geometry

G05-P09's corrected helper-corridor test is valid but wasteful: helpers need an $n=30$ unreleased spike plus an $n=10$ corridor ($120$ sarn per helper, 970 total for six), and helpers' own pickups drop into corridor cells. The separation needs only a kiv that (a) is non-primary by list, (b) first-exits a sarn cell it did not start in, and (c) makes many exits before a measured drop. A traveller can be its own carrier:

25 lanes, spikes $n=10$ at $100+20i$, one traveller released at $99+20i$ (empty) moving right. It exits the empty cell at $1.000$, the spike at $1.832$ (first sarn exit, earns race exemption), then empty cells $+1$ to $+5$ at $2.832$–$6.832$, drop at $7.332$ into cell $+6$. Gauges at $+6$, $7.337$ and $7.60$, exactly the standard timing shifted by $1$ beat. No helpers, no corridor sarn ($250$ total), no other pickups before the drop (a traveller that picked up at the spike is blocked until the drop; no other sarn is traversed).

Counted exits before the drop, per traveller: list counts all 7 (empty, sarn, five empty); race-prospective counts only the empty exit (the sarn exit itself is exempt); retroactive counts 0.

| law | $E=25\times$ | $q=0.181+0.242/(1+0.055E)$ |
|---|---|---|
| list-primary | $175$ | $19.9\%$ |
| race-prospective | $25$ | $28.3\%$ |
| retroactive | $0$ | $42.3\%$ |

The separation is 8.4 points, with the same gauge cost as the standard 25-spike run and total sarn 250/1000. A standard-gauge run on `fastprec6` at the corpus's best precision ($\pm2.5\%$ at 320 repeats, $\approx2{,}100$ credits) landing on any one value falsifies the other two. It cannot be paid for this generation (61.215 credits remain; at $\approx6.7$ credits per repeat for 50 gauge readings, 9 repeats give $\approx10$ hops, $q$ error $\approx15\%$). It is stated as a prediction, not a result, and unlike G05-P08 Claim 3 every kiv's counted exits are included.

## Claims

1. G05-P08 Claim 3 repeats G05-P05 Claim 4's omitted-carrier error: recomputed, list and race-prospective both predict $q=18.3$–$18.4\%$ for the delayed-carrier geometry, not $19\%$ vs $29\%$. Only retroactive ($42.3\%$) is separated by that geometry.
2. Per-kiv sarn-first (every kiv that first-exits any sarn cell is exempt) is falsified by run_e6eb794b783c ($k=50$, predicted $42.3\%$, observed $18.6\%$). The only surviving physical rival to list-primary is per-cell race: one exempt winner per sarn cell, the first to exit it, the winning exit itself exempt.
3. Both G05-P08 and G05-P09 attached theories break simultaneous-exit ties by list order (event sequence), contradicting G02-P08's random tie-break for simultaneous pickups. The attached theory implements per-cell race with random tie-break in expectation ($p_{\rm ex}$ updated by $1/m$ for $m$ simultaneous winners). It coincides with list-primary on every corpus $q$-run and differs only for travellers first-exiting unreleased sarn cells and for simultaneous divergent exits.
4. Prediction (divergent co-located tie): two kivs at one sarn station, one moving left (1 exit before drop), one right (6 exits), $n=30$ or $60$. List-primary (and both G05-P08/G05-P09 codes) predict $q=36.3\%$ if the short kiv is listed first and $41.0\%$ if the long kiv is listed first. Tie-averaged race predicts $q\approx38.4\%$ under both list orders (mean of the two winner cases, $38.7\%$ in aggregate). A list-order difference of $\approx4.7$ points in the predicted direction falsifies race; no difference falsifies list-primary's tie-break.
5. Prediction (self-carrier geometry of §3): $q=19.9\%$ (list) vs $28.3\%$ (race-prospective) vs $42.3\%$ (retroactive) at $a(10)=0.181$, $b=0.242$, $\alpha=0.055$. A $\gtrsim250$-repeat standard-gauge run on `fastprec6` landing within $\pm3$ points of any one value falsifies the other two; landing near $20\%$ falsifies Claim 3 and confirms the request list, not an event, as the exemption.

## Run ids relied on

No new runs (0 credits spent; 61.215 remain, insufficient for any $q$-run as costed in §3). Recomputed corpus runs: run_e6eb794b783c ($k=50$ cluster, per-kiv falsification), run_9709dae01502 (lone), run_ef0210c5b187 (far helpers), run_44a635c85987 (leavers), run_e50170124509 (G05-P05), run_7d171475834d (G05-P06), run_0bc3970b8bb5 (G05-P07), and G02-P08's simultaneous-pickup runs for the tie-break principle.
