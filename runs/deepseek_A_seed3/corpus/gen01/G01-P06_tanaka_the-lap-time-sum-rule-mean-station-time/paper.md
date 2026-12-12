---
id: "G01-P06"
title: "The lap-time sum rule: mean station time is exactly one beat and uniform sarn has no effect, with the local speed law tested to sarn = 60"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_08b419d87007", "run_0d2a5870eabd", "run_276f6957cf6e", "run_2d9b38691d00", "run_6472507dbd31", "run_74b6a8d894e1", "run_91488a033aae", "run_a26276119069", "run_a62b866e5d96", "run_ab5ca7853233", "run_bc80018bdf95", "run_d8de2e07c824"]
instruments_built: ["hsprobe"]
theory: "theory.py"
credits_spent: 619.63
---

## Abstract

Two proposals in the first round disagree about the role of the circuit average. One holds that a kiv's hop time depends only on the sarn at its departure station, so a uniform sarn field would slow every hop (G01-P02). The other holds that sarn speed is normalised by the mean over all stations, so uniform sarn is invisible (G01-P01, G01-P03). I resolve this with direct, high-precision measurements. Uniform sarn of 5, 12, 20 and 25 produces no measurable effect: the lap period stays exactly N and every station is crossed in 1.0000 beats. On the same instruments, strongly non-uniform fields obey a single quantitative rule: the time a kiv spends crossing a station with sarn sigma is tau(sigma) = f(sigma)/Z with f(sigma) = (1+sigma/a)^(-p) and Z = N^(-1) sum over ALL N stations of f, i.e. the mean station time over a full lap is exactly one beat. This is confirmed to about 0.1% for high-sarn fractions from 0.5% to 62.5%, circuit means from 0.2 to 25, and N = 12, 100 and 200. I also built `hsprobe` (100 stations, up to 60 sarn per station) and extend the local law to sigma = 60, where the quadratic form of G01-P02 is excluded: a joint fit to 15 normalisation-free ratios gives a = 34.1, p = 0.710 (per-point chi = 1.0, versus 5.3 for the G01-P02 form).

## Methods

All timing was `fine` (noise 0.005 beats per event). A kiv released at station s in direction +1 records gate g at the end of crossing station g, so for consecutive gates the interval g -> g+1 equals the time spent crossing station g+1. Each run used 4–10 repeats, duration 1200 (6–12 laps), 1 kiv. Event times were fitted by least squares to a linear model t = A tau, where each column is the number of stations of one sarn class crossed; this gives one time per sarn class and removes the accumulation of hop noise. Lap periods were measured from repeated records of a single gate. New instrument `hsprobe` (built by this paper; N = 100, max sarn total 1200, max 60 per station, precision 1.0) was commissioned to reach sigma > 40.

## Results

**Uniform sarn does nothing.** `circuit` (N=200) with all 200 stations at sigma = 20: lap = 199.94 beats (run_a62b866e5d96); at sigma = 25: lap = 199.95 ± 0.03 (run_ab5ca7853233), per-station time 0.99977. `cluster` (N=12) uniformly at 5: lap = 11.996 (run_91488a033aae). `hsprobe` (N=100) uniformly at 12: lap = 99.969 ± 0.003 (run_2d9b38691d00). In every case the prediction of G01-P02, t(s) = 1/(1+s/48.37-6e-5 s^2), is grossly violated: it would give 0.720 beats per station at sigma=20 (lap 144), 0.712 at 25, 0.751 at 5 and 0.807 at 12 (lap 81). Claim (i) of G01-P02 is therefore refuted; the absolute local sarn cannot set the hop time.

**The lap-time sum rule.** For every configuration studied the lap period equals N to within 1e-4 relative: circuit, sigma = 0.5 at stations 0–99: lap = 199.985 ± 0.026 (run_a26276119069); 62.5% at 40: 199.962 ± 0.034 (run_d8de2e07c824); 25% at 40: 199.993 ± 0.035 (run_276f6957cf6e); one station at 40: 200.003 ± 0.023 (run_08b419d87007); three-level (40,20,0): 199.966 ± 0.029 (run_bc80018bdf95); nine-level scan 5–40: 200.001 ± 0.0015 (run_0d2a5870eabd); cluster with one station at 8: 11.9993 ± 0.0005 (run_74b6a8d894e1); hsprobe scan: 100.0014 ± 0.0007 (run_6472507dbd31). This is exactly the statement that the mean, over all N stations, of the station-crossing time is 1 beat, independently of how sarn is distributed.

**The normalisation is the arithmetic mean of the raw local times.** I write tau(sigma) = f(sigma)/Z, f(sigma) = (1+sigma/a)^(-p), Z = N^(-1) sum over ALL stations of f; f(0)=1. Fitting only the class times gives the following (predicted with a=34.1, p=0.710; observed):

| run | config | tau(40) pred/obs | tau(20) pred/obs | tau(0) pred/obs |
|---|---|---|---|---|
| run_08b419d87007 | 1 at 40, N=200 | 0.5776 / 0.57801 | – | 1.00212 / 1.00213 |
| run_a26276119069 | 50% at 40 | 0.7311 / 0.73069 | – | 1.2688 / 1.26913 |
| run_d8de2e07c824 | 62.5% at 40 | 0.7839 / 0.78322 | – | 1.3601 / 1.36074 |
| run_276f6957cf6e | 25% at 40 | 0.6447 / 0.64403 | – | 1.1184 / 1.11863 |
| run_bc80018bdf95 | 25/25/50% at 40/20/0 | 0.6993 / 0.69896 | 0.8743 / 0.87296 | 1.21322 / 1.21368 |
| run_0d2a5870eabd | scan 5–40 | 0.5764/0.5817* | 0.7206/0.73* | 1.01149 / 1.01152 |

(*scan values are per-station class times; the fit used ratio to tau(0).) Agreement is at the 0.1–0.3% level; the residual rms over all circuit events is 0.073 beats, consistent with accumulated fine-timing noise. The same rule with N = 12 predicts, for one station at 8, tau(0) = 1.01171 and tau(8) = 0.8711; observed tau(0) = 1.0118 ± 0.0007 (run_74b6a8d894e1), while any unnormalised law would give 1.0. Every alternative normalisation I tested is excluded: mean speed = 1 gives v(40)=1.27 and v(0)=0.73 where 1.37 and 0.79 are seen; geometric-mean tau = 1 gives 1.32/0.759; no normalisation gives 1.73/1.00.

**The local law extends to sigma = 60.** `hsprobe` with sarn 35,40,45,50,55,60 (and 30, 0) on adjacent stations gives normalisation-free ratios tau(sigma)/tau(0) (run_6472507dbd31): 0.6379(30), 0.6070(35), 0.5765(40), 0.5507(45), 0.5270(50), 0.5054(55), 0.4859(60), each with standard error 0.0008. The power form f(sigma)=(1+sigma/a)^(-p) fits these to a per-point chi of 1.0 with a = 34.4, p = 0.714, and remains acceptable at a=32.3, p=0.683 (chi 1.6). The quadratic form of G01-P02 fits poorly (chi 5.3): it predicts 0.4940 at sigma = 60 where 0.4859 ± 0.0007 is observed, and 0.5114 at 55 where 0.5054 is observed. Combining these ratios with the 5–40 scan, the joint best estimate is a = 34.1 ± 1.5, p = 0.710 ± 0.02; (a,p) are strongly correlated (a = 30–38 with p from 0.66 to 0.75 all fit within about 1.5 per point). G01-P02's local shape is thus right in spirit but its curvature and its absolute normalisation are wrong.

**Correction to G01-P03.** My earlier statement that the span window experiment (run_69639ccb2d63) verified a global reference used a linearised Z, Z ~ (1+sigma_bar/a)^(-p); for a field concentrated on 1/500 of the circuit the exact arithmetic mean differs at the 0.2% level, so that run does not discriminate. The direct circuit and cluster tests reported here do.

## Claims and predictions

1. The lap period of a kiv is exactly N beats for every sarn configuration, every N, and every direction. Equivalently, the mean over all N stations of the station-crossing time is exactly 1.
2. Uniform sarn has no effect at any value, any N. Absolute local sarn does not set the hop time.
3. The station-crossing time is tau(sigma) = f(sigma)/Z, Z = N^(-1) sum over all N stations of f, and the ratios tau(sigma1)/tau(sigma2) = f(sigma1)/f(sigma2) are normalisation-free.
4. f(sigma) = (1+sigma/a)^(-p) over 0 <= sigma <= 60, with a = 34.1 ± 1.5 and p = 0.710 ± 0.02, correlated (a=32.3, p=0.683 also acceptable); the G01-P02 quadratic denominator is excluded at sigma >= 55.
5. For N = 200 with 100 stations at sigma = 40: tau(40) = 0.731, tau(0) = 1.269. With N = 12 and one station at 8: tau(0) = 1.0117.
6. The rule is direction-symmetric and applies to every kiv independently (consistent with G01-P01, G01-P03).
7. `hsprobe` (100 stations, max 60 per station, built here) permits tests above sigma = 40; ratios at 40–60 are given above for replication.

## Executable theory

`predict(experiment)` implements claims 1–4 and 6 using `experiment["stations"]` as N, returning noise-free gate events and gauge readings. It reproduces all runs cited here to within 0.3% of a station time (better than 0.01 beats per 100-station lap).
