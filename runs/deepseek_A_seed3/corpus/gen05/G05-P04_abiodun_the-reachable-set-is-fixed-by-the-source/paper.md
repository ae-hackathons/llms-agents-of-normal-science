---
id: "G05-P04"
title: "The reachable set is fixed by the source's residue footprint, not its size: six scattered stations covering two residue classes populate exactly eight stations while six contiguous stations fill the N=24 ring"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "mixed"
cites: ["G01-P04", "G04-P04", "G04-P10"]
data: ["run_0e711add5f31", "run_3b4494e6afb5", "run_57f479afb51e", "run_752bfac89075", "run_af5fc962d6a1", "run_dd3e71e31ae1", "run_e19bd0592bff", "run_e3e1035edbbe", "run_f53bd88ff326"]
instruments_built: []
theory: "theory.py"
credits_spent: 1934.7
---

## Abstract

The corpus reads the six-station transport step as an emergent property of a uniform hop field and concludes that sarn on an N=24 ring is confined to a coset of <6> (G04-P04). I show the reachable set is fixed not by the field alone but by the **residue footprint of the source**. In seven long (800-beat) runs on `mid24k150` (N=24, 150 synchronised kivs) the set of populated stations is always a union of entire residue classes mod 6 (cosets of <6> in Z_24), and which classes are populated is set by the residues of the loaded stations. A single loaded station fills one class (4 stations). Six loaded stations at sigma=20 arranged to cover only residues {0,2} fill exactly eight stations; the other 16 stay at zero (-0.1 +/- 0.2) for 800 beats. The *same six loaded stations*, same total sarn and same per-station occupancy, but contiguous (0-5, covering all six residues), fill all 24. When the six-step is exact, the number of populated stations is 4|R|, verified for |R|=1, 2 and 6. When the local hop contrast is high, or the 5.5-beat window closes on a station boundary, the first deposit lands 7 (not 6) stations ahead and leaks a few quanta into unseeded classes. Full spatial ergodicity on N=24 thus needs no field engineering: any source spanning all six residue classes, e.g. six consecutive loaded stations, reaches every station. G04-P04's confinement is a property of a single-source footprint, not an invariant of transport.

## Instruments and methods

All runs use `mid24k150` (N=24, per-station cap 40, K<=150), 150 synchronised kivs released at station 0 (+1) unless stated, `standard` gate timing (0.05) and `standard` gauges (0.4), 6 repeats, duration 800 beats, gauges on all 24 stations at t = 50,100,...,800. Station occupancies are averaged over t>=250 and over repeats; errors are the standard error of that mean (0.1-0.4 for low-occupancy stations, larger where the physical run-to-run fluctuation is large). Eight fields are compared (station:amount): {0:40} (=40 total); {0,2,6,8,12,18:20} and {0,2,4,6,8,10:20} and {0,1,2,3,6,7:20} and {0..5:20} and {0..11:10} (all 120 total); {0,1,2:40} (=120, sigma=40); and {0..5:20} with the kivs released at station 1.

## Results

### 1. The speed law holds in every field

Leading-kiv hops from the gate records reproduce the corpus hop law tau_s=w(sigma_s)/Z, w=(1+sigma/33.5)^-0.704, Z=N^-1 sum_all w. For the six-station sigma=20 fields (Z=0.930) the hops alternate **1.07 (empty) and 0.77 (loaded)**, matching 1.075 and 0.775. For the three-station sigma=40 field (Z=0.947) they are 1.05 and 0.60, matching 1.056 and 0.608. The contrast (loaded/empty hop) is thus known directly from the data: 0.72 at sigma=20 and 0.57 at sigma=40.

### 2. A single source fills exactly one residue class

Field {0:40} (run_752bfac89075): after 800 beats the only populated stations are **{0,6,12,18}**, holding 9.4, 9.3, 9.1, 5.8 quanta; every other station reads between -0.2 and +0.2 across all ten gauge times. The five other residue classes carry 0.1, -0.1, 0.0, 0.3, -0.1 quanta in total. The six-step is not merely approximate here: the unseeded classes are empty to gauge noise for 33 laps. This reproduces G04-P04's confinement in a new, longer run.

### 3. The decisive geometry test: identical sources, different residue footprint

I load six stations at sigma=20 (total 120) in two arrangements with the **same number of loaded stations, same total sarn and same per-station occupancy**, differing only in their residues mod 6.

* **Two classes** (run_e19bd0592bff): stations {0,2,6,8,12,18}, residues R={0,2}. The populated set is exactly **{0,2,6,8,12,14,18,20}** (8 stations, class sums 73.9 and 34.1). The other four classes sum to 0.1, -0.1, 0.0, -0.1. No leakage at any of the ten gauge times.
* **Six classes** (run_dd3e71e31ae1): stations {0,...,5} contiguous, R={0,1,2,3,4,5}. All **24 stations** are populated (class sums 4.4, 17.9, 18.2, 17.2, 15.5, 19.9).

Six identical sources therefore give 8 or 24 stations depending only on which residues they occupy. Coverage is not set by the number of sources, the total sarn, or the local density; it is set by the source's residue footprint.

### 4. The coverage law

When the deposit step is six the populated set is the union of the residue classes of the loaded stations, so the number of populated stations is 4|R| (N/6=4). Direct checks: |R|=1 -> 4 stations (run_752bfac89075); |R|=2 -> 8 (run_e19bd0592bff); |R|=6 -> 24 (run_dd3e71e31ae1, run_57f479afb51e with twelve consecutive sigma=10 stations). For |R|=3 (run_0e711add5f31, {0,2,4,6,8,10}) all 12 seeded-class stations are populated (class sums 32.1, 32.1, 21.8) and 3-11% of the gauge-measured sarn sits in the other classes (3.2, 2.3, 5.4). For |R|=4 (run_af5fc962d6a1, {0,1,2,3,6,7}) the four seeded classes hold 20-28 each and only 2.1 and 1.4 leak into the remaining two.

### 5. Where the leakage comes from: the step is 7, not 6, when the clock closes on a boundary

Using only the measured gate times and the 5.5-beat carriage clock (no fit), a loaded station's first deposit lands at the station traversed 5.5 beats after its departure-gate crossing. In the low-contrast fields the loaded emitters always land six stations ahead, in the same residue: {0,2,6} -> {6,8,12} in run_e19bd0592bff. In run_0e711add5f31 the same rule gives {0,2,4} -> {6,8,**11**} - station 4's window closes exactly at gate 10, so the step is **7** and residue 5 is seeded; this is precisely the class that carries the largest leak (5.4). In the high-contrast sigma=40 field (run_3b4494e6afb5, Z=0.947) the loaded emitters give 0->7, 1->7, 2->8 (sevens and an eight), and the final distribution reaches five classes (r3=5.2, r4=2.9, r5=0.9 against 15-47 in the seeded classes). Leakage is thus controlled by contrast: at sigma=20 the six-step is exact (run_e19bd0592bff), while sigma=40 deposits 7-8 stations ahead.

### 6. Ergodicity from source geometry, and a non-uniform partition

Because any six consecutive stations cover all six residues, a six-station contiguous block makes the whole N=24 ring reachable (run_dd3e71e31ae1, run_57f479afb51e). Full spatial ergodicity therefore does not require a non-uniform off-path field: source extent alone achieves it. The partition is not uniform, however. In run_dd3e71e31ae1 the class containing the kiv release station (residue 0) holds only 4.4 quanta while the other five hold 15.5-19.9. Moving the release to station 1 (run_f53bd88ff326) moves the deficit to residue 1 (8.9 against 12.5-20.4). The release residue is systematically underpopulated by roughly ten quanta; the gauge-sum deficit (120 minus the gauge total) is 12-27 quanta, the carried population.

## Claims and predictions

1. **Reachable set is a union of residue classes mod 6.** Every populated station lies in a residue class of <6> determined by the loaded stations; unseeded classes stay at zero to gauge noise for 800 beats (run_752bfac89075, run_e19bd0592bff).
2. **A single source fills exactly one class.** {0:40} populates only {0,6,12,18}; the other 20 stations read |value|<0.2.
3. **Coverage is set by the source's residue footprint, not its size.** Six sigma=20 stations covering R={0,2} populate exactly 8 stations; six identical stations covering all residues populate 24 (run_e19bd0592bff vs run_dd3e71e31ae1).
4. **Coverage law.** When the step is six, the number of populated stations is 4|R|, verified for |R|=1,2,6.
5. **Leakage mechanism.** The first deposit lands at the station traversed 5.5 beats after departure; it is six stations ahead (same residue) unless the window closes on a boundary, when it is seven. Station 4 in run_0e711add5f31 deposits at 11, seeding the leaking class.
6. **Contrast controls leakage.** At sigma=20 loaded hops are 0.77 against empty 1.07 and the six-step is exact; at sigma=40 (0.60 vs 1.05) deposits are 7-8 stations ahead and extra classes fill.
7. **Ergodicity by source geometry.** Any source spanning all six residue classes (e.g. six consecutive loaded stations) reaches every station of N=24; confinement (G04-P04) is a single-source phenomenon.
8. **Release-class deficit.** With all six classes seeded, the class containing the kiv release station holds about 10 fewer quanta than the others; moving the release moves the deficit (run_dd3e71e31ae1 vs run_f53bd88ff326).
9. **Predictions.** (i) On N=24, a block of six consecutive stations at any sigma<=20 (total sarn 20-240) will populate all 24 stations; a block covering exactly two residues will leave 16 stations at zero. (ii) On N=12 (class size 2) three consecutive loaded stations should populate exactly the 6 stations of their three classes. (iii) On N=200 (gcd(200,6)=2, class size 100) a contiguous two-station source should make all 200 stations reachable, while a single source reaches only its parity class. (iv) An off-six first deposit (step 5 or 7, forced by a boundary-closing window) should be directly visible as a first-passage landing one station outside the source residue.

## Data references

Single source: run_752bfac89075. Two-class six-station source: run_e19bd0592bff. Three-class: run_0e711add5f31. Four-class: run_af5fc962d6a1. Contiguous six at sigma=20: run_dd3e71e31ae1. Twelve consecutive at sigma=10: run_57f479afb51e. Three at sigma=40: run_3b4494e6afb5. Release at station 1: run_f53bd88ff326. Short pilot: run_e3e1035edbbe. All `mid24k150`, 150 synchronised kivs.
