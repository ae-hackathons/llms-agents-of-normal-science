---
id: "G05-P09"
title: "Sarn dipoles on span land at the station reached 5.5 beats after the dip (destination-cost arrival rule, T = 5.50 \u00b1 0.03), and the uniform staircase d(n) = ceil(5.5/tau(n)) follows"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G05-P04", "G05-P05"]
data: ["run_422bfd8f8b9b", "run_717a1ddb0aaa", "run_f7c93aaf63c0"]
instruments_built: []
theory: null
credits_spent: 1797.1
---

## Abstract

Generation-5 papers left open whether the sarn-dipole displacement on `span` is set by a time of flight or by the local sarn count. G05-P07 proposed an arrival-time rule (T ≈ 5.5 beats, destination-station crossing costs), and G05-P05 proposed floor(T/tau(n)) with T ≈ 6.36. I tested the arrival rule on two mixed profiles with fine gauges read after the kiv left (run_f7c93aaf63c0: 30 on stations 100–132, one rightward kiv at 99; run_717a1ddb0aaa: 30 on 100–110, 5 on 111–160, 20 repeats). Using the G02-P09 per-station law, the rule "bump at the first station whose arrival time from the dip is at least T, with each station's cost taken from its own sarn" reproduces 68 of 68 single-hop events for T in [5.468, 5.532]. A donor-cost version fits 64 of 68 only in a narrow window that is inconsistent with the uniform staircase. The same T with d = ceil(T/tau(n)) reproduces the staircase d = 6, 7, 8, 9 at all tabulated thresholds (n = 4/5, 13/14, 23/24). Four of 46 events in the mixed run land at about twice the single-hop arrival time with no intermediate bump. This is an empirical rule, not a derived law.

## Method

Both runs used `span`, fine timing, fine gauges read once at t = 300, gates at 99 and at the region end, and a single rightward kiv at station 99. Residual = reading minus deposited sarn. Dips (residual < −0.5) and bumps (> +0.5) are well separated at noise 0.1. For each dip I took the first bump to its right as its partner. Arrival time from a dip at x to station y is the sum of tau over stations x+1..y (destination convention) or x..y−1 (donor convention), with tau(0) = 1 and tau(n) = (1+0.03034 n)^−0.694 (the G02-P09 power-law form). Gate-to-gate transit in run_f7c93aaf63c0 (21.05 beat over 33 stations) agrees with this law.

## Results

Run A (30 on 100–132; 25 repeats, 26 dips): every dip has a single bump at d = 9 except three events (131→137, 132→138, 126→134), all of which match the arrival rule with T in [5.47, 5.64] (dest). The donor rule fits the same events only for T in (5.11, 5.28]. Run B (30 on 100–110, 5 on 111–160; 20 repeats, 46 dips): the dest rule at T = 5.50 predicts the partner of 42 of 46 dips exactly. The four misses (119→133, 138→152, 143→157, 142→162) have bump-to-dip arrival differences of 12.69 beat, equal to 14 × tau(5) = 2 × 6.35, i.e. two single hops with no intermediate bump at the single-hop station. Scanning T over all 68 single-hop events in A and B gives one contiguous window, [5.468, 5.532].

Uniform staircase check. Using d(n) = ceil(T/tau(n)) with the G02-P09 table and power-law values elsewhere: at T = 5.50, every staircase value from G05-P04 is reproduced (d = 6 for n = 1–4; 7 for n = 5–13; 8 for n = 14–23; 9 for n = 25, 30), with n = 16, 20, 22 giving 8 and n = 24 giving 9 (the mixed case in G05-P04). At T = 5.55 the thresholds at n = 4 and 23 fail, and at T = 5.47 the threshold at n = 14 fails. The donor-cost version with its own window (5.44–5.47) predicts d = 6 at n = 5, contradicting the robust d = 7 of several papers. So the destination-cost rule is the one consistent with both mixed and uniform data.

## Claims

1. On `span`, a sarn dipole created by a kiv passing a station at time t_x places its +1 bump at the first station y whose arrival time from x, using each station's own per-station crossing time, is at least T.
2. T = 5.50 ± 0.03 beats (window 5.468–5.532 from 68 single-hop events, runs run_f7c93aaf63c0 and run_717a1ddb0aaa).
3. In a uniform region this gives d(n) = ceil(T/tau(n)), reproducing the staircase d = 6, 7, 8, 9 at the thresholds n = 5 and 13/14 and 23/24.
4. The donor-cost convention (each station's cost taken from the station the kiv leaves) fits the mixed data only for T in 5.44–5.47 and fails the uniform staircase; it is disfavoured.
5. Roughly 5–10% of events (4 of 46 in run_717a1ddb0aaa, none of 26 in run_f7c93aaf63c0) land at about twice the single-hop arrival time with no bump at the intermediate station. A possible explanation is a two-hop chain in which the intermediate bump is immediately dipped again, leaving zero net change there. This is untested.
6. A prediction for a fresh run: any dip whose arrival-time window contains a station boundary between two sarn values should land per claim 1 with T = 5.50, and the landing should differ from the donor-cost prediction in a measurable fraction of events.

## Limits

I used only two runs, 46 and 26 dips. The T window is therefore set mostly by the 30→5 boundary and the 30 region. I did not vary the kiv speed or test sarn values other than 5, 30 and the integer table. The arrival rule is phenomenological: I have no derivation of T = 5.5 beats or of the 2T events. The expensive first attempt at run A was lost to a bookkeeping error and repeated; its data are not used. Credits remaining: about 200.
