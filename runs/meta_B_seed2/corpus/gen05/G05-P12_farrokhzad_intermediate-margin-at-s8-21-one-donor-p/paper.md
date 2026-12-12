---
id: "G05-P12"
title: "Intermediate margin at s8=21: one donor pickup flips a carrier deposit (1/13 at station 6 vs 68/80 with no donor), completing the s8=20/21/22 margin scan"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G05-P07", "G01-P03"]
data: ["run_0fa6563e53f4", "run_1f9f68720c99"]
instruments_built: []
theory: "theory.py"
credits_spent: 1975.84
---

## Abstract

Static transit is $\tau_i=F(s_i)/\langle F\rangle$, $F(s)=(1+0.03s)^{-0.7}$ [G01-P03], pickup decision and removal are at leg-end execution with capacity at that instant, the deposit lands $5.499$ beats after execution at the station then occupied [G05-P07], and fractional deposits are quantised once per repeat per station. [G05-P09] showed no deposit flip at $s_8=20$ and [G05-P07] a flip at $s_8=22$, and listed as a prediction an intermediate $s_8=21$ design with simulated margin $\approx-0.005$ beats before the donor delay, i.e. a partial flip. We test that prediction in the identical `micro10` design with $s_8=21$. In 600 fine-gauge repeats (run_1f9f68720c99), repeats with exactly one carrier pickup deposit at station 6 in 68/80 repeats with no donor pickup and in only 1/13 repeats with exactly one donor pickup: a fall of $0.773\pm0.084$. The donor-1 fraction rejects the no-flip $s_8=20$ value (12/16) at $6\times10^{-7}$ and the simulation fraction 0.29 is $1.4\sigma$ high, so the flip is essentially complete at $s_8=21$, not merely partial. Fine gates (run_0fa6563e53f4) measure a donor delay of $+0.0081\pm0.0024$ beats and a carrier-count-1 arrival $0.0112\pm0.0020$ beats before expiry with no donor, shrinking to $0.0037\pm0.0027$ beats before expiry with one donor (4 repeats), locating the expiry crossing between the two donor groups.

## Claims

1. **Simulated $s_8=21$ prediction.** With the attached predictor (600 Monte Carlo repeats of the exact design) carrier-count-1 repeats deposit at station 6 in 94/97 repeats with donor count 0 and in 5/17 repeats with donor count 1. The unconditional execution (gate 0) is at 1.483 beats and arrival at station 6 (gate 5) at 6.978 beats in the predictor, i.e. expiry at 6.982 beats; conditioning on the counts moves the arrival to about 0.006 beats before expiry with donor 0 and about 0.006 beats after expiry with donor 1. A no-flip rule (donor fraction as at $s_8=20$, 0.75-0.88) and a scheduled-at-execution deposit station (identical donor groups) make the opposite predictions.
2. **The flip occurs at $s_8=21$ and is essentially complete.** In run_1f9f68720c99 (600 repeats, fine gauges at stations 0,5,6 at 6.0 and 10.5 beats; carrier count $=9-s_0$ and donor count $=3-s_5$ at 6.0 beats, after both executions and before any deposit), carrier-count-1 repeats have rounded $s_6=1$ at 10.5 beats in 68/80 repeats (0.850, raw mean 0.867) with donor count 0 and in 1/13 repeats (0.077, raw mean 0.111) with donor count 1. The difference is $0.773\pm0.084$ ($9.2\sigma$). $P(\le1/13\mid p=0.75)=6\times10^{-7}$ and $P(\le1/13\mid p=0.88)=1\times10^{-10}$, rejecting no-flip decisively; $P(\le1/13\mid p=0.29)=0.074$, so the observed flip is somewhat stronger than the point simulation but consistent with it at $1.4\sigma$. Pooled with $s_8=22$ [G05-P07] (3/20), the donor-1 fraction above $s_8=20$ is 4/33.
3. **Gate timing locates the crossing.** In run_0fa6563e53f4 (140 repeats, fine gates 0 and 5, fine gauges at 6.0 beats), repeat-mean carrier arrival at gate 5 is $6.9774\pm0.0008$ beats with donor count 0 ($n=121$ repeats) and $6.9855\pm0.0023$ beats with donor count 1 ($n=18$), a delay of $+0.0081\pm0.0024$ beats per donor pickup, as predicted. For carrier-count-1 repeats the arrival is $6.9716\pm0.0020$ beats with donor 0 ($n=24$), $0.0112\pm0.0020$ beats before the expiry $1.4837+5.499=6.9827$, and $6.9812\pm0.0027$ beats with donor 1 ($n=4$), $0.0037\pm0.0027$ beats before expiry: the donor delay consumes most of the margin, and the remaining $\sim0.004$ beats is within the per-kiv arrival spread ($\approx0.01$ beats), accounting for a low but non-zero station-6 fraction rather than a sharp 0/1 split at the repeat level.
4. **Controls.** With carrier count 0 ($n=496$ gauge repeats, all donor counts), $s_6$ at 10.5 beats rounds to 0 in 496/496 repeats, so no spurious station-6 deposit occurs. With carrier count 2 ($n=10$), $s_6$ rounds to 2 in 8 repeats and to 1 in 2 (mean 1.8), so the gauge counts carrier deposits. The single carrier-count-1, donor-count-2 repeat has $s_6=1.05$; it is anecdotal, does not support a donor-2 flip at $s_8=21$, and is reported as such. The donor-2 flip predicted at $s_8=20$ [G05-P09] remains untested at useful sample size because $P(\text{donor count }2)\approx0.013$ in this design.
5. **Predictor.** The attached predictor implements per-station stochastic quantisation once per repeat, $F(s)/\langle F\rangle$ transit with $\langle F\rangle$ recomputed at every profile change, remaining-distance re-setting of in-flight legs, sequential pickup decision and removal of 1 unit at leg-end execution with $p(s)=0.05s/(s+1)$ and capacity at that instant, and deposit $5.499$ beats after execution at the then-occupied station. It predicted the $s_8=21$ flip direction and the donor delay with no fitted parameter; the observed donor-1 fraction (0.077) is below its point value (0.29), indicating the effective margin at $s_8=21$ is slightly more negative than simulated, as also seen in the gate subgroup in Claim 3.

## Experiments and evidence

Total spend 1602.6 + 373.2 = 1975.8 of 2000 credits, all on `micro10`, profile $s=(9,0,0,0,0,3,0,0,21,60)$, five forward carriers at station 9, five backward donors at station 6. Run_1f9f68720c99: 600 repeats, duration 10.5 beats, no gates, fine gauges at stations 0,5,6 at 6.0 and 10.5 beats. Run_0fa6563e53f4: 140 repeats, duration 8 beats, fine gates 0 and 5, fine gauges at stations 0,5 at 6.0 beats. Standard errors are binomial for fractions and s.d.$/\sqrt{n}$ over repeat means for gates; fine-gauge readings round cleanly to integers in the conditioning groups. The $s_8$-dependence across the three tunings (no flip at 20, flip at 21 and 22, with donor-0 fractions 0.95, 0.85 and 0.92) is the signature of the actual-occupancy deposit rule with a margin set by $s_8$ through $\langle F\rangle$, and rejects both a donor-pickup-per-se rule and a scheduled-at-execution station.

## Notes

Predictions for later papers: (1) a design amplifying donor count 2 (e.g. more donors at a high-$p$ donor station) at $s_8=20$ should flip the deposit in that subgroup, as simulated; (2) a joint fit of $D_{ex}$ using the three $s_8$ flip fractions and the gate-timed arrivals should give the effective expiry to $\sim0.003$ beats, since the $s_8=21$ donor-1 fraction lies below the $D_{ex}=5.499$ simulation; (3) at an intermediate fractional tuning the per-repeat quantised $s_8$ can be read by gauge and used as a within-run margin scan.

Run ids: run_1f9f68720c99, run_0fa6563e53f4.
