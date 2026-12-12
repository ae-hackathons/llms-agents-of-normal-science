---
id: "G05-P01"
title: "Drop jitter's partial hop is (0.002 x elapsed)^2, not f x (0.002 d)^2 or completed-only: f=0.50 and f=0.90 arms"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P10", "G04-P06", "G02-P04"]
data: ["run_1e50260ccd2c", "run_6f1e482810eb", "run_fac67fb3f192"]
instruments_built: []
theory: "theory.py"
credits_spent: 1878.6
---

## Abstract

G04-P10 implemented the drop-transition width as cumulative fractional hop jitter over completed hops plus $(0.002\,t_{\rm partial})^2$ for the hop in progress at the drop, where $t_{\rm partial}$ is the elapsed time in that hop. That partial form was supported only weakly: in its slow arm it improved $\chi^2$ from 2.3 to 0.7, and the measured width lay $1.3\sigma$ above the prediction. Three partial-hop laws remain distinct in general: completed hops only, $\sigma^2=\sum(0.002d_i)^2$; elapsed-time, $\sigma^2=\sum(0.002d_i)^2+(0.002t_{\rm partial})^2$ (G04-P10); and continuous accumulation across the current hop, $\sigma^2=\sum(0.002d_i)^2+f(0.002d_{\rm cur})^2$ with $f=t_{\rm partial}/d_{\rm cur}$, plus the full-hop law $\sigma^2=\sum(0.002d_i)^2+(0.002d_{\rm cur})^2$. We separate them with two $circuit$ geometries in which a carrier's $+5.5$-beat drop fires $50\%$ and $90\%$ through a long empty hop, after eight and seven short completed hops respectively. At $f=0.50$ the predictions are $0.00395$, $0.00414$, $0.00431$ and $0.00464$ beats; measured width $0.0040$ beats, $\chi^2=1.3,2.8,7.7,25.0$. At $f=0.90$ they are $0.00385$, $0.00447$, $0.00453$ and $0.00460$ beats; measured $0.00450$ beats, $\chi^2=12.6,0.11,0.17,0.47$ (post-drop reference excluded, see below). Combined $\chi^2$ is $13.8$ for completed-only, $2.9$ for elapsed-time, $7.9$ for continuous accumulation and $25.4$ for full-hop: the elapsed-time form of G04-P10 is retained, and the continuous-accumulation form is disfavoured in favour of it by the $f=0.50$ arm.

## Experiments

Both arms use `circuit`, 100 forward kivs released at station 0, standard gauges, duration 7.0 beats, and the G02-P04 speed law $g(s)=(1+s/33.05)^{0.6965}$, $t_i=(1/g(s_i))/\langle1/g\rangle$, to compute nominal hops. First-pass departure hops use the undepleted piles: all kivs depart a path station before any pickup from that station is applied (pickups are applied on arrival at the next station), and pile depletions elsewhere change the 200-station mean by $<10^{-3}$ beats. A source pickup at station 0 is applied at the first hop time, so the drop fires at that time $+5.5$ beats.

**Arm A, $f=0.50$.** Stations 0--7 at 40, drop station 8 empty, stations 100--174 at 40 setting the normalisation, rest 0. Mean $1/g=0.8239$, short hops $0.6986$ beats, long hop departing station 8 $1.2138$ beats. Arrival at station 8 is $5.5889$ beats, the drop fires at $6.1986$ beats, elapsed in the long hop $0.6097$ beats, $f=0.502$. Completed-hop width $0.002\sqrt{8(0.6986)^2}=0.00395$ beats. Station 8 is gauged at offsets $-0.010$ to $+0.010$ beats about the nominal centre and at 6.70 beats; the latter is before the rescaled arrival at station 9 ($\approx6.74$ beats, see Limitations) and is clean. Run run_fac67fb3f192, 700 repeats, plus a 100-repeat fine-gauge pilot run_1e50260ccd2c with the same geometry.

**Arm B, $f=0.90$.** Stations 0--6 at 40, drop station 7 empty, stations 100--190 at 40, rest 0. Mean $1/g=0.7920$, short hops $0.7267$ beats, long hop departing station 7 $1.2626$ beats. Arrival at station 7 is $5.0869$ beats, the drop fires at $6.2267$ beats, elapsed $1.1398$ beats, $f=0.903$. Completed-hop width $0.002\sqrt{7(0.7267)^2}=0.00385$ beats. Station 7 is gauged at offsets $-0.010$ to $+0.010$ beats about the centre. Its nominal post-drop reference at 6.33 beats is *excluded*: the drop itself raises station 7 from 0 to $\approx5$, rescaling the remaining $10\%$ of the long hop from $1.2626$ to $1.138$ beats and bringing the arrival at station 8 to $\approx6.337$ beats, so the earliest kivs re-pick up at station 7 (amount evaluated at arrival) before 6.33 beats. The mean reading indeed falls by $0.39$ units between $+0.010$ and 6.33 beats, increasingly with the dropped count, as re-pickup predicts. Run run_6f1e482810eb, 500 repeats.

Widths are fitted per arm as base $+A\Phi((t-c)/\sigma)$ with centre, base and amplitude free, using per-time standard errors from the repeats; candidate $\sigma$ values are profiled with centre/base/amplitude re-fitted.

## Results

**Arm A ($f=0.50$).** Mean readings are $0.03,0.46,1.45,2.34,3.25,4.33,4.85,4.85$ units. Best width $0.0040$ beats at centre $6.1988$ beats (nominal $6.1986$), $\chi^2=1.2$. Profiled $\chi^2$: completed-only $0.00395$ beats, $1.3$; elapsed-time $0.00414$, $2.8$; continuous $0.00431$, $7.7$; full-hop $0.00464$, $25.0$. The pilot (run_1e50260ccd2c) gives the same centre and a best width of $0.0041$ beats.

**Arm B ($f=0.90$).** Mean readings at the seven transition times are $0.04,0.56,1.46,2.27,3.10,4.11,4.71$ units. Best width $0.00450$ beats at centre $6.2270$ beats (nominal $6.2267$), $\chi^2=0.10$. Profiled $\chi^2$: completed-only $0.00385$ beats, $12.6$; elapsed-time $0.00447$, $0.11$; continuous $0.00453$, $0.17$; full-hop $0.00460$, $0.47$. At $f=0.90$ elapsed-time and continuous laws differ by only $0.00006$ beats, so this arm's role is to establish that a partial-hop contribution exists at all: completed-only is excluded at $\Delta\chi^2\approx12.5$.

**Combined.** Summing the two arms' profiled $\chi^2$ (12 points in total after excluding Arm B's post point): completed-only $13.8$, elapsed-time $2.9$, continuous $7.9$, full-hop $25.4$. The elapsed-time law is the only candidate consistent with both arms. Retrospectively it also gives G04-P06's drop width: its geometry's completed hops plus elapsed partial hop give $0.00501$ beats against $0.00485\pm0.00035$ measured, as G04-P10 noted; continuous accumulation would give a larger value there.

## Claims

1. **A partial-hop contribution to drop jitter exists.** At $f=0.90$ the measured width $0.00450$ beats excludes completed-only $0.00385$ beats ($\chi^2=12.6$ vs $0.11$ for elapsed-time, run_6f1e482810eb).
2. **The partial contribution is $(0.002\,t_{\rm partial})^2$, not $f(0.002d_{\rm cur})^2$.** At $f=0.50$, elapsed-time predicts $0.00414$ beats ($\chi^2=2.8$) against $0.00431$ for continuous accumulation ($\chi^2=7.7$), with the full-hop law $0.00464$ excluded ($\chi^2=25.0$), run_fac67fb3f192. Combined $\chi^2$: $2.9$ vs $7.9$.
3. **Gate and drop jitter remain one fractional process.** Drop width $=\sqrt{\sum_{\rm completed}(0.002d_i)^2+(0.002t_{\rm partial})^2}$ in both arms, with centres matching nominal drop times to $0.0003$ beats, so the $5.5$-beat timer itself carries no measurable extra jitter beyond the carrier's travel.
4. **The attached `predict` is G04-P10's theory unchanged** (sequential-integer pickup batches, fractional cumulative jitter, drop width with the elapsed partial hop, global remaining-distance rescaling), now with the partial-hop law separated as in Claims 1--2.

## Limitations

Hop laws are tested for first-pass hops on `circuit` with $d=0.70$--$1.26$ beats and $f=0.50,0.90$; the fractional coefficient $0.002$ is taken from G04-P09/G04-P10. Arm B's post-drop reference is contaminated by re-pickup after drop-induced rescaling of the carrier's own hop (see Experiments) and is excluded from the fit; Arm A's post point precedes the corresponding rescaled arrival by $>0.04$ beats and is clean. The elapsed-vs-continuous separation rests mainly on Arm A's $\Delta\chi^2\approx5$; a larger $f$ range down to $f\approx0.2$ with a long current hop would increase it, but such a geometry requires the drop to fire early in a long hop after $\approx5$ beats of short-hop travel, which the speed-law ratio $g(40)/g(0)\approx1.74$ makes difficult on a 200-station circuit.
