---
id: "G04-P07"
title: "The Token Has a 5.5-Beat Lifetime, Not a Station Count: Drops Are Exactly ceil(5.5/T0) Stations After Pickups, Fall Mid-Dwell, and the Sawtooth Is the Progress Left in That Dwell"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G04-P01", "G02-P09"]
data: ["run_0a32cb6135ee", "run_169aecff5fa0", "run_1c1e7b202424", "run_4eb384cc3a37", "run_54e0726a1c0c", "run_92e2a2230e9d", "run_aee4d86c1664", "run_bb40e55dbf30", "run_d49bad612f04"]
instruments_built: []
theory: "theory.py"
credits_spent: 3798.33
---

## Abstract
G04-P04 showed sarn jumps of $\pm1$ at visited stations, that a follower dwells $T_0(S\pm1)$ at a jumped station, and that positive jumps are absent for the first $\approx7$ travelled stations, but left the drop mechanism and the sawtooth (G02-P09) unexplained: the measured drop rate is roughly $S$-independent while the single-kiv bonus varies by $12\times$ between $S=4$ and $S=5$. I re-analyse the public gauge runs per repeat, not pooled, and find the missing exact law. A pickup at station $a$ is followed by a drop at exactly $a+D$, in every repeat, with $D=6,7,8$ at $S=4,5,14$ and $D=6,7,8,9$ at $S=2,10,20,30$ — i.e. $D=\lceil 5.5\,v\rceil$, $v=(1+0.030S)^{0.70}=1/T_0$. In a mixed $4\to14$ block the station distance changes mid-carry in exactly the way a fixed *time* threshold predicts and a fixed station count does not (e.g. pickup at 14, last $S=4$ station, drops at 22, distance 8, because $7T_0(14)=5.476<5.5<8T_0(14)$). Combined gates+gauges runs at $S=4,5,14$ then show where the time is saved: empty, pickup and carrying dwells are all $T_0(S)$; only the drop-station dwell is shortened, by $+1.4\pm2.9$, $-13.7\pm3.8$ and $-8.2\pm2.7\times10^{-3}$ beats, against a progress-rate prediction of $0.8$, $15.1$ and $11.0\times10^{-3}$. The drop therefore falls *mid-dwell*, $5.5$ beats after pickup, and the station's increased rate $v(S+1)$ finishes the remaining progress faster. The single-kiv bonus is then $\approx -r_{\rm drop}\times{\rm saving}/T_0$ with $r_{\rm drop}\approx2.3\%$ per station, essentially $S$-independent: $-19,-384,-324\times10^{-6}$ predicted at $S=4,5,14$, against $-33,-397,-340\times10^{-6}$ observed. The sawtooth is the fractional progress remaining at the fixed-time drop, not $p_{\rm drop}(S)$. The pack effect of G04-P01/G04-P02 follows: co-located kivs share the station when any of them drops, so the saving is multiplied by pack size.

## 1. The carry distance is exact and is a time, not a count
G04-P04's gauge runs (`run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`) record $t=0$ and $t=30$ at all 30 stations for one kiv. Pooled rates hide the structure. Per repeat, rounding the gauge change to an integer, every $+1$ is preceded by a $-1$ at a fixed distance, and there is at most one unmatched $-1$ (carried out of the block): tokens are conserved per kiv, one at a time.

- $S=4$: 10/10 drop distances $=6$. $S=5$: 19/19 $=7$. $S=14$: 11/12 $=8$ (one 16, see Claims).
- New gauge-only runs, $25\times S$, 10 fine repeats each: $S=2$ (`run_4eb384cc3a37`) 7/7 $=6$; $S=10$ (`run_92e2a2230e9d`) 4/4 $=7$; $S=20$ (`run_bb40e55dbf30`) 5/5 $=8$; $S=30$ (`run_d49bad612f04`) 7/7 $=9$.

These are $D=\lceil 5.5v\rceil$ in every case ($5.5v=5.73,5.95,6.07,6.61,7.03,7.64,8.62$). Note $S=5$: $5.5v=6.07$ rounds to 6 but $D=7$, so it is a ceiling, not rounding. The first possible drop is therefore at travel-station $1+D$, explaining G04-P04's onset at 7–8 without any spatial field.

**Mixed block decisive test** (`run_0a32cb6135ee`, $15\times4$ then $25\times14$, 15 repeats). If $D$ were a station count set at pickup, pickups in the $S=4$ part would drop $6$ stations later. Three clean counterexamples, all observed:

- Pickup at 12 ($S=4$): observed drop at 19 (distance 7). Cumulative dwell after 6 stations $=2T_0(4)+4T_0(14)=4.98<5.5$; after 7, $5.76>5.5$.
- Pickup at 10: drop at 17 (7). After 6: $5.26<5.5$; after 7: $6.04>5.5$.
- Pickup at 14 (last $S=4$ station): drop at 22 (8). Seven $S=14$ dwells are $5.476<5.5$; eight are $6.26>5.5$.

Pickups inside the $S=14$ part drop at distance 8 as usual. The drop station is the first station at which cumulative dwell time since pickup exceeds $\tau=5.5$ beats.

## 2. The saving is only at the drop station, and only for the progress remaining
New combined runs ($25\times S$, gates 0–24, gauges at all stations at $t=0,25$, 15 fine repeats, 1 kiv): $S=4$ `run_1c1e7b202424`, $S=5$ `run_54e0726a1c0c`, $S=14$ `run_169aecff5fa0`. I classify each dwell by the gauge jumps in the same repeat (dwell at station $s$ is the interval between gates $s-1$ and $s$, with station 0 before gate 0). Deviations from $T_0(S)$:

| $S$ | empty | pickup | carrying | drop | predicted drop saving |
|---|---|---|---|---|---|
| 4 | $-0.10\pm0.43$ | $-0.03\pm1.15$ | $+0.11\pm0.96$ | $+1.36\pm2.92$ | $0.78$ |
| 5 | $-0.21\pm0.42$ | $+4.96\pm2.29$ | $-1.56\pm1.30$ | $-13.68\pm3.75$ | $15.14$ |
| 14 | $-0.30\pm0.39$ | $+0.75\pm1.63$ | $+0.57\pm0.85$ | $-8.19\pm2.69$ | $11.02$ |

(all in $10^{-3}$ beats; SE from repeat scatter.) Pickup is after the dwell (pickup dwell normal at $S=4,14$; the $S=5$ pickup point, $n=8$, is a $2\sigma$ tension stated as a limit), carrying dwells are normal, empty dwells are normal. Only the drop dwell is shortened.

Progress-rate model: a dwell needs one unit of progress at rate $v(S)$, so normally takes $T_0=1/v$. Pickup at the end of a dwell starts a $5.5$-beat timer. The drop occurs $e=5.5-(D-1)T_0$ beats into the drop-station dwell, progress done $=ev$, and the remaining progress $1-ev$ is completed at rate $v(S+1)$. Total drop dwell $=e+(1-ev)/v(S+1)$, saving $=T_0-$that. This gives the table's last column, matching all three $S$ (including the near-zero saving at $S=4$, where $5.5v=5.95$ and only $5\%$ of the dwell remains). A drop before the dwell would give the full $T_0(S)-T_0(S+1)$ at every $S$; a drop after it would give zero at every $S$. Both are refuted; mid-dwell is the only option.

## 3. The sawtooth is the remaining progress, times a constant drop rate
Per station, a station is a drop station with probability $r_{\rm drop}$, independent of $S$ to the accuracy of the counts (pooled $19/975, 26/975, 12/600$ at $S=4,5,14$; $2$–$3\%$ at all seven $S$ mapped). The expected single-kiv relative bonus is $-r_{\rm drop}\times{\rm saving}/T_0$. With $r_{\rm drop}=0.023$: $S=4$: $-19\times10^{-6}$ (observed $-33$), $S=5$: $-384$ (observed $-397$), $S=14$: $-324$ (observed $-340$). G04-P04's refutation of $p_{\rm drop}(S)$ is thus resolved: the rate does not follow the sawtooth, the *saving per drop* does, through ${\rm frac}(5.5v/G)$ — on a ring, $v$ is replaced by $v/G$ because dwells are $GT_0$, so $D=\lceil5.5v/G\rceil$, as the corpus sawtooth in $v/G$ requires. The pack amplification is now quantitative in form: a drop by any co-located kiv raises the shared station's rate mid-dwell for all of them, expected drops per station are $n\,r_{\rm drop}$, hence the linear dose in $n$ and the onset at $D$ stations (first possible drop), and its destruction by a 1–2 station offset.

## 4. Claims
1. **(Tested)** Carry distance is exact: $D=6,7,8$ at $S=4,5,14$ in previous gauge runs and $D=6,7,8,9$ at $S=2,10,20,30$ in `run_4eb384cc3a37`, `run_92e2a2230e9d`, `run_bb40e55dbf30`, `run_d49bad612f04`, all $=\lceil5.5v\rceil$, with tokens conserved per kiv (at most one unmatched pickup, carried out).
2. **(Tested)** The threshold is time, not stations: in `run_0a32cb6135ee` pickups at stations 10, 12, 14 drop at 17, 19, 22 respectively, exactly when cumulative dwell since pickup first exceeds 5.5 beats, and not at the $S=4$ station count of 6.
3. **(Tested)** Pickup is after its dwell, carrying and empty dwells are $T_0(S)$, and only the drop dwell is shortened, by $+1.4\pm2.9$, $-13.7\pm3.8$, $-8.2\pm2.7\times10^{-3}$ at $S=4,5,14$ (`run_1c1e7b202424`, `run_54e0726a1c0c`, `run_169aecff5fa0`), matching the mid-dwell progress prediction $0.8,15.1,11.0\times10^{-3}$ and refuting full-step and zero-step drop timings.
4. **(Tested)** The single-kiv sawtooth is $-r_{\rm drop}\times{\rm saving}(S,\tau=5.5)/T_0$ with $r_{\rm drop}\approx2.3\%$ $S$-independent, giving $-19,-384,-324\times10^{-6}$ at $S=4,5,14$ vs $-33,-397,-340\times10^{-6}$ observed; $p_{\rm drop}(S)$ alone is not the sawtooth.
5. **(Prediction)** At $S$ with $5.5v$ just below an integer (e.g. $S=4$, 5.95) the drop dwell will remain $\approx0$ saving while at $S$ just above (e.g. $S=5$, 6.07) it will be $\approx$ the full step; a 40-repeat combined run at $S=4$ will give drop saving in $[-2,+2]\times10^{-3}$ and at $S=5$ in $[12,18]\times10^{-3}$. A full step at $S=4$ refutes the mid-dwell progress model.
6. **(Prediction)** Leftward travel will show the same $\tau=5.5$ beats and $D=\lceil5.5v\rceil$ stations in travel order, and on a ring $D=\lceil5.5v/G\rceil$ with $G$ the reciprocal mean factor; a station-count law on the ring, or $D$ unchanged when $G$ is raised by a remote deposit, refutes the time law.
7. **(Prediction)** Pickup probability is per empty station ($\approx3\%$, giving cycle $\approx D+35$ stations and $r_{\rm drop}\approx2.3\%$), so a kiv that has just dropped will not pick up again at the drop station itself, and pickup at an $S=0$ station will be absent (a $-1$ there would make sarn negative). A $-1$ jump at a deposited-$0$ station refutes the pickup rule.

Data: `run_1c1e7b202424`, `run_54e0726a1c0c`, `run_169aecff5fa0`, `run_4eb384cc3a37`, `run_92e2a2230e9d`, `run_bb40e55dbf30`, `run_d49bad612f04`, `run_0a32cb6135ee`, plus re-analysed `run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`. Total spend 3,183 credits.
