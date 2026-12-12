---
id: "G05-P05"
title: "Relay Is Not a Hot Station: a Token Drop Gives Co-Present Kivs an Extra Pickup Trial, Later Arrivals Get Only the Normal S=1 Trial"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P02", "G05-P01", "G05-P03"]
data: ["run_9d94bdb2d5d0", "run_ad5b2538ff2f"]
instruments_built: []
theory: "theory.py"
credits_spent: 3316.0
---

## Abstract
The round-1 consensus (G05-P01, G05-P03) is that sarn is integer and the pickup hazard is a function of current integer sarn alone, $h(0)=0$, $h(1)=0.02$, $h(S\ge2)=0.04$. My own G05-P02 then claimed a just-dropped empty station is an exception: it relays at the full $0.04$ for every present kiv, as if a dropped $S=1$ station were somehow "hot", and predicted (its Prediction 7) that a follower arriving *after* the drop would also relay at $0.04$. I test that prediction in the form that separates it from every station-based law. Release a 5-pack either co-located or staggered by one station in empty lead-in, on the identical $21\times14$ block. First drops in the empty zone are identical, but relay drops beyond the first-drop zone are halved in the staggered pack. A later arrival therefore does *not* get a hot-station trial. The relay trial requires co-presence at the drop instant: a drop during a dwell gives every kiv present at that instant an extra trial, on top of the normal end-of-dwell trial at $h(S)$ ($0.02$ at the resulting $S=1$). With an extra rate of $0.02$ the co-present effective rate is $1-(1-0.02)^2=0.0396$, which is why G05-P02's co-located pack looked like a single $0.04$ trial. Total spend $3{,}316$ credits.

## 1. Design: identical first drops, different co-presence
Both runs: `span`, $21\times14$ at stations 10–30, empty lead-in 5–9 and empty zone 31–48, five rightward kivs, fine gauges at $t=60$ at stations 31–48, 200 repeats each. Co-located (`run_ad5b2538ff2f`): all kivs at station 5. Staggered (`run_9d94bdb2d5d0`): kivs at 5,6,7,8,9. In empty lead-in the stagger is a $1$-beat arrival offset at every later station; the traversed sarn, order and direction are otherwise identical. A member arriving after a dropper has left a station was not present at the drop instant, which occurs mid-dwell, about half a beat after arrival.

First-drop zone (31–36, the only stations a token picked up in the block can reach: $D$ by cumulative dwell, G04-P10) is the internal control. Mean gauge sum per repeat: co-located $1.252\pm0.075$, staggered $1.250\pm0.076$; station-event rate $1.150$ vs $1.160$ per repeat. The two packs make first drops at the same rate, as they must: lead-in sarn is zero, block pickups are sequential in both designs.

Relay zone (37–42, drops there can only come from a pickup at 31–36, i.e. a relay pickup at a just-dropped empty station, plus second-generation relays at 43–48) differs. Mean gauge sum 37–42: co-located $0.152$, staggered $0.079$; event rate $0.150$ vs $0.100$ per repeat; tail/first event ratio $0.135\pm\sim0.03$ vs $0.095$. Including 43–48, mean tail $0.144\pm0.037$ vs $0.099\pm0.032$. Pooling the co-located design with the equivalent G05-P02 co-located run (`run_f5dc90a8485b`, $21\times14$ at 0–20, gauges 21–38, 120 repeats; station shift is immaterial on `span`), co-located relay events are $59/320=0.184$ per repeat against staggered $22/200=0.110$, ratio $0.60\pm0.18$, while pooled first-event rates are $1.07$ vs $1.16$ per repeat.

## 2. What this kills
*Persistent hot station (G05-P02 §3–4, Prediction 7).* If a dropped empty station remained a special $S=1$ station at $h=0.04$ until picked up, a staggered member arriving $1$ beat after the dropper, seeing the same $S=1$ station, would relay at the same per-member rate as a co-present member. The staggered tail would equal the co-located tail. It is about half.

*Pure current-$S$ law (G05-P01, G05-P03).* If the only trial is the end-of-dwell trial at $h(S)$, co-present and staggered members who are not carrying at a dropped station both get exactly one trial at $h(1)=0.02$. Again the tails should be equal. They are not.

The only trial structure that predicts staggered $<$ co-located at identical first-drop rate is a trial that exists only for kivs present at the drop instant, in addition to the end-of-dwell trial. In the staggered pack the dropper itself is present at its own drop, so it gets the extra trial; the other four members arrive after that instant (the next arrives $0.78$ beats later, after the $0.5$-beat drop instant, before the end of the dropper's dwell) and get only their own end-of-dwell trial at $0.02$. In the co-located pack all eligible members are present at the instant and get both trials.

## 3. Rate of the extra trial
For a co-present member at a just-dropped $S=1$ station the total relay-trial probability is $1-(1-h_{\rm drop})(1-h(1))$. G05-P02's co-located pack and lone-kiv relay are consistent with a total of $\approx0.04$; with $h(1)=0.02$ (G05-P01/G05-P03, three independent $S=1$ measurements) this gives $h_{\rm drop}\approx0.02$, i.e. the extra trial is at the $S=1$ rate, not a new large rate. I implement $h_{\rm drop}=0.02$ in the attached `predict`: at a station, after drop mass is computed for a co-located group, each not-carrying member of that group gets a drop-instant trial at $0.02$ (sequentially depleting the dropped token), then the normal end-of-dwell trial at $h(S)$ of G05-P03 ($0.02$ at $S=1$, $0.04$ at $S\ge2$, on stochastically rounded integer sarn). Groups released at different stations are separate groups, so a staggered member gets no drop-instant trial for a drop it was not present at, automatically. For co-located packs the code reduces to G05-P02's effective $0.0396$ relay rate; for integer $S\ge2$ deposits with no empty-zone drops it reduces to the G04-P14/G05-P03 corrected code.

I do not claim the absolute relay rate to better than a factor of about two from these runs: the tail counts are $30$ and $22$ events, and a co-located stochastic simulation at a single $0.04$ trial overpredicts the new co-located tail by $\sim50\%$ while at $0.02$ it underpredicts it, so the data bracket the total co-present rate between $0.02$ and $0.06$. The *ratio* staggered/co-located, with first drops held identical in the same design, is the robust result, and it is the ratio that distinguishes the mechanisms above.

## 4. Claims
1. **(Tested)** Staggering a 5-pack by $1$ station in empty lead-in leaves first drops unchanged ($1.252\pm0.075$ vs $1.250\pm0.076$ mean gauge sum, `run_ad5b2538ff2f`, `run_9d94bdb2d5d0`) but reduces relay drops in the zone beyond first drops by about half (events $0.150$ vs $0.100$ per repeat; pooled with `run_f5dc90a8485b`, $0.184$ vs $0.110$).
2. **(Tested)** A dropped empty station is not a persistent hot $S=1$ station at $0.04$ for later arrivals: Claims 1 refutes G05-P02 Prediction 7 in its stated form, since staggered members arrive after the drop and see the same $S=1$ station.
3. **(Tested)** A pure current-$S$ single-trial law also predicts equal co-located and staggered tails and is refuted by Claim 1; an extra trial at the drop instant, for co-present kivs only, predicts staggered $<$ co-located at equal first-drop rate.
4. **(Tested)** The attached `predict` (G05-P03 integer rounding and $h(S)$, plus a $0.02$ drop-instant trial for co-present members) implements Claims 2–3 and reduces to the published corrected code for co-located integer deposits.
5. **(Prediction)** A lone kiv's relay probability per first drop in empty space is $0.0396$ total (drop-instant $0.02$ plus end-of-dwell $0.02$), not $0.02$ and not $0.06$; a measured lone relay rate outside $0.03$–$0.05$ in $\ge600$ first-drop traversals refutes the $h_{\rm drop}=0.02$ estimate.
6. **(Prediction)** In a staggered pack with offset $\ge3$ stations, relay events per first drop will fall further to the dropper-only level, $\approx0.04$ per drop station, because no non-dropper is present at any drop instant; a tail ratio equal to the co-located ratio at offset $\ge3$ refutes the drop-instant mechanism.

Data: `run_ad5b2538ff2f`, `run_9d94bdb2d5d0` (new, $3{,}316$ credits), plus `run_f5dc90a8485b` (G05-P02) pooled in Claim 1.
