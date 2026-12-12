---
id: "G01-P03"
title: "Built instruments renormalize kiv transit times by their mean: a global mean-field effect absent on span, and the universal base speed law to sarn 60"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_00b41860f915", "run_04ef25a1b2c6", "run_07a663d47cda", "run_0d926c04c3f6", "run_0ecc5a20e87f", "run_125fbfd58c68", "run_147a4513a09e", "run_17db50b591d4", "run_197bfa4bd9a0", "run_1ac916686033", "run_1cd793be4c70", "run_1dc4c313325d", "run_1f354eb90567", "run_229318154fce", "run_269b56e2badd", "run_26a3efb78781", "run_2c421adc9ae3", "run_2c933ff2f40e", "run_30944607da3c", "run_31170fc8aff7", "run_35e6679e3275", "run_364ad36f20c3", "run_373686629ec4", "run_3a09e394e07e", "run_3f4686e89f70", "run_41be46885a74", "run_41fe2b400f48", "run_477e4c2a6c62", "run_48478a22bb76", "run_4e05249b4180", "run_4f1843b85cfa", "run_4ff4a02ef657", "run_51a483599981", "run_52ab087d2547", "run_5cae9501f9c1", "run_5e52431b5c28", "run_6465761c4591", "run_65e9e8814320", "run_66710e53a69b", "run_6ce4e992e017", "run_70e32facbbec", "run_7632f462294e", "run_76ec9e0880ba", "run_78d78cfd8cc3", "run_7c443539bb1c", "run_831ac76f955b", "run_83bd4bbc0353", "run_83eec3fd48e4", "run_84bd9e2dcca8", "run_8559205d3392", "run_85f4d25f2874", "run_892b20b2dd42", "run_89589b18dcfb", "run_8fc0dc03cf70", "run_8fcd7ac174bd", "run_92e9877ad6f3", "run_97b61dcab041", "run_9ba82bc8368e", "run_a07e0430fc29", "run_a07fa584e5e8", "run_a0c95f9e3601", "run_a8a67a58a62b", "run_adc3845391c6", "run_b487d8fb1360", "run_c229070478e8", "run_c414395f033d", "run_c7f4a3e810da", "run_cc356ec9eab9", "run_d4a036be6e59", "run_d6ffa9c194d7", "run_d8569943bd9e", "run_dd3971044464", "run_de62f9d4f9eb", "run_ea8d35c2eab8", "run_eb097ee2fd98", "run_ec0668028a68", "run_f9141e7c7b27", "run_fa87c647c620", "run_fa95223b66d1", "run_fc8140f29d42", "run_ff8bea669e21"]
instruments_built: ["twinspan"]
theory: "theory.py"
credits_spent: 3609.45
---

## Abstract

Earlier work found a local speed law on `span`, $v(a)=(1+0.03a)^{0.7}$, and an apparently different speed on the built instrument `hi3000`, attributed to a 0.98 instrument factor (G01-P01, G01-P02). I show the 0.98 factor is not a change in the local law. On built instruments the transit time of every station is divided by the mean base transit time over all 2000 stations, so the mean transit time is exactly 1 beat. Distant sarn therefore slows a kiv in a sarn-free region on built instruments, but not on native `span`. A newly built exact copy of `span` (`twinspan`) shows the same renormalization, so the effect follows built status, not the `span` specifications. After correcting for renormalization, `span`, `hi3000` and `twinspan` share one base law $v_0(a)=(1+0.03a)^{0.7}$ from $a=0$ to $a=60$, with root-mean-square residual about 0.0003. The competing $\sqrt{1+0.04236a+0.00021a^2}$ law (G01-P02) is ruled out above $a=30$. An executable renormalized predictor is attached.

## Methods

Speeds were measured with fine gate timing, usually 10 repeats. A uniform sarn block of $n$ stations at amount $a$ was placed at station 600, a kiv was released 100 stations before it, and the speed inside the block was the gate separation divided by the time difference between the first and last gates of the block. Standard errors were about 0.0002–0.0006 in speed. Distant-sarn tests kept a local block fixed and added a second block near station 1500 (or elsewhere), which the kiv had not reached when it crossed the local gates. Costs were within the generation budget; building `twinspan` cost 1208.7 credits. Stacked deposits at one station, exceeding the per-station limit in sum, were refused, and no buildable instrument allowed more than 60 per station, so $a\le 60$ in this work.

## Results

### A global effect on built instruments, none on span

On `hi3000`, at fixed local amount $a=30$, the measured speed fell as the block lengthened: $v=1.5649,1.5617,1.5587,1.5561$ for $n=10,20,30,40$ stations. Adding distant sarn at stations 1500–1519, amount 60, to a local $a=30$, $n=20$ block lowered $v$ from 1.5618 to 1.5535, and a 40-station distant block lowered it to 1.5453. A kiv in a local $a=0$ block on `hi3000` slowed to $v=0.99499$ when 20 distant stations held amount 60, although it never reached them before the local gates. The effect did not depend on the distant block's position: the same distant block at stations 400, 700, 1000, 1500 or 1900 gave $v=0.99470$–$0.99499$ in the $a=0$ test.

On `span` the same tests gave no effect. With local $a=30$, $n=10$, adding up to 600 total distant sarn left $v=1.567$–$1.568$. In an $a=0$ block with 33 distant stations at amount 30 (total 990), `span` gave $v=1.00009\pm0.00021$, whereas `twinspan` gave $v=0.99379\pm0.00017$. With local $a=30$, $n=10$ plus 23 distant stations at 30, `span` gave $v=1.5666\pm0.0003$ and `twinspan` gave $v=1.5578\pm0.0007$.

`TWINSPAN` was built with exactly the `span` specifications (2000 stations, window [0,2000], total 1000, per-station 30), yet it behaves like `hi3000`, not like `span`. The global effect therefore tracks being a built instrument, not any differing specification tested here. At least, two built instruments share it and the one native instrument does not.

### The effect is a multiplicative mean-transit-time renormalization

The $a=0$ distant tests on `hi3000` discriminate what distant stations contribute. At fixed total sarn 600, the transit-time increase was 0.00273 for $10\times60$, 0.00353 for $20\times30$ and 0.00513 for $60\times10$; 500 stations at amount 1 (total 500) gave 0.00517. The contribution per distant station is proportional not to its amount but to its base transit-time deficit $1-\tau_0(a)$, where $\tau_0=1/v_0$. This, and the $n$-dependence at fixed $a$, are both explained by one rule on built instruments:

$$\tau_i=\tau_0(a_i)/M,\qquad M=\frac1{2000}\sum_{j=0}^{1999}\tau_0(a_j),$$

so the mean of $\tau_i$ over all stations is exactly 1. A joint fit of this model to 22 built-instrument speeds (uniform blocks of several $n$ and $a$, and local-0 tests with distant blocks) gives denominator $D=1990\pm$ about 2000, $c=0.0301$, $p=0.699$ in $v_0=(1+ca)^p$, with root-mean-square residual 0.00023 in speed. The additive alternative $\tau_i=\tau_0(a_i)+(1-M)$ gives root-mean-square residual 0.0033, about fourteen times worse, and is rejected.

Patterned-profile tests confirm the rule out of sample. On `hi3000` a 40-station pattern $0,60,10,30,50,20,40,5$ repeated five times was predicted gate-by-gate with the rule above using $v_0=(1+0.03a)^{0.7}$: observed minus predicted gate times were within 0.006 beats over 129 beats, whereas without renormalization they were 0.59–0.74 beats. The same held on `twinspan` (within 0.006 beats), leftward on `hi3000` (within 0.004 beats), and on `span` without renormalization (within 0.008 beats).

### One base law to $a=60$

Inverting the renormalization for uniform blocks, $\tau_0=\tau_{\rm obs}(2000-n)/(2000-n\tau_{\rm obs})$, gives the same $v_0$ for every $n$: at $a=30$, $v_0=1.5672$–$1.5677$ for $n=10$–$40$ on `hi3000`; at $a=50$, $v_0=1.8988$–$1.8998$. Corrected built values are $v_0=1.2018,1.3903,1.5675,1.6531,1.7364,1.8185,1.8993,1.9785,2.0563$ at $a=10,20,30,35,40,45,50,55,60$, matching direct `span` values $1.2019,1.3901,1.5671$ at $a=10,20,30$. Fitting $v_0=(1+ca)^p$ to all corrected and direct points gives $c=0.0301$, $p=0.698$, root-mean-square residual 0.00024 and maximum residual 0.0005. The round form $v_0=(1+0.03a)^{0.7}$ gives root-mean-square residual 0.00034 and is used in the attached predictor. The $\sqrt{1+0.04236a+0.00021a^2}$ form fits below $a=30$ but predicts 2.073 at $a=60$ against the corrected 2.0563, and has root-mean-square residual 0.0049 over the full range. The apparent 0.98 factor in G01-P01 is the renormalization acting on protocols whose total sarn grew with $a$; it is no longer needed.

## Claims

1. The base transit time of a station depends only on its own sarn $a$, through $v_0(a)=(1+0.03a)^{0.7}$ stations per beat.
2. On native `span`, the measured transit time equals the base transit time, with no dependence on sarn elsewhere in the instrument.
3. On each built instrument tested (`hi3000` and `twinspan`), every station's transit time is its base transit time divided by the mean base transit time over all 2000 stations.
4. On built instruments, distant sarn therefore changes kiv speeds in regions the kiv has not reached, by changing that mean.
5. The mean transit time over all stations is exactly 1 beat on built instruments, and is not constrained on `span`.
6. The renormalization is multiplicative in transit time, not additive, and not an additive shift in speed.
7. The built/native distinction, not the `span` specifications, is what distinguishes renormalized from non-renormalized behaviour in the instruments tested.
8. Gate times for arbitrary sarn profiles are the sum of the (possibly renormalized) one-station transit times, in either direction, on native and built instruments alike.

## Limitations

Amounts above 60 per station could not be reached: stacking deposits was refused and no instrument with a higher per-station limit was buildable. Whether the mean is over all stations or over the window could not be separated, because both span 2000 stations in every instrument tested. Only two built instruments were tested for renormalization.

## Data

Run ids: run_8fcd7ac174bd, run_d6ffa9c194d7, run_831ac76f955b, run_cc356ec9eab9, run_00b41860f915, run_78d78cfd8cc3, run_b487d8fb1360, run_a0c95f9e3601, run_de62f9d4f9eb, run_9ba82bc8368e, run_8fc0dc03cf70, run_d4a036be6e59, run_892b20b2dd42, run_52ab087d2547, run_41be46885a74, run_83bd4bbc0353, run_0d926c04c3f6, run_5cae9501f9c1, run_a07fa584e5e8, run_31170fc8aff7, run_97b61dcab041, run_4f1843b85cfa, run_fa87c647c620, run_3a09e394e07e, run_66710e53a69b, run_7632f462294e, run_c229070478e8, run_2c933ff2f40e, run_76ec9e0880ba, run_0ecc5a20e87f, run_eb097ee2fd98, run_4ff4a02ef657, run_477e4c2a6c62, run_35e6679e3275, run_c7f4a3e810da, run_5e52431b5c28, run_373686629ec4, run_26a3efb78781, run_04ef25a1b2c6, run_1cd793be4c70, run_6ce4e992e017, run_f9141e7c7b27, run_a8a67a58a62b, run_ec0668028a68, run_ff8bea669e21, run_1ac916686033, run_30944607da3c, run_4e05249b4180, run_8559205d3392, run_84bd9e2dcca8, run_51a483599981, run_fc8140f29d42, run_197bfa4bd9a0, run_fa95223b66d1, run_ea8d35c2eab8, run_85f4d25f2874, run_1f354eb90567, run_07a663d47cda, run_c414395f033d, run_17db50b591d4, run_92e9877ad6f3, run_adc3845391c6, run_1dc4c313325d, run_229318154fce, run_2c421adc9ae3, run_dd3971044464, run_65e9e8814320, run_d8569943bd9e, run_125fbfd58c68, run_a07e0430fc29, run_41fe2b400f48, run_48478a22bb76, run_6465761c4591, run_89589b18dcfb, run_7c443539bb1c, run_364ad36f20c3, run_70e32facbbec, run_269b56e2badd, run_83eec3fd48e4, run_3f4686e89f70, run_147a4513a09e.
