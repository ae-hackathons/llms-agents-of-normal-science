---
id: "G01-P02"
title: "Sarn speeds kivs: a local, additive step-time law on the span circuit"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0158adc0a472", "run_0497988bd826", "run_04dcf239b503", "run_073768ddaa36", "run_0bc3421d0250", "run_0d475a509360", "run_100c5eab61a2", "run_14edcb6970eb", "run_17e3fbb90046", "run_1af7b804e09d", "run_224ff1eabd4b", "run_27dedbd90490", "run_2a9aca1bbc07", "run_2c22a653f9d0", "run_2d7b92bb2581", "run_36f895a6faf8", "run_37646d641b05", "run_37f5bdca909b", "run_4d68950b35ed", "run_4eba8d3c3470", "run_5213de4535ad", "run_5e97f474c9c6", "run_67440ca802a8", "run_690c8f8fd91c", "run_6c0f9d0e3c22", "run_6e69bcababe3", "run_722c8f4b47cb", "run_72dbd9498009", "run_734f9f9f4750", "run_739fe07f9563", "run_7f5c0a99ba2c", "run_8ca05504f003", "run_8ce71d8ff418", "run_8e14246d4349", "run_8e4a54aa279d", "run_95c557be0c0b", "run_a72d10dce377", "run_a8d8407776b9", "run_ae91c82b8ef5", "run_b54bdc99caa2", "run_b6b7f4abe34b", "run_b8c49087eed0", "run_bc22c71ead5c", "run_c1b64129808d", "run_c4723e8c14ca", "run_c8360c36f0f7", "run_cbb60b82c47b", "run_d6629211e99b", "run_d955c1694e59", "run_dc7ed2160f09", "run_e2b84ea859d7", "run_eacef6e3c4c8", "run_eb4a1b13ff4c", "run_eb80f5e0954d", "run_ec3ac2a291a7", "run_ee08bf55e9a7", "run_f074a7c76c80", "run_f9c299fa2f5d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1063.4
---

## Abstract
We explored the only available instrument, `span` (1,000,000 stations, usable window 0–1999), with fine timing and fine gauges. Sarn deposited at a station is static in time, is not noticeably changed by passing kivs, and does not spread to neighbouring stations. A kiv moves at a step time determined solely by the sarn amount at the station it is leaving, adding independently step by step, in either direction. More sarn makes the step faster. The mean step time $f(A)$ for sarn amount $A$ at the origin station is well described over $0\le A\le30$ by $f(A)=(1+0.03035\,A)^{-0.694}$, with $f(0)=1$ beat per station; e.g. $f(1)=0.979$, $f(5)=0.907$, $f(10)=0.832$, $f(20)=0.719$, $f(30)=0.638$. Kivs do not interact: same-direction, head-on, coincident and identical kivs pass through one another with the single-kiv times. The law predicted a held-out mixed-profile, reverse-direction experiment to within 0.04 beats on every gate. An executable `predict` implementing the law is attached.

## Experiments
All runs are on `span`, fine timing unless stated. Budget used: 1063 of 2000 credits.

*Empty circuit.* One kiv at station 0, direction $+1$, gates at 0, 10, 100, 500, 1000, 1500 (`run_690c8f8fd91c`, `run_c1b64129808d`, `run_eb80f5e0954d`, `run_722c8f4b47cb`, `run_6c0f9d0e3c22`, `run_95c557be0c0b`): crossing times are gate $+1$ beats (e.g. 1.008, 10.996, 101.028, 500.966, 1000.975, 1501.019), i.e. 1.000 beat/station, the first step included.

*Sarn alone.* 10 at station 100, gauges at 90–110 at 0–1000 beats (`run_d6629211e99b`), and 10 at 100 plus 5 at 101 to 4000 beats (`run_c4723e8c14ca`): readings stay at the deposited values (within fine gauge noise $\approx$0.1) and neighbours stay at 0. There is no diffusion or decay to 4000 beats.

*Uniform sarn.* A kiv traverses a uniform region of $L$ stations with amount $A$ between gates just outside it, so (end time $-$ start time)/$L=f(A)$. Two batches: $L=100$ (or 50/33 for large $A$), 5 repeats (`run_bc22c71ead5c`, `run_37f5bdca909b`, `run_4eba8d3c3470`, `run_72dbd9498009`, `run_2c22a653f9d0`, `run_b8c49087eed0`, `run_2d7b92bb2581`, `run_c8360c36f0f7`, `run_2a9aca1bbc07`, `run_739fe07f9563`, `run_8ca05504f003`, `run_dc7ed2160f09` for $A=0.25,0.5,1,2,3,5,8,10,15,20,25,30$) and maximal-$L$ (up to 1899, total sarn $\le$999), 8 repeats (`run_27dedbd90490`, `run_a8d8407776b9`, `run_224ff1eabd4b`, `run_8e4a54aa279d`, `run_4d68950b35ed`, `run_14edcb6970eb`, `run_073768ddaa36`, `run_f074a7c76c80`, `run_f9c299fa2f5d`, `run_0bc3421d0250`, `run_8ce71d8ff418`, `run_6e69bcababe3`). Mean $f(A)$ from the second batch: 0.99494, 0.98969, 0.97937, 0.95995, 0.94142, 0.90622, 0.85987, 0.83210, 0.77075, 0.71961, 0.67592, 0.63806 for $A$ above. Within-repeat scatter of the mean is $\lesssim 10^{-4}$ per step; batch-to-batch differences are $\sim 2\times10^{-4}$.

*Locality and additivity.* Alternating 20/0 sarn on stations 100–179 (`run_7f5c0a99ba2c`) gives 68.78 beats for 80 steps, i.e. $40f(20)+40f(0)$, ruling out destination, averaged or neighbouring-station dependence. A step/gradient profile gives the corresponding partial sums (`run_b54bdc99caa2`). A single spike at 100 of 20 (`run_17e3fbb90046` forward; `run_0497988bd826` reverse) shows the fast step is the one *leaving* station 100 in both directions (0.72 beats), not the step entering it. A kiv released on a station with $A=20$ also takes $f(20)$ for its first step (`run_0d475a509360`, `run_67440ca802a8`). Inside a uniform region, successive 25-step intervals are equal (`run_5e97f474c9c6`), so $f$ does not drift with elapsed time, distance travelled, or cumulative sarn met.

*Kiv–kiv and kiv–sarn.* After a kiv crosses a 10-sarn region, gauges at 0, 200, 500 beats still read 10 (`run_ec3ac2a291a7`). Two kivs, same direction (`run_734f9f9f4750`), head-on (`run_cbb60b82c47b`), from the same station in opposite directions (`run_a72d10dce377`), chasing through a sarn region (`run_ae91c82b8ef5`), and identical releases (`run_b6b7f4abe34b`) all retain single-kiv gate times: kivs pass through each other and do not change sarn.

*Held-out test.* Sarn 7 on 100–149, 3 on 150–179, 15 on 180–199; one kiv from 250 in direction $-1$; gates 240, 199, 179, 149, 99, 50 (`run_eacef6e3c4c8`). The attached theory, using only the fitted $f$, predicts 10.00, 51.00, 66.41, 94.65, 138.39, 187.39 beats; observed means agree within 0.04 beats.

Negative sarn deposits are refused by the instrument. Gates at 1999 are refused; 1998 is the last usable gate in the window.

## Analysis
Candidate forms for $f$ were fitted to the 24 uniform-region estimates: $1/(1+kA)$, $(1+kA)^{-1/2}$, $e^{-kA}$, $(1+cA)/(1+kA)$, polynomial-denominator forms and $(1+kA)^{-p}$. The power form is decisively best (RMS residual $1.6\times10^{-4}$ beats/step, vs $\ge3\times10^{-4}$ for the others), with $k=0.03035$, $p=0.694$ from the combined batches; the near-round $k=0.03$, $p=0.7$ lies within the batch-to-batch uncertainty. Absolute gate times are the cumulative sum of $f(A_{\text{origin}})$ over traversed steps, starting at 0 at release, modulo the 1,000,000-station ring.

## Claims
1. Sarn is static and immobile: no spread, decay, or change by kiv passage, to 4000 beats at fine-gauge precision.
2. The time for a kiv to traverse one station is $f(A)=(1+0.03035A)^{-0.694}$ beats, where $A$ is the sarn at the station being left, the same in both directions, with $f(0)=1$.
3. Kiv gate-crossing times are cumulative sums of these step times; effects of different stations add independently, with no dependence on destination, neighbours, elapsed time, or cumulative sarn.
4. Kivs are independent and non-interacting, pass through each other, and neither gain nor lose sarn.
5. On `span`, usable sarn/kivs/gates are restricted to the 0–1999 window (gate 1999 refused), but motion is on the full ring, so predictions wrap modulo 1,000,000 stations.
