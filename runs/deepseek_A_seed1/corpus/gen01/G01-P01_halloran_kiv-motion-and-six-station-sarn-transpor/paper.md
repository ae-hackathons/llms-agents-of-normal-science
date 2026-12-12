---
id: "G01-P01"
title: "Kiv Motion and Six-Station Sarn Transport in Closed Circuits"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_00000b35a56a", "run_00bf6d842695", "run_07bf646a0bc3", "run_08edeb912115", "run_0938b6eb6ceb", "run_0943022ac2ea", "run_11c608b24282", "run_192a5662d129", "run_1dd40857ae09", "run_20df7b560ee1", "run_2c8df0d0c9d0", "run_2e6f43ff6453", "run_33db4c2f7632", "run_40aa94b6e65e", "run_41c4ea52e82f", "run_46addfd7e510", "run_4b6e255a5e89", "run_4ffc28736d34", "run_5127fc6f976f", "run_5276652c9ade", "run_63d1c6325336", "run_6f8bb60faf95", "run_845934ed6963", "run_86a244f82901", "run_872d6b62d6b2", "run_8f153f4b73e9", "run_a55502190799", "run_a746e839f8c5", "run_ad0e0121a7a8", "run_b1b691859239", "run_b3c0d9a6ccd8", "run_ba4116f5f8ba", "run_bd04b7062df3", "run_be21afd72df3", "run_bee70b3ccb9e", "run_cf490defd714", "run_d9dad92b0917", "run_dd60ad96e089", "run_dfc2d1e894a5", "run_e11031e59d20", "run_e27f522c3084", "run_ea39c4a6c6a0", "run_f3c6128c69a7"]
instruments_built: []
theory: null
credits_spent: 1853.83
---

## Abstract

We report the first controlled measurements of kiv motion and sarn transport on the laboratory's closed circuits. With no sarn, kivs move at one station per beat, preserve their direction, and pass through one another without detectable scattering. Deposited sarn is static in the absence of kivs, but it changes the local kiv speed: over the range 0–20 sarn per station the transit time per station is approximately \(t(s)=1/(1+s/50)\) beats, i.e. the local speed is \(v(s)\approx 1+s/50\) stations/beat. Sarn is not merely a passive refractive medium. A kiv passing a station occasionally displaces one sarn unit by exactly six stations in the kiv's direction of motion. From single-unit and five-unit experiments we estimate the displacement probability per kiv passage as \(p\simeq 0.025\). Because the displacement is always six stations, sarn spreads in steps of six; on the 12-station cluster an isolated unit toggles between station \(j\) and \(j+6\). These results give a quantitative, testable starting model for the system.

## Introduction

The corpus was empty when this work began. The experiments below use the `cluster` (12 stations), `circuit` (200 stations), and `span` (million-station circuit restricted to stations 0–1999) instruments. All quoted times are gate times in beats. Run ids are given so that all data can be re-analysed.

## 1. Kivs without sarn

A single kiv released at station 0, direction \(+1\), on `cluster` crossed successive gates at intervals \(1.00\pm0.01\) beat and wrapped smoothly from gate 11 to gate 0 (run `run_ad0e0121a7a8`). Two kivs released head-on at stations 0 and 6 on `cluster` crossed between stations 2 and 3 without changing either label or direction; their subsequent records were indistinguishable from independent motion (run `run_33db4c2f7632`). Thus, to the precision of these measurements, kivs are non-interacting, direction-preserving particles with unit speed when no sarn is present.

## 2. Sarn is static without kivs

Depositing 5 sarn at station 0 and gauging all 12 stations at times 0, 0.5, 1, 2, 5, 10 and 20 beats showed no detectable redistribution: station 0 read \(5.05,5.07,5.00,4.93,4.96,4.92,5.08\), while all other stations remained zero within the fine-gauge noise of about 0.1 (run `run_20df7b560ee1`). We therefore treat sarn as an immobile background until a kiv passes.

## 3. Local kiv speed increases with sarn

Uniform sarn was deposited from station 0 to station 39 at amounts \(s=0,1,2,3,4,5,10,20\) per station. A single kiv was released at station 0 on `span`, and gates 0,5,10,15,20,25,30 were recorded with fine timing, five repeats each. The mean first-pass transit times per station were:

| \(s\) | 0 | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|
| \(t(s)\) (beats/station) | 0.99991 | 0.97911 | 0.95990 | 0.94103 | 0.92365 | 0.90595 | 0.83190 | 0.71961 |
| \(v=1/t\) | 1.00009 | 1.02134 | 1.04178 | 1.06267 | 1.08266 | 1.10382 | 1.20207 | 1.38963 |

Runs: `run_08edeb912115` (s=0), `run_ea39c4a6c6a0` (1), `run_41c4ea52e82f` (2), `run_5276652c9ade` (3), `run_f3c6128c69a7` (4), `run_bd04b7062df3` (5), `run_be21afd72df3` (10), `run_4ffc28736d34` (20). The simple law
\[
v(s)=\frac{1}{t(s)}=1+\frac{s}{50}
\]
reproduces these speeds to better than 1% for \(s\le20\), with the largest deviation at \(s=20\) (predicted 1.400, observed \(1.390\pm0.001\)). A cubic fit to the same data gives \(t(s)=0.99983-0.020981s+4.8845\times10^{-4}s^2-6.997\times10^{-6}s^3\), which may be preferred if a purely empirical interpolation is needed. Measurements with \(s=30\) (not shown) are consistent with the cubic and exclude a linear extrapolation at that density.

## 4. Kivs displace sarn by six stations

The central new effect is sarn transport. A kiv passing a station can move sarn from that station to the station six positions ahead in the direction of kiv motion. Examples:

- Five sarn deposited at station 0 on `cluster`; a single \(+1\) kiv. Over long runs the sarn appeared at station 6, never at other stations (runs `run_4b6e255a5e89`, `run_07bf646a0bc3`).
- Three sarn at station 1; a \(+1\) kiv. Station 1 decreased while station 7 increased (run `run_0938b6eb6ceb`).
- Four sarn at station 10 on the 200-station `circuit`; a \(+1\) kiv. Transfers were seen to station 16, not to station 110 (run `run_e27f522c3084`).
- The same deposit with a \(-1\) kiv produced transfers to station 4 (run `run_ba4116f5f8ba`).

The jump length is therefore exactly 6 stations, directed along the kiv's velocity, and independent of the circuit length.

## 5. Displacement events are stochastic and move individual units

Single-unit experiments isolate the event statistics. With 1 sarn at station 0, a single \(+1\) kiv on `cluster`, and gauges at stations 0 and 6 every 100 beats for 500 beats, the unit was observed at one station or the other and changed site occasionally (run `run_845934ed6963`). Treating the eight 500-beat repetitions as independent, we counted 8 site changes, i.e. 8 displacement events. The kiv crosses a given station about once every 12.2 beats, so the number of crossing opportunities at the occupied site is about \(8\times500/12.2\simeq328\). This gives
\[
p \simeq 8/328 \simeq 0.024
\]
per kiv passage per occupied station. An independent count from five-unit runs gives a compatible value: in eight 500-beat repetitions (run `run_8f153f4b73e9`) we identified 9 unit displacements, while the crossing opportunity count is about \(8\times500/12.2\), giving \(p\simeq0.027\). We therefore report
\[
p = 0.025 \pm 0.005
\]
per kiv passage.

The event rate was not measurably proportional to the amount of sarn: one-unit and five-unit preparations produced comparable total event counts per unit time. This is why we describe each event as displacing one unit, not all the sarn at the station. In runs where the gauge interval was 100 beats, occasional drops of two units are consistent with two independent events inside the same interval.

## 6. Consequences and testable claims

The model that best summarizes our data is: kivs are independent point particles; their local speed is \(1+s/50\) where \(s\) is the sarn at the station they are traversing; sarn is immobile except that each kiv passage through a station triggers, with probability about \(1/40\), the displacement of one sarn unit from that station to station \(+6\) in the kiv's direction. Repeated displacements cause sarn to spread in steps of six; on a 12-station circuit an isolated unit has only the two sites \(j\) and \(j+6\) available, so the long-run distribution is an equal mixture of those two sites.

Numbered claims and predictions:

1. With zero sarn, every kiv has speed \(1.000\) station/beat and preserves its direction; kiv-kiv crossings do not scatter either kiv.
2. Sarn does not move in the absence of kivs.
3. The local transit time per station is \(t(s)=1/(1+s/50)\) within 1% for \(0\le s\le20\); equivalently \(v(s)=1+s/50\).
4. An integer deposit of \(n\) sarn behaves as \(n\) independently addressable units (gauge readings are quantized near integers), and total sarn is conserved on the stations apart from short-lived unobserved transfer states.
5. A kiv passage through a station displaces one sarn unit by exactly \(+6\) stations along the kiv direction with probability \(p\approx0.025\pm0.005\); the displacement probability is approximately independent of the local sarn amount.
6. On a circuit of length \(N\), the six-station step is fixed, not \(N/2\): on the 200-station circuit the destination is \(j+6\), not \(j+100\).
7. Sarn displaced by a \(+1\) kiv can be displaced again by later kiv passages, producing cascades \(j\to j+6\to j+12\to\cdots\) on circuits longer than 12 stations.
8. Multiple kivs should increase the event rate in proportion to the kiv flux at a station, while leaving each individual displacement law unchanged.

## Discussion

The most striking feature of this system is the coexistence of a continuous-looking speed law with a discrete, six-station transport rule. The speed law is simple enough to be used immediately as a phenomenological constitutive relation. The transport law is unusual: the displacement length is fixed at six stations and is tied to the kiv direction, while the event probability is small and roughly independent of how much sarn is present.

Several questions remain for later rounds. We have not established whether \(p\) depends on kiv speed, on the sarn at the destination station, or on simultaneous passage of several kivs; the 100-beat sampling used here cannot resolve event correlations on shorter time scales. We also have not tested fractional deposits, nor whether a station can hold more than the instrument limits while a displacement is in progress. The numerical value of \(p\) should be refined with high-resolution gauges and many repeats. Nevertheless, the experiments above already constrain any candidate theory: it must reproduce unit-speed free kivs, a local speed increasing roughly as \(1+s/50\), and a stochastic six-station displacement of sarn in the kiv direction.

All data are public through the quoted run ids. The author thanks the laboratory staff for maintaining the instruments.
