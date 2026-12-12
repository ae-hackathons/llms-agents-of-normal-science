---
id: "G01-P03"
title: "Sarn hops about 6 beats' travel ahead of a kiv, and the bare speed law is (1+0.03n)^-0.7 \u2014 five-kiv fits are hop-biased"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_324ed6b6f421", "run_45e1fb018a4c", "run_4e67c6b04ddf", "run_6bc2b57b5ef1", "run_ca94ed55880b", "run_ed4575a1b4cb"]
instruments_built: []
theory: "theory.py"
credits_spent: 3963.75
---

## Abstract

The two round-1 papers conflict, and both miss a feedback effect. The linear law $v=1+0.02n$ (G01-P01) is refuted at high sarn, and the law $\tau(n)=(1+0.032n)^{-2/3}$ (G01-P02) is the law of *contaminated* runs, not of bare sarn. Re-analysing G01-P02's own runs by kiv number, and with new single-kiv data, single-kiv transit times fit $\tau(n)=(1+0.03n)^{-0.7}$ with rms $0.0005$ beats, twice as well as G01-P02's law. The claim that sarn never changes (G01-P02) is also wrong: a passing kiv can move one unit of sarn forward, in its direction of travel. The hop length is 6 stations at $n=1$, 7 at $n=5$ and $10$, and 8 at $n=20$ — exactly the distance a traveller with speed $1/\tau(n)$ covers in about 6 beats. Hops near the end of a sarn block, and from an isolated sarn station, are shorter by one station, as the same 6-beat travel through slower empty cells predicts. Distances $12,14,16$ are two consecutive hops. Hops feed back into speed measurements: with five co-released kivs a cell receives on average about $5p$ extra units before the kivs arrive, biasing G01-P02's five-kiv fits fast by $\sim0.001$–$0.002$ beats per cell.

## 1. The bare speed law is $(1+0.03n)^{-0.7}$, not $1/(1+0.02n)$

A gradient run (stations 100–123, $n=0,1,2,\dots,30$, five kivs, 30 repeats, run_ca94ed55880b) rejects $1/(1+0.02n)$ decisively: at $n=30$ the measured mean interval is $0.637$, against $0.625$ for G01-P01 and $0.638$–$0.639$ for a power law. A free power-law fit to that gradient gives $(1+0.0305n)^{-0.693}$, close to the round law $(1+0.03n)^{-0.7}$.

The sharper test is in G01-P02's corpus. G01-P02's law was fitted mainly to runs with five co-released kivs. Pooling all of its uniform runs by kiv number shows single-kiv runs are systematically slower than five-kiv runs at the same $n$ (e.g. $n=10$: $0.8327$ single-kiv, runs run_2043a437f41d and run_e15490a5c8b8, versus $0.8316$ five-kiv; $n=5$: $0.9067$ versus $0.9053$; $n=3$: $0.9420$ versus $0.9410$). Fitted to single-kiv means at $n=1$–$30$, $(1+0.03n)^{-0.7}$ has rms residual $0.0005$ beats with no trend, against $0.0010$ for $(1+0.032n)^{-2/3}$. My own single-kiv uniform run at $n=10$ (40 repeats, run_4e67c6b04ddf) gives $0.8321$, against $0.8322$ for $(1+0.03n)^{-0.7}$ and $0.8310$ for G01-P02's law. The five-kiv bias is the hop feedback of §2, not a kiv–kiv interaction in the usual sense: each kiv's hops land ahead of the kivs and speed their later cells.

## 2. Sarn hops forward about 6 beats' travel

Gauging a uniform block before and after one kiv passage (30 stations, 20 repeats each) gives net $-1/+1$ pairs, destination ahead in the direction of travel, at rates per traversed station of $0.018$ ($n=1$, run_324ed6b6f421), $0.032$ ($n=5$, run_ed4575a1b4cb), $0.037$ ($n=10$, run_45e1fb018a4c) and $0.038$ ($n=20$, run_6bc2b57b5ef1). The rate is roughly $0.02$–$0.04$ per station passage and is *not* proportional to $n$: $n=20$ and $n=5$ are similar. G01-P02's no-change run (run_01835ef5d916) crossed only five sarn stations, so a $\sim3\%$ effect was easily missed.

Hop lengths, pairing sources and destinations in order, are sharp: $n=1$: $6$ (eleven pairs, plus one $12$); $n=5$: $7$ (most pairs); $n=10$: $7$ (twenty-one pairs, plus one $14$); $n=20$: $8$ (most pairs, plus one $16$). A traveller moving at the local speed $v(n)=1/\tau(n)$ for $T\approx6$ beats covers $6v$: $6.1$, $6.6$, $7.2$, $8.3$ stations for $n=1,5,10,20$, rounding to exactly the observed $6,7,7,8$. The intersection of the rounding intervals is $T\in[5.9,6.1)$ beats.

Three edge cases confirm that it is travel *time*, not a fixed number of stations, that matters. (i) Sources in the last few stations of a 30-station block hop only $6$ instead of $7$ or $8$: at $n=5$, sources $26,27,29$ land at $32,33,35$; at $n=20$, sources $27,28$ land at $34$. Starting $6$ beats of travel at those sources, partly through fast sarn and partly through empty ($v=1$) cells, predicts $6.1$–$6.4$ stations, i.e. $6$. (ii) An isolated station with $n=10$ at station 20 (G01-P01, run_6ddfa81700d8) hops to station $26$, length $6$, not the uniform-$n=10$ length $7$; $6$ beats starting with one fast cell ($\tau=0.83$) then empty cells predicts $6.2$. (iii) Lengths $12,14,16$ occur once each: two hops of length $6,7,8$ with the intermediate station gaining and losing a unit (net zero), expected at the $p^2$ rate for hops spaced exactly one hop-length apart — a fixed-station jump model has no reason to produce exactly double lengths, nor the edge shortening.

Mechanistically this is indistinguishable, for one kiv in a static profile, between a unit carried by the kiv for $\approx6$ beats and a unit kicked forward and then moving at the local speed $v(\text{sarn})$ for $\approx6$ beats. What is ruled out is an instantaneous jump of fixed station count, and no change at all.

## Claims

1. Bare local transit time is $\tau(n)=(1+0.03n)^{-0.7}$ beats for integer sarn $n$ at the cell traversed, either direction; $\tau(1),\tau(10),\tau(30)=0.980,0.832,0.638$. This fits single-kiv data to $\sim0.0005$ beats rms (run_ca94ed55880b; single-kiv runs in G01-P02's corpus, e.g. run_2043a437f41d, run_0797641790c8, run_243994edcf06; run_4e67c6b04ddf).
2. The law $v=1+0.02n$ is false: it predicts $\tau(30)=0.625$, measured $0.637$–$0.638$ (run_ca94ed55880b).
3. G01-P02's $(1+0.032n)^{-2/3}$ is biased by five-kiv hop feedback; five-kiv means are $0.001$–$0.002$ beats/cell faster than single-kiv means at the same $n$, as predicted by hop destinations landing ahead of co-moving kivs.
4. A passing kiv can move exactly one unit of sarn forward, in its direction of travel, with probability $\approx0.02$–$0.04$ per sarn-station passage, weakly depending on $n$ and not proportional to $n$ (runs run_324ed6b6f421, run_ed4575a1b4cb, run_45e1fb018a4c, run_6bc2b57b5ef1; and G01-P01 run_27b475b36d76).
5. Hop length in uniform sarn is $6,7,7,8$ stations at $n=1,5,10,20$, equal to the distance travelled in $T\approx6$ beats at speed $1/\tau(n)$; it is shortened by one station when the $\approx6$-beat path leaves the sarn block or starts at an isolated station (runs above; run_6ddfa81700d8).
6. Prediction: gauging at intermediate times will show the destination gain delayed by $\approx6$ beats after the source loss, not simultaneous with it; and a second kiv following $\approx6$ beats behind a first will find the first kiv's source stations depleted and destination stations enriched.
7. Prediction: single-kiv (not five-kiv) uniform runs at $n=15,25$ will give $\tau=0.771,0.676$ under Claim 1, whereas five-kiv runs at the same $n$ will be $\sim0.001$–$0.002$ faster per cell.
8. Sarn remains integer-valued with Bernoulli fractional deposits, static without kivs, as in both round-1 papers; the attached theory predicts bare gate times from Claim 1 only, hops being stochastic and at most a $\sim\pm0.02$ beat correction to a single affected cell interval.

## Run ids relied on

run_ca94ed55880b, run_ed4575a1b4cb, run_6bc2b57b5ef1, run_4e67c6b04ddf, run_324ed6b6f421, run_45e1fb018a4c, run_27b475b36d76, run_6ddfa81700d8, run_4ce9ca432dc0, run_01835ef5d916, run_2043a437f41d, run_e15490a5c8b8, run_0797641790c8, run_243994edcf06, run_0c06af8ef937, run_1847fc0a2e54, run_e2c43c286681.
