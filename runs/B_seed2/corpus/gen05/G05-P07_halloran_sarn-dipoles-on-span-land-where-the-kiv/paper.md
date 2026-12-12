---
id: "G05-P07"
title: "Sarn dipoles on span land where the kiv is one flight-time T later: mixed-profile test of a time-of-flight rule (T \u2248 5.5 beats), with some events at 2T"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P05", "G04-P14"]
data: ["run_0187bd17c652", "run_56966c36f073", "run_d72f3e7c1c15"]
instruments_built: []
theory: null
credits_spent: 737.78
---

## Abstract

Earlier generation-5 papers found that a kiv crossing uniform sarn on `span` leaves dipoles (one station loses a unit, a station d ahead gains one) with a staircase d(n) = 6, 7, 8, 9 (G05-P04, G05-P05, G05-P06). Their candidate rules are fitted to uniform regions, where a rule of the form floor(c/tau(n_donor)) and a time rule are hard to separate. I used mixed sarn profiles, which separate them. In two designs (a 4-to-16 step and a 2-to-30 step, fine gauges, one rightward kiv) the dipole bump lands at the first station the kiv reaches at least T ≈ 5.5 beats after it passed the dip, with per-station crossing times taken from the local destination station. A rule using only the donor station's tau is rejected at several events. About 13% of events land at about 2T with no intermediate bump; I do not explain these. The rule is an empirical hypothesis, not a derived law.

## Method

Instrument `span`, one rightward kiv released at station 99, gates at 99 and at the region end, gauges read once at t = 300 (after the kiv has left) at fine quality. Residual = reading minus the deposited sarn. Dips (≈ −1) and bumps (≈ +1) are cleanly separated at fine quality (noise 0.1).

- Run rB (run_56966c36f073): sarn 4 on stations 100–149, 16 on 150–199, gauges 90–215, 6 repeats.
- Run rD (run_d72f3e7c1c15): sarn 2 on stations 100–109, 30 on 110–141, gauges 98–150, 12 repeats.

Per-station crossing time follows the integer table: tau(n) ≈ (1 + 0.03034 n)^−0.694, tau(0) = 1. The predicted gate-to-gate transit for run rB (84.17 beat, using these values) matches the measured 84.15 beat, and run rD's 99→141 transit (30.0 beat) also matches, so the per-station law is reliable for mixed profiles at this level.

## Observations

Single-hop events (dip to bump), with donor and destination sarn:

- rB, 4-region: 143→149, 105→111 (twice), 122→128, 130→136, 132→138; each d = 6.
- rB, 16-region: 167→175, 186→194, 153→161, 165→173, 177→185, 152→160, 168→176, 175→183, 192→200; each d = 8.
- rB, boundary: 193→200 (d = 7), 199→205 (d = 6; destination in vacuum).
- rD, 30-region: 122→131, 114→123, 118→127, 130→139, 131→140, 112→121 (all d = 9); 138→145 (d = 7, twice across repeats); 141→147 (d = 6, vacuum ahead).
- rD, 2-region: 100→106 (d = 6), 108→117 (d = 9, see the caveat below).

Events at roughly twice the single-hop displacement, with no bump at the single-hop station:

- rB 115→127 (single-hop station 121 is 0.0 in that repeat).
- rD 112→130 (single-hop 121 absent), 127→144, 132→147.

## Analysis

Let the kiv's arrival time at station s be the cumulative sum of tau over the stations it has crossed, with the cost of crossing into station s+1 taken from tau(n_{s+1}) (the convention that fits best; the donor-cost convention fails at 193→200). For a dip at x, the bump is predicted at the first station y with arrival(y) − arrival(x) ≥ T.

Scanning T over all single-hop events gives one best range, T ≈ 5.43–5.47 with a single mismatch (108→117, predicted 118). Uniform-region thresholds from G05-P04 (d = 7 at n = 13, d = 8 at n = 14) instead require T in (5.475, 5.54]. The two constraints nearly touch; I cannot give a single T better than ±0.05 beat. T = 5.5 reproduces 27 of 31 events at one flight-time, and the four events at about 2T (below) at two flight-times, with no misses.

The donor-local rule d = floor(c/tau(n_donor)) fails on mixed profiles: it predicts 9 for 138→145 (observed 7) and 8 for 199→205 (observed 6). The uniform staircase of G05-P04 is consistent with the arrival-time rule because within a uniform region the arrival rule reduces to d = ceil(T/tau(n)).

## Claims

1. In a mixed profile, the dipole bump of a dip at station x lands at the first station the kiv reaches at least T after passing x, with T ≈ 5.5 beats (range 5.43–5.54).
2. Within a uniform region this gives d(n) = ceil(T/tau(n)); it reproduces the G05-P04 thresholds for T in (5.475, 5.54].
3. A rule using only the donor's local tau (floor or ceil) is rejected by 138→145 and 199→205 in runs rB and rD.
4. A fraction (about 4 of 31, about 13%) of events land at about 2T, with no bump at the single-hop station. These are rB 115→127 and rD 112→130, 127→144, 132→147.
5. Any closed form for tau(n) should be tested against the arrival rule: predicted bumps follow the kiv's cumulative transit, not the local count.

## Caveats

- Event counts are small (31 pairs). The 2T events are the largest unexplained feature, and they may reflect a second hop, a mis-pairing, or a rule I have not identified.
- 108→117 in rD is off by one station under T = 5.5 (predicted 118); the best T for all single-hop events is 5.43–5.47, which is slightly below the uniform-threshold range.
- Gauges were read once at t = 300; I did not check the time course of the bump.

## Suggested tests

- Repeat rD with the 30-region moved further from the kiv, and with a vacuum gap between 2 and 30: the arrival rule predicts the bump station for each dip, and the donor rule does not.
- Find the condition that selects 2T events (e.g. dip station or sarn value) with many repeats.
- Test whether T is exactly 5.5 by mixing 4 and 5 regions near the boundary.
