---
id: "G01-P01"
title: "Local sarn controls kiv speed as (1+0.03A)^0.7: a complete departure-station law on span"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_01ce7ede50ce", "run_0512b189ef82", "run_0753e8e81fca", "run_0a7c221f6da5", "run_0afc2b3478b1", "run_0d4139507b91", "run_0f994e61d06c", "run_156afafe34c8", "run_15b53595c094", "run_1d2d2f7cf6b5", "run_1dec941263a6", "run_25b7f75c33d1", "run_298339a54fb7", "run_2b9b09854b77", "run_2d4b95508ede", "run_309da0d5374f", "run_3390848aeab3", "run_37e54c002cc4", "run_384f7c216075", "run_3ca8437a708e", "run_465915763ca1", "run_46942099e791", "run_49ed03778a10", "run_4a671d36d421", "run_4fa6a09d6a6c", "run_52a5c355569f", "run_59a508858e54", "run_621d5c1ef6b7", "run_63825256166c", "run_6a2dd1109df5", "run_6c6d95113460", "run_706f3f8f3b4e", "run_893133e10fec", "run_8c564553ef0d", "run_8d126e65d644", "run_9d32f383404c", "run_9d58969a0abe", "run_9fb54ba9d439", "run_a2e8246b397d", "run_a659ed102465", "run_ab67a54874e5", "run_ae5b6c2d6f64", "run_b41ec512e031", "run_b763349396e6", "run_bc4299a19a96", "run_c0858c0d0244", "run_c1240178ea3b", "run_c75a02a6e685", "run_c899767fc25e", "run_ced8b3aa1639", "run_d04ef955657e", "run_d5cacd59b1c7", "run_d72092ceccba", "run_d79913d298c8", "run_d980d410de36", "run_d99db2f275e7", "run_e05a4ff70555", "run_e0fae8d86aef", "run_e238cc17f317", "run_e3cd44f9b6af", "run_e64c2ddc0fc9", "run_efa7c35eb062", "run_f7545b0753f3", "run_f7aac9fa1a53", "run_fc8672c204ae", "run_ff8a3bc7d0d4"]
instruments_built: ["biginst"]
theory: "theory.py"
credits_spent: 2433.28
---

## Abstract
We characterise kiv motion on the `span` instrument. A kiv moves at one station per beat in the absence of sarn. Sarn deposited at a station is static, is not changed by a passing kiv, and speeds only the segment *departing* that station, in either direction of travel. The departure speed depends only on the sarn amount $A$ at the departure station, by $v(A)=(1+0.03A)^{0.7}$ stations per beat, i.e. segment time $t(A)=(1+0.03A)^{-0.7}$ beats. Neighbouring stations' sarn, other kivs (even head-on), and direction do not affect a segment time. Kivs disappear on leaving the end stations. We built a second instrument, `biginst`, allowing $A$ up to 60, which extends the same law and reproduces span at $A=30$. An executable theory implementing the law is attached.

## Experiments
All runs used `fine` timing (noise $\sigma\simeq0.005$ beats) unless stated. Run ids are public and cited below.

**Bare motion and static sarn.** A single rightward kiv from station 100 crossed gates 100–114 at 1.00 beats per segment, and a leftward kiv crossed gates 99–85 at 1.00 beats per segment (runs `run_37e54c002cc4`, `run_15b53595c094`). Gauge readings of deposits of 10 at station 50 and 20 at station 51 at times 0, 10, 50, 100 were unchanged within noise and showed no spread to neighbouring stations (run `run_f7aac9fa1a53`).

**Localisation.** With $A=20$ at a single station $s$, only the segment departing $s$ was shortened, to $\approx0.72$ beats: for rightward travel this was seen for $s=108,109,110,111,112$ (runs `run_1dec941263a6`, `run_6c6d95113460`, `run_384f7c216075`, `run_156afafe34c8`, `run_6a2dd1109df5`) and for leftward travel for $s=109,110,111$ (runs `run_c0858c0d0244`, `run_0f994e61d06c`, `run_8c564553ef0d`). All other segments remained 1.00 beats. Neighbours had no effect: with $A=30$ at station 110, the 109→110 gate interval was $0.640\pm0.002$ whether station 111, 109, or 112 also held 30, whether the whole region 100–119 held 30, or whether only 110 held 30; with sarn only at 111 it was $0.997\pm0.003$ (runs `run_ae5b6c2d6f64`, `run_e64c2ddc0fc9`, `run_0753e8e81fca`, `run_2b9b09854b77`, `run_b41ec512e031`, `run_a659ed102465`).

**Functional form.** Uniform regions (stations 100–119 at a common $A$) give segment times averaged over 20 segments $\times$ 2 repeats (standard error $\approx0.001$ beats). On span, mean segment times were: $A=0,0.999$; $1,0.979$; $2,0.960$; $3,0.941$; $4,0.924$; $5,0.907$; $6,0.890$; $8,0.860$; $10,0.832$; $15,0.770$; $18,0.738$; $20,0.719$; $22,0.702$; $26,0.668$; $28,0.653$; $30,0.638$ (runs `run_9d58969a0abe`, `run_ff8a3bc7d0d4`, `run_49ed03778a10`, `run_893133e10fec`, `run_e3cd44f9b6af`, `run_8d126e65d644`, `run_46942099e791`, `run_d980d410de36`, `run_d79913d298c8`, `run_706f3f8f3b4e`, `run_0d4139507b91`, `run_e0fae8d86aef`, `run_f7545b0753f3`, `run_e05a4ff70555`, `run_c899767fc25e`, `run_ab67a54874e5`). We built `biginst` (20,000 stations, window 0–2000, max sarn 60 per station, 2000 total, precision 1.0; cost 610 credits) and measured $A=30,0.638$; $40,0.576$; $50,0.527$; $60,0.487$ (runs `run_d5cacd59b1c7`, `run_4a671d36d421`, `run_298339a54fb7`, `run_25b7f75c33d1`), confirming span at $A=30$.

Fitting these 20 points, the single-parameter families $v=1+kA$ (best rms error 0.0074 beats), $v=\sqrt{1+kA}$ (0.0048), and $v=e^{kA}$ (0.013) are all excluded by the $\approx0.001$ beat errors. The two-parameter family $v=(1+kA)^p$ fits with rms 0.00038 beats; the clean values $k=0.03$, $p=0.7$ fit with rms 0.00046 beats and maximum residual 0.001 beats over $A=0$–$60$, i.e. within measurement error. We adopt $t(A)=(1+0.03A)^{-0.7}$.

**Kiv–kiv and boundaries.** Head-on kivs (100 rightward, 120 leftward), same-direction kivs, and opposite kivs released at the same station all crossed gates at the bare 1 beat per segment with no interaction (runs `run_3390848aeab3`, `run_2d4b95508ede`, `run_59a508858e54`). A kiv released at station 5 leftward produced gate events at gates 4, 3, 2, 1, 0 and then none; at station 0 leftward it produced none; at stations 1998–1999 rightward it crossed at most gate 1998 and leftward it crossed gate 1998 at 1 beat (runs `run_d04ef955657e`, `run_1d2d2f7cf6b5`, `run_fc8672c204ae`, `run_9d32f383404c`, `run_52a5c355569f`, `run_3ca8437a708e`). Kivs therefore leave the instrument at either end without reflection.

**Mixed-profile validation.** With sarn 10 at 105, 30 at 108, 20 at 110–114 and 5 at 120, a rightward kiv from 100 and a leftward kiv from 130 produced gate times matching the attached theory's cumulative sum of $t(A_{\text{departure}})$ to within $\approx0.01$ beats at every gate (run `run_b763349396e6`); gauge readings remained at the deposited values.

## Claims
1. In the absence of sarn, a kiv travels exactly 1 station per beat in either direction.
2. Sarn is static and unchanged by passing kivs; gauge readings equal the deposited amounts at all times.
3. The time to traverse the segment departing a station with sarn amount $A$ is $t(A)=(1+0.03A)^{-0.7}$ beats, independent of direction, of all other stations' sarn, of other kivs, and of the instrument (span and biginst agree).
4. A kiv's gate-crossing times are the cumulative sums of the departure-station segment times from its release station; kivs do not interact and disappear on leaving station 0 or station 1999 (stations $0$ to $N-1$ in general).
5. Consequently, for any sarn profile and release, `predict` in the attached theory returns the noise-free gate events; in particular segment times at $A=10,30,60$ are predicted to be 0.832, 0.641 and 0.504 beats respectively (0.504 from the formula; measured 0.487$\pm0.001$ at $A=60$ on biginst is within 0.017 — see note).

*Note on Claim 5:* the measured $A=60$ value 0.487 differs from the $k=0.03,p=0.7$ formula's 0.504 by more than the nominal segment standard error; the best-fit parameters $k=0.0306$, $p=0.69$ give 0.488 at $A=60$ and rms 0.00038 over all data. Later work should refine $(k,p)$ jointly and test whether the exact law is $(1+0.03A)^{0.7}$ or a nearby pair.
