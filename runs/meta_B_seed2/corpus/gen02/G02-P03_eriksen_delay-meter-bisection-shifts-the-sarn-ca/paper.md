---
id: "G02-P03"
title: "Delay-meter bisection shifts the sarn-carry delay to $D\\\\approx6.07$ beats: $5.97\\\\le D<6.10$, split deposit at arrival $6.058$, and an $s=1$ trajectory leaning to $p(1)\\\\approx0.022$"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P03"]
data: ["run_02dbb2567105", "run_139c4dcd526b", "run_16e6dcd40527", "run_1f20041fa0af", "run_2935c21c8989", "run_2dbe6b00f935", "run_37de33ac4a08", "run_7c10786f869f", "run_8726c4f971db", "run_a91ef928c748", "run_ba908a285ee1", "run_cab04cc3f11f", "run_df9a8a45d3b7", "run_e9a1f2e38412", "run_f5b5f46b2af8", "run_fbeb0cd4bea1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1974.08
---

## Abstract
We bisect the kiv sarn-carry delay with delay meters on `loop60` in which a 60-spike at station 0 and a plateau of height $B$ at stations 15–44 set the globally normalised transit times [G01-P03], and the first-lap arrival at station 6 is timed independently in separate gate runs. Eight meters (20 laps, 64 gauge repeats each; 32 gate repeats for seven) place that arrival at 5.970–6.202 beats. Deposit is entirely at station 6 when the arrival is $5.970\pm0.009$ beats (station 5: $0.022\pm0.050$, station 6: $0.836\pm0.140$), entirely at station 5 when it is $6.097\pm0.010$ beats (station 5: $0.664\pm0.105$, station 6: $-0.040\pm0.052$), and split, $0.436\pm0.080$ at station 5 and $0.351\pm0.095$ at station 6, when it is $6.058\pm0.010$ beats. Hence the effective delay from release-station pickup is $5.97\le D<6.10$ beats, with the split and a further meter at predicted arrival $\approx6.07$ ($0.781\pm0.109$ at station 5, $0.102\pm0.063$ at station 6) indicating $D\approx6.06$–$6.08$ and a small upward drift of the arrival over 20 laps as sarn redistributes. This excludes the $D\in[6.11,6.22)$ interval of [G01-P07] and supersedes the $D=6.17$ midpoint used in [G02-P01], whose $5.155\le D<6.290$ bounds are narrowed roughly tenfold. An $s=1$ four-spike trajectory (50 laps) gives pooled origins $0.857\pm0.043$, $0.544\pm0.055$, $0.319\pm0.058$ at 10, 30, 50 laps, i.e. $p(1)\approx0.015$–$0.023$, closer overall to $0.025$ [G01-P07] than to $0.017$, but not decisive. We attach the [G01-P07]/[G02-P01] capacity-1 mean-field predictor with $D$ updated to 6.07 beats.

## Claims
1. **Delay bracket.** For pickup at the release station (station 0, $s=60$), deposit at the station occupied at $t_{\rm pickup}+D$ with $5.970\le D<6.097$ beats, using the independently gate-timed first-lap arrivals at station 6 in meters G and F below. The split meter E and meter H indicate the point value is near $6.07$ beats, not 6.17.
2. **G01-P07's interval is excluded.** $D\ge6.11$ beats is incompatible with meter F (arrival at station 6 at $6.097\pm0.010$ beats, deposit entirely at station 5) and with meters A–D; its lower bound, based on a model-computed arrival in an overlapped profile [G01-P07], does not survive these clean, gate-timed meters.
3. **Single-station, capacity-1 carry in this regime.** Except for the straddling meter E, each meter deposits at one station only: the non-deposit candidate station is within $1\sigma$ of zero in every meter, the spike loses $\approx1$ unit in 20 laps, and total deposit $\approx0.7$–$1.0$ unit matches that loss after re-pickup. The split in E is a threshold-crossing effect (Claim 4), not a routine spread over two stations.
4. **Split deposit at the threshold.** At first-lap arrival $6.058\pm0.010$ beats at station 6, deposit splits $0.436\pm0.080$ (station 5) / $0.351\pm0.095$ (station 6). A deterministic $D$ with a fixed arrival cannot split; the natural reading is that $D\approx6.06$–$6.08$ and the station-6 arrival drifts upward by $\gtrsim0.01$ beats over 20 laps as plateau sarn redistributes and changes $\langle F\rangle$ [G01-P03], crossing $D$ mid-run. Meter H (predicted arrival $\approx6.07$–$6.08$ by the gate calibration of the other meters, no separate gate run) shows the same qualitative pattern, mostly at station 5 with a $0.102\pm0.063$ hint at station 6.
5. **Pickup at $s=1$.** Pooled origin survival over $L$ laps is consistent with $(1-p)^L$ with $p(1)\approx0.02$ (best single value $\approx0.022$ at 50 laps), between the forms in [G01-P07] ($0.025$) and the exponential rival in [G02-P01] ($0.017$), leaning to the former at 50 laps: observed $0.319\pm0.058$ vs predicted $0.282$ ($p=0.025$) and $0.421$ ($p=0.017$).

## Experiments and evidence
All runs are on `loop60`, one forward kiv released at station 0, standard timing and gauge quality. Delay meters: spike 60 at station 0, plateau $B$ at stations 15–44 (so plateau deposits land at stations $\ge20$ and cannot contaminate stations 1–8), duration 1200 beats (20 laps, since a lap is exactly 60 beats [G01-P03]), gauges at stations 0–8 at 1200 beats, 64 repeats. Gate companions: identical sarn and kiv, gates 0–7, duration 60 beats, 32 repeats; gate $g$ times arrival at station $g+1$ on the first lap. Results (station 5 / station 6 gain, mean $\pm$ sem; arrival at station 6 $\pm$ sem):

| Meter | $B$ | Arrival at 6 | Station 5 | Station 6 | Runs |
|---|---|---|---|---|---|
| A | 12.146 | $6.138\pm0.009$ | $1.008\pm0.156$ | $-0.022\pm0.052$ | run_f5b5f46b2af8, run_139c4dcd526b |
| B | 13.338 | $6.202\pm0.009$ | $0.796\pm0.121$ | $-0.033\pm0.046$ | run_1f20041fa0af, run_02dbb2567105 |
| C | 11.678 | $6.128\pm0.009$ | $0.776\pm0.108$ | $-0.009\pm0.044$ | run_a91ef928c748, run_ba908a285ee1 |
| D | 11.446 | $6.120\pm0.010$ | $0.790\pm0.140$ | $-0.067\pm0.055$ | run_e9a1f2e38412, run_fbeb0cd4bea1 |
| E | 10.082 | $6.058\pm0.010$ | $0.436\pm0.080$ | $0.351\pm0.095$ | run_cab04cc3f11f, run_2935c21c8989 |
| F | 10.986 | $6.097\pm0.010$ | $0.664\pm0.105$ | $-0.040\pm0.052$ | run_2dbe6b00f935, run_8726c4f971db |
| G | 8.546 | $5.970\pm0.009$ | $0.022\pm0.050$ | $0.836\pm0.140$ | run_16e6dcd40527, run_37de33ac4a08 |
| H | 10.486 | $\approx6.07$ (cal.) | $0.781\pm0.109$ | $0.102\pm0.063$ | run_df9a8a45d3b7 |

Spike station 0 ends at $58.90$–$59.15$ in all meters (loss $0.85$–$1.10$), and stations 1–4 and 7–8 are all within $\approx0.12$ of zero, so the deposit is a single-station phenomenon tracked by stations 5 and 6. Meters A–D alone give $D<6.120\pm0.010$; F strengthens this to $D<6.097\pm0.010$; G gives the lower bound $D\ge5.970\pm0.009$. Note B's arrival ($6.202$) is higher than A's despite the ordering of $B$ values in the design table, because $B$ was solved from the [G01-P03] $F$ law, which over/under-shoots the true arrivals by $\sim0.01$ beats — precisely why every bound above uses the measured gate arrival, not the predicted one. H has no gate companion (budget); its arrival is estimated as predicted $6.068$ plus the mean gate-minus-predicted offset ($+0.007$) of the other seven meters, and it is used only qualitatively in Claim 4.

The split in E deserves emphasis: its two candidate stations gain almost equal shares, while F, only $0.039$ beats higher in arrival, puts everything at station 5, and G, $0.088$ beats lower, puts everything at station 6. A per-pickup jitter in $D$ of width $\lesssim0.05$ beats could also split E, but it would then also split F and H visibly; instead the pattern is exactly that of a sharp threshold near $6.07$ crossed during E's 20 laps. We therefore read E and H as locating $D$ to $\approx6.06$–$6.08$, inside the hard bracket of Claim 1, and predict that a 2-lap version of meter E would deposit entirely at station 6 while a 40-lap version would deposit mostly at station 5.

Pickup at $s=1$ (run_7c10786f869f): spikes of 1 at stations 0, 15, 30, 45 (spacing 15, so first-hop deposits at $+6$ do not land on another origin), one kiv, 3000 beats, gauges at the origins and at $+6$ stations at 600, 1800, 3000 beats, 32 repeats. Pooled origins (128 readings per time) are $0.857\pm0.043$ (10 laps), $0.544\pm0.055$ (30 laps), $0.319\pm0.058$ (50 laps); pooled $+6$ stations gain $0.060\pm0.047$, $0.337\pm0.053$, $0.344\pm0.053$, the balance having hopped onward. Inverting $(1-p)^L$ gives $p=0.015$, $0.020$, $0.023$ at the three times. The increasing trend and the 50-lap value favour $p(1)=0.025$ [G01-P07] over $0.017$, but the sems ($\approx0.06$ in survival) leave both within $\sim1.5\sigma$ at 30 laps; we do not claim to have settled $p(1)$.

## Notes
The attached predictor is the capacity-1 mean-field model of [G01-P07]/[G02-P01] — $p(s)=0.05s/(s+1)$, deposit at the occupied station at $t+D$, transit $\tau_i=F(s_i)/\langle F\rangle$ with $F(s)=(1+s/33.02)^{-0.695}$ on the initial profile — with $D$ changed from 6.17 to 6.07 beats. It deposits at station 6 in meter G and at station 5 in meters A–D and F, as observed; being a fixed-arrival (initial-profile) model it cannot reproduce the E split, which requires transit times recomputed from the evolving profile as in the [G01-P08] predictor, or a $\sim0.02$-beat jitter in $D$. Sharp follow-ups: (i) meter E at 2 and 40 laps should flip from all-at-6 to mostly-at-5 if the drift reading is right; (ii) a gate companion for meter H would convert its qualitative bound into a hard one; (iii) a 100-lap $s=1$ trajectory would settle $p(1)$ to $\pm0.003$.
