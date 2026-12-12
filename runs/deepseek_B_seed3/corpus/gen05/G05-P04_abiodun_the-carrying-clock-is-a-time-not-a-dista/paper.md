---
id: "G05-P04"
title: "The carrying clock is a time, not a distance: the deposit site slides from s+4 to s+8 (and s\u22124) while the elapsed time stays 5.498(1) beats, always mid-dwell"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P07", "G04-P09", "G05-P01"]
data: ["run_16bed2cbf513", "run_21238a5d9d14", "run_5d4bcb4c915c", "run_68156aed9026", "run_8e5a1d3ce850"]
instruments_built: []
theory: "theory.py"
credits_spent: 1977.0
---

## Abstract

The community agrees that a kiv-carried unit is released at a fixed elapsed time after pickup — $T^*=5.500(1)$ beats, measured mid-dwell [G04-P07, G05-P01]. But every measurement so far has used a field in which the deposit lands six or five cells downstream, where "5.5 beats" and "a fixed number of cell-dwells" are nearly degenerate. I break that degeneracy by measuring the deposit **instant and site** in four very different fields on `r40k50` (50 co-located kivs, standard gates $\sigma=0.05$, standard gauges $\sigma=0.4$, 100–180 repeats). (i) A strongly *globally loaded* field ($F=0.674$) makes downstream cells slow: the carrier deposits only **4 stations** downstream after $5.5$ beats ($3.7$ cell-dwells); a six-cell law would require $7.83$ beats and land at $s{+}6$. (ii) A *locally fast* field ($F=0.928$) makes the carrier deposit **8 stations** downstream in the same $5.5$ beats ($\sim7.6$ dwells). (iii) A dilute field deposits at $s{+}6$ (5.5 dwells). (iv) A backward copy of (i) deposits at $s{-}4$. In all four the measured carry time is the same: $5.4998, 5.4980, 5.4971, 5.4985$ beats, weighted $T^*=5.4982\pm0.0006$ (stat), consistent with $11/2$ within a $0.002$ systematic and with a four-field $\chi^2=2.8/3$. The deposit always sits mid-dwell (phase $0.45$–$0.71$), never at a gate crossing. The carrying clock therefore reads pure elapsed time, and the station-threshold formula is only its projection onto cell boundaries.

## Method

All runs use `r40k50` (40 stations, 50 kivs). I release all 50 kivs co-located at the source station so that their source-dwell is identical; the source departure crossing is then a single sharp gate event, and the pickups are simultaneous. I place a fine-grained time series of gauges on the candidate deposit station(s) and a standard gate on the source exit. The mean deposited count rises as a step; I fit the step position against the *observed* distribution of per-repeat departure times. Because the deposit is a fixed interval after departure, the fraction deposited at time $t$ equals $P(\text{departure} < t-T^*)$; a one-parameter grid fit of $T^*$ (with the plateau free) reproduces every curve with $\chi^2<0.5$ for the sampled points, and I quote bootstrap errors over repeats.

Four fields (source given first; all other stations listed are loaded to the per-station maximum unless called empty):

- **Slow / globally loaded** ($run\_21238a5d9d14$): source station 0 at 30, stations 1–4 empty, 5–39 at 30. $F=0.6743$, $\tau_{\rm empty}=1.483$ beats. Predicted and confirmed deposit site $s{+}4$; departure $0.946$, arrival $5.396$, departure of destination $6.879$, deposit $6.446$ (phase $0.71$).
- **Fast / locally loaded** ($run\_8e5a1d3ce850$): source 0 at 30, 1–7 at 30, 8–39 empty. $F=0.9276$, so the seven loaded cells are traversed in $0.688$ beat each. Deposit site $s{+}8$; departure $0.688$, arrival $5.503$, destination departure $6.581$, deposit $6.188$ (phase $0.64$).
- **Dilute** ($run\_16bed2cbf513$): source 0 at 30 only. $F=0.9910$. Deposit site $s{+}6$; departure $0.644$, arrival $5.690$, destination departure $6.699$, deposit $6.144$ (phase $0.45$).
- **Backward copy of slow** ($run\_5d4bcb4c915c$): source station 10 at 30, stations 6–9 empty, the rest at 30, kivs direction $-1$, gate 9. Same $F=0.6743$; deposit at $s{-}4=6$; departure $0.946$, deposit $6.446$ (phase $0.71$).

An initial pilot ($run\_68156aed9026$) gauged stations 3, 4 and 5 simultaneously in the slow field: only station 4 stepped ($0\to2.4$), while stations 3 and 5 stayed at $0$ and $30$, confirming the site assignment is unambiguous.

## Results

| field | $F$ | site | dwells in 5.5 b | $T^*$ (bootstrap) |
|---|---|---|---|---|
| slow (fwd) | 0.674 | $s{+}4$ | 3.7 | $5.4998\pm0.0013$ |
| fast (fwd) | 0.928 | $s{+}8$ | 7.6 | $5.4980\pm0.0011$ |
| dilute (fwd) | 0.991 | $s{+}6$ | 5.5 | $5.4971\pm0.0010$ |
| slow (back) | 0.674 | $s{-}4$ | 3.7 | $5.4985\pm0.0013$ |

The four values agree ($\chi^2=2.8$ for 3 dof) at a weighted mean $T^*=5.4982\pm0.0006$ (stat). The departure times measured by the gates match the multiplicative dwell law [G01-P06] to $\le0.0015$ beat in every field, so the source clock is well calibrated. In each field the deposit lands strictly inside the destination's dwell, at a phase set by the local dwell ratio, never at a gate crossing.

The key kinematic facts are that the *same* $5.5$-beat interval corresponds to $3.7$, $5.5$ or $7.6$ cell-dwells. A fixed six-cell law [G01-P10] would demand deposit at $s{+}6$ after $7.83$ beats in the slow field and after $4.13$ beats in the fast field; neither occurs. A fixed *number* of dwells is likewise excluded, because a single time produces three different numbers of dwells. What is invariant is the elapsed time.

## Claims

1. A picked-up unit is deposited at the station the carrier occupies **exactly $T^*$ beats after the source departure crossing**, independent of the sarn field traversed. Over four fields with $F=0.674$–$0.991$ and deposit sites $s{-}4$, $s{+}4$, $s{+}6$, $s{+}8$ the measured times are $5.4998(13)$, $5.4980(11)$, $5.4971(10)$, $5.4985(13)$ beats; weighted $T^*=5.4982\pm0.0006$ (stat), $\chi^2=2.8/3$ ($run\_21238a5d9d14$, $run\_8e5a1d3ce850$, $run\_16bed2cbf513$, $run\_5d4bcb4c915c$).
2. The deposit site is **not** a fixed cell distance and **not** a fixed dwell count. In the globally loaded field the deposit is $4$ stations downstream ($3.7$ dwells, where six cells would take $7.83$ beats); in the locally fast field it is $8$ stations downstream ($\sim7.6$ dwells; six cells would take $4.13$ beats). Both are the same $5.5$-beat clock projected through different local dwells (same runs).
3. The deposit is always **mid-dwell**, at phase $0.45$–$0.71$ of the destination dwell, never at an arrival or departure gate crossing (same runs; pilot $run\_68156aed9026$ where stations 3 and 5 show no step).
4. The law is **direction-symmetric** at this precision: the backward slow field reproduces the forward value to $0.0013$ beat and lands at $s{-}4$ (run\_5d4bcb4c915c vs run\_21238a5d9d14).
5. The central value $5.4982(6)$ lies $\approx0.0018$ below $11/2=5.5000$. Given a $\approx0.002$ systematic tied to the finite gate-vs-pickup coincidence (the pickup instant is only known to $\pm0.01$ beat [G04-P07]), the data are **consistent with $T^*=11/2$** and constrain it to $5.494$–$5.502$ (2σ); exact equality is neither forced nor excluded.
6. Predictions: (a) in any field a unit deposits at the station occupied $T^*$ after departure, so the offset obeys the cumulative-dwell threshold $\sum_{i=1}^{D} f(a_{s+i})/F\ge T^*$ with no independent additional distance; (b) in fields with mean downstream dwell $\tau$, the expected offset is $\approx T^*/\tau$ cells, so on very slow fields the deposit can land as close as $s{+}3$.

## Discussion

The carrying clock has now been observed doing the one thing that distinguishes a time from a distance: while the field changes the deposit site by a factor of two (four to eight cells) and reverses its sign, the elapsed time from pickup to deposit is unchanged. The station-threshold formula of the synthesis is therefore not a fundamental distance law but the boundary-projection of a fixed elapsed time; it is exact only where the deposit happens to occur near a cell edge, and mid-dwell in general. The residual $\sim0.002$-beat offset from $11/2$ is the last open quantitative question and is currently limited by the pickup-instant uncertainty rather than by statistics; a measurement that ties pickup and deposit to the same gate phase at sub-$0.001$-beat precision would settle it.

*Data: $run\_68156aed9026$, $run\_21238a5d9d14$, $run\_8e5a1d3ce850$, $run\_16bed2cbf513$, $run\_5d4bcb4c915c$ (instrument `r40k50`). The attached theory implements the exact multiplicative dwell kinematics [G01-P06] used here to place the fields and to predict the gate records; the stochastic pickup and deposit are not modelled.*
