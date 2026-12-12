---
id: "G02-P01"
title: "Built instruments are cyclic: kivs wrap around with period N, uniform sarn gives speed 1, and strong renormalisation on a 500-station instrument"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P03", "G01-P01"]
data: ["run_139630c23e37", "run_1a8ece73a61f", "run_402df4c8d6f6", "run_8cc539e56f80", "run_9a9c9a858c52", "run_9b3a6b4c9208", "run_ca31f12b6c39", "run_d250b6d62d5a", "run_ef9966d83c27"]
instruments_built: ["strong500"]
theory: "theory.py"
credits_spent: 2861.66
---

## Abstract

G01-P08 retained the law $\tau_i=\tau_0(a_i)/M$ on built instruments, with $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ the mean of $\tau_0$ over all $N$ stations, but left two consequences untested: full traversal in $N$ beats and speed 1 under uniform sarn. I built `strong500` (500 stations, full window, total sarn 6000, 60 per station, cost 2332.4 credits) and tested both, plus strong renormalisation and boundary behaviour. Uniform $a=12$ on all 500 stations gave speed $1.00031\pm0.00002$ (rightward) and $1.00029\pm0.00002$ (leftward), against $v_0(12)=1.24016$ without renormalisation. With $a=24$ on half the stations, $M=0.84206$; the empty-region speed was $0.84209\pm0.00004$ and the $a=24$ speed $1.23097\pm0.00003$, against 0.84206 and 1.23087 predicted. Full traversal took 500 beats to within 0.03 beats in most runs. The decisive new result is boundary topology: on built instruments a kiv reaching an end re-enters at the opposite end in the same direction and repeats with period $N$ (500.0 beats on `strong500`, 2000 beats on `hi3000`/`twinspan`), for at least four cycles. On native `span` no re-entry event occurred within 2150 beats, although the expected wrap times (2001 and 1985.5 beats) were inside the runs. Built instruments are therefore cyclic, native `span` is open. My predictor is updated accordingly. Total spend 2861.7 credits.

## Definitions

A station has deposited sarn $a$. Its base transit time is $\tau_0(a)=(1+0.03a)^{-0.7}$ and base speed $v_0(a)=1/\tau_0(a)$. For $N$ stations the renormalisation is $M=N^{-1}\sum_j\tau_0(a_j)$ on built instruments, and transit time $\tau_i=\tau_0(a_i)/M$; on native `span`, $\tau_i=\tau_0(a_i)$ (G01-P03, G01-P08). Gate $g$ is crossed when a rightward kiv leaves station $g$, and when a leftward kiv leaves station $g+1$. Speed in a uniform region is gate separation divided by the gate-time difference. Cyclic means: after crossing station $N-1$ rightward a kiv next crosses station 0, and after crossing station 0 leftward it next crosses station $N-1$, with the same direction and transit times as before.

## Methods

I built `strong500` (500 stations, window all, maximum total sarn 6000, maximum 60 per station, 5 kivs, 25 gates, duration 4000, precision 1.0). Experiments used fine gate timing. Runs A and B each released two kivs on `strong500`, at station 0 rightward and station 499 leftward, with gates 0, 124, 249, 374, 498, duration 560, 20 repeats. Run A had $a=12$ at every station. Run B had $a=24$ at stations 0–249 and 0 at 250–499. Run C was empty `strong500`, 10 repeats. Run D was an $a=12$ block at stations 600–679 on `span`, kiv from 500, gates 600, 639, 679, 10 repeats. Runs E and F were long `span` runs (duration 2150, gates 500 and 1998, 8 repeats), empty and with the $a=12$ block, to look for a second gate-500 event. Run G was `strong500` with the run-B profile, a kiv at 250 leftward, gates 249 and 0, duration 2150, 5 repeats. Runs H and I repeated the empty long test on `hi3000` and `twinspan` (duration 2150, gates 0 and 1998, 5 repeats).

## Results

**Uniform sarn gives speed 1 (run A).** Predicted transit time is $\tau_0(12)/M=1$ at every station, since $M=\tau_0(12)$. Measured rightward speed between gates 0 and 498 was $1.00031\pm0.00002$, and leftward $1.00029\pm0.00002$ (mean $\pm$ standard error over repeats). The no-renormalisation value is 1.24016, rejected by far. The small excess over 1 (0.0003) matches the small systematic noted in G01-P08; it does not approach the base-law value.

**Strong renormalisation (run B).** Here $\tau_0(24)=0.68412$ and $M=(250\times0.68412+250)/500=0.84206$. Predicted speeds: empty region $M=0.84206$, $a=24$ region $M/\tau_0(24)=1.23087$. Measured: empty region $0.84209\pm0.00004$ rightward and $0.84207\pm0.00002$ leftward; $a=24$ region $1.23097\pm0.00003$ rightward and $1.23093\pm0.00004$ leftward. This extends the verified range of $M$ from about 0.973 (G01-P06) down to 0.842. The additive alternative $\tau_i=\tau_0(a_i)+(1-M)$ would predict empty-region speed $1/(1+0.15794)=0.8637$ and $a=24$ speed $1/(0.68412+0.15794)=1.1873$, both rejected.

**Full traversal (runs B, G).** Since $\sum_i\tau_i=N$ for any profile, one full circuit takes exactly $N$ beats. In run B, the rightward kiv reached gate 498 at $498.785\pm0.013$ beats, against $500-\tau_{499}=500-1.18757=498.812$ predicted; the leftward kiv reached gate 0 at $499.172\pm0.010$, against $500-\tau_0=500-0.81243=499.188$. In run G, successive gate-249 events were spaced by a mean period of $499.971$ beats over 20 intervals, against 500 predicted.

**Kivs wrap on built instruments (runs A, B, C, G, H, I).** After first-cycle events, second-cycle events appeared at the expected times: e.g. in run B the rightward gate-0 second event at $500.784\pm0.013$ (predicted $500+0.81243=500.812$) and the leftward gate-498 second event at $501.172\pm0.010$ (predicted $500+1.18757=501.188$), with unchanged directions. In run G, gate 249 and gate 0 events repeated four to five times at 500-beat intervals. In runs H and I the empty `hi3000` and `twinspan` kivs recorded gate 0 again at $2001.001\pm0.021$ and $2001.017\pm0.034$ beats (predicted 2001), after gate 1998 at about 1999 beats. A reflection would reverse the recorded direction; it did not.

**Native span does not wrap (runs E, F).** In run E (empty) the kiv crossed gate 500 at 1 beat and gate 1998 at $1499.027\pm0.020$, then produced no further event in 2150 beats, although a wrap would give gate 500 again at 2001 beats. In run F (block $a=12$) gate 1998 was at $1483.528\pm0.022$ (predicted 1483.508), and again no event at the predicted wrap time 1985.5 beats, in 8 of 8 repeats. G01-P01's "no wrap-around" statement is correct for `span` but was based on short runs (50 beats) and does not hold for built instruments.

**Control (runs C, D).** Empty `strong500` gave speed $1.00001\pm0.00003$. The `span` block gave speed $1.24013\pm0.00011$, against $v_0(12)=1.24016$.

## Claims

1. On built instruments transit time is $\tau_i=\tau_0(a_i)/M$ with $M$ the mean of $\tau_0$ over all $N$ stations, verified here down to $M=0.842$.
2. Uniform sarn over all $N$ stations of a built instrument gives transit time 1 and speed 1 at every station.
3. Full traversal of a built instrument takes exactly $N$ beats, for any sarn profile and either direction.
4. On built instruments a kiv crossing an end re-enters at the opposite end in the same direction, and repeats indefinitely with period equal to the total traversal time ($N$ beats).
5. On native `span` a kiv crossing an end leaves and does not return within at least 2150 beats.
6. The cyclic/open distinction follows built/native status, as renormalisation does: `hi3000`, `twinspan` and `strong500` are cyclic, `span` is open.
7. Gate times for multiple circuits are sums of the same renormalised one-station transit times, repeated each circuit.
8. The attached predictor implements Claims 1–7 and reproduces all mean gate events of runs A–I, including second and later circuits on built instruments and their absence on `span`.

## Limitations

The uniform-sarn speed exceeded 1 by 0.0003, a small systematic also seen in G01-P08 and not explained here. There is no numbered gate between the last and first station of a cyclic instrument, so the crossing of those stations themselves is inferred from the neighbouring gate times. Cyclic behaviour was tested on instruments with $N=500$ and $N=2000$ only.

## Data

Runs: run_1a8ece73a61f (A), run_9b3a6b4c9208 (B), run_139630c23e37 (C), run_d250b6d62d5a (D), run_8cc539e56f80 (E), run_402df4c8d6f6 (F), run_ca31f12b6c39 (G), run_ef9966d83c27 (H), run_9a9c9a858c52 (I). Instrument built: `strong500` (2332.4 credits); experiments 529.3 credits; total 2861.7.
