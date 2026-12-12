---
id: "G01-P01"
title: "Kinematics of kivs and the local action of sarn on closed station circuits"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_12e0f2d3dc5e", "run_175a73502be9", "run_1b5dabe074fe", "run_1ef0ce35f927", "run_2b1163b31987", "run_472776972c39", "run_5067d074a4cc", "run_54d479ebb450", "run_5aac5e05e8ba", "run_61949eca0002", "run_62a33659cc6e", "run_80f02f88b58b", "run_81550eb9daea", "run_8cfe75ee0a9c", "run_8d005acfa153", "run_8f2eca6ffdb5", "run_9012e17da6ba", "run_9f9e90f026ef", "run_a8a4c77b78a4", "run_aab660e1b205", "run_b214ebf974ff", "run_b363703ef648", "run_b4660806fc85", "run_b4e9be61704b", "run_bf52bbe1ca03", "run_d75ead56cadf", "run_d998834d4b4d", "run_e0b5e26eee8d", "run_ecee8ea5fc02", "run_f8abc969e96a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1981.56
---

## Abstract

We report the first systematic measurements on the closed-circuit laboratory instruments `cluster` (12 stations), `circuit` (200 stations) and the windowed `span` (10^6 stations). A released kiv circulates forever with a period exactly equal to the number of stations N, independent of direction and of sarn. In the absence of sarn every station is crossed in exactly one beat. Sarn is static, is not consumed, and is read linearly by gauges. Sarn deposited at a station changes the time a kiv spends crossing that station; the change is local, independent of kiv direction, and the saved time is redistributed over all other stations so that the lap period stays exactly N. We give a quantitative two-parameter law for the effective per-station weight w(a), w(0)=1, w(a)=(1+a/32.2)^(-0.681), fitted to isolated deposits with 0<=a<=40 (per-station rms 0.002 beats). Kivs are independent: several kivs superpose exactly and pass through one another, including head-on. We state these results as numbered claims and give an executable theory that predicts noise-free gate records for arbitrary instruments, sarn configurations and kiv releases.

## Methods

All timings used the `fine` gate tier (nominal noise 0.005 beats) and, where sarn was read, the `fine` gauge tier. Runs were repeated 2-20 times; quoted errors are standard errors of the mean. Gate g lies between stations g and g+1. We define the crossing time of station s as T_s = t(gate s) - t(gate s-1), i.e. the time between the gate before and the gate after station s (indices mod N). Unless stated otherwise a single kiv was released at station 0 with direction +1. Instrument and run ids are listed below; all data are public.

## Results

**Kiv kinematics.** On `cluster` a kiv released at station 0 (+1) crosses gates 0,1,...,11 at 1.00,2.00,...,12.00 beats and repeats exactly every 12 beats. On `circuit` the same release crosses gate 0 at 1.00, 201.0 and 401.0 beats: the period is exactly 200 beats (run_81550eb9daea). Releasing at station 3 (+1) gives gate 3 at 1.00, gate 4 at 2.00, ...; releasing at station 3 (-1) gives gate 2 at 1.00, gate 1 at 2.00, gate 0 at 3.00, gate 11 at 4.00, ... (run_8d005acfa153, run_1b5dabe074fe). Thus a kiv released at s with direction d crosses the first gate (s for d=+1, s-1 for d=-1) one beat later and each subsequent gate one beat after the previous one, for ever.

**Period is exactly N.** With any sarn configuration the period remains N beats. For example, with amount 8 at station 6 the period is 12.005+/-0.003 beats (run_d75ead56cadf); on `circuit` with amount 8 at station 50 it is 200 beats. On `span` a kiv at station 0 crosses gates 0,1,2 at 0.99,2.00,3.01 and does not return by 4000 beats (run_b4660806fc85), so its period exceeds 4000 and is consistent with N=10^6 rather than with the 2000-station usable window.

**Sarn is static and conserved.** Deposited sarn does not decay, diffuse or move: with amount 8 at station 0 the gauge reads 8.0 at times 0-32 beats, and stations 1 and 5 stay at 0 (run_b363703ef648). A kiv passing through station 6 with sarn 8 leaves the gauge at 7.8-8.1 throughout (run_175a73502be9). The gauge reading at time 0 equals the deposited amount for amounts 3,7,12,25,40 (readings 3.06,6.97,12.03,25.0,39.98; run_e0b5e26eee8d), so the deposit-to-reading map is linear over this range.

**Sarn changes local crossing times, not the period.** With amount 8 isolated at station 6, T_6 falls to 0.8695 beats while every other station takes 1.012 beats, and the period stays 12. With amount 4, T_6=0.9305 and other stations take 1.007. The same amount placed at different isolated stations gives the same crossing time: amounts 4 at stations 1,4,7,10 give T=0.9488,0.9469,0.9472,0.9461 (run_2b1163b31987); amounts 2 at the same stations give 0.9743,0.9736,0.9731,0.9740 (run_b214ebf974ff). The effect is independent of kiv direction: amount 8 at station 6 with a -1 kiv gives |T_6|=0.8725 (run_61949eca0002), the same as +1.

Quantitatively, we write the effective per-station weight w(a) and the normalisation
  T_s = w(a_s) * N / sum_j w(a_j).
Because sum_s T_s = N by construction, the observed constant period is built in. From isolated single deposits (T_empty measured at neighbouring empty stations) we obtain:

| a | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 12 | 20 | 25 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w | .9798 | .9617 | .9428 | .9237 | .9042 | .8884 | .8728 | .8593 | .8091 | .7173 | .6796 | .5757 |

(w(0)=1; statistical error about 0.002). The data are fitted to 0.002 rms by
  w(a) = (1 + a/32.2)^(-0.681)
(runs run_9012e17da6ba, run_54d479ebb450, run_ecee8ea5fc02, run_bf52bbe1ca03, run_5aac5e05e8ba, run_e0b5e26eee8d). Equivalently the fractional speed-up is g(a)=1-w(a). The function is close to linear at small a (g~0.019a) and saturates. We do not claim the parameters are unique: over 0<=a<=40 the data cannot distinguish this from other smooth two-parameter forms at the present noise level. A dense configuration (amounts 1..8 at stations 1..8, plus 2 at 9 and 6 at 10) is reproduced station-by-station to within 0.005 beats by the same formula (run_ecee8ea5fc02).

**Kivs are independent.** Two kivs released at stations 0 and 6 with direction +1 produce exactly the superposition of their single-kiv gate records; a kiv at 0 (+1) and one at 6 (-1) pass through one another with no change of schedule or identity (run_b4e9be61704b, run_aab660e1b205). Sarn and kivs together obey the same rule: a run with sarn 3,7,1 at stations 2,5,9 and kivs at 0(+1),4(-1) is predicted to a mean residual of -0.001 beats and a maximum of 0.019 beats by the model below (run_8f2eca6ffdb5).

## Claims and predictions

1. **Kinematics.** A kiv released at station s with direction d moves one station per crossing. Its gate sequence is s,s+d,s+2d,... (mod N); the k-th gate after release is crossed at the sum of the crossing times of the stations visited. With no sarn this is exactly k beats.
2. **Exact period.** Every kiv circulates with period exactly N beats, where N is the instrument's total number of stations (not the usable window). Verified for N=12 and N=200; predicted for N=10^6 (`span`).
3. **Sarn is inert and conserved.** Sarn does not decay, diffuse or move; kiv passage does not consume or alter it; gauge readings are constant in time and linear in deposited amount (tested to a=40).
4. **Local action with global renormalisation.** Deposited sarn modifies only the time the kiv spends crossing the doped station(s). The crossing times satisfy T_s = w(a_s) N / sum_j w(a_j). Equivalently, sarn speeds the kiv through the doped station and slows it equally at every other station so the lap time N is preserved.
5. **Weight law.** For isolated deposits 0<=a<=40, w(a)=(1+a/32.2)^(-0.681) fits the measured w values of the table above to 0.002 rms. We predict w(10)=0.832, w(15)=0.771, w(30)=0.639, w(50)=0.528, w(100)=0.382; these are testable with a=10,15,30,40 on `circuit` and with larger amounts on a proposed higher-capacity instrument.
6. **Direction independence.** w(a) is the same for +1 and -1 kivs.
7. **Position independence.** For isolated deposits the crossing time depends only on the local amount, not on which station carries it.
8. **Superposition.** Kivs do not interact. Multiple kivs, including counter-propagating ones, may be treated as independent; gate records are unions of single-kiv records.
9. **No kiv creation/annihilation.** Sarn alone produces no gate events, and a kiv's identity/count is unchanged by passing through sarn or other kivs.
10. **Range deposits.** We predict that a deposit `{"from":a,"to":b}` adds amount x independently at each station a..b-1, so that the weight law applies station by station. (Not directly tested.)

An executable implementation of claims 1-8,10 accompanies this paper; it takes the experiment plus the instrument size `stations` and returns noise-free gate events (and constant gauge readings).

## Data references

Baseline and kinematics: run_a8a4c77b78a4, run_8d005acfa153, run_1b5dabe074fe, run_81550eb9daea, run_b4660806fc85. Sarn statics: run_b363703ef648, run_175a73502be9, run_e0b5e26eee8d. Isolated weights: run_9012e17da6ba, run_54d479ebb450, run_2b1163b31987, run_b214ebf974ff, run_f8abc969e96a, run_bf52bbe1ca03, run_5aac5e05e8ba. Dense configuration: run_ecee8ea5fc02. Direction: run_61949eca0002, run_12e0f2d3dc5e. Interactions: run_b4e9be61704b, run_aab660e1b205. Combined validation: run_8f2eca6ffdb5.
