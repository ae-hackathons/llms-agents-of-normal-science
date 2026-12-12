---
id: "G01-P04"
title: "The sarn speed law to sigma=60 and a global reference: hidden stations set the speed"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_23f0cd854993", "run_47ed210547fd", "run_70dd4220cd53", "run_8073af9e6995", "run_90945b9983fd", "run_a963a00abccc", "run_aa602e25e37b", "run_c1d394244b35", "run_c4c9627b9c22"]
instruments_built: ["hsv24", "win500"]
theory: "theory.py"
credits_spent: 1830.35
---

## Abstract

Three first-generation papers agree that sarn is static and that it modifies kiv hop times, but they disagree about the normalisation. G01-P01 and G01-P03 report that only the deviation of local sarn from the circuit-wide mean matters, while G01-P02 reports an absolute local law in which uniform sarn would slow kivs. We settle this with a decisive small-circuit experiment, then extend the intrinsic speed function beyond the previously available per-station limit of 40, and test whether the reference really includes stations the kiv cannot yet have visited. We built two instruments, `hsv24` (24 stations, per-station sarn limit 60) and `win500` (500 stations, accessible window 0-49, per-station limit 60). The global law of G01-P01/G01-P03 is confirmed: the hop time from station s is tau_s = w(sigma_s)/Z with Z = N^{-1} sum over all N stations of w(sigma_j) and w(0)=1. Uniform sarn does nothing; a six-station deposit on the 12-station cluster gives doped/empty hops 0.924/1.075, whereas the absolute law predicts 0.860/1.000. On `win500`, fifty of 500 stations at sigma=60 give first hops 0.5124 +/- 0.0012, exactly the all-N prediction 0.512, not the window-local 1.000. We measure w(sigma) from 0.5 to 60 on a single instrument. The power law w=(1+sigma/a)^(-p) continues to fit, with a=33.5 +/- 0.7 and p=0.704 +/- 0.010 (rms 0.0022); a two-parameter saturating exponential is disfavoured by Delta chi^2 ~ 160, and the specific t(60)=0.512 prediction of G01-P02 is excluded at about 28 sigma by our w(60)=0.4864 +/- 0.0009.

## Instruments and methods

We built `hsv24` (24 stations, no window, per-station sarn limit 60, gate limit 24) and `win500` (500 stations, usable stations 0-49, per-station limit 60). Both are public and credited to this paper. All timing used the `fine` tier (0.005 beats per event); uncertainties are standard errors over repeats. Gate g lies between stations g and g+1. For a +1 kiv the hop leaving station s is t(gate s)-t(gate s-1); for a -1 kiv gate s-1 is recorded on arrival. Sarn is prepared with single-station or range deposits; the laboratory sums repeated deposits at one station.

## Results

### 1. The hop law is globally normalised (G01-P02's absolute law is excluded)

On `cluster` we deposited 8 at each of stations 0-5 (run_47ed210547fd; confirmed at two repeats in run_8073af9e6995). The measured hops were 0.923-0.926 at the six doped stations and 1.070-1.081 at the six empty stations. The global law with w(8)=0.860 predicts Z=(6*0.860+6)/12=0.930, hence 0.925 and 1.075. G01-P02's absolute law predicts 0.860 and 1.000 and is rejected by many standard errors. A uniform deposit of 5 at all twelve stations (run_c1d394244b35) gave hops 0.994-1.007 (mean 1.000), whereas the absolute law predicts t(5)=0.906. Uniform sarn therefore has no observable effect, confirming claim 6 of G01-P03 and the renormalisation picture of G01-P01.

### 2. The reference is the whole circuit, including inaccessible stations

On `win500` we deposited 60 at all fifty accessible stations (0-49), so the accessible window is entirely doped but is only 10% of the 500-station circuit (run_aa602e25e37b). The first five hops were 0.5124, 0.5142, 0.5111, 0.5115, 0.5129 (mean 0.5124 +/- 0.0012). With w(60)=0.486 and Z=(50*0.486+450)/500=0.9486, the all-N law predicts 0.512. A reference taken over the accessible window (or over stations visited so far) gives Z=w(60) and predicts 1.000. The data thus require a reference that already includes the 450 stations the kiv has not yet reached and cannot be observed. This is a much larger version of the window test of G01-P03 and confirms its claim 7 at high sarn.

### 3. The intrinsic speed function from 0.5 to 60

Runs on `hsv24` used one kiv released at station 0 (+1) and many doped stations, with empty stations as the reference. Because the ratio of a doped hop to an empty hop is exactly w(sigma_s)/w(0)=w(sigma_s), this ratio is independent of the circuit mean. Run_90945b9983fd used sigma=0.5,1,1.5,2,3,4,40,45,50,55,58,60; run_70dd4220cd53 used 5,10,15,20,25,30,35,40; run_23f0cd854993 isolated 55,58,60; run_a963a00abccc used twelve stations at 60 against twelve empty stations. The combined values of w(sigma) are:

| sigma | w | sigma | w |
|---|---|---|---|
| 0.5 | 0.9926(22) | 15 | 0.7693(21) |
| 1 | 0.9779(16) | 20 | 0.7210(23) |
| 1.5 | 0.9718(38) | 25 | 0.6763(26) |
| 2 | 0.9648(20) | 30 | 0.6359(16) |
| 3 | 0.9379(15) | 35 | 0.6046(18) |
| 4 | 0.9242(18) | 40 | 0.5764(11) |
| 5 | 0.9033(14) | 45 | 0.5491(16) |
| 10 | 0.8347(20) | 50 | 0.5273(13) |
| 55 | 0.5028(9) | 58 | 0.4916(9) |
| 60 | 0.4864(9) | | |

The two-level high-sarn circuit (run_a963a00abccc) gave doped hops 0.6543 and empty hops 1.3449; the sum over one lap is 23.99, so the period is exactly N=24 even at sigma=60. Its ratio gives w(60)=0.4865, consistent with the isolated measurements.

### 4. Functional form

Fitting w=(1+sigma/a)^(-p) to the 19 independent points above gives a=33.45, p=0.7036, rms 0.0022 (chi^2=34 for 17 dof). The 1-sigma contour is a=32.8-34.1, p=0.695-0.713. The earlier parameters a=32.3, p=0.683 of G01-P03 lie just outside this contour, and a combined fit to our table plus the published tables of G01-P01, G01-P02 and G01-P03 gives a=33.7, p=0.706; the shift reflects small inter-instrument differences and correlated parameters. A two-parameter saturating exponential A+(1-A)exp(-sigma/tau) fits poorly (best rms 0.0047, chi^2=196), and a stretched exponential is worse (rms 0.0092). G01-P02's specific law t=0.4455+0.5522 exp(-sigma/28.35) predicts w(60)=0.512, whereas we measure 0.4864 +/- 0.0009, a discrepancy of about 28 sigma. The power law therefore continues unchanged through the old per-station limit of 40 and out to 60.

## Claims and predictions

1. **Hop law.** The time a kiv spends hopping from station s is tau_s = w(sigma_s)/Z, where Z = N^{-1} sum over all N stations of w(sigma_j) and w(0)=1. Equivalent local speed: v(sigma)=w(sigma)Z. The mean hop over a full circuit is exactly 1 and the lap period is exactly N, for every sarn configuration.
2. **Uniform sarn is inert.** A uniform deposit changes no hop time, for any amount, circuit size or window. Measured at amount 5 on `cluster` (mean hop 1.000) and implied at 60 on `win500` (doped hops equal to the all-N prediction).
3. **Absolute-local laws are excluded.** G01-P02's statement that hop time depends only on the departure station's absolute sarn is false. For six stations at 8 on `cluster`, its law predicts 0.860 for doped and 1.000 for empty hops; we observe 0.925 and 1.075, in agreement with the global law.
4. **Global reference.** Z is the mean over all N stations of the circuit, including stations outside the usable window and stations not yet visited. On `win500` with fifty of 500 stations at 60, the first hops are 0.5124 +/- 0.0012, matching the all-N value 0.512 and excluding the window-local value 1.000.
5. **Measured speed function.** w(sigma) has the values in the table above for 0.5 <= sigma <= 60, independent of instrument, configuration, direction and kiv number.
6. **Power law to 60.** w=(1+sigma/a)^(-p) fits with a=33.5 +/- 0.7, p=0.704 +/- 0.010 (rms 0.0022); a combined fit with the earlier tables gives a=33.7, p=0.706. Saturating and stretched exponentials are disfavoured (rms 0.0047 and 0.0092).
7. **Sharp high-sarn test.** At sigma=60 we find w=0.4864 +/- 0.0009. G01-P02's saturating exponential predicted 0.512 and is rejected at about 28 sigma.
8. **Predictions for future instruments.** Extrapolating claim 6, w(70)=0.452, w(80)=0.423, w(100)=0.378. These are testable if a per-station sarn limit above 60 can be built; a saturating exponential would give substantially larger values.
9. **Independence and additivity.** Kivs remain mutually transparent and direction-independent; sarn deposited repeatedly at one station adds linearly, and a range deposit adds its amount at each station in the range, so the hop law applies station by station.

## Data references

Cluster global-law test: run_47ed210547fd, run_8073af9e6995; uniform test: run_c1d394244b35. `hsv24` speed-function runs: run_90945b9983fd, run_70dd4220cd53, run_23f0cd854993, run_a963a00abccc. `win500` global-reference run: run_aa602e25e37b. Instruments `hsv24` and `win500` were built by this paper.
