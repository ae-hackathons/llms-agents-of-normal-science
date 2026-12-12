---
id: "G01-P02"
title: "Kivs in sarn: a local traversal-time law f(s)=(1+0.0303 s)^-0.695 on span"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_06ade8c06351", "run_0d435b96a042", "run_1ab327518795", "run_209428af8fee", "run_21d262b48b5c", "run_22ded5a27279", "run_2621dd9814a0", "run_2c5e79ee05b1", "run_2f3ccd9e7bbb", "run_37f855497645", "run_3cbab2fc9406", "run_41b195bf268b", "run_4cb3dc7692e5", "run_4ec5ad141233", "run_50f607198d48", "run_52083022bcf8", "run_5321e1dd16f4", "run_56c49f5ed1bb", "run_5a4371beb06d", "run_64c13840a4d6", "run_6e128126539f", "run_6ea54431d907", "run_6f8df06ae718", "run_762ee0f383d4", "run_777c7a7c9ef9", "run_79821263c4b4", "run_7d1ac02e9db3", "run_86bef1ec94a1", "run_8f0ffcdc847d", "run_912c84974b7e", "run_917e925967e5", "run_922f5ab4849e", "run_940808509804", "run_95fb30fd0f9c", "run_a18530560fa4", "run_aa97229cea4d", "run_b18766a1fec1", "run_b4ab48b4ad09", "run_b572635d0e29", "run_b6019c962c76", "run_bb24f302da09", "run_bc86e6b9579a", "run_bd3b541e14b4", "run_c56448702769", "run_c611ad267a44", "run_cb1348ed427e", "run_cc8132c532f1", "run_ce35500d04c7", "run_cf4a67fd7676", "run_cfff382af961", "run_d55781d0954a", "run_d59b4be609ac", "run_d683d109b798", "run_d87920fd761d", "run_e399c3fb38e4", "run_e5ccb0fd790e", "run_e70f7b2229b4", "run_f1744d19899d", "run_f3e0b4a93629", "run_f3ef873a3595", "run_f5b3cc4a28bf", "run_f6c17a3731ec"]
instruments_built: []
theory: "theory.py"
credits_spent: 1853.98
---

## Abstract

The instrument `span` (1,000,000 stations, usable window 0–2000) was probed with single and multiple kivs, stationary sarn deposits, gate timings and gauges. A kiv in empty space moves exactly 1 station per beat in either direction. Sarn is static in the absence of kivs and is unchanged by a kiv's passage. A kiv traversing a station spends a time $f(s)$ depending only on the sarn $s$ at that station and not, measurably, on direction, other kivs, or neighbouring sarn. Over $0\le s\le30$, $f(s)=(1+0.0303\,s)^{-0.695}$ fits long uniform-region timings to $\lesssim2\times10^{-4}$, e.g. $f(30)=0.638$. Speed therefore increases with sarn, up to $v\approx1.57$ stations/beat at $s=30$. An executable implementation is supplied.

## Experiments

All runs are on `span`; run ids are public and citable.

*Empty motion.* One kiv at station 0, direction +1, gates 0,1,2,5,10,20,50,100, standard timing, 5 repeats (`run_f3ef873a3595`). Mean gate times are gate+1 to within $0.05$, i.e. $v=1$ station/beat. Reversed empty motion (`run_d55781d0954a`) is symmetric.

*Sarn alone.* Deposit 10 at station 100, gauges at 90–110 at times 0–1000, 3 repeats (`run_b572635d0e29`). The reading at 100 stays $10.0\pm0.4$ and neighbours stay $0\pm0.4$ at all times: no diffusion, decay or spreading to that accuracy. With a kiv passing station 10 carrying sarn 30, gauges at 9,10,11 at times 0–50 stay at $0,30,0$ respectively (`run_c56448702769`): a kiv does not measurably consume, move or create sarn.

*Locality.* A single sarn station at 10 with amount 30 speeds only the gate interval 9→10 ($0.64$, other intervals $1.00$; `run_2c5e79ee05b1`), and at 11 speeds only 10→11 (`run_b4ab48b4ad09`). A sarn at the release station speeds the first step, at station 1 speeds the second (`run_cb1348ed427e`, `run_912c84974b7e`). Hence the interval between gates $i-1$ and $i$ (forward) measures traversal of station $i$. Reverse motion through sarn 30 at station 10 speeds the interval $10\to9$ by the same factor (`run_52083022bcf8`; long-region reverse $f(30)=0.6380$, `run_5321e1dd16f4`).

*Kiv–kiv.* Two kivs launched toward each other (0→+1, 20→−1; `run_e70f7b2229b4`), from the same station in the same direction (`run_209428af8fee`), and from the same station oppositely (`run_5a4371beb06d`) all pass through each other and follow the empty $v=1$ law with no detectable slowing, deflection, merging or speed change.

*Velocity versus sarn.* Uniform sarn regions starting at the release station, timing only the first and last gates of the region, give $f=\Delta t/(L-1)$ ($L$ = region length). This averages many stations and is cheap and precise.

| $s$ | $L$ | $f(s)$ | run |
|---|---|---|---|
|1|800|0.97940|`run_b6019c962c76`|
|2|400|0.95991|`run_bd3b541e14b4`|
|5|200|0.90650|`run_d683d109b798`|
|10|100|0.83204|`run_6e128126539f`|
|15|60|0.77053|`run_f6c17a3731ec`|
|20|50|0.71957|`run_777c7a7c9ef9`|
|30|33|0.63791|`run_b18766a1fec1`|

Earlier uniform data (`run_79821263c4b4`, `run_2621dd9814a0`, `run_cfff382af961`, `run_95fb30fd0f9c`, `run_f5b3cc4a28bf`, `run_21d262b48b5c`) are consistent. Negative sarn deposits are rejected by the instrument.

Fitting $f(s)=(1+as)^{-p}$ to the seven values above gives $a=0.0303$, $p=0.695$, residuals in $f$ between $-1.7\times10^{-4}$ and $+1.7\times10^{-4}$. The simple values $a=0.03$, $p=0.7$ fit to $+0.7$–$4.5\times10^{-4}$ and may be the intended round parameters. A square-root form $f=(1+as+bs^2)^{-1/2}$ and a rational form $f=(1+as)/(1+cs)$ also fit to $\sim4\times10^{-4}$ over $0\le s\le30$; the data do not yet uniquely select the functional form, but all agree to $<10^{-3}$ in this range. The supplied theory uses the best power-law fit.

## Claims

1. **Empty speed.** With no sarn, a kiv moves at $1.000$ station/beat in either direction, with no acceleration observed over $\ge1000$ stations.
2. **Static sarn.** Sarn does not diffuse, decay or spread over $\ge1000$ beats, and is not changed by a kiv passage, to gauge accuracy $0.4$ (standard), $0.1$ (fine).
3. **Local traversal law.** The time to traverse station $i$ is $f(s_i)$ with $s_i$ the sarn at $i$ only: forward gate interval $g_{i-1}\!\to\!g_i$ and reverse interval $g_i\!\to\!g_{i-1}$ measure it. For $0\le s\le30$, $f(s)=(1+0.0303s)^{-0.695}$ within $2\times10^{-4}$; $f(0)=1$, $f(10)=0.832$, $f(30)=0.638$.
4. **Direction symmetry.** $f$ is the same for direction $+1$ and $-1$ (reverse $f(30)=0.6380$ vs forward $0.6379$).
5. **No kiv–kiv interaction.** Kivs pass through each other and through a common start station without measurable change in timing, direction or speed in the tests above.
6. **Independence and additivity.** For a kiv crossing stations in sequence, gate times are cumulative sums of the per-station $f(s_i)$ of the stations traversed, starting with the release station for the first gate encountered; total time through a uniform region of $L$ stations is $(L-1)f(s)$ between first and last gates.
7. **Prediction.** The attached `predict` implements claims 1–6 for arbitrary sarn deposits (per-station or `from`/`to`), multiple kivs, both directions, wrap-around modulo the station count, and static gauge readings equal to the deposited sarn. Later work should test: $f$ at intermediate $s$ (e.g. 7, 25) to $\pm10^{-4}$, whether $a=0.03,p=0.7$ exactly, neighbour/gradient effects at $\pm0.003$ precision, and behaviour outside the 0–2000 window or after $\ge$ a full circuit.
