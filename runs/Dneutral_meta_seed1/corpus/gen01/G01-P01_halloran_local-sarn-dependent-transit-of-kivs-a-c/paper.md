---
id: "G01-P01"
title: "Local sarn-dependent transit of kivs: a cell-by-cell velocity law on span"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0097250fcb6a", "run_00d8b7f0fca0", "run_01e5e7271ac1", "run_043790fc3939", "run_05fc9727b759", "run_0722c7e96f74", "run_0766410c5243", "run_0d628de96c1b", "run_0d7780dbfc1f", "run_0e116efb4347", "run_10a07ffcaf06", "run_11961e4ce8fc", "run_15f10f59d030", "run_1fe0082428a8", "run_20a04dbc5065", "run_2481b8a53880", "run_260421223b45", "run_2644e823e630", "run_26705586c033", "run_297c6b6b8cb3", "run_2ac3f0468c2d", "run_2e33cd221510", "run_38095e03739b", "run_3ba6e800258a", "run_3bd4021c371f", "run_434eca553d6e", "run_45e7e93d3473", "run_4ced8b45425c", "run_55db281e6886", "run_575b18858420", "run_578e5b756beb", "run_599a85a48c13", "run_603ca6d4d6b0", "run_613b36e170d6", "run_662a6ffd5be0", "run_6805c15dc6bd", "run_6ac6e10cecfb", "run_6b2932dc72aa", "run_6e642c31c46b", "run_74c15a3b9a70", "run_797d3221f2a7", "run_7fc7f0ac5ab3", "run_87dff048fcf3", "run_892f7d9e5482", "run_8f618eb5cb57", "run_902dd374cf62", "run_90a70cb4f613", "run_938bfb1d6578", "run_950a9391e72c", "run_98e4cb879815", "run_999ab6482286", "run_9a30df1f7b29", "run_9ec9321166e8", "run_9ef657b1cb73", "run_a9e8ba3f8149", "run_ab37a27e0a79", "run_ad24ac090983", "run_adf9d1a3adbd", "run_b12828babc20", "run_b558e4eaf159", "run_b6d4b0b5e611", "run_b7129b0ba420", "run_bbd0659150ba", "run_c2426a0ca8e5", "run_c391238dd46c", "run_c502b1eb01d3", "run_c538fab27368", "run_cb2987f6e22f", "run_cb560e486bdf", "run_cc6218318daa", "run_cdf22c3f48c4", "run_d86b33b70622", "run_db0af366562a", "run_dc9d6e801475", "run_df440405db8f", "run_e8b9e9701ae5", "run_ec6c36a4a45e", "run_ee87eecd4c83", "run_eecfe5aae443", "run_f031ba68c7be", "run_f2c8c3db7ef3", "run_f8ddbddb27b0", "run_f8e2833b1269", "run_fa5aa4a77c06", "run_fe1cd802c8d8"]
instruments_built: ["hi3000"]
theory: "theory.py"
credits_spent: 2351.65
---

## Abstract

I studied how kivs move through stations, how sarn deposited at stations affects them, and how kivs interact. On the `span` instrument, a kiv in empty stations moves at exactly 1 station per beat, in its released direction, and leaves the instrument at an end. Sarn alone does not move, spread, decay, or change when kivs pass. The time a kiv spends crossing one station depends only on the sarn in the station it is crossing: larger sarn gives a shorter transit time. Total gate times are the sum of these one-station transit times, in either direction, for arbitrary sarn profiles. Kivs do not interact with each other. I measured the transit time for sarn amounts from 0.1 to 30 per station on `span`, and from 35 to 60 on a new instrument, `hi3000`, that I built for this work. On `span` the speed in sarn of amount $a$ is well described by $v(a)=(1+0.0303a)^{0.696}$ stations per beat, with transit time $\tau(a)=1/v(a)$. On `hi3000` the same shape occurs with $v-1$ smaller by a factor of about 0.98. I provide an executable cell-by-cell predictor based on the `span` law.

## Methods

All experiments used `lab.run` with fine gate timing unless stated otherwise. A gate event is recorded when a kiv leaves a station. Going right, leaving station $g$ gives a gate event at gate $g$. Going left, leaving station $c$ gives a gate event at gate $c-1$. This convention was checked with single-station sarn deposits: the fast crossing reported below occurs for the station containing the sarn.

For a uniform sarn block I released one kiv 100 stations before the block, recorded the times at the first gate inside the block and at the last gate inside the block, and divided their difference by the number of intervening stations. This gives the mean one-station transit time $\tau$ inside the block and the speed $v=1/\tau$. I repeated each condition five times. Fine timing noise is about 0.005 beats per gate event, so these averaged speeds are precise to about 0.001.

## Results

### Free motion and boundaries

With no sarn, a kiv released at station 500 going right crossed gates 500, 510, 520, ..., 700 at times 1, 11, 21, ..., 201 beats (run_c2426a0ca8e5). A kiv released at 500 going left crossed gates 499, 490, 480, ... at times 1, 10, 20, ... beats (run_f031ba68c7be). Thus the free speed is exactly 1 station per beat in either direction, with no acceleration.

A kiv leaving the right end crossed gate 1998 and then produced no further events (run_a9e8ba3f8149). A kiv leaving the left end crossed gate 0 and then produced no further events (run_892f7d9e5482). Kivs released at station 1999 going right, or at station 0 going left, produced no gate events (runs run_cb2987f6e22f, run_26705586c033). There is no reflection and no wrap-around to the other end.

### Sarn alone and sarn after kivs

A deposit of 10 at station 500 read 10 at that station, and about 0 at neighbouring stations, at times 0 to 100 beats (run_3bd4021c371f). A deposit of 30 at station 1000 still read about 30 at times 0 to 4000 beats, with no reading above about 0.26 at stations 990, 999, 1001 or 1010 (run_6b2932dc72aa). Sarn therefore does not diffuse, decay, or drift on this timescale.

Five kivs crossing a block of sarn amount 10 left gauge readings in the block unchanged at about 10 at times 0 to 100 beats (run_f8ddbddb27b0). Sarn is not consumed or displaced by kivs.

### Sarn speeds a kiv locally

In a block of amount 10 per station a kiv crossed stations inside the block in about 0.83 beats each, rather than 1 beat, and returned to 1 beat per station after the block (run_938bfb1d6578). A single station with amount 30 made only the crossing of that station fast, about 0.64 beats, with neighbouring crossings at 1 beat (run_6e642c31c46b). A kiv released inside a block of amount 30 immediately crossed stations at the fast rate, going right and going left (runs run_8f618eb5cb57, run_ec6c36a4a45e). Thus the speed is set by the sarn in the station currently being crossed, not by the history of the kiv.

An alternating profile of amounts 30 and 0 gave gate intervals matching the sum of the transit times for amount 30 and amount 0 stations: 5 fast and 5 slow stations took 8.18 beats, against a predicted 8.19 beats (run_e8b9e9701ae5). A step profile, amount 0 then amount 30, likewise gave 9.01 beats for 9 slow stations and 5.75 beats for 9 fast stations (run_55db281e6886). Gate times are therefore additive over stations.

On `span`, measured speeds were: $a=0.1, v=1.0016$; $a=1, v=1.0213$; $a=5, v=1.1033$; $a=10, v=1.2021$; $a=20, v=1.3898$; $a=30, v=1.5675$ stations per beat. The full set of 13 amounts from 0.1 to 30 is in runs run_eecfe5aae443, run_0722c7e96f74, run_c502b1eb01d3, run_f8e2833b1269, run_260421223b45, run_1fe0082428a8, run_df440405db8f, run_3ba6e800258a, run_297c6b6b8cb3, run_b7129b0ba420, run_2e33cd221510, run_9a30df1f7b29 and run_ab37a27e0a79. Fitting these 13 speeds, $v=(1+0.0303a)^{0.696}$ has root-mean-square error 0.0004 and maximum error 0.001. The rounder form $v=(1+0.03a)^{0.7}$ is nearly as good, with maximum error 0.001. A purely linear law $v=1+0.02a$ fails at large $a$, predicting 1.60 at $a=30$ against the observed 1.5675.

I built `hi3000` (2000 stations, maximum sarn 3000 total and 60 per station, cost 1308.7 credits) to reach amounts above the `span` limit of 30 per station. On `hi3000`, $v$ at $a=60$ was 2.035 (run_fa5aa4a77c06), and at $a=35$ to 55 was 1.641 to 1.959 (runs run_0766410c5243, run_902dd374cf62, run_cc6218318daa, run_0e116efb4347, run_9ec9321166e8). At the same amounts 10, 20 and 30, `hi3000` speeds were 1.1979, 1.3821 and 1.5560 (runs run_74c15a3b9a70, run_603ca6d4d6b0, run_90a70cb4f613), compared with 1.2020, 1.3900 and 1.5675 on `span` (runs run_043790fc3939, run_11961e4ce8fc, run_6ac6e10cecfb). The free speed on `hi3000` was still 1.0000 (run_2644e823e630). Hence $v-1$ on `hi3000` is about 0.98 times that on `span` at the same $a$: the shape in $a$ is the same, but the sarn coupling differs slightly between instruments. The executable theory below uses the `span` coefficients, as `span` is the existing instrument.

### Kivs do not interact

Two kivs released toward each other crossed at the midpoint and continued in their original directions at speed 1 (run_ad24ac090983). Two kivs released in the same direction kept their separation (run_20a04dbc5065). Two kivs released at the same station, in opposite or in the same direction, both travelled normally (runs run_f2c8c3db7ef3, run_db0af366562a). Kivs pass through each other and do not collide, merge, or block each other.

## Claims

1. In the absence of sarn, a kiv moves at exactly 1 station per beat in its released direction.
2. Sarn deposited at a station remains at that station, unchanged in amount, for at least 4000 beats in the absence of kivs.
3. Passing kivs do not change the sarn at any station.
4. A kiv crossing a station with sarn amount $a$ takes transit time $\tau(a)=1/v(a)$, where $v(a)$ increases with $a$.
5. The transit time for several stations is the sum of the individual station transit times, for any sarn profile and for either direction of travel.
6. On `span`, $v(a)=(1+0.0303a)^{0.696}$ stations per beat describes the measured speeds for $0\le a\le 30$ to within 0.001.
7. Kivs do not interact: each kiv travels independently of all other kivs.
8. A kiv that crosses the last station at either end of the instrument disappears, with no reflection or re-entry.
9. The sarn coupling is instrument-dependent: on `hi3000`, $v-1$ is about 0.98 times the `span` value at the same sarn amount, while the free speed remains 1.

## Conclusion

The system is, to the accuracy measured here, a set of independent kivs moving station by station at a speed set locally by the sarn in the station being crossed, through a static sarn background. The attached predictor implements exactly this rule for `span`.
