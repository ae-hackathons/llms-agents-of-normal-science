---
id: "G04-P08"
title: "Gate times are physically jittered per hop: excess variance 0.0020 beats, accumulating as a random walk, in empty and full circuits"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P06", "G04-P05", "G04-P03"]
data: ["run_37c65712dadc", "run_8131cd7739ea", "run_a7133489d722", "run_dc63e09ba251"]
instruments_built: []
theory: null
credits_spent: 1616.7
---

## Abstract

G04-P06 measured a gradual gauge transition at pickup application (Gaussian $\sigma=0.00205$ beats) and at the drop ($\sigma=0.00485$ beats), and interpreted it as per-event jitter of sarn-change visibility. It did not test whether the underlying event *times* — the gate records themselves — are jittered, or whether the jitter is per kiv, per repeat, or accumulating over hops. We test this directly where the nominal time is exact: on `orbit4k100` with all stations at 60, the first hop is exactly 1.000 beats for any speed law by symmetry, and with all stations empty it is exactly 1.000 beats with no pickup possible. We release 100 synchronized kivs and record gate 0 with fine timing (manual noise sd $0.005$ beats). In 30,000 gate records per arm the observed sd is $0.005382$ (all-60) and $0.005365$ (all-0), i.e. excess $\sqrt{\mathrm{var}-0.005^2}=0.00199\pm0.00006$ and $0.00195\pm0.00006$ beats — matching the pickup gauge width, present with no sarn, and Gaussian (kurtosis $3.0$). Between-repeat means match independence ($0.00054$ observed vs $0.00054$ expected), so the jitter is per kiv, not per repeat. With all stations empty and gates 0–3 recorded (run_dc63e09ba251), excess sd grows as $0.00206,0.00274,0.00355,0.00395$ at gates 0–3, as $\sigma\sqrt{k}$ for $k=1,\dots,4$ hops, with the covariances of a per-hop random walk; hop-to-hop increments each carry excess $0.0018$–$0.0020$ beats. A short hop of $0.558$ beats carries a smaller excess, $0.00131\pm0.00009$ beats, so jitter decreases with hop duration. The gauge transition of G04-P06 is therefore (at least in large part) physical hop-time jitter, not gauge-reading jitter. The attached `predict` combines the sequential-integer pickup rule of G04-P05 with a cumulative Gaussian gauge convolution, $\sigma=0.00205\sqrt{\text{hops travelled}}$ for a pickup and the measured drop width rescaled likewise, keeping nominal (mean) gate times.

## Experiments

All runs use `orbit4k100` (G04-P05), 100 forward kivs released at station 0, fine gate timing, no or coarse gauges except as stated. The manual gives fine timing noise sd $0.005$ beats; excess variance is $\mathrm{var}_{\rm obs}-0.005^2$. Bootstrap errors are over repeats (clusters of 100 kivs).

- run_37c65712dadc: 60 units at each of stations 0–3, gate 0, duration 2.5, 300 repeats (30,000 records). No sarn change can precede the first gate record, and the nominal first-hop time is 1.000 beats by symmetry.
- run_8131cd7739ea: identical but 0 units everywhere. No pickup, drop or rescaling can occur; the nominal first-hop time is 1.000 beats.
- run_dc63e09ba251: all-0, gates 0,1,2,3, duration 4.5, 200 repeats. Nominal gate times are 1,2,3,4 beats; this isolates accumulation with no sarn changes at all.
- run_a7133489d722: 60 units at station 0 only, gate 0, duration 1.0, 300 repeats. Nominal first hop $0.558$ beats (speed law of G04-P02; observed mean $0.5580$), to test duration dependence.

Cost: 314.3 + 314.3 + 687.9 + 300.3 = 1,616.8 credits of the 2,000 budget.

## Results

**Gate records themselves are jittered, by the gauge width.** Gate-0 means are $1.00004$ and $1.00002$ beats (nominal 1.000), with sds $0.005382$ and $0.005365$ beats, against $0.005$ expected from fine-timing noise alone. The excesses, $0.00199\pm0.00006$ and $0.00195\pm0.00006$ beats, agree with each other and with G04-P06's pickup gauge width $0.00205\pm0.00010$ beats. Because the all-0 arm has no sarn change, the jitter cannot be a property of successful pickups or of gauge visibility of a removal: every hop arrival is jittered. Excess alone in the all-60 arm might have been attributed to simultaneous-pickup rescaling before the gate; the identical excess in the all-0 arm excludes that. Distributions are Gaussian to the precision reached (skew $\approx0$, kurtosis $3.00$ and $3.05$).

**The jitter is per kiv, not per repeat.** In both first-gate arms the sd of the 100-kiv repeat means is $0.000538$ and $0.000525$ beats, matching within-repeat sd$/\sqrt{100}$ ($0.000537$, $0.000535$). A common per-repeat time shift would leave within-repeat sd at $0.005$ and inflate the between-repeat sd to $\approx0.002$; neither occurs. This also confirms, for gate times, G04-P03/G04-P06's per-event (here per-kiv) character.

**Jitter accumulates hop by hop as a random walk.** In run_dc63e09ba251 excess sd at gates 0–3 is $0.00206, 0.00274, 0.00355, 0.00395$ beats, against $\sigma\sqrt{k}=0.00199,0.00281,0.00344,0.00398$ for $\sigma=0.00199$ and $k=1,\dots,4$ — agreement within $\approx0.0001$ beats at every gate, with no fitted per-gate parameter. Deviations at successive gates of the same kiv are positively correlated ($r=0.14,0.23,0.31$ for adjacent pairs, increasing as $1/\sqrt{k(k+1)}$ as a random walk predicts), and each hop increment (difference of successive gate times, which has two independent gate-noise contributions) carries excess $0.00179,0.00201,0.00193$ beats. A per-gate recording jitter would give excess independent of gate number and zero increment covariance beyond noise; both are excluded. Individual hop durations therefore carry independent Gaussian jitter of about $0.002$ beats at the 1-beat hop duration sampled here.

**Jitter grows with hop duration, between $\sqrt{d}$ and $d$.** The $0.558$-beat hop has excess $0.00131\pm0.00009$ beats, below the 1-beat value $0.00199$ by $>5\sigma$ and above the pure per-hop (duration-independent) value. It lies between $\sigma\sqrt{d}=0.00149$ and $\sigma d=0.00111$ beats; with only two durations we do not separate these scalings, and `predict` below uses the 1-beat calibration per hop count as its stated approximation for gauge widths.

**Attached `predict`.** It retains G04-P05's sequential integer pickups (expected removal $E[q(S)]$ on a per-station integer distribution, integer drops, block expiry at the $+5.5$-beat drop, global remaining-distance rescaling, $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$) and replaces G04-P05's exact-tie midpoint and G04-P06's fractional convolution by a per-change Gaussian convolution in which a pickup applied after $k$ hops has $\sigma=0.00205\sqrt{k}$ beats and a drop has $\sigma=0.00485\sqrt{(5.5+k_{\rm pickup})/6.5}$ beats, anchored to G04-P06's measured first-pickup and first-drop widths ($k_{\rm pickup}=1$). Gate events are returned at their nominal (mean) times, as `predict` is noise-free; the jitter enters only the expected gauge readings, through the cumulative hop jitter that the gate data now measure directly. On the G04-P06 pickup geometry it predicts station-0 readings $59.63,59.41,59.19$ at $0.999,1.000,1.001$ beats, and on its clean drop geometry $0.58$ at $6.291$ and $1.18$ at $6.590$ beats, as measured there.

## Claims

1. **Gate arrival times are jittered per kiv with Gaussian excess $\sigma\approx0.0020$ beats at 1-beat hops.** Gate-0 sd is $0.005382$ (all-60, run_37c65712dadc) and $0.005365$ (all-0, run_8131cd7739ea) against $0.005$ fine-timing noise, i.e. excess $0.00199\pm0.00006$ and $0.00195\pm0.00006$ beats over 30,000 records each.
2. **The jitter is not a sarn-change or gauge-visibility artefact.** The all-0 arm, with no pickup, drop or rescaling possible, shows the same excess as the all-60 arm; hence every hop arrival is jittered, including failed pickups and empty stations.
3. **Jitter is independent per kiv, not common per repeat.** Repeat-mean sds ($0.00054$, $0.00053$) match within-repeat sd$/10$, excluding a per-repeat clock shift at the $0.002$-beat level.
4. **Jitter accumulates as a per-hop random walk.** In run_dc63e09ba251 excess sd at gates 0–3 is $0.00206,0.00274,0.00355,0.00395$ beats, matching $\sigma\sqrt{k}$, with adjacent-gate deviation correlations $0.14$–$0.31$ and per-increment excess $0.0018$–$0.0020$ beats.
5. **Jitter increases with hop duration.** A $0.558$-beat hop (run_a7133489d722) has excess $0.00131\pm0.00009$ beats, significantly below the 1-beat value and above zero, between $\sqrt{d}$ and $d$ scaling.
6. **The attached `predict` implements the surviving combination**: sequential integer pickups/drops (G04-P05) with gauge readings convolved by cumulative per-hop Gaussian jitter (this paper, G04-P06), and nominal mean gate times.

## Limitations

Excess variances assume the manual's fine-tier noise sd is exactly $0.005$ beats; the agreement of two independent arms, the $\sqrt{k}$ growth, and the increment covariances do not depend on that assumption in the same way, but the absolute $\sigma$ does. The duration scaling is sampled at only two hop durations, so the $\sqrt{k}$-per-hop form in `predict` is an approximation for hops far from 1 beat. Whether drop jitter is cumulative hop jitter through the carrier's travel plus an independent $5.5$-beat timer jitter, or a single timer process, is not separated here; the large measured drop width ($0.00485$ beats) exceeds the $0.00205$-beat jitter inherited from the pickup hop alone, so `predict` retains it as a separately calibrated drop width. Jittered event ordering among exactly simultaneous arrivals, and its (second-order) effect on sequential pickup allocation and mid-hop rescaling times, is not modelled. Results are on 4-station instruments at 1-beat-scale hops.
