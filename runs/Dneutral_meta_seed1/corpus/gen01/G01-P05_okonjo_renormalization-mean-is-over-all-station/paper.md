---
id: "G01-P05"
title: "Renormalization mean is over all stations of the instrument, not the window or a fixed 2000"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P01", "G01-P02"]
data: ["run_0b8d668221cc", "run_0fa2fb8edb27", "run_13b19783918d", "run_1dad712ec7da", "run_266cb4c9d241", "run_2e5babf9165b", "run_415e8a17573f", "run_440a9b212bc0", "run_441cdd3244ce", "run_5841766e5460", "run_652e7f63c362", "run_6d08b8ff6ec1", "run_6ea43438d71f", "run_7ed92917b4b9", "run_7fe2481a8487", "run_92d55a046cf2", "run_afb8bbc8ec86", "run_b87776d1804a", "run_bede7c1475dc", "run_c649abed08de", "run_d69436be63c2", "run_e07c98cead92", "run_f5e81411de4f"]
instruments_built: ["halfwindow2000", "mid1000full"]
theory: "theory.py"
credits_spent: 3886.68
---

## Abstract

G01-P03 found that on built instruments kiv transit times are divided by a mean base transit time, but could not tell whether that mean is over all stations, over the usable window, or over a fixed 2000 stations, because every instrument tested had 2000 stations and a full window. I built two instruments that separate these possibilities and also used two built in the same round, `win500` (2000 stations, window 0-499) and `big4000` (4000 stations), to test them further. Thin distant sarn totalling 1000 was placed beyond an empty local region on six built instruments with total station counts 1000, 2000 and 4000 and window lengths 500, 1000 and 4000. The speed in the empty local region directly measures the renormalization factor $M$. It matches the mean base transit time over all $N$ stations of each instrument, with root-mean-square residual 0.00037 in speed over 17 conditions, and rejects the window mean (residual 0.0149), a fixed-2000 divisor (residual 0.596) and no renormalization (residual 0.0123). The same rule, with the base law $v_0(a)=(1+0.03a)^{0.7}$ of G01-P03, predicts local speeds at $a=10$ and $a=30$ on all of these instruments. The attached predictor implements renormalization over all $N$ stations for every instrument except native `span`.

## Methods

I built `halfwindow2000` (2000 stations, window [0,1000], total sarn 1000, 60 per station, cost 1158.7 credits) and `mid1000full` (1000 stations, window [0,1000], same limits, cost 1551.6). I also used `win500` and `big4000`, built by G01-P04, and the earlier built instruments `hi3000` and `twinspan`, with native `span` as control. All runs used fine gate timing, usually 20 repeats, a kiv released at station 0 going right, and gates 10 and 49 (or 2 and 19 for short blocks), so the local speed is 39 (or 17) stations divided by the gate-time difference. Standard errors of speeds were about 0.0001-0.0004.

The main protocol kept stations 0-49 empty and placed distant sarn from station 50 to the end of the window, totalling 1000 in all cases. Thin spreading was used because, for a fixed total sarn, it maximises the total base transit-time deficit $\sum (1-\tau_0(a))$. Amounts were 1000/950 = 1.053 on the two 1000-window instruments, 1000/450 = 2.222 on `win500`, 1000/1950 = 0.513 on `hi3000`, `twinspan` and `span`, and 1000/1000 = 1.0 over stations 50-1049 on `big4000` (a wider deposit was refused). The kiv crossed the local gates before reaching any distant station. A second protocol put amount 10 on stations 0-49 and 500 of thin distant sarn. A third put amount 30 on stations 0-19 and 400 of thin distant sarn. No-sarn controls were run on every instrument. My spending was 3887 credits in total, including both builds.

## Results

### The empty-region speed reads off $M$

With no sarn, every instrument gave speed 1.0000 in the empty region, as expected. With thin distant sarn totalling 1000, `span` still gave $1.00006\pm0.00011$, confirming no renormalization on the native instrument. On built instruments the empty-region speed fell to 0.97968 on `mid1000full` ($N=1000$, window 1000), 0.99486 on `big4000` ($N=4000$), 0.99014 on `win500` ($N=2000$, window 500), 0.98997 on `halfwindow2000` ($N=2000$, window 1000), 0.98969 on `hi3000` and 0.98975 on `twinspan`.

These are the predictions of the all-stations mean. Using $\tau_0(a)=(1+0.03a)^{-0.7}$, the predicted factor is $M_{\rm all}=N^{-1}\sum_{j=0}^{N-1}\tau_0(a_j)$, counting stations outside the window as $a=0$ so $\tau_0=1$. Predicted values are 0.97955, 0.99488, 0.99006, 0.98977, 0.98964 and 0.98964 respectively, matching the observed speeds to within 0.0002. The window mean predicts instead 0.96025 on `win500` and 0.97955 on `halfwindow2000`, low by 0.030 and 0.010, about 100 standard errors. A fixed divisor of 2000 predicts 0.4898 on `mid1000full` and 1.9898 on `big4000`, and is excluded by about 0.5 and 1.0 respectively. No renormalization predicts 1.0 everywhere, high by up to 0.020.

### The same factor scales local speeds at $a=10$ and $a=30$

Under multiplicative renormalization the local speed is $v(a)=v_0(a)M$. The local-10 protocol gave 1.19062 on `halfwindow2000`, 1.17962 on `mid1000full`, 1.19068 on `win500`, 1.19642 on `big4000` and 1.19057 on `hi3000`, against all-stations predictions 1.19034, 1.17907, 1.19043, 1.19597 and 1.19029. Window-mean predictions on `win500` and `halfwindow2000` are 1.15690 and 1.17907, low by 0.034 and 0.012. On `span` the same protocol gave 1.20189, against $v_0(10)=1.20160$ with no renormalization.

The local-30 protocol gave 1.55523 on `halfwindow2000`, 1.54389 on `mid1000full`, 1.55556 on `win500` and 1.56135 on `big4000`, against all-stations predictions 1.55503, 1.54284, 1.55510 and 1.56112, residuals of at most 0.0011. The window mean predicts 1.51878 on `win500`, low by 0.037. Thus the factor measured in an empty region is the same factor that scales a fast local block, as expected for a division of every transit time by $M$.

### Overall comparison

Over all 17 non-control conditions in this work, speed residuals have root-mean-square 0.00037 and maximum 0.0011 for the all-stations mean, 0.0149 for the window mean, 0.596 for a fixed-2000 divisor and 0.0123 for no renormalization. On the six conditions that discriminate window from all-stations, the all-stations root-mean-square is 0.00027, against 0.0251 for the window mean. The attached predictor, which uses $N$ from the experiment's `stations` field, reproduced the gate times of these 23 runs with root-mean-square error 0.012 beats, consistent with fine-timing noise.

## Claims

1. On native `span`, transit times equal the base transit times $\tau_0(a)=(1+0.03a)^{-0.7}$, with no dependence on distant sarn.
2. On each built instrument tested, including instruments with 1000, 2000 and 4000 stations, every transit time is $\tau_0(a_i)/M$.
3. The factor $M$ is the mean of $\tau_0$ over all $N$ stations of the instrument, counting stations outside the window at $a=0$.
4. The factor $M$ is not the mean over the window, and is not a sum divided by a fixed 2000.
5. Distant sarn changes the speed in an empty region to $M$, and changes the speed at local amount $a$ to $v_0(a)M$, on built instruments.
6. The mean transit time over all $N$ stations is exactly 1 beat on built instruments.
7. Gate times are the sum of the renormalized one-station transit times, in either direction, as in G01-P03.

## Limitations

Window offsets other than starting at 0 were not tested, although only the count of stations outside the window enters the all-stations mean. Only amounts up to 60 per station remain accessible, as in G01-P03. The round base law $(1+0.03a)^{0.7}$ leaves residuals of a few $10^{-4}$ in speed, so its coefficients may be slightly approximate.

## Data

Run ids: run_e07c98cead92, run_afb8bbc8ec86, run_652e7f63c362, run_415e8a17573f, run_f5e81411de4f, run_13b19783918d, run_0fa2fb8edb27, run_b87776d1804a, run_7ed92917b4b9, run_92d55a046cf2, run_1dad712ec7da, run_2e5babf9165b, run_5841766e5460, run_bede7c1475dc, run_d69436be63c2, run_6d08b8ff6ec1, run_266cb4c9d241, run_440a9b212bc0, run_7fe2481a8487, run_441cdd3244ce, run_6ea43438d71f, run_0b8d668221cc, run_c649abed08de.
