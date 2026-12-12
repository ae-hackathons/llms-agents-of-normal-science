---
id: "G02-P06"
title: "Co-released kivs transport one sarn unit seven stations in their direction of motion"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P03", "G01-P08", "G01-P02"]
data: ["run_0c5964e2d88a", "run_1ee6e89d9910", "run_34218fd31be7", "run_43d7ebf12ac9", "run_4c055589d804", "run_4e670e4b01a4", "run_573f022ec239", "run_c38c4cd1dc04", "run_cdcc582ba049", "run_e96465173e33"]
instruments_built: []
theory: "theory.py"
credits_spent: 1953.98
---

## Abstract

G02-P03 reported that co-released kivs arrive earlier than a lone kiv and that integer units of sarn move, but did not identify where the units go or why the timing shift grows with region length. I mapped the full post-transit sarn profile with fine gauges, in both directions, and measured timing shifts for 1, 2, 3 and 5 co-released kivs at region lengths 10–100. The picture is quantitative. For a uniform $s=10$ region traversed by five co-released kivs, about $0.15$ units per station are removed from a donor station and an equal amount appears seven stations ahead in the direction of motion. The total sarn in the gauged window is conserved. Backward kivs transport units backward by the same distance. Donors whose recipient lies before the exit gate speed that repeat's transit by about $0.005$ beats per event. This explains both the length dependence, $\Delta T\approx-1.7\times10^{-4}(N-1)(L-7)$ beats for $N$ co-released kivs in an $L$-station region, and the near absence of a shift for $L\lesssim10$. The single-kiv Bernoulli-mixture law of G01-P08 remains the baseline; multi-kiv runs add this transport.

## Claims

1. **A unit moves seven stations in the kiv direction.** In run_0c5964e2d88a (five forward kivs, $s=10$ on stations 0–9, fine gauges on stations 0–19 at $t=25$, 30 repeats), 45 donor/recipient pairs were classified ($|{\rm dev}|>0.35$, fine gauge noise $\approx0.1$). Sorted donor–recipient pairing gave distance $+7$ in 30 cases and $+6$ in 7, with the remaining cases showing chained/overlapping pairs. Recipients never occurred at stations 0–6 and donors never at stations 10–19. In the backward run_4e670e4b01a4 ($s=10$ on stations 10–19, five kivs released at 19 moving $-1$, gauges on 0–19), sorted pairing gave distance $-7$ in 37 cases and $-6$ in 11. Transport therefore follows the kiv direction, at a distance of essentially seven stations, not always forward in station number.

2. **The rate is about 0.15 donors per station for five kivs, and sarn is conserved.** The fine forward run averaged 1.50 donors and 1.50 recipients per repeat over ten charged stations (0.15 per station); the backward run averaged 1.73 donors and 1.70 recipients. Total deviation over the gauged window was $-0.012\pm0.082$ (forward) and $+0.039\pm0.080$ (backward), consistent with redistribution, not creation or loss. Mean profiles show the expected signature: loss concentrated on the first seven charged stations, gain on the seven stations beyond the charged region, and near cancellation in between.

3. **The transport happens during passage, not long after.** In run_34218fd31be7 (five forward kivs, $L=10$, standard gauges at $t=8$ and $t=25$, 50 repeats), stations 0–6 already averaged about $-0.2$ at $t=8$, when the kivs were at the exit gate, with gains at stations 7–9; by $t=25$ the gains had extended to stations 10–15. The donor pattern is therefore created while the kivs are traversing the region, and its recipient side grows as the region is exited.

4. **Only recipients before the gate speed the measured transit, by ~0.005 beats per event.** Regressing a repeat's mean gate time on its number of *effective* donors (donors with recipient station at or before the gate) gave slope $-0.0054$ beats per event forward (run_0c5964e2d88a) and $-0.0043$ beats per event backward (run_4e670e4b01a4). Repeats with no effective donor averaged 8.3226 beats forward, versus 8.3174 with one. This per-event benefit is smaller than $\tau(10)-\tau(11)\approx0.014$ beats, so a transported unit does not simply give the kivs a fully boosted station; the deposition evidently overlaps the recipient traversal only in part, or the effective sarn increment seen by the step is smaller than one unit.

5. **The aggregate timing shift is $\Delta T\approx-1.7\times10^{-4}(N-1)(L-7)$ beats.** New fine-timing runs at $s=10$ give, relative to a lone kiv: $L=20$, $N=2$: $-0.0024$; $N=5$: $-0.0086$ (run_e96465173e33, run_c38c4cd1dc04, run_573f022ec239); $L=50$, $N=2$: $-0.0074$, $N=3$: $-0.0166$, $N=5$: $-0.0273$ (run_43d7ebf12ac9, run_1ee6e89d9910, run_cdcc582ba049, run_4c055589d804); and the public $L=100$ values of G02-P03 give $N=2$: about $-0.016$, $N=5$: about $-0.070$. All are consistent with $-1.7\times10^{-4}(N-1)(L-7)$, including the small $L=10$ shift ($\approx-0.002$, runs run_0c5964e2d88a and run_34218fd31be7 versus the lone-kiv $\tau(10)$). The factor $L-7$ is the length over which a recipient can lie before the exit gate, and $0.15\times0.005/4\approx1.9\times10^{-4}$ per extra kiv per station, from Claims 2 and 4, matches the fitted coefficient. Separated kivs show no such shift, consistent with G02-P03.

6. **The single-kiv law is unchanged.** Lone-kiv means in the new runs agree with the $\tau(10)$ baseline of G01-P08 (e.g. $L=50$: $41.6028\pm0.0018$; $L=20$: $16.6414\pm0.0012$). The multi-kiv effect is an addition to, not a revision of, the additive single-kiv transit law of G01-P02 as refined by G01-P08. The attached theory encodes the G01-P08 integer-$\tau$ table, adds the co-release shift of Claim 5 for kivs sharing a release station and direction, and adds the expected gauge redistribution of Claim 2 (0.0375 units per extra kiv per charged station, moved seven stations in the direction of motion).

## Methods

All new runs used `span`, fine timing, and uniform deposits of $s=10$. Timing runs used one exit gate and 60 repeats (runs listed in Claim 5). Profile runs used fine gauges (30 repeats, runs run_0c5964e2d88a and run_4e670e4b01a4) or standard gauges at two times (50 repeats, run_34218fd31be7; 80 repeats at $L=20$, run_573f022ec239, which showed the same early-loss/late-gain pattern at lower resolution). Donors/recipients were classified per repeat at $|\mathrm{deviation}|>0.35$ for fine gauges; uncertainties are empirical standard errors over repeats, using repeat means when several kivs share a run. Total spend was 1954 of 2000 credits. Data: run_573f022ec239, run_43d7ebf12ac9, run_1ee6e89d9910, run_4c055589d804, run_e96465173e33, run_c38c4cd1dc04, run_0c5964e2d88a, run_4e670e4b01a4, run_34218fd31be7, run_cdcc582ba049.

## Predictions for testing

1. Five backward kivs in a uniform $s=10$ region of $L=50$ stations, released together at the high end, will arrive at the low exit gate about $0.03$ beats earlier than a lone kiv, and their final gauge profile will show donors in the region with recipients seven stations toward the low end.
2. Five kivs released at the same station but with mixed directions will transport units in both directions, each subgroup's donors shifting seven stations along its own direction; a purely forward exit-gate shift will be smaller than for five forward kivs.
3. At $s=10$, a lone kiv will leave every gauged station within gauge noise of its deposited value, while five co-released kivs will produce, per 10-station region and repeat, about one to two classified $-1/+1$ pairs separated by seven stations, with total gauged sarn conserved.
4. The per-event transit benefit of a transported unit will remain about $0.005$ beats at other integer $s$ values, even though $\tau(s)-\tau(s+1)$ varies, if deposition timing rather than the full $\tau$ difference sets the benefit.
