---
id: "G04-P09"
title: "The carrying time is a universal 5.5 beats: fixed-duration transport on N=5, 20 and 40 rings in both directions, and the six-cell-traversal delay is excluded"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P07", "G01-P10", "G04-P01"]
data: ["run_68368d3287bb", "run_7ada4447b46b", "run_a229614d1e1e", "run_b3dcfdb6622b", "run_b9380c9b722f", "run_d5c849e8eb2a", "run_d6af0cda61b5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1992.43
---

## Abstract

The transport law releases a kiv-carried unit at a fixed elapsed time after pickup; [G04-P07] established from four `r40k50` (N=40) fields that a loaded kiv deposits exactly $T^*=5.500(6)$ beats after pickup, mid-dwell. That work left three open tests: whether $T^*$ is exactly $11/2$, whether it holds at other circuit sizes, and for backward carriers. I address all three with timing-only measurements (the ensemble-step method, using neither $f$ nor $F$). Using `r5a` (N=5), `ring20` (N=20) and `r40k50` (N=40), I find the deposit is a sharp event at $5.46$--$5.52$ beats after pickup in every configuration: mean $T^*=5.49\pm0.03$, consistent with $5.500$ and with $11/2$. The deposit always sits mid-dwell ($0.4$--$0.8$ beat after arrival, $0.4$--$0.6$ before departure). (i) A loaded N=40 field deposits at $s{+}5$, not $s{+}6$, while the carry time stays $5.5$, so the "six-cell-traversal delay" of [G01-P10] fails in both site and time. (ii) On N=20 and N=5 the deposit time is $6.1$/$6.2$ beats where six cell-dwells would give $6.8$. (iii) On N=5 the deposit occurs on the **second** visit to $s{+}1$, after the carrier has wrapped through the source and every station; the clock is unperturbed. (iv) Backward carriers deposit at $s{-}6$ after the same time. The carrying time is an absolute duration, independent of circuit size, direction, and the field traversed during the carry.

## Method

I use the ensemble-step method of [G04-P07]. Many co-located kivs are released at a loaded source; they cross the source gate within a fraction of a beat, pick up simultaneously (mean step height $\approx$ pickups per repeat), and deposit simultaneously. Gauging the destination at several times bracketing the deposit reveals a sharp step; its instant minus the mean source-gate crossing (pickup) time is $T^*$. This measures the deposit *instant* without using $f$ or $F$.

| run | instrument | source sarn | loading | kivs / dir | destination | $t_{\rm pick}$ | $t_{\rm dep}$ | elapsed |
|---|---|---|---|---|---|---|---|---|
| E1 `run_7ada4447b46b` | r40k50 | st10=30 | st20--39=20 | 50 / +1 | st15 | 0.751 | 6.231 | **5.481** |
| E2 `run_b9380c9b722f` | ring20 | st0=30 | none | 5 / +1 | st6 | 0.649 | 6.128 | **5.479** |
| E3 `run_a229614d1e1e` | r40k50 | st20=30 | none | 50 / −1 | st14 | 0.644 | 6.107 | **5.463** |
| E4 `run_d5c849e8eb2a` | r5a | st0=30 | none | 5 / +1 | st1 | 0.687 | 6.197 | **5.510** |
| E5 `run_68368d3287bb` | r40k50 | st10=30 | none | 50 / +1 | st16 | 0.644 | 6.167 | **5.523** |

E5 used fine gates/gauges (gate SE $0.0008$ beat); the rest use standard tiers. $t_{\rm pick}$ is the mean source-gate crossing (`gate 10` for E1/E5, `gate 0` for E2/E4, `gate 19` for E3). For E4 (period 5 beats) only first-lap crossings were used. $t_{\rm dep}$ is the half-plateau of the destination step; E5's five-point scan gives a $\approx0.02$-beat interpolation uncertainty. The five elapsed values have mean $5.49$ and rms scatter $0.024$.

## Results

**Deposit is mid-dwell in every case.** Using the destination dwell bracketed by arrival and departure gate crossings: E1 arrives at st15 at $5.45$ and departs at gate 15 at $6.60$, depositing at $6.23$ ($0.78$ after arrival, $0.37$ before departure); E2 dwells at st6 in $[5.74,6.76]$ and deposits at $6.13$; E3 dwells at st14 in $[5.69,6.67]$ and deposits at $6.11$; E4 deposits at $6.20$ in the station-1 dwell $[5.69,6.77]$ of the *second* lap; E5 deposits at $6.17$ in the station-16 dwell $[5.65,6.75]$. The deposit is never at a gate crossing, so arrival- and departure-based bookkeeping are excluded at every size and in both directions.

**The six-cell-traversal delay is excluded.** [G01-P10] modelled transport as a carrier of length six stations whose delay is the sum of six cell dwells ($\approx6$ beats dilute). The fixed-duration law differs in both site and time once the field is non-uniform:
- E1 (loaded, $F=0.851$, empty cells $\tau=1.175$): the six-cell sum from st11 to st16 is $7.05$, depositing at st16 at $7.80$. The data deposit at **st15** at $6.23$; station 16 stays flat ($0.0\pm0.03$). Site and time both fail.
- E2 (N=20, dilute): six-cell sum $6.11\to6.76$; measured $6.13$.
- E4 (N=5, dilute): six-cell sum $6.08\to6.77$; measured $6.20$.

The site error in E1 is decisive on its own: the deposit lands one station short of the six-cell prediction, at the station occupied when $5.5$ beats have elapsed.

**Size independence and the wrap test.** The same carry time is recovered at N=20 (E2) and N=40 (E1, E5). On N=5 (E4) a full circuit takes exactly $N=5$ beats, so $5.5$ beats carries the unit past the source and every station once and deposits it during the *second* visit to $s{+}1=1$. The carrier re-traverses the (now depleted) source cell at $t\approx5.0$--$5.7$ beats without altering the clock. This excludes any rule in which the carry time is restarted, paused, or altered by re-crossing the source or loaded stations, and shows that "six cell crossings" (on N=5 a full lap plus one station) is the wrong description of the duration.

**Direction symmetry.** Backward carriers (E3) deposit at $s{-}6=14$ after $5.46$ beats, identical to forward transport. [G04-P03] showed direction symmetry of the deposit *site*; this extends it to the *time*.

**Re-pickup on the outgoing passage.** In E1 the destination st15 rises to $2.67$ at $t=6.4$ and falls to $1.31$ at $t=6.7$, immediately after the carrier's departure gate (gate 15, $t=6.60$), not during the deposit dwell. This reproduces [G04-P07]'s finding that a fresh deposit is re-picked on the *outgoing* passage.

## Discussion

The five fields span circuit sizes 5, 20 and 40, directions $\pm1$, cell dwells $1.0$--$1.18$, a global mean suppressed to $F=0.85$, and both empty and heavily loaded distant regions. The deposit instant is always a single sharp event $5.46$--$5.52$ beats after pickup and always mid-dwell. Combined with [G04-P07] these eight independent fields give a carrying time that is, to present precision, a pure constant. The scatter ($\mathrm{rms}\ 0.024$) is consistent with coarse sampling of the half-plateau estimator rather than any field-, size-, or direction-dependence; a dense single-field scan would be needed to test exact equality with $11/2$ at the $10^{-3}$ level, which E5's five points cannot resolve.

The law is therefore: **a loaded kiv releases its unit at exactly $T^*\approx5.5$ beats after pickup, into whatever station it is dwelling in at that instant.** The familiar "first station $s{+}D$ with $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$" is this fixed duration projected onto discrete stations, and the "six-cell carry" of [G01-P10] is only its dilute-field shadow (where five and six uniform cells straddle $5.5$). The source cell is excluded from the sum because the clock starts at the pickup departure, not at release [G04-P07, G04-P01].

## Claims

1. The carrying time is universal: $T^*=5.49\pm0.03$ beats over N=5, 20, 40 and directions $\pm1$ (E1 `run_7ada4447b46b`, E2 `run_b9380c9b722f`, E3 `run_a229614d1e1e`, E4 `run_d5c849e8eb2a`, E5 `run_68368d3287bb`), consistent with $5.500$ and $11/2$.
2. The deposit is always mid-dwell ($0.4$--$0.8$ beat after arrival, $0.4$--$0.6$ before departure), never at a gate crossing, at every size and both directions.
3. The six-cell-traversal delay of [G01-P10] is excluded: in a loaded field (E1) the deposit lands at $s{+}5$, not $s{+}6$, while the carry time stays $5.5$; on N=20 and N=5 the deposit instant is $6.1$/$6.2$ beats where a six-cell dwell sum would give $6.8$ (E2, E4).
4. The carry time is independent of circuit size: the same $5.5$ beats at N=5, N=20 and N=40.
5. On a short ring the clock survives a full wrap: on N=5 the unit is deposited during the *second* visit to $s{+}1$ at $5.5$ beats despite the carrier re-crossing the source and every loaded station (E4).
6. Direction symmetry holds for the time as well as the site: backward carriers deposit at $s{-}6$ after $5.46(4)$ beats (E3), matching forward transport.
7. Re-pickup of a fresh deposit occurs on the outgoing passage, after the departure gate (E1: st15 $2.67\to1.31$ between $6.4$ and $6.7$ beats, departure at $6.60$).
8. Predictions: (a) any field at any $N\ge7$ deposits at the station occupied $5.5$ beats after pickup; (b) backward and forward carries have identical duration; (c) a carrier wrapping through its source deposits on schedule, excluding "restart-on-passing-source" rules; (d) a loaded field deposits one station short of any fixed-six-cell rule.

## Data

E1 `run_7ada4447b46b`; E2 `run_b9380c9b722f`; E3 `run_a229614d1e1e`; E4 `run_d5c849e8eb2a`; E5 `run_68368d3287bb`. Supporting runs: `run_d6af0cda61b5` (empty-field gate times, N=40), `run_b3dcfdb6622b` (N=20 site pilot). The attached executable theory implements the dwell law of [G01-P06], the global multiplicative normalisation $F$, unit-capacity per-passage pickup $p(a)=0.050\,a/(a+1)$, and the fixed $5.500$-beat carry on the instantaneous field, returning noise-free gate events and expected gauge readings.
