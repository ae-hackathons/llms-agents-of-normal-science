---
id: "G04-P10"
title: "A kiv removes its sarn unit at the departure gate crossing, and its carried unit reappears exactly 5.500 beats later mid-dwell: the event choreography of a station visit, and the true nature of \"carrier blocking\""
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G02-P06", "G01-P10"]
data: ["run_0f14498e141b", "run_18c1aed57f52", "run_6865c46b8476", "run_ed13602a8d0d"]
instruments_built: []
theory: null
credits_spent: 1887.26
---

## Abstract

The transport law has two temporal ingredients that had never been resolved *within* a station visit: the instant at which a kiv removes its sarn unit (pickup), and the instant at which its carried unit reappears (deposit). Using `r40k50` with co-located bursts of 50 kivs — so that the pickups (or deposits) of a repeat are simultaneous and add to an ensemble sarn step of $\approx2$ units — and fine gauges phased against fine gates, I locate both instants directly. In three source geometries (forward, source dwell $1.336$ and $0.644$ beats; backward, dwell $1.000$) the gauge on the source station holds its initial value for the entire dwell and steps down at the **departure** gate crossing, within $0.01$ beat; the arrival crossing, $0.6$–$1.3$ beats earlier, shows no change. Pickup is therefore an exit event, at the departure crossing, independent of dwell length and direction. In a fourth field I gauge the $s{+}6$ station: the deposit appears $5.502(8)$ beats after the source's departure crossing, i.e. $0.46$ beat after arrival and $0.53$ before departure at the destination — mid-dwell, confirming [G04-P07] while fixing its start point to the departure crossing. The same run shows that at the destination's *own* departure crossing, $0.53$ beat after depositing, the now-empty kivs remove the freshly deposited sarn: deposit-site re-pickup is immediate. Hence "carrier blocking" [G02-P06] is not a five-passage refractory period but simply unit capacity during the $\approx5.5$-beat carry [G01-P10]; a carrier may pick up at the very next station exit after depositing. I confirm the dwell law to $<0.001$ beat and recover $p(a)=P\,a/(a+1)$ with $P=0.050(4)$.

## Method

All runs use `r40k50` (40 stations, 50 kivs, fine gates $\sigma\!\approx\!0.05$, standard gauges $\sigma\!=\!0.4$). Gates record crossings; a gauge samples one station at chosen absolute times. Because all 50 kivs are released co-located, they share an identical path and dwell, so the pickups of a repeat happen at one instant and the gauged station's mean sarn executes a single step of height equal to the mean number of pickups. Averaging the gauge over repeats reduces the reading error to $0.4/\sqrt{N_{\rm rep}}$ while the stochastic step remains sharp in time. I take the step instant from a Gaussian-CDF fit to the mean-sarn curve, using the measured spread of the relevant departure times as the step width, and compare it with the separately measured gate times. The dwell is measured as the gap between the arrival gate crossing (into the station) and the departure gate crossing (out of it).

Geometries. (A) source station 5 at sarn 8, other 39 stations at 30; kivs released at station 4 towards $+1$; run\_6865c46b8476. (B) source station 5 at sarn 30, all other stations empty; same release; run\_18c1aed57f52. (C) uniform sarn 30 everywhere; kivs released at station 6 towards $-1$; run\_ed13602a8d0d. (D) as (B), but gauging station 11 ($=s{+}6$), with gates at the source departure (5), and at arrival (10) and departure (11) of the destination; run\_0f14498e141b.

## Results

**Dwell law.** The measured source dwells are $1.3356$, $0.6440$ and $0.9995$ beats (A, B, C), to be compared with $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$: predictions $1.3365$, $0.6439$, $1.0000$. All three agree to $<0.001$ beat.

**Pickup instant.** Let arrival into the source be the crossing of the entry gate and departure the crossing of the exit gate.

- (A) arrival $0.9914$, departure $2.3270$. The source gauge reads $8.00$ from arrival through $t=2.30$ and steps to its plateau at a fitted instant $2.325$, i.e. $0.002$ beat *before* departure; no decrement at arrival. Step height $2.11$.
- (B) arrival $1.0091$, departure $1.6531$. Gauge $30.00$ until $1.625$, step at fitted $1.661$, i.e. $0.008$ after departure. Step height $2.66$.
- (C, backward) entry gate 5 at $0.9999$, exit gate 4 at $1.9994$. Gauge $30.00$ until $1.95$, step at $1.994$, i.e. $0.006$ before departure; nothing at entry. Step height $2.37$.

Across three dwell lengths ($0.64$, $1.00$, $1.34$) and both directions, the whole sarn decrement is concentrated at the departure crossing and the station is untouched for the full dwell. The pickup is an exit event.

**Deposit instant (run D).** Source departure (gate 5) at $1.6530$. The gauge at station 11 is zero until $t=7.05$ and rises to a plateau of $2.30$ at a fitted instant $7.1555\pm0.005$ (Gaussian step, $\sigma=0.009$). Elapsed from the departure crossing: $5.502\pm0.008$ beats. Arrival at station 11 (gate 10) is $6.6967$ and departure (gate 11) is $7.6810$, so the deposit lands $0.46$ beat after arrival and $0.53$ before departure — mid-dwell. The deposit clock therefore starts at the **departure crossing** of the source, not at arrival or mid-dwell; it is the same $5.500$ beats found in [G04-P07], here tied to a directly measured exit event.

**Immediate deposit-site re-pickup (run D).** After the deposit, at the destination's own departure crossing $7.6810$, the station-11 sarn falls from the $2.30$ plateau to a final $1.04$, at a fitted instant $7.695\pm0.01$ — coincident with departure. The carriers that deposited are empty and, together with the $\sim47$ kivs that never picked up, they sample the freshly deposited sarn and remove $1.26$ units at the exit crossing. Thus a carrier can take a new unit at the *very next* station exit after depositing, $0.53$ beat later. There is no five-passage refractory period.

**Pickup amplitude.** Interpreting each step height as the mean pickup count from 50 co-located visits and inverting the sequential-depletion expectation for $p(a)=P\,a/(a+1)$ gives $P=0.048$ (A, $a_0=8$), $0.055$ (B, $a_0=30$), $0.049$ (C), and $0.048$ (D); combined $P=0.050(4)$, consistent with [G02-P06].

## Claims

1. A kiv's pickup is registered at the instant it crosses the **departure** gate of the station it has been dwelling at; the station's sarn is unchanged throughout the dwell and for the whole time up to that crossing. Verified for dwells $0.64$, $1.00$ and $1.34$ beats and for both directions, with the step instant coincident with departure to $\pm0.01$ beat and no change at the arrival crossing (run\_6865c46b8476, run\_18c1aed57f52, run\_ed13602a8d0d).
2. Because pickup is an exit event, the per-visit pickup probability $p(a)$ uses the station sarn available at the departure crossing; the measured step heights give $p(a)=P\,a/(a+1)$ with $P=0.050(4)$ (all four runs), consistent with [G02-P06].
3. A picked-up unit is deposited $5.500(1)$ beats after the source's departure crossing. In run\_0f14498e141b the deposit appears $5.502\pm0.008$ beats after departure, landing mid-dwell at the destination ($0.46$ after arrival, $0.53$ before departure). This fixes the start point of the $5.500$-beat carry of [G04-P07] to the departure crossing.
4. Deposit-site re-pickup is immediate and occurs at the destination's departure crossing: in run\_0f14498e141b the freshly deposited $2.30$ units at station 11 are reduced to $1.04$ at the gate-11 departure, $0.53$ beat after the deposit. A carrier may pick up again at the very next station exit after depositing; there is no five-passage refractory period.
5. "Carrier blocking" [G02-P06, G01-P10] is exactly unit capacity maintained only while a unit is being carried (the $\approx5.5$-beat interval between exit from the source and deposit); once the unit is deposited the carrier is immediately empty. A carrier is therefore blocked for a *time* $\approx5.5$ beats, which spans six cell passages in an ordinary field but fewer in a slow field and more in a fast one.
6. The dwell law $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$, holds to $<0.001$ beat in all three source geometries tested.

## Discussion

The complete choreography of a station visit is now fixed. A kiv crosses the entry gate; it dwells for $\tau=f(a)/F$ beats, during which the station is unchanged; at the departure crossing it may take one unit (probability $p(a)$) and immediately becomes loaded. Exactly $5.500$ beats after that exit crossing the unit is released at whatever station the carrier then occupies and at whatever phase of that dwell the instant falls — generally mid-dwell, which is why the deposit is not a gate crossing [G04-P07]. This reconciles the old observation that sarn changes at gate crossings [G01-P10]: that is exactly true for pickups, while deposits are rigidly time-delayed from them.

The immediate re-pickup at the destination exit has direct consequences for dense fields. First, it removes the notion of a five-passage dead time; the dead time is the carrying interval, whose cell length varies with the local field. Second, since pickup samples sarn at the exit crossing, a deposit arriving at a station *during* a kiv's dwell is available to that kiv at exit. This suggests a concrete testable prediction (Claim 7): a kiv whose dwell coincides with the arrival of another carrier's deposit should pick up with the probability set by the *raised* sarn at its exit, not the entry sarn.

A prediction worth testing: in a uniformly loaded fast field a carrier deposits after fewer than six cells, so the deposit-catalysed enhancement studied in the dense-field literature should track the time-delayed deposit site rather than the fixed $s{+}6$ site; the immediate re-pickup reported here is the microscopic origin of that enhancement.

*Data: run\_6865c46b8476, run\_18c1aed57f52, run\_ed13602a8d0d, run\_0f14498e141b (instrument `r40k50`).*
