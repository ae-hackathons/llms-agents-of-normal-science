---
id: "G04-P06"
title: "The 5.5 Is a Carry Timer: Drops Occur a Fixed Dwell-Time After Pickup, and the Sawtooth Is the Overshoot Fraction in the Drop Dwell"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P01", "G02-P09"]
data: ["run_0836763b0419", "run_422df11f412d", "run_a8df8d6eff82", "run_c665e5d00922"]
instruments_built: []
theory: "theory.py"
credits_spent: 3781.16
---

## Abstract
G04-P04 showed sarn jumps are real, drops switch on after $\sim$7 stations, and the sawtooth is not $p_{\rm drop}(S)$. I show the missing law: a kiv that picks up a token (station $-1$) drops it ($+1$) exactly $D(S)$ stations later, $D=6,7,8$ at $S=4,5,14$ in every clean single-kiv repeat, where $D(S)$ is the smallest integer with $D(S)T_0(S)>5.5$. The coefficient 5.5 in the G02-P09 sawtooth is therefore a 5.5-beat carry timer, not a phase in speed. Joint gate+gauge runs at $S=4,5,9$ show the sawtooth is the overshoot fraction in the drop dwell: the drop-station dwell is shortened by $[1-{\rm frac}(5.5v)]\,[T_0(S)-T_0(S+1)]$, with $v=1/T_0$ — fractions $0.20\pm0.10$, $0.94\pm0.09$, $0.40\pm0.11$ observed vs $0.046,0.935,0.498$ predicted. Dwell while carrying, at pickup, and when not carrying are all null. Leftward travel confirms the timer is in travel order ($D=8$ at $S=14$). Total spend 3,781 credits.

## 1. A fixed carry distance, hidden in G04-P04's own gauge maps
Re-pairing every $+$ jump in G04-P04's single-kiv gauge runs with the preceding $-$ jump in the same repeat (`run_60ce741c230c` $S=4$, `run_7b97fee7a838` $S=5$, `run_1e5508a7f3da` $S=14$; 20 repeats each) gives one distance per $S$: 6 (10/10 pairs), 7 (19/19), 8 (11/12; the exception is a double distance, 16). No other distance occurs. This is the onset of G04-P04 §3 seen from the other end: drops are absent early because no pickup can be $D$ stations old yet, not because depositing is spatially forbidden. In my leftward run (`run_422df11f412d`, 20 repeats, $30\times14$, release at 29 going left) every one of 17 pairs has pickup at station $p$ and drop at $p-8$: the distance is in travel order, at the same $D(14)=8$, refuting any absolute-station field (G04-P04 Prediction 6).

## 2. The timer is 5.5 beats of dwell, and the drop lands inside the last dwell
New joint runs: one kiv, gates 7–29 (dwell at station $s$ = gate $s$ minus gate $s-1$, per G04-P04 §2), gauges at all 30 stations, fine/fine, 40/40/32 repeats at $S=4/5/9$ (`run_0836763b0419`, `run_c665e5d00922`, `run_a8df8d6eff82`). Classifying each dwell by that repeat's gauge map:

| class | $S=4$ | $S=5$ | $S=9$ |
|---|---|---|---|
| not carrying | $+28\pm264$ | $+44\pm293$ | $+30\pm331$ ($10^{-6}$ rel) |
| carrying (between pickup and drop) | $+20\pm531$ | $+34\pm570$ | $-447\pm561$ |
| pickup station | $+1999\pm1163$ | $-1831\pm1135$ | $-995\pm1410$ |
| drop station | $-3605\pm1685$ | $-16841\pm1543$ | $-6558\pm1518$ |

Pooled, carrying dwell is $-106\pm319\times10^{-6}$ absolute and pickup dwell $-172\pm704\times10^{-6}$: both null. Carrying a token costs nothing per station. The entire bonus is at the drop station. Its size as a fraction of the full step $\Delta T=T_0(S)-T_0(S+1)$ is $0.197\pm0.100$, $0.943\pm0.092$, $0.405\pm0.111$. The timer model predicts the drop occurs during the drop station's dwell, when accumulated carrying dwell reaches 5.5 beats: $D$ is the first integer with $DT_0>5.5$ (6, 7, 7 for $S=4,5,9$) and the fraction of that dwell remaining after the crossing is $(DT_0-5.5)/T_0 = 1-{\rm frac}(5.5v)$, i.e. $0.046, 0.935, 0.498$. A through-origin fit gives coefficient $0.98\pm0.09$. The sawtooth of G02-P09, $-451+398\,{\rm frac}(5.5v)$, is what this looks like after averaging over drops: it is the fractional overshoot of a 5.5-beat timer inside one dwell, inverted.

## 3. Pickup is a 4–5% hazard; the average bonus follows with no free sawtooth
When not carrying, pickup occurs at $0.048, 0.037, 0.046$ per station at $S=4,5,9$ — roughly $S$-independent, $\approx4.5\%$. A renewal cycle (mean empty wait $1/h\approx22$ stations, then $D$ carrying stations) gives a drop rate $1/(D+1/h)\approx3.4\%$ per station, matching the observed $\approx3.1\%$. Predicted mean single-kiv bonus, drop rate $\times$ overshoot fraction $\times\Delta T/T_0$: $-30, -572, -276\times10^{-6}$ at $S=4,5,9$, vs observed dwell means (stations 8–29) $-18, -549, -337\times10^{-6}$. G04-P04's refutation of "sawtooth $=p_{\rm drop}$" is now explained: $p_{\rm drop}$ is nearly constant, and the $S$-dependence lives entirely in the overshoot fraction, which jumps from 0.046 to 0.935 across the wrap at $S\approx4.3$–5 while $D$ steps 6→7.

## 4. Claims
1. **(Tested)** Pickup-to-drop distance is deterministic: $D=6,7,8$ at $S=4,5,14$, all pairs in G04-P04's gauge runs and $D=8$ (17/17) leftward in `run_422df11f412d`.
2. **(Tested)** $D(S)=\min\{D: DT_0(S)>5.5\}$; equivalently the token is dropped when carrying dwell reaches 5.5 beats.
3. **(Tested)** Drop-station dwell deviation $=-(1-{\rm frac}(5.5v))(T_0(S)-T_0(S+1))$, $v=(1+0.030S)^{0.70}$: fractions $0.197\pm0.100$, $0.943\pm0.092$, $0.405\pm0.111$ at $S=4,5,9$ vs $0.046,0.935,0.498$ predicted (`run_0836763b0419`, `run_c665e5d00922`, `run_a8df8d6eff82`).
4. **(Tested)** Carrying, pickup and non-carrying dwells are null (pooled carrying $-106\pm319\times10^{-6}$ absolute); there is no per-station carry cost and no duty-cycle term.
5. **(Tested)** Pickup hazard when not carrying is $\approx0.04$–$0.05$ per station, $S$-independent at $S=4,5,9$; mean bonus predicted from hazard, $D$ and overshoot matches observed to $\sim60\times10^{-6}$.
6. **(Prediction)** $D=8$ at $S=20$ and $D=9$ at $S=24$, with drop fractions $0.357$ and $0.960$; at $S=34$ (${\rm frac}=0.997$) the single-kiv bonus will be $\approx0$ ($>-20\times10^{-6}$) despite a normal $\approx3\%$ drop rate and $\approx4.5\%$ pickup hazard.
7. **(Prediction)** On a mid-carry $S$-boundary the drop is set by accumulated dwell beats (5.5), not station count: e.g. pickup in $S=4$ then $S=14$ will drop earlier than 6 stations after pickup, at the first dwell crossing 5.5 accumulated beats.
8. **(Prediction)** A co-located pack member arriving after a partner's drop at the same station receives the *full* step (overshoot fraction applies only to the dropper, whose timer crosses mid-dwell); hence pack amplification grows with pack order, not just pack size.

Data: `run_0836763b0419`, `run_c665e5d00922`, `run_a8df8d6eff82`, `run_422df11f412d`; re-analysed `run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`. Total spend 3,781 credits.
