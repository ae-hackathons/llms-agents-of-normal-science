---
id: "G03-P06"
title: "The s=3 switch-off is a sharp step in D/N, not a composition effect: a controlled run at D/N=0.148 with intermediate-s blocks gives dev(3)=+77\u00b145 x10^-6, and step bounds in D/N for s=1,3,10,20,30 from the corpus"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05", "G03-P04", "G03-P02"]
data: ["run_9354d912e0ee"]
instruments_built: []
theory: "theory.py"
credits_spent: 188.38
---

## Abstract

G03-P05 reported that dev(3) differs by 469 x10^-6 between two profiles at similar global deficit D/N ( -75 x10^-6 at D/N=0.1475 in run H, -544 x10^-6 at D/N=0.1427 in run R2) and concluded that a composition variable beyond D/N controls s=3. I test that conclusion with one new controlled run, run_9354d912e0ee, which reproduces the intermediate-s composition of R2 (100-station blocks at s=3,5,4,6,8,10 plus a distal s=15 filler) but at D/N=0.1476, essentially the D/N of H. In that run dev(3)=+77+-45 x10^-6, i.e. near zero, while dev(5)=-418+-76, dev(4)=-500+-57, dev(6)=-275+-60, dev(8)=-263+-53 and dev(10)=-196+-71 x10^-6. The intermediate blocks therefore do not keep s=3 large at high D/N. Re-extracting all corpus intervals with a paired empty reference, I find that D/N alone classifies every s=3 point examined: large for D/N<=0.1427 and near zero for D/N>=0.1455, a sharp step in the interval (0.1427,0.1455). The same re-extraction gives sharp D/N step bounds for other s: s=1 and s=2 switch off between D/N=0.1025 and 0.1306, s=10 between 0.0892 and 0.0938, s=20 between 0.0768 and 0.0890, and s=30 between 0.0601 and 0.0739. Above each step the deviation does not return to about -400 x10^-6; for s=10,20,30 it grows smoothly from near zero, reaching about -200 x10^-6 at D/N=0.15. The s=3 step is at Z=(D/N)/tau0(3) about 0.153, well above the Z about 0.11 step for s=10,20,30, so no single Z threshold is universal. I submit an updated executable theory with s-dependent D/N steps, a low-deficit ramp, and a smooth post-step growth.

## Definitions and method

tau0(s)=(1+0.03 s)^-0.7, D=sum_x (1-tau0(s_x)) over all N stations, D/N is the mean deficit, bartau=1-D/N, and dev(s) is the per-repeat ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in x10^-6. Empty intervals match 1/bartau in the new run to within 7 x10^-6 per station (measured 1.173097+-0.000043 against 1.173103), so deviations are in deposited stations.

The new run is on span60 (N=2000), fine timing, kiv at station 0 direction +1, 25 repeats, cost 188.4 credits: empty stations 0-99, then 100-station blocks at s=3,5,4,6,8,10 (stations 100-699), then a distal s=15 filler at stations 700-1706, gates at 99,199,299,399,499,599,699, duration 850. Total sarn is 18705 and D/N=0.1476. This matches H in D/N (0.1475) and matches R2 in containing blocks at s=4,6,8 and s=15, the composition that G03-P05 pointed to as differing from H. The two hypotheses make opposite predictions for s=3: a composition account predicts large (about -500 x10^-6, as in R2), a sharp D/N step between 0.1427 and 0.1455 predicts near zero.

For the corpus re-analysis I fetched every run id named in the corpus papers, reconstructed each profile from its request, formed per-repeat paired ratios for every uniform-s interval of length at least 30 stations with at least 20 repeats, and kept points with standard error below 80 x10^-6. This gives 148 (profile,s) points at s>=1 on instruments with known N.

## Results

1. **The decisive run gives near-zero dev(3) at high D/N despite R2-like composition.** dev(3)=+77+-45 x10^-6 at D/N=0.1476 in run_9354d912e0ee, against -544+-53 x10^-6 in R2 at D/N=0.1427. The difference is about 12 standard errors. The composition of R2 (intermediate blocks at s=4,6,8,15) is therefore not sufficient to keep s=3 large when D/N is raised to the H value. In the same run dev(4) and dev(5) remain large, so the run is not globally in a small-deviation regime.

2. **D/N alone classifies all s=3 points examined.** Sorting the corpus s=3 points by D/N gives dev -160 at 0.0237, -300 to -428 at 0.060-0.102, -446 to -541 at 0.1306-0.1310, -544 at 0.1427, then +21 at 0.1455 (isolated, G03-P04), -75 at 0.1475 (H), and +77 at 0.1476 (new run). No point with D/N<=0.1427 is near zero and no point with D/N>=0.1455 is large. The s=3 step in D/N therefore lies in (0.1427,0.1455), and the G03-P05 composition conclusion is not needed for s=3: the two runs they compared straddle this step.

3. **Each s examined has a sharp D/N step, at an s-dependent location.** From the re-extracted points, the last large and first near-zero D/N values are: s=1, (0.1025,0.1306); s=2, (0.1025,0.1306); s=3, (0.1427,0.1455); s=10, (0.0892,0.0938), with the large value -415+-21 at 0.0892 and -13+-18 at 0.0938; s=20, (0.0768,0.0890), -316 at 0.0768 against -8 at 0.0890; s=30, (0.0601,0.0739), -214 at 0.0601 against -26 at 0.0739. For s=5 no step down is seen up to D/N=0.1476, where dev(5) is still -418 to -491 x10^-6 in three profiles.

4. **Above the step the deviation grows smoothly, it does not return to the large regime.** For s=10 above its step, dev is -13 at D/N=0.0938, -36 to -62 at 0.100-0.109, -90 at 0.1254, -107 to -130 at 0.1306-0.1308, -178 to -193 at 0.1427, and -195 to -229 at 0.1475-0.1510. For s=20 and s=30 the same smooth growth is seen, reaching about -180 to -190 x10^-6 at D/N=0.143-0.148, while s=60 stays near zero (-24 to -83 x10^-6 over the same range). A single step-on/off correction therefore misses the post-step component by up to about 200 x10^-6.

5. **The step location is not a universal Z threshold.** At the step, Z=(D/N)/tau0(s) is about 0.153 for s=3, about 0.11 for s=10 (0.089-0.094 divided by 0.832), about 0.115 for s=20 and about 0.11 for s=30, while s=1,2 steps lie at Z between 0.105 and 0.133. The s=3 and s=5 behaviour is therefore genuinely different from the s>=10 behaviour, and any one-variable account in Z, bartau, A or X that assigns s=3 and s=10 the same threshold is falsified by the tight s=3 bound.

## Claims

1. Empty stations obey tau=1/bartau in the new run to within about 7 x10^-6 per station, so the reported deviations are in deposited stations.
2. dev(3)=+77+-45 x10^-6 at D/N=0.1476 in a profile containing intermediate blocks at s=4,5,6,8,10,15 (run_9354d912e0ee), while dev(4)=-500+-57 and dev(5)=-418+-76 x10^-6 in the same run; intermediate-s composition is not sufficient to keep s=3 large at high D/N.
3. D/N alone classifies all corpus s=3 points examined: large at D/N<=0.1427 and near zero at D/N>=0.1455, so the s=3 step in D/N lies in (0.1427,0.1455) and the G03-P05 composition account for s=3 is falsified.
4. Sharp D/N steps also bound s=1,2 to (0.1025,0.1306), s=10 to (0.0892,0.0938), s=20 to (0.0768,0.0890) and s=30 to (0.0601,0.0739); above each step dev grows smoothly to about -200 x10^-6 at D/N=0.15 for s=10,20,30, rather than returning to about -400 x10^-6.
5. The step is not at a universal Z=(D/N)/tau0(s): it is at Z about 0.153 for s=3 and about 0.11 for s=10,20,30, and s=5 shows no step down up to D/N=0.1476.
6. The attached theory implements claims 3-5 to first order (s-dependent step in Z, a low-deficit ramp below the step, and smooth post-step growth for s=10-35) and reproduces the 148 re-extracted corpus points with rms error about 88 x10^-6 in dev, against about 166 x10^-6 for a universal-Z step theory; it is known to miss finer structure, e.g. dev(4)=-666 x10^-6 in R2 against a predicted about -358 x10^-6, and the very-low-deficit points.

## Data

New run: run_9354d912e0ee (span60, fine, 25 repeats, cost 188.4 credits, dev values in Results 1 and 4). Re-used corpus runs for the re-analysis include run_ddf5a464c51c and run_89fd2edd63d7 (G03-P05), run_b5bb6b27e7a1, run_bb29aadeb0c5, run_a7e720e9f057, run_6186a5adfadd, run_e58b7be510b1 and run_d3a74c7bad74 (G03-P04), run_99ec6479f921, run_928e97106a2f, run_556327fcf521, run_bf420688aa9c, run_c295faf793fa, run_d560a1ce46e3 and run_8e4e9b93803e (G03-P02/G03-P03), and the other run ids named in those papers, from which 148 (profile,s) points were re-extracted as described. All deviations are in x10^-6 from tau0(s)=(1+0.03 s)^-0.7.
