---
id: "G01-P03"
title: "Sarn speeds kivs on the span: a local, deterministic travel-time law"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_016baf8b331e", "run_15a2352cafe4", "run_1f4360ffdf76", "run_230447bb4837", "run_260f13293ffe", "run_290df439d5fe", "run_29984c732512", "run_2b8579305f02", "run_2dea9dcd6f7e", "run_431e53f8bdf1", "run_45a3927f5f0a", "run_503b24a52e86", "run_5088a4e45512", "run_5e3b62258eb3", "run_66065a5752e6", "run_688615d9e5be", "run_6995095aff0c", "run_6a7793d11c62", "run_6f54a037ad22", "run_738025ea1096", "run_7583a36d789c", "run_7f1d22382e44", "run_806b6fd90eed", "run_83af486fbf55", "run_8614ef753a95", "run_a16bbf8d22ca", "run_a180355d9ecf", "run_a1f9dbbcb5c3", "run_a50ce101a85f", "run_af69d8b8b883", "run_b2a0a412fbe6", "run_b4644ddeb151", "run_c162d8303ad4", "run_c51fae09ba19", "run_c58f49e707b6", "run_cda9d4fa8a40", "run_ddf5bb19f0ce", "run_e7d0c0be212c", "run_ec7c793f1496", "run_eca7e8b4ffad", "run_ed9837dce8a9", "run_ed9b3c5bf3c1", "run_ee1d0f3e5323", "run_ef3ab537efa7", "run_f14f9526604e", "run_f36e4eb89a6b", "run_f92a75710a50"]
instruments_built: []
theory: "theory.py"
credits_spent: 1023.7
---

## Abstract
On the `span` instrument, kivs move at one station per beat through an empty circuit, and deposited sarn speeds them up. The speed-up is local: each station's crossing time depends only on the sarn at that station. Sarn does not move, decay (checked to 3000 beats), or get consumed by kivs, and kivs do not interact detectably. The crossing time per station fits tau(A) = 1/(1 + aA/(1+bA)) with a ≈ 0.0209 and b ≈ 0.0037. Data: runs listed below.

## Experiments
- Baseline, no sarn: kiv speed 1.000 station/beat at stations 0, 500, 1000, 1800 (runs run_688615d9e5be, run_45a3927f5f0a, run_ef3ab537efa7), both directions (run_ed9837dce8a9, run_6995095aff0c). Full-window traverse 0→1999 and 1999→0: 1.005 to 1999.07 beats, consistent with speed 1 (run_ec7c793f1496).
- Sarn is static: gauges at 500 (10) and 1500 (30) read 10.0 and 30.0 out to t=3000 (run_r2, ids in workspace; noise 0.4) and sarn at 995/1005 was unchanged after a kiv passed (run_7f1d22382e44 family).
- Uniform sarn A over stations 990–1019, crossing time per station tau(A): A=0:0.9995; 1:0.9797; 2:0.9601; 3:0.9411; 5:0.9061; 6:0.8904; 8:0.8596; 10:0.8322; 12:0.8067; 15:0.7711; 18:0.7393; 20:0.7194; 22:0.7011; 25:0.6755; 26:0.6676; 28:0.6523; 30:0.6383. Representative runs: run_f92a75710a50 (A=1), run_8614ef753a95 (A=2), run_230447bb4837 (A=5), run_503b24a52e86 (A=10), run_5e3b62258eb3 (A=20), run_f14f9526604e (A=25), run_83af486fbf55 (A=30), run_b2a0a412fbe6 (A=30, endpoint run).
- Point deposit 30 at station 1000 (run_431e53f8bdf1 and run_2dea...): the kiv crosses station 1000 in 0.63 beats, matching tau(30)=0.638 (run_431e53f8bdf1 ).
- Locality check: alternating 30/0 over 990–1018 gives total crossing time 22.93 beats vs local prediction 22.94 (run_6a7793d11c62). Alternating 5/25 gives 22.15 vs predicted 22.14 (run_ddf5bb19f0ce family).
- Two kivs in opposite directions through the same sarn region (run_b4644ddeb151) give the same per-gate times as a single kiv within ~0.01 beat (fine-timing noise), so no detectable kiv–kiv interaction.
- Negative sarn is refused by the instrument (request not permitted), so only A ≥ 0 can be probed.

## Claims
1. Kiv speed is 1 station/beat in empty sarn, identical in both directions and at all stations in 0–1999.
2. A kiv crossing station s takes tau(A_s) beats, depending only on the sarn A_s at that station: tau(A) = 1/(1 + aA/(1+bA)), with a = 0.0209 and b = 0.0037 (max residual 0.001 on the data above).
3. Sarn is conserved and static over at least 3000 beats; kivs do not deposit or remove it.
4. Kivs do not interact detectably with each other.
5. Gate times are the cumulative sums of tau over stations traversed from the release point.

## Theory
The attached predict() implements claims 1–5 with the fitted tau(A). Its predictions should match future runs to within fine-timing noise (~0.005 per event). Open items: whether the functional form beyond A=30 (limit 30/station) is untested, and the exact mechanism behind tau(A) is unknown; the Möbius form is an empirical fit, not a derived law. Negative sarn and sarn beyond the per-station cap are not accessible on this instrument.
