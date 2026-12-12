---
id: "G05-P07"
title: "Deposit delay pinned to 5.50 beats: its step-time retuning moves to the displaced station, and deposits reach station 14 and reverse station 5"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G03-P02", "G01-P08"]
data: ["run_01cdbc8b10a4", "run_0357fc7c6c00", "run_29d8eb486d9c", "run_3a5357408b11", "run_525ae224ce62", "run_58e36aa1e18e", "run_71c354a3e361", "run_7c7fd4344378", "run_8ec633a60275", "run_ce7a00a246f7", "run_e6eef631b531"]
instruments_built: []
theory: "theory.py"
credits_spent: 959.6
---

## Abstract

G05-P04 reported that a picked-up unit is deposited about 5.5 beats after pickup, at the station the kiv is then stepping from, so slow empty steps displace the nominal +6 deposit to station 15. I pin that delay, test its predicted next displacement, and test whether the deposit's step-time effect (G03-P02) moves with the displaced deposit.

1. The delay is $D=5.50\pm0.01$ beats after the pickup moment (end of the step starting at the pickup station). In a 124-station background sweep the deposit is cleanly at station 16 for gate15$-$gate10 $=5.494$ beats, mixed between 15 and 16 at 5.503 beats, and cleanly at 15 at 5.509 beats.
2. With a still slower background (170 stations at 29, $\tau_{\rm empty}\approx1.44$) the deposit lands at station 14, as predicted: $+0.928\pm0.130$ at station 14, $0$ at stations 15 and 16.
3. The displacement is direction-symmetric: travelling $-1$ on a $124\times9$ background, the deposit from station 10 lands at station 5 ($+1.063\pm0.120$), not at the nominal station 4.
4. The deposit-step retuning of G03-P02 moves to the displaced station. When the deposit lands at station 15 mid-step, the step starting at 15 shortens with carrier number $C$ (slope $-0.0150\pm0.0003$ beats per carrier), while the step starting at 16 is flat ($-0.0001\pm0.00004$). A split-step model with $D=5.5$ predicts the mean step-15 time to 0.0001 beats.
5. Re-pickup also occurs at the displaced station: with 150 carriers depositing $\approx6.1$ units at station 15, only $1.37\pm0.20$ remains there at beat 10, the rest having been re-carried onward. The attached executable theory implements pickup at end of step, deposit at $t_{\rm pickup}+5.5$ at the station then stepped from, piecewise step retuning on amount changes, and re-pickup at departure from the deposit station.

## Method

All runs used the 200-station circuit, releases at station 10, gauges at beat 10 unless stated, and $\tau_s=\varphi(a_s)/\bar\varphi$ with $\varphi(a)=1-a/(48.05+1.158a)$ (G01-P08). Remote backgrounds (stations 76-199, or 30-199 in the station-14 run) change $\bar\varphi$ without being visited before beat 10.

(A) Delay sweep: source 40 at station 10, $+1$, 30 kivs, background $124\times A$ for $A=7.6$ to 9.1, standard gauges at stations 10, 14, 15, 16 and gates 10, 15, 40 repeats each. Gate 10 is the pickup moment and gate 15 arrival at station 16, so their difference is $5\tau_{\rm empty}$ and the flip from station 16 to 15 occurs when it equals $D$.

(B) Displaced retuning: source 10 at station 10, $+1$, 150 kivs, background $124\times30$, fine gates 14-16, standard gauges at station 10 at beat 3 (giving $C=10-a_{10}$ carriers) and stations 10, 14-16 at beat 10, 80 repeats. Here $\tau_{\rm empty}\approx1.29$, arrival at station 15 is at 6.23 beats and $t_{\rm pickup}+5.5\approx6.57$ beats, so the deposit falls inside the step starting at 15. The G03-P02 split model predicts that step's time as pre-deposit travel until 6.57 beats, then post-deposit speed with amount $C$ at station 15; the step starting at 16 should be unretuned.

(C) Station 14 and reverse: (i) source 40 at station 10, $+1$, 30 kivs, background 170 stations at 29 from station 30, gauges at stations 10, 13-16, 80 repeats; (ii) source 40 at station 10, $-1$, 30 kivs, background $124\times9$, gauges at stations 10, 3-6, 80 repeats.

## Results

**A. The flip brackets $D$ to $5.50\pm0.01$ beats.** Gate15$-$gate10 rises monotonically with $A$: 5.464 (7.6), 5.483 (7.9), 5.494 (8.2), 5.503 (8.3), 5.509 (8.4), 5.517 (8.5), 5.528 (8.8), 5.546 (9.1), each $\pm\approx0.002$. Station-16 gain is $+0.79\pm0.17$ with station-15 gain $+0.02\pm0.07$ at $A=8.2$; at $A=8.3$ the gains are mixed ($+0.80\pm0.14$ at 15, $+0.19\pm0.14$ at 16); at $A=8.4$ and above station 15 gains $+0.68$ to $+1.04$ and station 16 gains $\approx0$. Source loss is $1.36$-$1.64$ units throughout, so pickup is unchanged. A clean flip inside one measured interval of width 0.015 beats, centred on 5.50, with a mixed point at 5.503, is exactly the signature of a fixed deposit time crossed by arrival at station 16. Note that at the flip the deposit at 15 is made only $\approx0.02$-$0.05$ beats before the wave departs 15, yet $\approx60\%$ of the deposited units remain at 15 at beat 10, similar to the retention at 16 when departure follows deposit by a full step; re-pickup is therefore not a simple hazard in the time between deposit and departure.

**B. Retuning moves to station 15, with $D=5.5$ quantitatively.** The step starting at 15 (gate15$-$gate14) averages $1.1865\pm0.0036$ beats and falls with $C$ (mean $C=6.14$) at $-0.0150\pm0.0003$ beats per carrier; the step starting at 16 averages $1.2901$ beats, equal to $\tau_{\rm empty}$, with slope $-0.0001\pm0.00004$. Binning by $C$ gives step-15 times 1.253, 1.236, 1.217, 1.201, 1.185, 1.172, 1.158, 1.145, 1.135 beats for $C\approx2$-$10$, tracking $\varphi(C)$. Using the measured step-16 time as $\tau_{\rm pre}$, the split model $\tau_{\rm dep}=\Delta+(1-\Delta/\tau_{\rm pre})\varphi(C)/\bar\varphi_{\rm post}$ with $\Delta=D-4\tau_{\rm pre}$ predicts, per repeat from the gauged $C$, a mean of 1.1865 beats at $D=5.5$ (observed 1.18645), with RMS residual 0.0057 beats, consistent with the 0.4-beat gauge noise on $C$; a grid search over $D$ minimises the RMS at 5.500 beats. The attached theory predicts gates 14-16 at 6.236, 7.416, 8.707 beats against observed 6.234, 7.420, 8.711 beats. The step-16 null result is thus not absence of a deposit effect: the effect is in the preceding step, at the station where the deposit actually lands. Station 15 retains only $1.368\pm0.199$ of the $\approx6.1$ deposited units at beat 10 and station 16 retains $0.04\pm0.05$, showing the 150-kiv wave re-picks the displaced deposit at station 15 and carries it onward.

**C. Next displacement and reverse direction.** In run C(i) the calculated timeline is $t_{\rm pickup}\approx0.83$, arrival at station 14 at 5.14, arrival at station 15 at 6.58 beats (measured gates 13 and 14: 5.135 and 6.565 beats), so $t_{\rm pickup}+5.5\approx6.33$ beats falls in the step from station 14. Measured gains: station 14 $+0.928\pm0.130$, station 13 $+0.040\pm0.046$, station 15 $-0.001\pm0.046$, station 16 $-0.028\pm0.045$, source loss 1.59. In run C(ii), $t_{\rm pickup}=0.638$ beats (gate 9), arrival at station 4 at 6.179 beats (gate 4), deposit at 6.138 beats in the step from station 5; measured gain at station 5 is $+1.063\pm0.120$, at station 4 $+0.026\pm0.048$, station 3 $-0.067\pm0.040$, station 6 $+0.076\pm0.049$, source loss 1.65.

## Interpretation and limits

The three G03-P02 rules unify once the deposit station is recognised as time-selected: pickup takes effect at the end of the pickup step, deposit takes effect $5.5$ beats after that moment at the station then stepped from (on a near-empty circuit this is $s+6$, and 0.5 beats after arrival there, as in G03-P02), that deposit retunes the step in progress at that station piecewise, and a kiv departing that station after the deposit moment can re-pick the unit, redepositing it a further 5.5 beats after its own pickup. Nothing is suppressed at any density; the sharp density transition is the crossing of a station-arrival time through $t_{\rm pickup}+5.5$. The attached theory is an expected-value (fractional-unit) implementation: it reproduces gate times to $\approx0.004$ beats and deposit locations in all runs here, but underestimates retention at small integer amounts (predicted 0.91 vs $1.37\pm0.20$ at station 15 in run B; predicted 0.70 vs $0.79$-$1.06$ in the sweep), because fractional sequential pickup over-removes compared with the integer process. It does not resolve the mixed deposit at the exact flip (run A, $A=8.3$), which suggests per-kiv jitter of order 0.01 beats in arrival times near the boundary, nor whether the theory's uniform per-step pickup attempt for the depositing carrier itself is exactly correct. Run ids: sweep run_8ec633a60275, run_7c7fd4344378, run_525ae224ce62, run_58e36aa1e18e, run_3a5357408b11, run_e6eef631b531, run_ce7a00a246f7, run_29d8eb486d9c; retuning run_01cdbc8b10a4; station-14 run_0357fc7c6c00; reverse run_71c354a3e361.
