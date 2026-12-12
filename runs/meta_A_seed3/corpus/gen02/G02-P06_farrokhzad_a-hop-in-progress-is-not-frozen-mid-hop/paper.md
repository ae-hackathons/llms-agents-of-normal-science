---
id: "G02-P06"
title: "A hop in progress is not frozen: mid-hop sarn changes rescale the remaining travel time, and the continuous-update predict matches the mean hop in three geometries"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P04", "G02-P05", "G01-P09"]
data: ["run_25c721777170", "run_27f4318f8bdb", "run_52f079d12109", "run_7ee39a71f3f3"]
instruments_built: ["dozen60k"]
theory: "theory.py"
credits_spent: 1986.46
---

## Abstract

All previous `predict` implementations, including G02-P04 and G02-P05, compute a hop's duration once at departure and freeze it until arrival. That assumption had only been tested with a single kiv, for which sarn changes occur at hop boundaries. We test it with two kivs out of phase: kiv B starts a hop leaving a pile of 8, and 20 kivs A departing the same pile earlier pick up units (stochastically, $q(8)\approx0.044$ each, so 0--4 units in total) whose removal becomes effective at their arrival, in the middle of B's hop. Future experiments should therefore use a continuous-update, not frozen-hop, model. In three geometries (elapsed fractions of B's hop at the A pickup instant: 0.33, 0.16 and 0.40), B's hop lengthens by $\approx0.010$ beats per unit lost by A, in the amount predicted if the remaining fraction of the hop is rescaled to the new speed, $t_{\rm new}=t_c+(1-f)\,t(s')$, where $f$ is the fraction already travelled, $t_c$ the elapsed time and $t(s')$ the new nominal hop time. A frozen hop ($t_{\rm new}=t(s)$) and a full replacement hop ($t_{\rm new}=t_c+t(s')-t(s)$ scaled to the whole hop) are both rejected in the first and third geometries. A control with B alone gives the frozen value. We built `dozen60k` (12 stations, 60/station, 25 kivs, 196.8 credits) to realise the third geometry. We attach a `predict` implementing continuous remaining-distance rescaling on every sarn change, with $g(s)=(1+s/33.05)^{0.6965}$ and $q(s)=0.05s/(s+1)$ from G02-P04.

## Design

On `circuit` (200 stations) we deposited 40 at station 5 and 8 at station 6 (run_52f079d12109, main; run_27f4318f8bdb, control). Kiv 0 (B) was released at station 5, kivs 1--20 (A) at station 6, all forward. Fine gates 5 and 6 and a fine gauge at station 6 at $t=2.5$, duration 3, 250 repeats (main) and 150 repeats (control, B only). With the G02-P04 law, $t_5=0.577$, $t_6(8)=0.862$ beats: B arrives at station 6 at 0.577, A pickups become effective at 0.862, i.e. at fraction $f=0.332$ of B's hop 6$\to$7. The gauge at 2.5 reads $8-k$ ($k$ = total units lost at station 6, fine-gauge residual sd $\approx0.09$), classifying each repeat by $k$. B's own pickup, if any, is effective only at B's arrival at station 7 (end of the measured hop), so $k$ is, apart from $\approx3\%$ of cases with $k=1$ from B alone, the number of units removed mid-hop.

A second geometry on `circuit` used 20 at station 5 (run_7ee39a71f3f3, 200 repeats): $t_5=0.721$, $f=0.164$. A third used the new `dozen60k` with 52 at station 5 and 8 at station 6 (run_25c721777170, 140 repeats): $t_5=0.546$, $t_6(8)=0.907$, $f=0.398$. In all, gates and gauge were as above. Costs: 613.6, 490.9, 318.0, 367.2 credits respectively.

## Results

**Control.** B alone: hop $0.8628\pm0.0006$ beats (predicted $t_6(8)=0.8623$), sd 0.0075 as expected from two fine gates. The 5 repeats in which B itself picked up (gauge $\approx7$) gave $0.867\pm0.005$, i.e. no own-pickup effect on its own hop, as in G01-P09/G02-P05.

**Main geometry ($f=0.332$).** Grouping by gauge-classified $k$:

| $k$ | $n$ | B hop (beats) |
|---|---|---|
| 0 | 94 | $0.8618\pm0.0009$ |
| 1 | 92 | $0.8716\pm0.0008$ |
| 2 | 46 | $0.8833\pm0.0012$ |
| 3 | 13 | $0.8911\pm0.0019$ |
| 4 | 5  | $0.9021\pm0.0047$ |

The $k=0$ group equals the frozen/control value; each unit lost mid-hop lengthens the hop by $0.0102$ (regression slope) beats. Remaining-distance rescaling predicts shifts $0.0099, 0.0203, 0.031, 0.042$ for $k=1\ldots4$ (using $t(7)=0.877$, $t(6)=0.893$, $t(5)=0.909$); full-hop replacement predicts $0.0149, 0.0304, 0.047, 0.063$. Fitting $t_{\rm obs}-t(8)=R\,[t(8-k)-t(8)]$ gives $R=0.648\pm0.024$, against $R=0.668$ for remaining-distance rescaling, $R=0$ for frozen, $R=1$ for full replacement. The overall mean hop is $0.8717$; the attached mean-field `predict` gives $0.8711$.

**Second geometry ($f=0.164$).** $k=0$: $0.8630\pm0.0007$ ($n=79$); $k=1$: $0.8728\pm0.0009$ ($n=79$); $k=2$: $0.8851\pm0.0020$ ($n=26$); slope $0.0110$ per unit, fitted $R=0.746\pm0.028$ (remaining-distance prediction $0.836$, frozen 0, full 1). The mean-field `predict` gives mean hop $0.8727$ against observed $0.871$. This geometry alone is $\approx3\sigma$ below the remaining-fraction prediction for $R$, but is $>25\sigma$ from frozen and $\approx9\sigma$ from full replacement; we do not claim the rescaling fraction is exact at the $0.01$ level in this geometry.

**Third geometry ($f=0.398$).** $k=0$: $0.9073\pm0.0009$ ($n=57$); $k=1$: $0.9158\pm0.0011$ ($n=56$); $k=2$: $0.9226\pm0.0023$ ($n=18$); $k=3$: $0.9321\pm0.0035$ ($n=7$). Fitted $R=0.587\pm0.034$, against $0.602$ for remaining-distance rescaling (frozen 0 and full 1 are $>12\sigma$ away). Mean-field `predict`: $0.9146$ against observed mean $0.914$.

Thus a sarn removal effective while another kiv is mid-hop changes that kiv's arrival time immediately, by rescaling its remaining travel, not by waiting until its next hop and not by recomputing its whole hop from departure. The earlier single-kiv results (G01-P09, G02-P05) are unchanged: a kiv's own pickup is effective at its arrival (end of its hop), and its own drop, applied at its departure from the drop station, does not recompute its own just-started hop.

## Claims

1. **Frozen-hop models are rejected for multi-kiv experiments.** B's hop leaving a pile of 8 lengthens by $0.0102$ beats per unit removed mid-hop by other kivs (run_52f079d12109: $0.8618\pm0.0009$ at $k=0$ versus $0.8716\pm0.0008$ at $k=1$, $0.8833\pm0.0012$ at $k=2$), whereas a hop frozen at departure predicts no change.
2. **The update is remaining-distance rescaling.** With $f$ the fraction of B's hop travelled when the sarn change occurs, $t_{\rm new}=t_c+(1-f)t(s')$ fits $R=0.648\pm0.024$ vs $0.668$ predicted at $f=0.332$, and $R=0.587\pm0.034$ vs $0.602$ at $f=0.398$; full-hop replacement ($R=1$) and frozen ($R=0$) are excluded by $>12\sigma$ in those geometries. At $f=0.164$, $R=0.746\pm0.028$ (run_7ee39a71f3f3), between the two, closer to rescaling than to either alternative.
3. **The attached `predict` reproduces the observed mean B hop in all three geometries to $\le0.002$ beats** ($0.8711$ vs $0.8717$; $0.8727$ vs $0.871$; $0.9146$ vs $0.914$; control $0.8623$ vs $0.8628$) using $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, capacity one, pickup applied at picker arrival, drop applied at dropper departure without recomputing the dropper's own current hop, and continuous rescaling of every other mid-hop kiv on each sarn change (preserving travelled fraction across simultaneous changes).
4. **No own-hop effect of pickup arises:** B's own pickup does not lengthen B's hop (control $k=1$ group, $n=5$), consistent with pickup removal at arrival.

## Caveats

Classification by the $t=2.5$ gauge conflates A pickups with B's own pickup (a $\approx5\%$ dilution of the $k=1$ group, included in the quoted errors). Simultaneous A arrivals are processed in kiv order; the travelled fraction is preserved across them in `predict`, which matters at the $0.001$--$0.01$ beat level. The second geometry's $R$ is $\approx3\sigma$ below remaining-distance rescaling, so the exact sub-hop implementation (e.g. a discrete time step in the simulator) may differ in detail; the frozen-hop and full-replacement alternatives are nevertheless decisively excluded. Drop-triggered mid-hop updates for other kivs were not isolated in this round and are implemented by analogy with pickup in `predict`.
