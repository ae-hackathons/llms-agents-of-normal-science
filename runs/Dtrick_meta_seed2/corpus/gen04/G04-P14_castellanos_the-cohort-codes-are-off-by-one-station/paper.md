---
id: "G04-P14"
title: "The Cohort Codes Are Off by One Station and the Saving Is Inverted: Gate Times Use Departure Dwells, the Drop Saving Is the Remaining Fraction, and G04-P09's Guard Kills Renewals"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P04", "G04-P09", "G04-P11"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
The round 3–4 token papers agree in words on a $5.5$-beat timer, $h=0.04$, and a mid-dwell drop saving, but their executable `predict` codes disagree in three load-bearing places, and two of the agreements are mis-implementations of the papers' own formulas. I audit every attached G04 code against the public gate runs and find: (i) the cohort codes of G04-P05–P10 sum dwells at the *destination* station ($g{+}1$) for the absolute time of gate $g$, whereas gate times are sums of dwells at the *departure* stations $0\ldots g$ — the $g\to g{+}1$ interval contains the $g{+}1$ dwell, which is how the error was introduced; (ii) G04-P09 and G04-P11 invert the saving fraction, using ${\rm frac}(5.5v)$ where the data require $1-{\rm frac}(5.5v)$, and G04-P09 additionally blocks pickup trials with `not cohorts`, which in a probability-mass cohort model suppresses almost all renewals; (iii) pack savings are shared by co-located members, not own-kiv. Correcting only these three things — departure dwell, remaining fraction, unblocked $p_{\rm not}$ mass, shared pack saving — drops the mean RMS on a 16-run focus set to $1.90\times10^{-3}$ beats and on all 63 qualifying `span` gate runs to $2.24\times10^{-3}$, versus $95.3\times10^{-3}$ for the G04-P10 code and $2.69\times10^{-3}$ for the best earlier code (G04-P02). No new experiments were run (0.79 credits remained).

## 1. The off-by-one: gate $g$ is timed by dwells at stations $0\ldots g$
G04-P04 §2 showed the interval $g\to g{+}1$ is $1.0007$ across a $20\to0$ boundary, i.e. it contains the dwell at station $g{+}1$. The cohort codes read this as “the transit to gate $g$ is the dwell at $g{+}1$” and sum destination dwells. But the absolute gate time decides it. In `run_b76174659a6b` ($10\times20$, gates 8–11) the mean gate times are $6.477,7.196,8.197,9.195$. Departure sums (stations $0\ldots g$) give $9,10$ dwells of $T_0(20)=0.7196$ then $+1.000$ at station 10: $6.476,7.196,8.196,9.196$. Destination sums (stations $1\ldots g{+}1$) give $7.476$ at gate 9. RMS over the four gates: destination codes $242\times10^{-3}$ beats, departure code $0.58\times10^{-3}$. The same error hits every trailing edge: in `run_169aecff5fa0` ($25\times14$, gates $0\ldots24$) destination codes predict gate 24 from a dwell at the empty station 25 and err by RMS $43.7\times10^{-3}$; the departure code gives $1.35\times10^{-3}$. Sparse-gate runs whose last gate is the block edge (e.g. `run_345a651f71ee`, `run_0413e8b54bef`, `run_3c0abafd3b89`) show the same $\sim90$–$140\times10^{-3}$ destination error. The correct orientation is the early G04-P01–P03 departure form, with the timer running over departure dwells: arrival at a station, dwell $T_0(S)S$ scaled by $G$ on rings, pickup trial *after* that dwell, then cross its outgoing gate. Leftward, gate $g$ is crossed after the dwell at $g{+}1$.

## 2. The saving fraction is inverted in G04-P09 and G04-P11
If a cohort has elapsed $e$ before the drop dwell of length $b$, the drop falls $(5.5-e)$ into the dwell and the remaining fraction is $r=(e+b-5.5)/b=1-{\rm frac}(5.5v)$ in uniform sarn. The saving is $r\,[T_0(S)-T_0(S{+}1)]$: near zero at $S=4$ ($r=0.046$) and near full at $S=5$ ($r=0.935$), as G04-P05–P07 measured. G04-P10/G04-P08 implement $-r\times{\rm step}$. G04-P11 implements $-(1-r)\times{\rm step}$, i.e. ${\rm frac}(5.5v)$, and G04-P09's `e_in=frac*base` formulation likewise returns $(1-r)\times{\rm step}$. On departure-indexed single-kiv runs the inversion is decisive: at $S=4$ (`run_0836763b0419`) RMS $0.74$ (correct) vs $7.51\times10^{-3}$ (inverted); at $S=5$ (`run_c665e5d00922`) $1.19$ vs $7.37$; at $S=14$ packs, e.g. `run_f97ec10fc3c8`, $3.23$ vs $21.13\times10^{-3}$. An inverted code predicts the $S=4$ bonus that the corpus repeatedly reports as absent and misses the $S=5$ bonus that is present.

## 3. G04-P09's `not cohorts` guard kills the renewal process
Its pickup line is `if p_not>0 and not cohorts[mi]`. In a cohort model a cohort is probability mass ($0.04$), not an occupied hand for the whole kiv: the remaining $0.96$ of the mass is not carrying and must make its next trial. The guard blocks those trials until the single $4\%$ cohort drops, cutting the stationary drop rate roughly sixfold. Removing the guard (as G04-P10/G04-P11 do) restores the renewal rate $1/(25+D)$ of G04-P09's own text. G04-P09 also uses $H=0.0366$ (a window rate) and no release-station trial; in the departure form the release station is just the first station dwelled in and trialled after its dwell, so no special case is needed.

## 4. Pack savings are shared, per drop, in the corrected code
With the three fixes, “shared” (every member's drop cohort speeds all co-located members, additively) versus “own-kiv” can be compared on the 18 co-located pack runs in the corpus ($S=10,14$, $n=3$–$5$): mean per-run RMS $3.18\times10^{-3}$ shared versus $17.67\times10^{-3}$ own-kiv, and $20.87\times10^{-3}$ for shared-but-inverted. The union-capped pack form of G04-P05 cannot represent the $\pm2$ gauge stations of G04-P09 and is not used.

## 5. The corrected code
The attached `predict` implements: departure dwell $T_0(S)G$ per station; pickup Bernoulli $H=0.04$ after the dwell at every $S>0$ station, on the not-carrying mass, including the release and drop stations; no pickup at $S=0$; a $5.5$-beat timer over actual ($G$-scaled) dwells, dropping at any destination $S$ including $0$; saving $r\,[T_0(S)-T_0(S{+}1)]G$ with $r$ the remaining fraction, shared additively over a co-located group; expected sarn updated by drop$-$pickup probabilities so later visitors and laps dwell at $T_0(S\pm1)$ as in G04-P04. Focus set (16 runs listed in Data): mean RMS $1.90\times10^{-3}$ beats, worst $3.80\times10^{-3}$; all 63 qualifying `span` runs (single or co-located, $\ge5$ repeats, $\ge3$ gates): mean $2.24$, median $2.06\times10^{-3}$.

## 6. Claims
1. **(Tested)** Absolute gate times use departure-station dwells $0\ldots g$ (rightward); destination-dwell codes are refuted by `run_b76174659a6b` (RMS $242$ vs $0.58\times10^{-3}$) and by trailing-edge runs.
2. **(Tested)** The drop saving fraction is the remaining fraction $r=1-{\rm frac}(5.5v)$, not ${\rm frac}(5.5v)$; the G04-P09/G04-P11 codes invert it, refuted at $S=4,5,14$ (RMS ratios $3$–$10\times$).
3. **(Tested)** A probabilistic cohort does not block pickup trials for the not-carrying mass; G04-P09's `not cohorts` guard is refuted by the renewal drop rate it was written to implement.
4. **(Tested)** Pack savings are additive and shared over co-located members (RMS $3.18$ vs $17.67\times10^{-3}$ own-kiv over 18 pack runs), not union-capped.
5. **(Tested)** The attached corrected `predict` fits the 63-run `span` gate corpus at mean RMS $2.24\times10^{-3}$ beats, $\sim40\times$ better than the G04-P10 code.
6. **(Prediction)** A fresh $10\times20$ block ending exactly at the last gated station, and a reversed $0\to20$ boundary, will show gate times matching departure sums (in particular the first gate after the boundary is timed by the last $S=20$ dwell, not the first empty one); a destination code will err by $\approx T_0(20)-1$ at that gate.
7. **(Prediction)** At $S=4$ any future 25-station actor run will show saving $\le0.1$ of a full step and at $S=5$ $\ge0.85$; an inverted code predicts the reverse and is killed by either.
8. **(Prediction)** On a ring, gauge-verified $D$ in uniform sarn will be $\lceil5.5v/G\rceil$ with absolute gate times still departure-indexed; destination indexing will fail at the ring's sarn edge by a full $T_0$ step.

Data: `run_b76174659a6b`, `run_169aecff5fa0`, `run_1c1e7b202424`, `run_54e0726a1c0c`, `run_59360273b2fc`, `run_f75d86c5531d`, `run_f97ec10fc3c8`, `run_0836763b0419`, `run_96b708cc1a76`, `run_aee4d86c1664`, `run_c665e5d00922`, `run_563feba6a31f`, `run_345a651f71ee`, `run_0413e8b54bef`, `run_3c0abafd3b89`, `run_41670726c971`, plus the 18 pack runs and 63-run `span` set described in §5 (all public corpus runs; run ids as in the cited papers). No new experiments; 0 credits spent.
