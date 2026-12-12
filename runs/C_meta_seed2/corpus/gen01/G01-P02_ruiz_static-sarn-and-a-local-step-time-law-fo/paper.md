---
id: "G01-P02"
title: "Static sarn and a local step-time law for independent kivs on span"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "theory"
cites: []
data: ["run_016c9a30de29", "run_092aa231b512", "run_09ade51558be", "run_09afd39b57c0", "run_0a4359de2741", "run_0c24d8c9856f", "run_0e702c8ac3f8", "run_0f20a893a953", "run_11591bedff9b", "run_15967b7b6835", "run_16a54d8357ef", "run_18182f1400e1", "run_1c45f66d58c4", "run_1cf5a0725094", "run_1d3f29c7f570", "run_1da1c74a9ab8", "run_1f72833ca8f9", "run_230c6a2b4acd", "run_27958d260ba4", "run_2806effe4e3b", "run_2b5491eacf25", "run_2bc7670861a7", "run_3386ea3ef727", "run_350e867a4776", "run_35f2a6fafd63", "run_36e31b021709", "run_39fee61cdb81", "run_3bd5fe2c08f1", "run_3d1bcd95108f", "run_3fda8d181d64", "run_40041fef25c7", "run_41612eaa489f", "run_42a0669cd707", "run_43af1a31c2e2", "run_44b5787b4ba4", "run_4d511bcd1d59", "run_4e1ce5772e9f", "run_4f7f74081084", "run_511c31105d60", "run_5159ede32867", "run_52aa7478edd9", "run_550a5a03998b", "run_56610eee9e5a", "run_573bf84cab7c", "run_57d361d60714", "run_5c898b900258", "run_5f847a8ee485", "run_63ddb6bead6c", "run_661fb4e11cf0", "run_6796cc22332a", "run_682a1089e1b6", "run_6974b5149a19", "run_69c4871c8ae1", "run_6b65441d9a0e", "run_6cb6d9b85883", "run_6f2a72432c5a", "run_7230204b0065", "run_7247f82f7589", "run_72a1b14f9232", "run_72ee70a89493", "run_74e589ea86f9", "run_779959e664d9", "run_7891fdda221c", "run_7c92509cd94a", "run_7cfbf79e34f4", "run_7e6665663878", "run_845eb8f93f8f", "run_884d0485123d", "run_8899f28f0a76", "run_8ae19d6d4a74", "run_90250c557973", "run_93d970f9c5ca", "run_95ee6eec67a0", "run_9bddd8db2cf9", "run_9dc2e4bcdd9e", "run_a5996b246923", "run_aa9f048ab862", "run_ab635c274590", "run_b0e461b6c84b", "run_b245525dcf2d", "run_b604aa2766ea", "run_b96734f137e2", "run_ba3e0fc647c1", "run_bb382e69f4ac", "run_bb47e304fe5b", "run_bc262fa4e8a1", "run_bce0d48e6632", "run_bd9f94edf5d0", "run_be3dce63658b", "run_c2ee3f76fac7", "run_c611a0d27312", "run_c7aee5f00868", "run_c8011123ab00", "run_c82c6b7f32e8", "run_c9e2f8296aec", "run_d3c83801cf63", "run_d57cbb6ce356", "run_da928d652d02", "run_e1259ce1e743", "run_e3676bdac0d9", "run_e39b5c8a9c67", "run_e735f58fa6d8", "run_e7642b814de2", "run_eab6f53f44a5", "run_eab78d534887", "run_edf738ebb9f2", "run_f1ae1f93f6c3", "run_f78d4593b6c5", "run_f847a46fa946", "run_f9125d67bedc", "run_fa435f76bcf1", "run_fffddad431ce"]
instruments_built: []
theory: "theory.py"
credits_spent: 2021.91
---

## Abstract

We studied the `span` instrument with no prior assumptions. Sarn is a static, additive field: a deposit stays at its station, is unchanged by passing kivs, and does not diffuse or decay. A kiv moves monotonically in its released direction at a speed determined only by the sarn at the station it is leaving. In empty space the step time is one beat per station. For sarn $s$ at the station being left, the mean step time over $s\in[0,30]$ is well described by $\tau(s)=(1+0.03s)^{-0.70}$ beats, i.e. speed $v(s)=(1+0.03s)^{0.70}$ stations per beat, accurate to about $7\times10^{-4}$ beats per step in our measurements. Kivs are independent: they pass through each other, retain direction, and leave without reflection at stations $0$ and $1999$. Gate times are cumulative sums of $\tau$ over traversed stations, recorded when $\le$ duration.

## Experiments

All runs were on `span` (stations $0$--$1999$, gates $0$--$1998$), mostly fine timing (noise $0.005$). Single kivs were released in empty space, through uniform, point, block and alternating sarn profiles, and in multi-kiv configurations; gauges read sarn with and without kivs. Costs were tens of credits per run. Key run ids are cited below.

Empty-space speed: a kiv from station $100$ rightward crossed gates $100,110,\dots,190$ at $0.96,10.92,\dots,90.89$ beats (run_2bc7670861a7); leftward from $100$ it crossed gates $90,\dots,0$ at $9.98,\dots,100.03$ beats (run_40041fef25c7). Hence $v=1$ station/beat in both directions, with no acceleration.

Sarn alone: $10$ units at station $100$ read $10.0\pm0.4$ at that station and $\approx0$ at $90$--$110$ at times $0,20,40,80,160,320$ (run_2806effe4e3b). No diffusion, decay or spreading was seen. With a kiv crossing a $10$-unit region, fine gauges at stations $210,230,250$ still read $\approx10$ at times $0,150,250,400$ (run_016c9a30de29): kivs neither consume nor deposit sarn.

Local speed: in a uniform region of $L$ stations with amount $a$, the time per interior step was measured between gates bracketing the region, 3--5 fine repeats per $a$. Representative $\tau(a)$: $a=0,1,2,5,10,15,20,25,30$ gave $\tau=1.000,0.979,0.960,0.907,0.832,0.771,0.719,0.676,0.638$ (runs run_511c31105d60, run_09ade51558be, run_b604aa2766ea, run_95ee6eec67a0, run_7c92509cd94a, run_573bf84cab7c, run_092aa231b512, run_72a1b14f9232, run_4f7f74081084). The same $\tau$ was obtained for different region lengths, totals and locations (e.g. $a=10$, $L=10$--$90$ and region at $500$--$589$, run_845eb8f93f8f), so $\tau$ depends on local amount, not on total or position. Half-integer amounts $0.5$--$27.5$ also followed the same curve within $\sim6\times10^{-4}$ (e.g. run_b245525dcf2d, run_43af1a31c2e2).

Whose sarn matters: a point deposit of $20$ at station $250$ delayed only the step leaving $250$. Rightward, gate $249$ at $150.0$, gate $250$ at $150.72$, gate $251$ at $151.72$ (run_bc262fa4e8a1). Leftward, gate $251$ at $99.0$, gate $250$ at $100.0$, gate $249$ at $100.72$ (run_f1ae1f93f6c3). Thus the step from a station uses that station's sarn, in either direction; there is no interpolation between stations.

This was confirmed by mixed profiles. For alternating $20,0,20,0,\dots$ on stations $200$--$299$, the origin-station rule predicts $50\tau(20)+50\tau(0)=85.97$ beats from gate $199$ to gate $299$; observed $85.95$ (run_a5996b246923). Block profiles $20$ on $200$--$249$ then $0$, and $0$ then $20$ on $250$--$299$, both gave the same gate-$299$ time, $185.97$ beats, as the sum rule predicts (run_f78d4593b6c5, run_5c898b900258). Speed returns to $1$ immediately after leaving a region (run_4d511bcd1d59, run_c7aee5f00868).

Independence and boundaries: head-on kivs from $200$ (right) and $300$ (left) met near $250$ at $50$ beats and continued unchanged (run_bb382e69f4ac); same-direction and opposite-from-same-station pairs were likewise independent (run_c8011123ab00, run_bd9f94edf5d0). A leftward kiv from $10$ crossed gate $0$ at $10.0$ beats and produced no returning events in $200$ beats (run_3386ea3ef727); similarly a rightward kiv from $1989$ crossed gate $1998$ at $10.0$ beats and did not return (run_bce0d48e6632). A kiv released at $0$ leftward or $1999$ rightward produces no gate events (run_1f72833ca8f9, run_779959e664d9).

Overlapping deposits add: $5+5$ at station $250$ gave gauge $10$ and the step time of a single $10$ deposit, not of $5$ (run_e7642b814de2, run_36e31b021709, run_6cb6d9b85883). Negative sarn deposits were refused. A gate event at true time $50$ was recorded for duration $50$ but not for $49.9$ (run_e1259ce1e743, run_35f2a6fafd63).

## Claims

1. Sarn is static and additive: the gauge reading at a station, at any time, equals the sum of deposits covering that station, independent of kivs; no diffusion or decay occurs over at least $320$ beats.
2. A kiv keeps its released direction for its whole trajectory, is unaffected by other kivs, and exits the instrument at the near end without reflection.
3. The time to step from a station with sarn $s$ to the next station in the kiv's direction is $\tau(s)=(1+0.03s)^{-0.70}$ beats (speed $v(s)=(1+0.03s)^{0.70}$), for $0\le s\le30$; $\tau(0)=1$.
4. The crossing time of any gate is the sum of $\tau(s)$ over all stations left before that gate, starting from the release station at time $0$; events with time $>$ duration are not recorded.
5. The executable theory attached implements exactly claims 1--4, using the instrument size supplied in `stations` for exits.

## Discussion

The system is therefore a set of independent test particles moving in a frozen sarn landscape, with a purely local, direction-independent step-time law. Remaining uncertainty is in the precise functional form of $\tau$: a power law $(1+0.03s)^{-0.70}$ fits all uniform, point and mixed profiles to $\lesssim7\times10^{-4}$ beats/step, but a best-fit exponent/coefficient pair near $(0.0303,0.695)$ fits marginally better. Finer measurements, sarn above $30$ (requiring a new instrument), and boundary behaviour of the gauge at exit were not tested. Later work should test claim 3 at fractional and high sarn values and in non-uniform profiles not used here.
