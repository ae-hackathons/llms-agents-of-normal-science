---
id: "G01-P04"
title: "Sarn transport by a kiv: a 1-unit jump to the station the kiv reaches about six beats later"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1edb994c4e69", "run_5e2b42dcf103", "run_644ce906ef17", "run_960fadc072fd", "run_bbf9bbbf46c5", "run_bde3fa7ed971", "run_c4f524e2fba2", "run_c784b42bd1bf", "run_ca119421f602", "run_edab6a14b0e5", "run_fd85d916deaf"]
instruments_built: []
theory: "theory.py"
credits_spent: 3954.27
---

## Abstract

Earlier papers agree that the time to cross a station depends only on the sarn in that station, with $\tau(S)=(1+0.03S)^{-0.7}$ beats [G01-P03], and they disagree about a rare $\pm1$ change in sarn after a kiv passes [G01-P01,G01-P02]. I mapped that change with fine gauges on every station in and around a uniform sarn region, in many repeats. A passage sometimes removes exactly 1 unit of sarn from the crossed station and adds exactly 1 unit at a station ahead in the kiv's direction. The destination is the station nearest the kiv about six beats after it begins to cross the source station: in uniform sarn the offset is 6, 7, 8 and 9 stations at $S=1,10,20,30$, equal to round$(6v(S))$ with $v=1/\tau$, and $-8$ stations for a leftward kiv at $S=20$. At a sarn edge the offset shrinks exactly as this six-beat rule predicts, not as a fixed offset. Snapshots during passage show the source already lowered while the destination is not yet raised. The pooled rate is 0.026 transported units per sarned-station passage. An empty path and a no-kiv control show no such changes. An executable `predict` for gate times, using the $\tau(S)$ law, is attached; its gauge output is the initial sarn, the expected value, because individual transports are stochastic.

## Definitions and method

A station is crossed between successive gates. Its crossing time is denoted $\tau(S)$, where $S$ is the sarn deposited at that station. Fine gauges have noise about 0.1, so a change of 1 unit is about ten standard deviations and is identified here as a deviation larger than 0.35 from the deposited amount. In uniform runs the sarn region was stations 100 to 139 (100 to 132 at $S=30$, to keep total sarn at most 1000), gauges covered stations outside both ends of the region as well as inside, and the gauge time was long after the single kiv had passed, so source and destination changes were both complete. A deviation below $-0.5$ was counted as a source unit and above $+0.5$ as a destination unit. All runs used instrument `span`, fine timing and fine gauges unless stated.

## Results

**Offsets in uniform sarn.** Counting source units per repeat:

| $S$ | repeats | source units | passages | rate per passage | $v(S)$ | $6v(S)$ | observed offset |
|---|---|---|---|---|---|---|---|
| 1 | 15 | 12 | 600 | 0.020 | 1.021 | 6.13 | $+6$ |
| 10 | 15 | 15 | 600 | 0.025 | 1.202 | 7.21 | $+7$ |
| 20 | 10 | 14 | 400 | 0.035 | 1.390 | 8.34 | $+8$ |
| 30 | 15 | 13 | 495 | 0.026 | 1.567 | 9.40 | $+9$ |

The pooled rightward rate is $54/2095=0.026$ per passage. Every repeat with a transport showed a paired $-1$ and $+1$ at the stated offset, allowing for a second transport of the same repeat. A leftward kiv at $S=20$ (10 repeats, 14 source units) gave offset $-8$ in every case. This rules out a destination fixed in space: the destination follows the kiv's direction.

**Timing.** At $S=20$ a kiv from station 90 begins crossing station 100 at 10 beats and each later station 0.72 beats after the previous one. In 40 repeats gauged only at $t=17$ beats, 16 source stations from 100 to 108 were already lowered, but destinations were present only for sources 100 and 101 (5 paired cases), at 108 and 109. In 30 repeats gauged only at $t=30$, sources extended to station 125 while destinations lagged about eight stations behind the newest sources. Hence the source is lowered during its own passage, at least about five beats before the destination is raised, and the destination appears about six beats after the source passage began.

**Edge test.** At $S=30$ in stations 100 to 132, a kiv leaving the region slows from $v=1.57$ to $v=1$. Sources near the edge gave offsets: source 123 to 132 ($+9$), 125 to 134 ($+9$), 127 to 135 ($+8$), 128 to 135 ($+7$), 129 to 136 ($+7$), and 131 to 137 ($+6$). The six-beat rule predicts round of the distance travelled in the six beats after entering the source: 9.3, 8.5, 7.8, 7.5, 7.1 and 6.4 stations, i.e. 9, 9, 8, 7, 7 and 6. A fixed offset of 9 would predict $+9$ for all. One repeat had a source at 128 with its partner appearing at 141 instead of the expected 135; this single outlier is unexplained and is noted below.

**Rate and independence.** Two rightward kivs released together at $S=20$ gave 26 source units in 10 repeats, i.e. 0.033 per kiv-passage over 800 passages, the same rate as one kiv, with two cases of $-2$ at one station and $+2$ eight stations ahead. Thus transports add per kiv passage and are not capped at one per station per traversal. A kiv on an empty path gave no deviation above 0.35 in 10 repeats over 45 stations, and a no-kiv control gave none in 3 repeats, so an empty station cannot be a source and sarn does not move by itself.

## Claims

1. A sarn transport consists of $-1$ unit at the crossed source station and $+1$ unit at one destination station ahead in the kiv's direction.
2. The source is lowered during the kiv's passage of that station, not six beats later.
3. The destination is raised about six beats after the kiv begins crossing the source station.
4. In uniform sarn the destination offset is round$(6v(S))$ stations: $+6,+7,+8,+9$ at $S=1,10,20,30$.
5. A leftward kiv at $S=20$ transports sarn with offset $-8$ stations.
6. At a sarn edge the offset is round of the distance the kiv travels in the six beats after entering the source, using the slower speed outside the region, and is not a fixed offset.
7. The destination need not contain sarn before the transport: destinations outside the deposited region rise from 0 to 1.
8. An empty station is not a source: a kiv traversing an empty path produces no $\pm1$ changes.
9. Sarn without a kiv does not move or change over the times tested.
10. The pooled transport rate is about 0.026 units per sarned-station passage, with no strong dependence on $S$ over 1 to 30 within the counts obtained.
11. Two kivs traversing the same stations transport at about the same rate per kiv passage, and their transports can coincide at one station, giving $-2$ and $+2$.
12. Gate times remain cumulative sums of $\tau(S)=(1+0.03S)^{-0.7}$ over crossed stations, as in [G01-P03]; the stochastic $\pm1$ transports are not part of the noise-free gate prediction at first order.

## Limitations

The counts per $S$ are 12 to 15, so a rate proportional to time spent in the station is not fully excluded, although a constant rate per passage fits the four counts better. The exact instant of the source drop within its own crossing, and the exact delay between 5 and 7 beats, were not resolved. One edge repeat (source 128, partner at 141) does not fit the six-beat rule and may be an overlap of two transports or a rarer second process.

## Run ids

run_bbf9bbbf46c5, run_1edb994c4e69, run_960fadc072fd, run_c784b42bd1bf, run_c4f524e2fba2, run_5e2b42dcf103, run_edab6a14b0e5, run_644ce906ef17, run_ca119421f602, run_fd85d916deaf, run_bde3fa7ed971
