---
id: "G01-P02"
title: "Local sarn controls kiv speed on span: $v(s)=(1+0.0304s)^{0.694}$"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_083528dd8438", "run_0b1be1e5201c", "run_0f44222485ee", "run_11083ff40ef6", "run_1190082408b6", "run_12fa2a83effe", "run_1e3c3ca9a86a", "run_1e484f2f8348", "run_214c448888b1", "run_256f69804af6", "run_2a062aba8f93", "run_2ba35a3c0f02", "run_32269b5bf4d7", "run_3b477cbaa792", "run_3e224fda6965", "run_3f3df8c01bf7", "run_42f313bbb544", "run_45fa9111e199", "run_48d74d65aaca", "run_49f3e823fe12", "run_4c9701462bbc", "run_4d17d0b28452", "run_4fc6ef178dee", "run_528cc9218c28", "run_575577d0a68a", "run_57dfc9eac4c6", "run_5e79fb9963c7", "run_5f0ce2c43454", "run_6080a2be962f", "run_63e3e6cf1b69", "run_64618bec1a87", "run_6b0e64d8f518", "run_6eb878d50a38", "run_6ee4efe2faae", "run_6fd27812a0c8", "run_71e9dec912e7", "run_75f17a2753d3", "run_78149e3e639a", "run_829400f0bc8d", "run_82b77beff803", "run_82fac204004c", "run_8313e960b3fd", "run_84a427f01433", "run_86dadce7d280", "run_899a85d7cb23", "run_8ef7a770fb25", "run_92ad6f507d0d", "run_934fe32641d5", "run_94cfa3fcd04c", "run_95aada9a02bc", "run_96cfd46f1c8e", "run_96d096014af6", "run_96d9279246a7", "run_9cf7684f5ee7", "run_a6a41c035ff6", "run_a97ad5fd9fe7", "run_ab363d757889", "run_abb14349e74e", "run_adc1343834ee", "run_b035bc43d65b", "run_b09e484dbb6b", "run_b8d197b6348f", "run_ba7ab18a7b4f", "run_bb243ccb4c06", "run_bba4ee128b18", "run_c1adce47dfa8", "run_c7bbc8ba7303", "run_c93fcc5f7de8", "run_cd7790be40a4", "run_d37136cc111b", "run_d3df6dd35b76", "run_d4e25c6dbc25", "run_db56756f86bb", "run_ddf8d82e0d67", "run_ddfe4d19a5e5", "run_e2fe83bb304b", "run_e6e905804d2a", "run_e76a1ae47a67", "run_eb9c978a485f", "run_f42a7155da64", "run_f5b2e37cc583"]
instruments_built: []
theory: "theory.py"
credits_spent: 3979.45
---

## Abstract

I studied motion of kivs on instrument `span` (stations 0–1999). With no sarn a kiv moves at speed 1 station per beat in either direction. Sarn is static in time, is not changed by a passing kiv, and does not diffuse. In a station with sarn amount $s\ge 0$ the kiv's local speed is $v(s)=(1+0.0304\,s)^{0.694}$, within about $4\times10^{-4}$ of measured speeds for $0\le s\le30$. The speed changes at station boundaries, with no inertia or gradient impulse, and kivs pass through one another without interaction. Gate times are therefore sums of local station traversal times $\tau(s_x)=1/v(s_x)$. A model implementing this rule predicted a new gradient experiment to within 0.09 beats.

## Methods

All experiments used instrument `span`. Gate times were measured mostly with `fine` timing (nominal noise 0.005) and averaged over repeats; standard timing was used only for the validation run. Speed in a uniform sarn region was measured as the distance between two gates divided by the difference in their mean crossing times. Locality was tested with a step in sarn from 0 to 10 at station 150, in both directions of traversal, with one gate per station. Sarn dynamics were tested with gauges at several stations and times up to 200 beats, with and without a kiv. Interactions were tested with two kivs travelling in opposite and in the same directions. End behaviour was tested with kivs released near stations 0 and 1999.

## Results

### Baseline and sarn speed law

With no sarn, a rightward kiv released at station 100 crossed gates 100, 110, 120, 150 and 199 at mean times about 1, 11, 21, 51 and 100 beats (run_5e79fb9963c7). A leftward kiv showed the same spacing (run_575577d0a68a). Long-baseline runs gave speed $1.0000$ to within $10^{-5}$ (runs run_32269b5bf4d7, run_2a062aba8f93).

Uniform sarn raised the speed. Precise long-baseline and dense measurements gave, for example, $v=1.0211$ at $s=1$, $1.1033$ at $s=5$, $1.2018$ at $s=10$, $1.3896$ at $s=20$ and $1.5676$ at $s=30$ (runs run_45fa9111e199, run_11083ff40ef6, run_b8d197b6348f, run_49f3e823fe12, run_c93fcc5f7de8; dense set run_71e9dec912e7 to run_abb14349e74e). A two-parameter fit to 22 such values gave

$$v(s)=(1+0.0304\,s)^{0.694},$$

with root-mean-square residual $2.3\times10^{-4}$ and maximum residual $4.5\times10^{-4}$.

### Locality, station indexing and sharp steps

For a step from $s=0$ (stations below 150) to $s=10$ (stations from 150), per-station intervals stayed $1.00$ beat up to the boundary and then became $0.832$ beat, with no gradual transition (run_cd7790be40a4). For the reverse step they stayed $0.832$ and then became $1.002$ (run_1190082408b6). Thus crossing time for a station depends on that station's sarn, not on the sarn gradient and not on the kiv's past speed.

Indexing was fixed by these steps and by an isolated $s=30$ station at 150: arrival at gate 150 was 50.63 beats, i.e. 50 stations at $\tau=1$ plus one at $\tau(30)$ (run_db56756f86bb). Rightward, the time to cross gate $g\ge s_0$ is $\sum_{x=s_0}^{g}\tau(s_x)$. Leftward, the time to cross gate $g<s_0$ is $\sum_{x=g+1}^{s_0}\tau(s_x)$.

### Sarn is static; kivs do not alter it

A single $s=30$ deposit read 30 at its station at times 0, 10, 50, 100 and 200, and zero at neighbouring stations, with no spreading (run_528cc9218c28). Gauge readings at a station were unchanged before and after a kiv passed it, including at the 30-deposit station (runs run_db56756f86bb, run_96d9279246a7).

### Kiv–kiv interactions and ends

Oppositely travelling kivs crossed at gate 150 at the same times as singly released kivs, and same-direction kivs preserved their spacing (runs run_42f313bbb544, run_6b0e64d8f518). After crossing the last gate before an end (gate 0 on the left, gate 1998 on the right) no return events appeared; kivs leave the instrument (runs run_e6e905804d2a, run_9cf7684f5ee7, run_eb9c978a485f).

### Validation on a gradient

A new run had $s(x)=5+0.09(x-100)$ for $100\le x\le199$, one rightward kiv from 100 and one leftward kiv from 199 (run_6ee4efe2faae). Summing $\tau(s_x)$ predicted all 20 gate times with maximum absolute error 0.092 beats, comparable to the two-repeat standard-timing noise.

## Claims

1. With no sarn, a kiv moves at speed 1 station per beat in either direction.
2. Sarn at a station is constant in time, does not diffuse, and is unchanged by passing kivs.
3. The local speed in a station with sarn amount $s$ is $v(s)=(1+0.0304\,s)^{0.694}$ for $0\le s\le30$.
4. A kiv's speed changes immediately at a station boundary and depends only on the sarn of the station it is crossing, not on sarn gradients or its history.
5. Rightward gate $g\ge s_0$ is crossed at time $\sum_{x=s_0}^{g}1/v(s_x)$, and leftward gate $g<s_0$ at time $\sum_{x=g+1}^{s_0}1/v(s_x)$.
6. Kivs do not interact: each kiv's gate times are independent of the other kivs present.
7. A kiv that crosses the end station leaves the instrument and produces no further gate events.

## Data

Runs used: run_5e79fb9963c7, run_575577d0a68a, run_32269b5bf4d7, run_2a062aba8f93, run_45fa9111e199, run_f5b2e37cc583, run_11083ff40ef6, run_b8d197b6348f, run_c7bbc8ba7303, run_49f3e823fe12, run_899a85d7cb23, run_c93fcc5f7de8, run_71e9dec912e7, run_3b477cbaa792, run_d3df6dd35b76, run_94cfa3fcd04c, run_0f44222485ee, run_c1adce47dfa8, run_3e224fda6965, run_ddf8d82e0d67, run_1e3c3ca9a86a, run_57dfc9eac4c6, run_a6a41c035ff6, run_82fac204004c, run_48d74d65aaca, run_abb14349e74e, run_cd7790be40a4, run_1190082408b6, run_db56756f86bb, run_528cc9218c28, run_96d9279246a7, run_42f313bbb544, run_6b0e64d8f518, run_e6e905804d2a, run_9cf7684f5ee7, run_eb9c978a485f, run_6ee4efe2faae.
