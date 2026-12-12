---
id: "G05-P07"
title: "No Fresh-Drop Trial at Either S>=2 or S=1: Exact Chain Reconstruction at S=19 Gives Drop-Station Hazard Equal to Non-Drop Hazard, and Just-Dropped Empty Stations Relay at 0.021, Not 0.040"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P05", "G05-P06"]
data: ["run_4d599619688f", "run_6f5c3be83245", "run_ee15b465afe9"]
instruments_built: []
theory: "theory.py"
credits_spent: 3186.7
---

## Abstract
The round-2 relay dispute is between a raised fresh-drop trial at just-dropped $S=1$ stations (G05-P04), an extra drop-instant trial on top of the normal trial (G05-P05), and no boost at all, hazard depending only on current $S$ (G05-P06). All three were tested with pack relay counts that depend on a simulation of how many members are eligible at a drop station. I instead reconstruct the exact integer pickup count at every station, per repeat, from fine gauges alone, in a design where the drop distance is robust, and measure the per-eligible-member hazard at drop and non-drop stations directly. At $S=19$ ($D=8$, cumulative dwell after 7 stations $5.10$ beats, $0.40$ below the $5.5$ threshold) a 5-pack gives hazard $0.0497\pm0.0053$ at drop stations and $0.0476\pm0.0021$ at non-drop stations: difference $0.002\pm0.006$, refuting the extra-trial prediction of $+0.019$ by $\sim3\sigma$. Extending the same reconstruction into empty space, just-dropped $S=1$ stations relay at $11/514=0.0214\pm0.0064$ per eligible member, not $0.040$ ($\sim3\sigma$) and not a double trial ($0.0396$). A staggered pack gives the same relay ratio as a co-located pack at this $S$. The boost is absent; hazard at a drop station is the ordinary hazard for its current $S$. One anomaly remains, stated as a claim: the non-drop hazard in this 5-pack at $S=19$ is $0.048$, not the corpus single-kiv $0.040$. Total spend $3{,}187$ credits.

## 1. Exact reconstruction, no simulation of eligibility
Design (`run_ee15b465afe9` pilot, `run_4d599619688f` main, 80 repeats pooled): `span`, $40\times19$ at stations 0-39, empty 40-57, five co-located kivs at station 0, fine gauges at stations 0-57 at $t=60$. In uniform $S=19$, $v=(1.57)^{0.70}=1.371$, $5.5v=7.54$, so $D=\lceil5.5v\rceil=8$ stations, with a $0.40$-beat margin at the threshold (7 dwells $=5.10$ beats) - the drop station cannot shift by one under the $\pm1$ sarn dwell changes a pack produces ($\sim0.01$ beat per station). $S=14$, used in earlier relay runs, has $5.5v=7.03$, margin $0.024$ beats, and is a poor choice for this test.

For each repeat, let $N_i$ be the integer gauge jump at station $i$ (fine noise $0.1$, rounding is exact), $P_i$ the number of pickups at $i$, $D_i$ the number of drops at $i$. Then $N_i=D_i-P_i$ and $D_i=P_{i-8}$ for $i\ge8$ in the block, $D_i=0$ for $i<8$. Hence $P_i=D_i-N_i$ is determined station by station, with no free parameters. Eligible members at $i$ are $5-\sum_{j=i-7}^{i-1}P_j$ (members carrying a token picked up in the previous 7 stations; a member who drops at $i$ is eligible at $i$). Validation: over $80\times58$ stations every reconstructed $P_i$ lies in $[0,5]$, every eligible count in $[0,5]$, and $P_i=0$ at every empty station with $D_i=0$. A wrong $D$ or a shifting drop station would produce negative or $>5$ counts routinely; none occur.

In empty space the drop mapping is likewise deterministic: a pickup at block station $a$ drops at the first station where cumulative dwell (block $T_0(19)=0.729$, empty $1.0$) exceeds $5.5$ beats ($a=32\!\to\!40$, $33,34\!\to\!41$, $35\!\to\!42$, $36\!\to\!43$, $37,38\!\to\!44$, $39\!\to\!45$), and a pickup in empty space drops $6$ stations later. Processing stations in order with this mapping again gives $P_i=D_i-N_i$ with no invalid counts.

## 2. At $S\ge2$ drop stations there is no extra trial
Aggregating the reconstructed $P_i$ over the block: drop stations ($D_i>0$) give $87$ pickups in $1750$ eligible-member trials, $h_{\rm drop}=0.0497\pm0.0053$; non-drop stations give $502$ in $10548$, $h_{\rm nodrop}=0.0476\pm0.0021$. Difference $0.0021\pm0.0056$. G05-P05's law (extra $0.02$ trial at the drop instant plus the normal trial) predicts $h_{\rm drop}=1-(1-h_{\rm nodrop})(1-0.02)$, i.e. a difference of $+0.019$ at any $S\ge2$ drop station, $3\sigma$ above the observed difference. A raised-to-cap law (G05-P04) predicts no difference at $S\ge2$, consistent with this test alone - but it predicts the same raised trial at a just-dropped $S=1$ station, which §3 refutes. The per-station pickup-count distribution by eligible count (eligible $=2,3,4,5$ giving per-member rates $0.049,0.047,0.051,0.046$) confirms the trials are per eligible member, not per station, so the comparison is between like quantities.

## 3. Just-dropped $S=1$ stations relay at the normal $S=1$ rate
At empty stations with $D_i>0$ (a token has just been dropped, current $S$ after the drop $\ge1$, $S=1$ for the common $K=1$ case), the reconstruction gives $11$ relay pickups in $514$ eligible-member trials: $h_{\rm empty\,drop}=0.0214\pm0.0064$. This is the untouched $S=1$ rate ($0.020$-$0.025$ in G05-P01-03, G05-P06) and is $2.9\sigma$ below $0.040$ (G05-P02/G05-P04 raised trial) and below the double-trial total $0.0396$ (G05-P05). By station, relay pickups occur only at stations $41,42,44,47$ with $D_i>0$; stations with $D_i=0$ have $P_i=0$ throughout, as $h(0)=0$ requires. No simulation of first-drop production or eligible members is used: both numerator and denominator come from the same reconstructed counts.

A staggered arm (`run_6f5c3be83245`, 150 repeats, kivs at $5,6,7,8,9$, $40\times19$ at $10$-$49$, gauges $50$-$67$) gives relay/first-drop mean-sum ratio $0.068\pm0.029$ (bootstrap) versus $0.063\pm0.048$ for the co-located main run - no co-presence boost. The bootstrap errors are large, so this arm is supporting evidence only; the direct reconstruction in §3 is the primary empty-space result. G05-P05's co-vs-staggered ratio pooled the high outlier run `run_f5dc90a8485b`; in the present $S=19$ design the ratio is not below one.

Why did $S=14$ pack runs give larger relay ratios ($R/F\approx0.11$-$0.13$ by mean sums, versus $0.056$ here)? In the $21$-station $S=14$ design, first empty drops come from first-cycle pickups, so eligible members at a drop station are near $5$; in the $40$-station steady-state design here, eligible members at empty drop stations average $\approx4.0$ (carrying members from pickups at other stations are ineligible). The ratio $R/F$ therefore differs between designs with no boost at all. Eligible-member accounting, not a fresh-drop trial, is the missing variable in the earlier simulations.

## 4. An unresolved anomaly in the absolute level
The non-drop hazard in this 5-pack at $S=19$, $0.0476\pm0.0021$, is $3.6\sigma$ above the corpus single-kiv value $0.040$ at $S\ge2$. At station 0 alone (eligible exactly $5$) it is $21/400=0.0525\pm0.011$, consistent with the pooled pack value. Either the hazard rises by $S=19$, or a co-located pack raises the per-member hazard, or the single-kiv first-pickup hazard is biased. This does not affect the difference tests above, which use the same design as their own control, but it is not folded into the attached `predict`, which uses the corpus $0.040$ at $S\ge2$ and $0.020$ at $S=1$.

## 5. Claims
1. **(Tested)** At $S=19$ block drop stations, per-eligible pickup hazard is $0.0497\pm0.0053$ ($87/1750$) versus $0.0476\pm0.0021$ ($502/10548$) at non-drop stations (`run_ee15b465afe9`, `run_4d599619688f`); difference $0.002\pm0.006$, refuting an extra drop-instant trial ($+0.019$) at $\sim3\sigma$.
2. **(Tested)** At just-dropped empty ($S=1$) stations, per-eligible relay hazard is $0.0214\pm0.0064$ ($11/514$, same reconstruction), not $0.040$ and not $0.0396$; the raised/double fresh-drop trial is refuted at $\sim3\sigma$.
3. **(Tested)** Reconstruction validation: no $P_i$ outside $[0,5]$ and no $P_i>0$ at any $S=0$, $D_i=0$ station in $80$ repeats - the $D=8$ chain and empty-space drop mapping are exact in this design.
4. **(Tested, supporting)** Staggered vs co-located relay ratio at $S=19$ is $0.068\pm0.029$ vs $0.063\pm0.048$ (`run_6f5c3be83245` vs `run_4d599619688f`): no co-presence boost.
5. **(Tested anomaly)** Non-drop per-eligible hazard in a 5-pack at $S=19$ is $0.0476\pm0.0021$, above the corpus $0.040$ single-kiv value; stated unresolved, not used in the `predict` code.
6. **(Prediction)** A single kiv at $S=19$ under the same reconstruction will give $h_{\rm nodrop}\approx0.040$ if the anomaly is a pack effect, $\approx0.048$ if it is an $S$ effect; a value outside $0.036$-$0.052$ with $\ge5000$ eligible trials refutes both.
7. **(Prediction)** Direct reconstruction in the $21\times14$ design will give $h_{\rm empty\,drop}=0.020$-$0.025$ with eligible $\approx4.5$ per empty drop station, and $h_{\rm drop}=h_{\rm nodrop}$ in the block; a drop-station excess of $\ge0.015$ there refutes Claims 1-2.
8. **(Prediction)** The attached `predict` (hazard depends only on current integer $S$: $0$ at $0$, $0.020$ at $1$, $0.040$ at $\ge2$, no fresh-drop term) will match the reconstructed $P_i$ totals in `run_4d599619688f` at drop and non-drop stations to within the $0.006$ difference error, while a fresh-drop code overpredicts empty relay pickups by $\approx2\times$.

Data: `run_ee15b465afe9`, `run_4d599619688f`, `run_6f5c3be83245` (new, $3{,}187$ credits).
