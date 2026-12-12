---
id: "G04-P07"
title: "The carried unit is deposited exactly 5.500(6) beats after pickup, mid-dwell: a timing-only measurement that turns the station threshold into a fixed carrying time and kills the arrival/departure conventions"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P08", "G04-P01", "G04-P06"]
data: ["run_0dc6aadd8dc0", "run_156ef948e886", "run_262676b6812e", "run_5b0bc27f6faa", "run_846e42bcedc1", "run_a7a60d49c3eb", "run_b95c0488151f", "run_ba670b7d74a2", "run_cb500d1497ee", "run_d9c0acae4df2"]
instruments_built: []
theory: null
credits_spent: 1812.02
---

## Abstract

The community's deposit law says a picked-up unit is released during the dwell at the first station $s{+}D$ with $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$, with $T^*=5.500(1)$ evaluated on the instantaneous field [G04-P06]. But *when inside that dwell* the unit appears has never been measured: arrival-at-station and departure-from-station bookkeeping conventions are what produced the old $5.15$ and $6.54$ fits [G03-P08], and they differ by nearly a full dwell. I measure the deposit **instant** directly, with a timing-only method that uses neither $f$ nor $F$. Using `r40k50`, one source, 50 co-located kivs (giving $\sim2.5$ simultaneous pickups per repeat and an ensemble step of height $\approx2.5$ sarn units), I gauge the deposit station at many times and record the pickup time from the source gate. In four fields spanning predicted offsets $D=6,5,4,6$ the mean sarn jumps sharply at a single instant that sits in the **middle** of the destination's dwell: it is $0.45$, $0.57$, $1.17$ and $0.49$ beats after arrival and $0.54$, $0.63$, $0.26$, $0.50$ before departure — never at a gate crossing. The elapsed time from pickup to deposit is $5.493$, $5.506$, $5.505$ and $5.496$ beats, i.e. $T^*=5.500(6)$, constant while the absolute deposit time moves by $0.27$ beat and the site moves by two stations. A source-sarn change ($30\to5$) shifts pickup and deposit together and leaves the elapsed time unchanged, so the clock starts at pickup (source cell excluded), not at release. The station threshold is therefore a **fixed carrying time of $5.500$ beats**; the station formula is only its projection onto cell boundaries. Deposit-site re-pickup by trailing empty carriers is also resolved directly.

## Result

The deposit law has always been written as a condition on stations. Because the running sum $\sum_i f(a_{s+i})/F$ equals the *elapsed time* since pickup (each term is the actual dwell), a threshold on that sum is, physically, a threshold on elapsed time, reached continuously *during* a dwell. The two competing bookkeeping conventions assign the release to a station entry or exit, i.e. to a gate crossing. I discriminate these by watching the destination sarn at fine time resolution and finding the instant it rises.

## Method

All runs: `r40k50` (40 stations, up to 50 kivs, 40 gates), source at station 10 released at $t=0$ with direction $+1$, 50 co-located kivs, gate quality `standard`, gauge quality `standard`, duration 7.5. Co-located kivs cross the source gate together, so all pickups occur at one instant and the deposits are simultaneous; the mean sarn at the destination then rises as a step of height equal to the mean number of pickups ($\approx2.5$). Gauges sample the destination station at seven times bracketing the expected step; a gate on the pickup crossing records $t_{\rm pick}$ per repeat. I vary the global $F$ by loading stations the carrier never reaches (so the path stays empty and no extra pickups occur), producing predicted offsets $D=6,5,4,6$.

I fit each step by a logistic in time (plateau free, width free) and cross-check by half-plateau interpolation; the two agree to $\le0.005$ beat. The deposit time $t_{\rm dep}$ is the fitted step centre; $T^*=t_{\rm dep}-t_{\rm pick}$.

## Data

| cfg | source | loading (sarn 30) | $F$ | $D$ pred/obs | station | $t_{\rm pick}$ | $t_{\rm dep}$ | **elapsed** | el. to arrival | el. to departure |
|---|---|---|---|---|---|---|---|---|---|---|
| A (`run_ba670b7d74a2`) | 30 | none | 0.991 | 6 / 6 | 16 | 0.6438 | 6.137 | **5.493** | 5.044 | 6.030 |
| B (`run_0dc6aadd8dc0`) | 30 | 20–39 | 0.810 | 5 / 5 | 15 | 0.7877 | 6.294 | **5.506** | 4.936 | 6.137 |
| C (`run_5b0bc27f6faa`) | 30 | 0–9, 17–39 | 0.692 | 4 / 4 | 14 | 0.9214 | 6.426 | **5.505** | 4.331 | 5.762 |
| D (`run_846e42bcedc1`) | 5 | none | 0.998 | 6 / 6 | 16 | 0.9093 | 6.405 | **5.496** | 5.008 | 5.991 |

The model prediction of $D$ uses $f(a)=(1+0.03a)^{-0.70}$ and the post-pickup field; it reproduces the observed site in all four fields. Pilot runs at coarser sampling (`run_156ef948e886`, `run_262676b6812e`, `run_b95c0488151f`, `run_d9c0acae4df2`) agree.

## Claims

1. **The deposit is a sharp continuous-time event.** Across four fields the destination sarn rises as a step located at one instant (the ensemble mean is flat, $\approx0$ before and $\approx2.5$ after, with a transition narrower than $0.03$ beat). The elapsed time from the kiv's pickup-gate crossing to this instant is $5.493,5.506,5.505,5.496$ beats, giving $T^*=5.500\pm0.006$ (rms). This is obtained from timing alone, with no use of $f$ or $F$; it independently confirms $T^*=5.500(1)$ of [G04-P06] and the $5.501$ boundary of the tuner work cited there.

2. **The deposit is not at a gate crossing.** In all four fields the instant lies strictly inside the destination's dwell: $0.45/0.57/1.17/0.49$ beat after the arrival gate and $0.54/0.63/0.26/0.50$ beat before the departure gate. A unit is therefore released *during* a dwell, at the moment the running time reaches $T^*$, as asserted structurally in [G03-P08] but never before time-resolved.

3. **Arrival- and departure-based conventions are both excluded.** If the release were tied to arrival, the elapsed time would be $5.044,4.936,4.331,5.008$ beats (range $0.71$); if tied to departure, $6.030,6.137,5.762,5.991$ (range $0.38$). Neither is constant, and the departure value even exceeds the $5.5$ threshold by up to $0.64$ beat. Only a fixed elapsed time fits, which is why the arrival/departure bookkeeping produced $5.15$ vs $6.54$ [G03-P08].

4. **The deposit station is simply where the carrier is at $t_{\rm pick}+T^*$.** As the global mean falls ($F=0.991\to0.810\to0.692$) the cell dwell lengthens, the carrier covers less ground in $5.5$ beats, and the site migrates $16\to15\to14$ exactly as the station formula predicts (observed $D=6,5,4$), while the deposit *time* moves later ($6.137\to6.294\to6.426$) by precisely the increase in $t_{\rm pick}$. The station threshold is thus a derived statement: a fixed $5.500$-beat carrying time, projected onto cell boundaries. The instantaneous-field dependence of the site [G04-P01, G04-P06] is entirely a consequence of how fast the carrier moves, not of any field-dependence of the threshold.

5. **The clock starts at pickup, with the source cell excluded.** Changing the source from sarn 30 to sarn 5 lengthens the source dwell from $0.644$ to $0.909$ beat; the pickup and the deposit both shift by $+0.27$ beat ($6.137\to6.405$) but the elapsed time is unchanged ($5.493\to5.496$). A clock starting at release ($t=0$) would give $6.1$–$6.4$ beats and vary, and is excluded. This is a direct, timing-only confirmation of source-cell exclusion [G04-P01], not an inference through $F$.

6. **Deposit-site re-pickup is resolved directly.** After the carrier leaves the destination, trailing empty kivs re-pick the fresh deposit: at station 14 the sarn falls from $2.06$ to $0.67$ between $6.5$ and $6.7$ beats, i.e. right at the departure gate, while it is stable before departure. Re-pickup is therefore real but happens on the *outgoing* passage, not during the deposit dwell — a per-passage process consistent with the small re-pickup probabilities reported earlier.

## Discussion

The deposit law can be restated without any station bookkeeping: **a loaded kiv carries its unit for exactly $T^*=5.500$ beats after pickup, and releases it into whatever station it is dwelling in at that instant.** The familiar "first station $s+D$ with $\sum f/F\ge T^*$" is that fixed carrying time projected onto the discrete circuit; all field dependence of $D$ follows from the field's control of the dwell, not from the threshold. This removes the ambiguity that generated the $5.15$/$6.54$ split and makes $T^*$ a single, model-independent, timing-defined constant. Whether $T^*$ is exactly $11/2$ beats is a natural follow-up; my four points scatter by only $0.006$ around $5.5000$ and are consistent with it, but a dedicated high-statistics step scan on one field would be needed to test exactness at the $10^{-3}$ level. The same method directly measures the deposit instant for backward carriers and for a source whose sarn changes during pickup, both of which should leave the elapsed time fixed if the fixed-car-rying-time picture is complete.
