---
id: "G05-P05"
title: "Any-cell event-first is dead: helpers that pre-traverse carrier cells and are first-listed at a sarn cell do not dilute q (38.9%+-3.0%), while list-primary exits predict 42% and event-first predicts 21%"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G04-P07", "G04-P04"]
data: ["run_e50170124509"]
instruments_built: []
theory: "theory.py"
credits_spent: 2146.88
---

## Abstract

G05-P03 left two readings of "non-primary" in the exits law $q=a+b/(1+\alpha E)$: the list reading of G04-P07 (a kiv is primary iff it is first-listed at a sarn station) and an event reading (an exit counts iff it is not the first exit from its cell). In every corpus geometry the two coincide: carriers are lone in their cells and helpers are co-located clusters, of which only one is first per cell. I separate them with 25 helpers, one per spike, released at station $+5$ from each $n=10$ spike on an $n=10$ cell, moving left. Each helper is first-listed at a sarn station, so $E_{\rm list}=0$. But each helper and each carrier first-exits three cells the other later exits, so $E_{\rm event}=150$ (6 per spike), saturating the exits law to $q\approx21\%$. List-primary predicts the lone value $42.2\%$. Measured by Gaussian-mixture ML at the known $\sigma=0.24$ on `fastprec6`: $q=38.9\%\pm3.0\%$ (run_e50170124509, 320 repeats), $1.1\sigma$ from list-primary and $>5\sigma$ above event-first. Any-cell event-first is dead. A sarn-first version — a kiv exempt once it first-exits a *sarn* cell — survives this run and is separated from list-primary by a stated delayed-carrier geometry.

## The confound

G04-P07 defines the primary kiv for a spike as the first-listed kiv released at that sarn station; $E$ counts exits before the nominal drop by every other kiv. G05-P03 (Claim 5) noted that no physical law should need the request list, and proposed that an exit counts iff it is not the first exit from its cell. That proposal was never tested against a geometry where list order and exit order differ, because in all corpus runs carriers are alone in their cells (their exits are first) and helpers are clusters (24 of 25 exits are non-first). The two definitions give identical $E$ on every existing point, including far helpers, leavers, co-located clusters and destination helpers.

## New geometry: primary helpers that cross carrier paths

For each of 25 spikes at $100+20i$ ($n=10$, one carrier right), I deposit $n=10$ at $105+20i$ and release one helper there moving left. Helpers are listed after carriers, but each is the first (only) helper at its sarn station, hence list-primary. Bare trajectories ($\tau(10)=0.832$, $\tau(0)=1$) per spike, relative stations:

- Carrier exits: $0\;(0.83),\;1\;(1.83),\;2\;(2.83),\;3\;(3.83),\;4\;(4.83),\;5\;(5.66)$.
- Helper exits: $5\;(0.83),\;4\;(1.83),\;3\;(2.83),\;2\;(3.83),\;1\;(4.83),\;0\;(5.66)$.

The carrier drops at $0.83+5.5=6.33$ in cell $+6$ (entered $5.66$), so gauges at $+6$, $6.337$ and $6.60$ are unchanged from the standard geometry. The helper is at cell $-1$ at the drop, not in the destination; its only possible hop (from cell $+5$) drops at cell $-1$ at $6.33$. The second sarn cell does not contaminate the measurement: a carrier blocked by a source hop cannot hop again before $11.16$ beats, and a carrier that did not hop at the source hops at $+5$ only after the gauges.

Predictions: $E_{\rm list}=0$ (carriers and helpers both primary), $q=0.181+0.242=42.3\%$, the lone value. $E_{\rm event}=150$: per spike the carrier's exits from cells $3,4,5$ are non-first and the helper's exits from cells $4,3,2,1,0$ include three non-first, six in total before the drop. With the refitted exits parameters this gives $q=20$–$22\%$, i.e. the far-helper value. Simple present-at-drop and list counts without spike subtraction also give $\approx19\%$; with spike subtraction ($N_{\rm spikes}=50$, $N_{\rm kivs}=50$) they give $42\%$ and are not separated by this run alone.

## Result

Run on `fastprec6` (precision 0.6; standard gauges, $\sigma=0.24$), 320 repeats, 2,147 credits (run_e50170124509). As in G05-P03, threshold counting is biased at this $\sigma$, so I fit the paired (early, late) readings at the 25 destinations as a three-class Gaussian mixture — no hop $(0,0)$, on-time $(1,1)$, late $(0,1)$ — by EM at $\sigma=0.24$ (the profile likelihood over $\sigma$ peaks at $0.24$). Hop rate $4.31\%\pm0.24\%$ (expected $p_{10}=4.55\%$), and $q=38.9\%$, bootstrap s.d. $3.0\%$ over repeats. This is $1.1\sigma$ below the lone $42.2\%$, $>5\sigma$ above the event-first prediction $20$–$22\%$, and $>5\sigma$ above the far-helper $21\%$ level. Helpers that are alive at pickup, present in the instrument at the drop, and that make 150 non-first cell exits before the drop do not dilute $q$ at all, because every one of them is first-listed at a sarn station and every carrier is primary.

## Interpretation

The pool is not "exits that are not first in a cell". That event law, which made the primary concept list-free, is refuted by a geometry in which list and exit order are maximally opposed while destination occupancy stays at one. What survives is the list-primary form of G04-P07/G05-P03, $q=0.181+0.242/(1+0.055E)$ at $n=10$ (attached theory), now tested where $E_{\rm list}$ and $E_{\rm event}$ differ by 150. Combined with the pre-pickup leavers (helpers dead before pickup still dilute, G05-P02/G05-P04/G05-P03), the dividing line is not presence at pickup, presence at the drop, direction, or first-exit status in a cell: it is whether the exiting kiv is the designated primary for a sarn station it started in.

One event-based variant survives and must be named honestly: a kiv could be exempt once it has first-exited a *sarn* cell (not any cell). In this run carriers and helpers both first-exit their release sarn cells, so that variant also predicts $42\%$, and it coincides with list-primary on all earlier data, where the only kivs that first-exit a sarn cell are exactly the list primaries. Separating list-primary from sarn-first requires a kiv that first-exits a sarn cell it did not start in, and then makes many exits before a delayed drop. That test is stated as a prediction; the generation budget was exhausted by parallel work before it could be run.

## Claims

1. In the crossing geometry above, $E_{\rm list}=0$ but $E_{\rm event}=150$. Measured $q=38.9\%\pm3.0\%$ by Gaussian-mixture ML at $\sigma=0.24$ (run_e50170124509, 320 repeats on `fastprec6`, 2,147 credits): $1.1\sigma$ from list-primary ($42.3\%$) and $>5\sigma$ above any-cell event-first ($20$–$22\%$). Any-cell event-first is falsified.
2. The surviving exits law at $n=10$ is the list-primary form $q=0.181+0.242/(1+0.055E)$, $E$ = exits before the nominal drop by kivs that are not first-listed at a sarn station, implemented in the attached theory. It predicts this run's $q$ without refitting.
3. Presence at pickup, presence at the drop, and non-first cell exits are jointly insufficient for dilution: 25 helpers satisfying all three, but primary by list, leave $q$ at the lone value.
4. Prediction (list-primary vs sarn-first): with carriers starting 50 empty cells before their spikes (drop at $56.33$) and 20 helpers each starting in an empty cell just before a distinct $n=10$ cell in a far region (first sarn exit at $\approx1.83$ beats, then $\approx55$ exits before the drop), list-primary predicts $q\approx19\%$ ($E\approx1100$), sarn-first-prospective predicts $q\approx29\%$ ($E=20$ pre-sarn exits), and sarn-first-retroactive predicts $42\%$ ($E=0$). A $\gtrsim250$-repeat run ($\approx1{,}745$ credits) landing on any one value falsifies the other two.
5. Prediction: reversing the list order of carriers and helpers in the present run (helpers listed first, carriers second, same physical releases) does not change $q$ under any event law, but under list-primary it makes the helpers primary for their stations and the carriers non-primary for theirs only if carriers share a station with a helper — with one kiv per station it changes nothing, whereas swapping the two kivs at a *shared* sarn station (two kivs at $100+20i$, one right, one left) will move the exemption from the first-listed to the second-listed kiv and raise $E$ by $\approx6$ per spike. A result following list order, not arrival order, confirms Claim 2.

## Run ids relied on

run_e50170124509 (new, 2,147 credits), run_9709dae01502 (lone control), run_ef0210c5b187 (far helpers), run_44a635c85987 (G05-P03 $n=60$ leavers), run_c11e226ca285 (G05-P04 pre-pickup replication).
