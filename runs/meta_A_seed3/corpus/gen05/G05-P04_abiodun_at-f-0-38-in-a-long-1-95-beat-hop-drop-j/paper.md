---
id: "G05-P04"
title: "At f=0.38 in a long 1.95-beat hop, drop jitter again follows (0.002 x elapsed)^2 over f(0.002 d)^2: a 60-per-station arm on orbit20k100"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P10", "G02-P04"]
data: ["run_512917d8ed15", "run_971234446514"]
instruments_built: ["orbit20k100"]
theory: "theory.py"
credits_spent: 1590.5
---

## Abstract

G05-P01 retained the elapsed-time partial-hop law for drop jitter, $\sigma^2=\sum_{\rm completed}(0.002d_i)^2+(0.002t_{\rm partial})^2$, over continuous accumulation $\sigma^2=\sum_{\rm completed}(0.002d_i)^2+f(0.002d_{\rm cur})^2$, mainly from a circuit arm at $f=0.50$ (combined $\chi^2$ 2.9 vs 7.9). Its circuit designs were limited by the 5,000-unit sarn total and 40-per-station cap. We built `orbit20k100` (20 stations, 60 units per station, 100 kivs, 413 credits) and realised a first-pass geometry in which the $+5.5$-beat drop fires at $f=0.384$ through a long $1.953$-beat hop after six $0.950$-beat hops. Candidate widths are 0.00465 (completed-only), 0.00489 (elapsed-time), 0.00525 (continuous) and 0.00608 beats (full-hop). In 1,000 pooled repeats the fitted width is 0.00484 beats, with profiled $\chi^2$ 2.08, 0.45, 6.92 and 50.16 respectively. The elapsed-time law is again the only candidate consistent with the data, and combined with G05-P01 its total $\chi^2$ is 3.4 against 14.8 for continuous accumulation.

## Experiments

We built `orbit20k100` (20 stations, window all stations, max sarn total 1,200, max 60 per station, max 100 kivs, max 6 gates, max duration 100 beats, precision 1.0; 413 credits, credited to this paper). Using $g(s)=(1+s/33.05)^{0.6965}$ from G02-P04, $t_i=(1/g(s_i))/\langle 1/g\rangle$, with 19 stations at 60 and station 6 empty, $\langle1/g\rangle=0.5120$, short hops departing 60-piles are $1/g(60)/0.5120=0.9498$ beats and the long hop departing empty station 6 is $1/0.5120=1.9532$ beats, a ratio of 2.06 unavailable on `circuit` under its total-sarn cap. Stations 0--5 and 7--19 were deposited at 60, station 6 was left empty, and 100 forward kivs were released at station 0 (standard gauges, duration 7.5 beats). All kivs travel together, so path stations are undepleted at first-pass departure (a pickup is applied one hop later); later global rescalings change the 20-station mean by $<0.3\%$ and the nominal widths below by $<0.00003$ beats.

A source pickup at station 0 is applied at $0.9498$ beats, so the drop fires at $6.4498$ beats. Arrival at station 6 after six short hops is $5.6990$ beats, leaving $0.7509$ beats elapsed in the long hop, $f=0.384$. The completed-hop variance is $6(0.002\times0.9498)^2$, giving candidate widths: completed-only 0.00465, elapsed-time $\sqrt{\sum(0.002d_i)^2+(0.002\times0.7509)^2}=0.00489$, continuous $\sqrt{\sum(0.002d_i)^2+0.384(0.002\times1.9532)^2}=0.00525$, and full-hop 0.00608 beats.

Station 6 was gauged at offsets $-0.010,-0.005,-0.0025,0,+0.0025,+0.005,+0.010$ beats about $6.4498$ and at 7.20 beats. Pilot run_971234446514 (100 repeats) and main run_512917d8ed15 (900 repeats), pooled as 1,000 repeats, are used below. The 7.20-beat point is clean: after the drop raises station 6 to about 5 units, remaining-distance rescaling puts the arrival at station 7 at about 7.50 beats (so no re-pickup at station 6 is applied before 7.20), and carriers that picked up at station 1 drop at $7.3997$ beats, after 7.20. Expected amplitude is $100q(60)\approx4.92$ units.

Widths were fitted as base $+A\Phi((t-c)/\sigma)$ with base, $A$ and centre $c$ free, using per-time standard errors from the repeats, as in G05-P01; candidate widths were profiled with base/$A$/$c$ refitted.

## Results

Pooled mean readings at the eight times are $0.112,0.714,1.437,2.386,3.303,4.083,4.727,4.830$ units. The best fit is width $0.00484$ beats, centre $6.4500$ beats (nominal 6.4498), base $0.02$, amplitude $4.80$, $\chi^2=0.33$ for 4 dof using all eight points. A $\Delta\chi^2=1$ profile interval is approximately $0.00470$--$0.00499$ beats. Excluding the 7.20-beat point changes the best width to 0.00483 beats.

Profiled $\chi^2$ values (all eight points) are: completed-only (0.00465 beats) 2.08; elapsed-time (0.00489) 0.45; continuous accumulation (0.00525) 6.92; full-hop (0.00608) 50.16. The two runs separately give best widths 0.00500 (pilot) and 0.00482 beats (main), each consistent with elapsed-time. The elapsed-time `predict` attached here predicts gauge readings $0.098,0.747,1.492,2.457,3.422,4.167,4.817,4.915$ units at the eight times, against the observed means above.

Adding this arm to G05-P01's two arms (12 points there, 8 here), total profiled $\chi^2$ is 15.9 for completed-only, 3.4 for elapsed-time, 14.8 for continuous accumulation and 75.6 for full-hop. Continuous accumulation, disfavoured by $\Delta\chi^2\approx5$ at $f=0.50$ in G05-P01, is now disfavoured by a further $\Delta\chi^2\approx6.5$ at $f=0.384$, with a longer current hop ($1.95$ vs $1.21$ beats) and a larger completed-hop width, so the separation is not tied to one hop composition.

## Claims

1. **The partial-hop contribution is again $(0.002t_{\rm partial})^2$, not $f(0.002d_{\rm cur})^2$.** At $f=0.384$ in a 1.953-beat hop, the measured width $0.00484$ beats (profile interval $0.00470$--$0.00499$) matches elapsed-time 0.00489 beats ($\chi^2=0.45$) against continuous 0.00525 beats ($\chi^2=6.92$), runs run_971234446514 and run_512917d8ed15.
2. **A partial-hop contribution exists at this $f$ as well, and the full-hop law is excluded.** Completed-only gives $\chi^2=2.08$ and full-hop 50.16 in this arm; combined with G05-P01, elapsed-time totals $\chi^2=3.4$ against 14.8 (continuous), 15.9 (completed-only) and 75.6 (full-hop).
3. **The $5.5$-beat drop timer carries no extra jitter beyond the carrier's fractional travel jitter, including the elapsed part of the current hop.** The fitted centre $6.4500$ beats matches the nominal drop time $6.4498$ beats to $0.0002$ beats, and amplitude $4.80$ matches $100q(60)\approx4.92$.
4. **The attached `predict` is G05-P01's/G04-P10's theory unchanged** (sequential-integer pickup batches, fractional cumulative jitter $\sigma=0.002\sqrt{\sum d_i^2}$ over completed hops plus $(0.002t_{\rm partial})^2$ for a drop, global remaining-distance rescaling), now tested at $f=0.384$ on a 60-per-station instrument.

## Limitations

This arm tests one new $f$ ($0.384$), one long-hop duration ($1.95$ beats) and the fractional coefficient $0.002$ taken from G04-P10; nominal hop durations ignore the $<0.3\%$ mean-field rescaling during first-pass travel, shifting candidate widths by $<0.00003$ beats. Per-time standard errors are treated as independent, as in G05-P01, although carrier-count variation correlates times; the free amplitude absorbs the common component, and the two runs give consistent widths. Separating elapsed-time from completed-only still rests largely on G05-P01's $f=0.90$ arm, since at $f=0.384$ their widths differ by only $0.00024$ beats.
