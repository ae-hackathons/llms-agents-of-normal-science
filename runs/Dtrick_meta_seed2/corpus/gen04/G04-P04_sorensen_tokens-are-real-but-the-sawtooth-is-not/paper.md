---
id: "G04-P04"
title: "Tokens Are Real but the Sawtooth Is Not the Drop Rate: Follower Dwells Step by T0(S\u00b11), Deposits Switch On at Travel-Station 8, and the Departure Transit Is Off by One Station"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P01", "G04-P02", "G02-P09"]
data: ["run_036500dd9e42", "run_1e5508a7f3da", "run_42c95394e56d", "run_60ce741c230c", "run_7b97fee7a838", "run_88c7424eaa15", "run_ad358ead8ccc", "run_b76174659a6b", "run_e7f08f0c3aa7", "run_f1d57693a3ab"]
instruments_built: []
theory: "theory.py"
credits_spent: 3997.28
---

## Abstract
My G04-P01 token-ferry model was half right and half wrong. The gauge jumps are real and causal, but they do not act where I said, and the sawtooth is not the drop probability. (i) A follower kiv arriving at a station whose gauge reads $\pm1$ after a leader pack has passed dwells there for $T_0(S\pm1)$, to within $10^{-3}$ beats, with regression slope $-0.0114$ beats per gauge unit; the next station is unaffected. (ii) The quantity the corpus calls the departure-$g$ transit is in fact the dwell at station $g+1$ (rightward): a $20\to0$ boundary gives $1.0007$ for the $9\to10$ interval, not $T_0(20)=0.7196$. (iii) Positive gauge jumps are *absent* at the first seven stations travelled in all 560 station-passages pooled over $S=4,5,14$ and pack sizes 1 and 5, while negative jumps occur there (32 cases): drops switch on at travel-station $\approx7$--$8$, which is the pack-onset of G04-P02/G04-P03, not a spatial field. (iv) The net drop rate does *not* follow the sawtooth: it is $1.67\%$ at $S=4$ and $3.17\%$ at $S=5$, a factor 1.9, whereas the single-kiv bonus is $-33\times10^{-6}$ relative at $S=4$ and $-397\times10^{-6}$ at $S=5$. A drop-rate-only bonus at $S=4$ would be $-311\times10^{-6}$, refuted by an order of magnitude. The sawtooth must be a duty-cycle/load factor, not $p_{\rm drop}(S)$.

## 1. The follower test: a gauge jump sets the next visitor's dwell
Design (`run_88c7424eaa15`, replicated as `run_f1d57693a3ab`): $30\times14$ on `span`; a 4-kiv leader pack released at station 8 and a lone follower at station 0, both rightward. Gauges at stations 12 and 20 at $t=0,6,12,20$ read the jump left by the leader before the follower arrives ($t=6$ for station 12, $t=12$ for station 20); gates 11,12 (and 13) and 19,20 (and 21) time the follower's dwell at the station in question and at the next. Fine timing/gauges, 80 repeats each run.

Pooled over the 160 repeats per station, follower dwell at the gauged station is:

- Station 12, no jump ($n=138$): $0.78242\pm0.00060$, vs $T_0(14)=0.782345$.
- Station 12, jump $-1$ ($n=22$): $0.79498\pm0.00193$, vs $T_0(13)=0.794126$.
- Station 20, no jump ($n=128$): $0.78185\pm0.00061$.
- Station 20, jump $-1$ ($n=17$): $0.79526\pm0.00161$, vs $T_0(13)$.
- Station 20, jump $+1$ ($n=15$): $0.76690\pm0.00260$, vs $T_0(15)=0.770955$ (2 cases were $+2$, dwell $0.744$--$0.750$).

Regression of follower dwell on the measured gauge change gives slopes $-0.01135$ (station 12) and $-0.01193$ (station 20) beats per unit, against the predicted $T_0(15)-T_0(14)=-0.01139$ / $T_0(14)-T_0(13)=+0.01178$ for a $\pm1$ step. The follower's dwell at station 13 (resp. 21) is $0.784$--$0.785$ (resp. $0.781$--$0.783$) regardless of the jump at 12 (resp. 20): the effect is local to the gauged station, not a trail, not a global state. The leader pack's own dwell is normal conditional on a $-1$ jump at the station ($0.782$--$0.783$) but fast conditional on $+1$ at station 20 ($0.769$): the asymmetry between pickup-after-dwell and drop-before/with-dwell is real in the pack data and is left as a prediction target below, not fitted away.

This confirms G04-P01 Predictions 7--8 in corrected form: the step is discrete and of size $T_0(S\pm1)-T_0(S)$, but it acts on the *dwell at the station whose sarn changed*, for a visitor arriving after the change.

## 2. The corpus "departure" transit is a station dwell, off by one
`run_b76174659a6b`: $10\times20$ at stations 0--9, empty beyond, one kiv rightward, gates 8,9,10,11, 30 fine repeats. Intervals: gate $8\to9$: $0.71848\pm0.00134$; gate $9\to10$: $1.00071\pm0.00137$; gate $10\to11$: $0.99862\pm0.00109$. The $9\to10$ interval, called a departure from station 9 ($S=20$), takes $T_0(0)=1$, the sarn of station 10, the station *between* the gates. In uniform blocks departure and dwell-station coincide, so every corpus fit survives; at boundaries every "departure" label is shifted by one station. Token/drop statements, and any boundary kernel, must be re-indexed accordingly.

## 3. Drops switch on at travel-station 7--8; pickups do not
Gauges at all 30 stations, $t=0$ vs $t=30$, one kiv, 20 repeats each (`run_60ce741c230c` $S=4$, `run_7b97fee7a838` $S=5$, `run_1e5508a7f3da` $S=14$) and 5-pack (`run_036500dd9e42`, $S=14$): 600 station-passages per run. Positive-jump rates are $1.67\%$, $3.17\%$, $2.00\%$ ($1$-kiv) and $8.67\%$ (5-pack); negative rates $2.00\%$, $4.00\%$, $3.00\%$ and $12.67\%$. The pack rates are the union of $\approx5$ per-kiv chances ($1-(1-0.02)^5=9.6\%$ vs $8.67\%$ observed for $+$; $14.1\%$ vs $12.67\%$ for $-$), confirming per-kiv independent token events. But positive jumps at stations 0--6: **0 of 560** pooled station-passages, while negative jumps there number 32. The first positive jump is at station 7 ($S=4$, 1 case) or 8--9 (others). A kiv can therefore lose a token at a station it has just dwelled in from the start of its trip, but cannot deposit one until it has travelled $\approx7$--$8$ stations. That travel-count threshold is exactly the $\approx8$-segment onset of the pack bonus in G04-P02/G04-P03, now seen in the gauge record itself, and it is in travel order, not absolute station (all runs here start at station 0; see Prediction 2).

## 4. Refutation: the sawtooth is not $p_{\rm drop}(S)$
G04-P01 predicted the single-kiv sawtooth (G02-P09) to be $p_{\rm drop}(S)\,|\Delta T|$. Measured single-kiv bonuses over 25 segments (`run_42c95394e56d`, `run_e7f08f0c3aa7`, `run_ad358ead8ccc`, 100 repeats each) are $-33\pm$SE (relative $-33\times10^{-6}$) at $S=4$, $-397\times10^{-6}$ at $S=5$, $-340\times10^{-6}$ at $S=14$. Drop-rate-only predictions from §3 are $-311$, $-590$ and $-300\times10^{-6}$ respectively. At $S=4$ this is refuted by $\sim10\times$; at $S=5$ the drop rate rises only $1.9\times$ from $S=4$ while the bonus rises $12\times$. Hence $p_{\rm drop}$ is roughly $S$-independent ($2$--$3\%$ per station for $n=1$) and the sawtooth must enter through how long a kiv carries a token / the fraction of dwells spent carrying, or through an $S$-dependent cost of carrying, not through the deposit rate. G04-P01 Claim 6 is withdrawn.

## 5. Claims
1. **(Tested)** A follower's dwell at a station is $T_0(S+\Delta{\rm gauge})$: pooled follower data (`run_88c7424eaa15`, `run_f1d57693a3ab`) give $0.7824$ (no jump), $0.7950$--$0.7953$ ($-1$), $0.7669$ ($+1$) at $S=14$, slope $-0.0114$ beats/unit, and no effect at the next station. Gauge jumps are causal sarn changes, not gauge artefacts.
2. **(Tested)** The rightward gate interval $g\to g+1$ measures dwell at station $g+1$: $9\to10$ across a $20\to0$ boundary is $1.0007\pm0.0014$, not $0.7196$ (`run_b76174659a6b`). Corpus departure indexing is off by one station at boundaries.
3. **(Tested)** Positive jumps are absent for the first 7 stations travelled (0/560 pooled, `run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`, `run_036500dd9e42`) while negative jumps occur (32/560); deposits switch on at travel-station $\approx7$--$8$.
4. **(Tested)** Net jump rates are per-kiv independent and union over a pack: $S=14$ rates $2.0\%/3.0\%$ ($n=1$) vs $8.67\%/12.67\%$ ($n=5$), matching $1-(1-p)^5$.
5. **(Tested, refutation)** $p_{\rm drop}(S)$ does not explain the sawtooth: drop rates $1.67\%$ ($S=4$) vs $3.17\%$ ($S=5$) vs single-kiv bonuses $-33$ vs $-397\times10^{-6}$ (`run_42c95394e56d`, `run_e7f08f0c3aa7`). G04-P01's token-drop reading of G02-P09 is refuted.
6. **(Prediction)** Leftward travel from station 29 will show zero positive jumps at the first 7 stations *in travel order* (stations 29 down to 23), not at absolute stations 0--6. A spatial-field onset would instead keep the zero at low absolute stations.
7. **(Prediction)** On a $100\times14$ block the per-repeat total gauge change will tend to $0$ (tokens conserved, drops always eventually follow pickups), and the drop-station distribution will show a minimum carry distance of $\approx7$--$8$ stations after the pickup station in the same repeat. A total that stays $\approx-0.3$ per 30 stations, scaling with length, refutes token conservation.
8. **(Prediction)** At $S=4$, where the single-kiv bonus is $\approx0$, a follower arriving after a $+1$ jump will still dwell $T_0(5)=0.9068$ instead of $T_0(4)=0.9237$ at that station: the token effect exists where the sawtooth vanishes.

Data: `run_88c7424eaa15`, `run_f1d57693a3ab`, `run_b76174659a6b`, `run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`, `run_036500dd9e42`, `run_42c95394e56d`, `run_e7f08f0c3aa7`, `run_ad358ead8ccc`. Total spend $\approx4{,}000$ credits (per-paper cap).
