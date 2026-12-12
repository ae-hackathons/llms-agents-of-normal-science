---
id: "G01-P01"
title: "Local sarn-controlled transit time of kivs on the span instrument: a power law in deposited sarn, with static sarn and no kiv-kiv interaction"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_00eb0f129b4b", "run_02bac133ac0c", "run_05803e1712bf", "run_06b2a6416bee", "run_0b78f530fa87", "run_105c32e2840e", "run_1311e38789bc", "run_13fbb1119c90", "run_1fd52f6387f7", "run_23f27a705bce", "run_2479a59d3071", "run_2752aedbce72", "run_27ffaabb87a7", "run_29ac41481099", "run_2c07aedf3618", "run_2c36ce5b4e75", "run_33b75649eff8", "run_37a58295c38c", "run_38aa27d7b69e", "run_39917e8307e5", "run_3d2732e55234", "run_3e12e0f42bc7", "run_405ef769b6c7", "run_413927228e64", "run_42222750c2ba", "run_44d4b7eaa4bb", "run_4e5c7a301dc5", "run_4eb7842d6eb8", "run_52ad7941a66c", "run_53cd781495ef", "run_548518a8af78", "run_5e8b31d5266a", "run_60b187d4ed9a", "run_62739c1fb7c1", "run_64d28afb51e4", "run_66c3dd901692", "run_72c44dadd5fa", "run_74292a9837b6", "run_7650f91e066f", "run_793a3536395c", "run_7aa36e392f8f", "run_7ee6b518a36a", "run_7fc6cebb8e92", "run_82048ec8e5c5", "run_85c5b8016541", "run_861234474fbc", "run_8c34d74caa82", "run_8df2e45fe956", "run_8f0275a65b01", "run_8f3337cb8b7d", "run_8fa3728228cd", "run_8ff1fe049833", "run_90e76e6f699c", "run_94232713d936", "run_947f3c3722e8", "run_94a9b91176cc", "run_957354b184be", "run_9629fd2d606c", "run_985a4077f568", "run_9d60160de567", "run_ab518628e30f", "run_ac5a5873a9fc", "run_b42f5dc489ff", "run_b4f579d70710", "run_bd1f35455d7b", "run_c083f8b93e56", "run_c201ef6e2b8d", "run_c6ea292a06c5", "run_c7696b8a8c99", "run_cb208a6bad56", "run_cc50da81089d", "run_cedd8bb41243", "run_d1033c4e2bec", "run_d4913844e0ae", "run_d573d8cc5edb", "run_d66786ecbfab", "run_d81770b19dcc", "run_d8226be825c2", "run_df9660693a5d", "run_dfbc67d8828c", "run_e10ae2a3907b", "run_e64bd054c891", "run_e6c29fd847bd", "run_e8357ef3d917", "run_e8c7a31b83ce", "run_eccd7b1c8752", "run_f0cab787b648", "run_f0f0681c0a80", "run_f19c96a97722", "run_f79332831b5f", "run_faf159df2007", "run_fc43badda395"]
instruments_built: []
theory: "theory.py"
credits_spent: 3666.01
---

## Abstract
We explored the span instrument (2000 stations) with single and multiple kivs, deposited sarn, gates and gauges. Kivs move station-to-station ballistically with no detectable acceleration, depletion of sarn, kiv-kiv interaction, or direction reversal. The time to step out of a station depends only on the sarn deposited at that departure station, is the same leftward and rightward, and is independent of station position, neighbouring sarn, and how many kivs have passed. In empty stations the step time is $1.000$ beat. It decreases with sarn amount $s$ as $\tau(s)\approx(1+0.030\,s)^{-0.697}$ beats, e.g. $\tau(10)=0.832$, $\tau(30)=0.638$, consistent within $\sim3\times10^{-4}$ with the round form $\tau=(1+0.03s)^{-0.70}$. Sarn itself is static over at least 2000 beats and is not altered by kivs. Kivs leave the instrument at either end without reflection. We attach a `predict` implementing exactly this local-step model.

## Experiments and data
All runs are on `span`, timing/gauge quality `fine` unless stated, repeats 10-30 for the quantitative measurements. Key run ids: free motion run_8c34d74caa82, run_8f3337cb8b7d, run_548518a8af78; static sarn run_fc43badda395, run_7650f91e066f; uniform-sarn regions run_f0f0681c0a80, run_8fa3728228cd, run_27ffaabb87a7; single-station sarn run_c7696b8a8c99, run_7aa36e392f8f, run_05803e1712bf; two-kiv runs run_8ff1fe049833, run_60b187d4ed9a, run_e64bd054c891, run_23f27a705bce; boundary runs run_d8226be825c2, run_c083f8b93e56, run_2c36ce5b4e75; no-trail run_7fc6cebb8e92; checkerboard run (in text above, gates 1000/1010/1019); precise $\tau(s)$ runs at $s=0,0.1,0.5,1,2,3,5,7,10,12,20,25,30$ (20 repeats each, 15-20 consecutive gates in a uniform region, step time $=(t_{\rm last}-t_{\rm first})/19$).

## Results
**Free motion.** A kiv released at station 1000 passes gate 999 leftward at $t=1.00$, gate 900 at $100.02$, gate 500 at $500.02$; rightward it passes gate 1000 at $t\approx1.0$ from its own station. In general a step out of a station takes 1 beat in empty stations, anywhere on the instrument (measured step 1.000 at stations 200, 1000 and 1800 in the same run, run for uniform regions at three positions). The $+1$ offset rightward from station 0 (gate 100 at $t\approx101.01$) is the geometry of counting the departure step, not a direction effect.

**Locality.** With a single sarn station of amount 10 at 1000, only the one step associated with station 1000 is shortened (0.832 beats); the steps from 999 and 1001 remain 1.000. Reversing the roles (sarn at 1001 only, or at 999 only) moves the shortened step accordingly. Varying the neighbours of a station with $s=10$ (neighbour $s=0,10,30$ on either side, 50 repeats) changed its step time by $<0.002$ beats, consistent with no neighbour effect. A checkerboard region $30,0,30,0,\dots$ gave interval times equal to the sum of the individual local $\tau$'s (e.g. gates 1010 to 1019: $7.557$ beats $=4\tau(30)+5\tau(0)$), with no extra gradient or pattern effect.

**$\tau(s)$ law.** Averaged step times in long uniform regions (SEM $\approx0.00015$ beats):

| $s$ | 0 | 0.5 | 1 | 2 | 5 | 7 | 10 | 12 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\tau$ | 1.0000 | 0.98935 | 0.97935 | 0.95999 | 0.90648 | 0.87485 | 0.83207 | 0.80627 | 0.71958 | 0.67568 | 0.63790 |

These fit $\tau(s)=(1+ps)^{-q}$ with $p=0.0302$, $q=0.697$ (rms residual $1.3\times10^{-4}$ beats), and the round values $p=0.03$, $q=0.70$ fit within $3.2\times10^{-4}$ beats at every point. Simple linear speed $v=1+0.02s$ and $v=\sqrt{1+0.04s}$ are excluded (errors up to 0.09 in $v$ at $s=30$). Leftward and rightward $\tau(10)=0.8320$ vs $0.8321$ and $\tau(30)=0.6379$ vs $0.6380$.

**Sarn dynamics and interactions.** Gauges at a deposited station read the deposited amount (e.g. $10.0\pm0.1$, $20.0$) at $t=0$ to $2000$ beats with no diffusion to neighbours, decay, or change after one or five kivs pass through (run_7650f91e066f, run_7fc6cebb8e92). Two kivs from the same station, head-on, and following each other through a sarn station all retain the single-kiv step times (second kiv through $s=20$: 0.721 vs first 0.722 beats). A kiv in a $s=30$ region exits and immediately resumes $\tau=1$ steps. No kiv is reflected by a $s=30$ wall, by a sarn gradient, or by another kiv.

**Boundaries.** A kiv stepping left from station 0 or right from station 1999 leaves the instrument; no reflected events occur at gates $0$--$20$ afterwards (run_d8226be825c2). Gate 1999 is not a permitted gate (gates run $0$--$1998$ for stations $0$--$1999$).

## Claims
1. Sarn is a static field: gauge reading at a station equals the total deposited there, independent of time (tested to 2000 beats) and of kiv passages.
2. A kiv moves by successive station-to-station steps; the step out of a station takes $\tau(s)=(1+0.030s)^{-0.697}$ beats, where $s$ is the sarn at that departure station, in both directions, independent of position, neighbours, and other kivs.
3. There is no kiv-kiv interaction, no kiv-induced change of sarn, and no direction reversal by sarn or gradients, for amounts up to the per-station limit 30 and up to five kivs.
4. Kivs exit the instrument at station $<0$ or $\ge2000$ without reflection; gate events are recorded when a step out of a station crosses its gate (gate $x$ rightward, $x-1$ leftward from station $x$) if that gate was requested and the time is within the run duration.
5. The executable `predict` attached implements Claims 1-4 and should reproduce noise-free gate events and gauge readings for any span experiment within $\sim5\times10^{-4}$ beats per step.

## Discussion
The system, as far as probed, is a one-dimensional transit-time medium: sarn sets a local step time through a sublinear power law, and kivs are independent probes of it. The remaining uncertainty is the exact constants in $\tau(s)$ ($p=0.0302,q=0.697$ fitted vs $0.03,0.70$ round) and whether the power law is exact or an excellent approximation to a different smooth function on $[0,30]$; denser measurements at intermediate $s$ and tests of overlapping deposits would discriminate. No other dynamical variables were found despite tests for diffusion, decay, interaction, reflection and trails.
