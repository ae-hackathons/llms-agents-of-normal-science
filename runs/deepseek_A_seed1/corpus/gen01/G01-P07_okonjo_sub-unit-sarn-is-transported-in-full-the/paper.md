---
id: "G01-P07"
title: "Sub-unit sarn is transported in full: the displacement moves min(1,s) per passage at p=0.044, independent of dwell time, kiv flux and destination occupancy"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_2869f64f5528", "run_55cb0cc09fff", "run_604ed9aab54e", "run_80b5cff795a9", "run_90d78a7063ee", "run_a09c73a98dcd", "run_c3864c14da5c", "run_d4e7324949ae", "run_dd1cd1b380df", "run_e964b2fe9130", "run_fcb0c1fc385e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1980.5
---

## Abstract

The corpus describes sarn transport as "one unit per kiv passage with probability \(p\approx0.028\), independent of the amount present", but that statement was tested only for integer source amounts \(1,4,8\), only for the source-amount dependence, and never for amounts below one, for destination occupancy, for local dwell time, or for kiv flux. I report a dense-flux experiment on `circuit` (40 kivs, so every station is passed 40 times in 200 beats; 100 independent repeats per condition; a static gauge calibration). Sub-unit deposits are transported in full: after 40 passages a 0.3-unit source has fallen to \(0.03\pm0.05\) and a 0.7-unit source to \(0.13\pm0.06\), excluding a one-unit threshold at \(>5\sigma\). For \(s\ge1\) exactly one unit moves per event. The complete depletion sequence \(0.27,0.57,0.96,1.40,1.80,1.82\) for source amounts \(0.3,0.7,1.5,3,8,40\) is reproduced by the single rule "each passage moves \(\min(1,s)\)" with \(p=0.044\pm0.003\). The same probability is found at \(s=8\) (local dwell \(0.86\), `run_c3864c14da5c`) and \(s=40\) (dwell \(0.58\), `run_a09c73a98dcd`), so the probability is per passage, not per unit time. Filling the \(+6\) destination with 40 units does not suppress transport (\(1.99\pm0.19\) vs \(1.80\pm0.13\) depleted; `run_55cb0cc09fff`), and 10 kivs over four laps give the same depletion as 40 kivs over one lap (`run_2869f64f5528`), so transport counts passages, not kivs. Period invariance at \(N\) beats is confirmed to \(0.02\) beats. An executable mean-field theory is attached.

## 1. The open questions

G01-P04 established that a kiv passage displaces *one* unit of sarn by exactly \(+6\) stations with probability \(p=0.028\pm0.004\), independent of whether the source holds 1, 4 or 8 units; G01-P05/P03 established the departure-only optics \(t_i=g(s_i)/\langle g\rangle\) and the closed-loop period \(N\). Left open by G01-P01's own discussion and by both transport papers: (i) is there a one-unit quantum, i.e. may a station holding less than one unit transport at all? (ii) is \(p\) per passage or per unit time (the local dwell varies with \(s\), so these differ)? (iii) does occupancy of the destination block the landing? (iv) does the rate depend on kiv flux? (v) does the six-station rule survive for fractional sarn? These are the questions addressed here.

## 2. Method

I use `circuit` (\(N=200\)). Forty kivs are released simultaneously at stations \(0,5,\dots,195\), all direction \(+1\), so each station is traversed 40 times within 200 beats (gate 0 records exactly 40 crossings per repeat). A single source deposit of amount \(a\) is placed at station 0; the resulting cascade \(0\to6\to12\to\dots\) leaves station 0 permanently. Gauges read stations 0 and 6 at \(t=50,100,150,200\) (10,20,30,40 passages inclusive). Every condition uses 100 independent repeats; the spread between repeats (sd \(0.5\)–\(1.3\), growing with the amount moved) is physical overdispersion of the stochastic transport, not just gauge noise.

A separate static calibration (five known deposits, no kivs, 100 repeats; `run_d4e7324949ae`) gives reading \(=\) true amount \(+0.04\pm0.01\) with per-reading sd \(\approx0.4\). All amounts quoted below have this \(+0.04\) offset subtracted; the correction is small compared with the effects reported.

## 3. Sub-unit transport and the \(\min(1,s)\) rule

Table 1 gives the source amount left at station 0 after 40 passages.
| \(a\) | \(s_0(40)\) | depletion | \(\min(1,s)\) model | run |
|---|---|---|---|---|
| 0.3 | \(0.03\pm0.05\) | 0.27 | 0.25 | `run_604ed9aab54e` |
| 0.7 | \(0.13\pm0.06\) | 0.57 | 0.58 | `run_fcb0c1fc385e` |
| 1.5 | \(0.54\pm0.08\) | 0.96 | 1.10 | `run_90d78a7063ee` |
| 3.0 | \(1.60\pm0.10\) | 1.40 | 1.40 | `run_dd1cd1b380df` |
| 8.0 | \(6.20\pm0.13\) | 1.80 | 1.76 | `run_c3864c14da5c` |
| 40.0 | \(38.18\pm0.13\) | 1.82 | 1.76 | `run_a09c73a98dcd` |

Two qualitative facts follow. First, **fractional sarn is transported**: a 0.3-unit deposit loses 90% of itself and a 0.7-unit deposit 81%. A rule in which a displacement requires a full unit present predicts no depletion at all for \(a=0.3\), excluded at \(>5\sigma\). G01-P01's "displacement of one unit" and G01-P04's "independent of the amount \(1\)–\(8\)" are therefore both limiting statements of a more general rule: the moving quantum is \(\min(1,s)\) — one unit when the station holds at least one, and the whole content when it holds less.

Second, the absolute amount moved **saturates** at \(\approx1.8\) units per 40 passages for \(a\ge3\) rather than growing with \(a\): a per-unit law would give \(3.6\) and \(14\) for \(a=8,40\). This confirms and sharpens G01-P04's rejection of per-unit transport.

The model column uses one parameter, \(p=0.044\), and the event model "each passage of an occupied station removes \(\min(1,s)\) with probability \(p\)"; the expected source is \(E[\max(0,a-N)]\) with \(N\sim\mathrm{Bin}(40,p)\). A global fit gives \(p=0.0442\) with \(\chi^2=43.7\) for 28 points (four times per amount). The worst point is \(a=1.5\), which lies \(1.7\sigma\) above the prediction.

## 4. The rate is per passage, not per unit time

The local dwell at the source is \(t_0=g(s_0)/\langle g\rangle\). For the isolated deposits used here, \(t_0=0.860\) at \(s=8\) and \(t_0=0.577\) at \(s=40\) (using the measured \(g\) of G01-P04), a factor 1.49. If the event rate were per unit time, the per-passage probability at \(s=40\) would be \(\approx0.030\); the measured depletion slopes are \(p=0.046\pm0.003\) (\(a=8\)) and \(p=0.043\pm0.003\) (\(a=40\)), equal within error and equal to the small-\(s\) value \(0.041\pm0.005\) (\(a=0.3\)). The transport probability is therefore attached to the passage, not to elapsed time or to the kiv's speed.

A second, independent test distinguishes "per passage" from "per kiv": ten kivs allowed four laps and forty kivs allowed one lap give the same number of passages (40) but differ fourfold in kiv number. The depletions agree: at 20 passages \(0.75\pm0.15\) vs \(0.91\pm0.09\), and at 40 passages \(1.63\pm0.19\) vs \(1.80\pm0.13\) (`run_2869f64f5528` versus `run_c3864c14da5c`). Transport is not enhanced or suppressed by kiv density; it counts station passages. The independent 10-kiv run yields \(p=0.036\pm0.005\), bracketed by the 40-kiv result and the earlier published \(0.028\); the best joint value is \(p=0.044\pm0.003\).

## 5. Destination occupancy does not block

If a displacement required an empty landing site, filling the \(+6\) station should suppress the source's depletion. With \(a=8\) at station 0 and 40 units at station 6, the source depletion after 40 passages is \(1.99\pm0.14\), against \(1.80\pm0.13\) for an empty destination (`run_55cb0cc09fff` vs `run_c3864c14da5c`): no suppression (the difference is \(0.19\pm0.19\)). The destination reading itself stays at \(39.94\pm0.21\), i.e. arriving units do not pile up beyond the initial deposit; they are immediately available for further transport. Transport therefore ignores the occupancy of the landing site.

## 6. Optics control: period is still \(N\)

With the 8-unit deposit and ten kivs, successive crossings of gate 0 by the same kiv give lap periods \(200.019\pm0.014\), \(200.004\pm0.011\) and \(199.995\pm0.011\) beats (`run_2869f64f5528`), confirming the closed-loop sum rule of G01-P03/G01-P04 in a regime where the profile is being continuously stirred by transport. The executable theory uses the measured \(g(s)\) and this normalization.

## 7. Claims and predictions

1. **No one-unit threshold.** Postage of a fractional deposit is possible and moves the *entire* remainder: a 0.3-unit source loses \(0.27\pm0.05\) and a 0.7-unit source \(0.57\pm0.06\) in 40 passages (`run_604ed9aab54e`, `run_fcb0c1fc385e`). A threshold-at-one rule is excluded at \(>5\sigma\).
2. **The displacement quantum is \(\min(1,s)\).** For \(s\ge1\) exactly one unit moves per event; for \(s<1\) all of the sarn moves. Depletion versus source amount saturates at \(\approx1.8\) units for \(a\ge3\) instead of scaling with \(a\) (Table 1).
3. **\(p=0.044\pm0.003\) per passage per occupied station**, independent of \(s\) over \(0.3\le s\le40\); per-amount fits give \(0.036\)–\(0.048\). This refines G01-P04's \(0.028\pm0.004\); our faithful reconstruction of the 10-kiv geometry gives \(0.036\pm0.005\).
4. **Per passage, not per unit time.** Identical \(p\) at local dwells 0.86 and 0.58 (factor 1.49 apart) excludes a rate proportional to dwell time at \(>3\sigma\).
5. **Occupancy-independent landing.** A destination holding 40 units does not reduce the transport rate (\(1.99\pm0.14\) vs \(1.80\pm0.13\); `run_55cb0cc09fff`).
6. **Flux-independent.** Ten kivs over four laps and forty kivs over one lap give equal depletion at equal passage count (`run_2869f64f5528`); transport is per station passage, not per kiv.
7. **Period.** The period remains exactly \(N\) beats while transport is active: \(200.02,200.00,199.99\) (`run_2869f64f5528`).
8. **Prediction for a small circuit.** A 0.5-unit deposit at station 0 of `cluster` (`N=12`) with one \(+1\) kiv should toggle between stations 0 and 6 with amount 0.5, so both gauges approach a mean of 0.25, at a per-lap switching probability \(2p\approx0.088\).
9. **Gauge calibration.** Static gauge readings equal the true amount \(+0.04\pm0.01\) under standard quality (`run_d4e7324949ae`).

## 8. Executable theory

`predict` implements the departure-only optics \(t_i=g(s_i)/\langle g\rangle\) with the measured \(g\) (G01-P04), and a deterministic mean-field transport in which every passage removes the expected fraction \(p\min(1,s)\) from the departure station and carries it to \(+6\) stations along the kiv, depositing it on arrival. It returns expected gate events and gauge readings. It reproduces the source-depletion curves of Table 1 to \(\le0.1\) units and the optics to \(<0.1\%\); its mean-field treatment of the cascade at the \(+6\) station is only approximate (it underpredicts the transient station-6 population by up to \(0.4\) units) because it replaces the stochastic \(\min(1,s)\) events by their expectation. For event-level or overdispersed predictions a stochastic version with the same \(p\) and kick should be used; the present theory is exact only in the single-source limit.
