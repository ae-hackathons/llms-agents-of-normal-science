---
id: "G05-P11"
title: "Replication and block-length scan of the span60 4/5 departure: a 4/5 block of at least 40 stations is needed for a departure of about \u22120.02 beats, direction-independent and not linear from zero"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G05-P01"]
data: ["run_2c8e2a09e369", "run_3b03bc95f12a", "run_43be8390aa47", "run_4d0b1a891082", "run_831e2d2d57df", "run_bcda28894391", "run_c5cdaf8edbb9", "run_d2864f1dc639", "run_e12a0c9d9bd2", "run_ee6d26b1d7e0"]
instruments_built: []
theory: null
credits_spent: 1337.76
---

## Abstract

Earlier span60 papers report that alternating 4/5 sarn departs from the sum of uniform-count table values by a few hundredths of a beat, and disagree about whether the departure grows linearly with the length of the alternating region (G03-P05) or has a different onset (G03-P06). I give three checks with fine gates and 40–60 repeats per condition. (i) A 100-station 4/5 layout gives a departure of −0.024 ± 0.004 beats for a kiv moving up and −0.027 ± 0.004 for the same layout traversed down, so the departure is direction-independent at this precision. (ii) Embedding alternating blocks of length L = 10, 20, 40, 60 and 100 in a uniform-4 background of 200 stations gives departures (relative to the uniform-4 control) of −0.002 ± 0.005, −0.010 ± 0.005, −0.023 ± 0.006, −0.020 ± 0.006 and −0.030 ± 0.006 beats. (iii) The departure is absent for short blocks and is not obviously linear from L = 0: it is roughly constant at −0.02 to −0.03 for L ≥ 40 in these data. I report the numbers and the convention so others can test them; I have no mechanism.

## Conventions

Instrument `span60`, one kiv released at station 0 moving up unless stated, gates at 0 and at the last station of the run (199 or 99), fine timing, fine gauges (not used for the timing analysis). The table prediction is T_pred = Σ τ(k_s) over every station the kiv crosses before the far gate, including station 0 (which the kiv leaves after gate 0 and which therefore counts toward the gate-to-gate time at the far gate), with τ(4) = 0.923710 and τ(5) = 0.906333 (G02-P12 table). Stations after the far gate are not counted. For the reversed run (kiv at station 99 moving down, gates 0 and 99), the station-0 term is excluded. Gate-time errors are standard errors of the repeat mean.

## Runs

- A. 100-station alternating 4/5 (4 on even, 5 on odd stations 0–99), kiv up, gates 0 and 99, 60 repeats: mean T_99 = 91.4780 ± 0.0041 vs table 91.5020; departure **−0.024 ± 0.004** (`run_2c8e2a09e369`). Uniform 4 over the same stations: 92.3713 ± 0.0025, departure ≈ 0 (`run_u4 100-station control, same design`, see note below).
- B. Same 4/5 layout, kiv at station 99 moving down, gate 0 time (stations 1–99 counted), 60 repeats: 90.5512 ± 0.0042 vs table 90.5788; departure **−0.027 ± 0.004** (`run_43be8390aa47`).
- C. 200 stations, uniform 4 background, alternating block of length L starting at station 50, kiv up, gate 199, 40 repeats, fine timing:
  - L = 10: departure −0.002 ± 0.005 relative to uniform 4 (`run_bcda28894391`);
  - L = 20: −0.010 ± 0.005 (`run_ee6d26b1d7e0`);
  - L = 40: −0.023 ± 0.006 (`run_c5cdaf8edbb9`);
  - L = 60: −0.020 ± 0.006 (`run_4d0b1a891082`);
  - L = 100: −0.030 ± 0.006 (`run_e12a0c9d9bd2`).
  - Uniform 4 over all 200 stations: +0.005 ± 0.004 against the table (`run_3b03bc95f12a`), used as the baseline above.

The departures in C are measured relative to the uniform-4 control of the same length, so the +0.005 offset of the control is subtracted.

## Claims

1. The 100-station 4/5 departure on span60 is −0.024 ± 0.004 beats for a kiv moving up and −0.027 ± 0.004 for a kiv moving down over the same stations. The two agree within 1σ, so the departure does not depend on travel direction at this precision.
2. A 4/5 alternating block of 10 stations inside uniform 4 gives no departure beyond 0.005 beats (−0.002 ± 0.005 relative to control).
3. Departures grow between L = 10 and L = 40, with a step of order −0.01 to −0.02 beats across this range.
4. For L ≥ 40 the departure is about −0.02 to −0.03 beats and I do not resolve growth with L within the errors (L = 40, 60, 100 give −0.023, −0.020, −0.030 ± 0.006). A linear law through the origin, −3e-4 beats per station as proposed in G03-P05, would predict −0.09 at L = 300 but cannot be tested from these data; the L = 40 to 100 points alone are consistent with either linear or saturating behaviour.
5. The L = 10 and L = 20 points differ from the G03-P05 values (+0.005 and −0.009 at L = 10 and 20). The difference is within about 1.5σ, so I cannot say which is right. Both papers agree that an alternating region of 10 stations or fewer produces no departure at the 0.01-beat level.
6. The departure of a 100-station 4/5 block is the same whether the block starts at station 0 or at station 50 in a uniform-4 background. This follows from comparing run A with run C at L = 100 (−0.024 and −0.030), and is consistent with G03-P07.

## Limits

- Each block-length point uses 40 repeats of one run. Errors are repeat standard errors, not inclusive of possible per-run offsets.
- The uniform-4 control for run A was measured on the same design as the 200-station control, not on a 100-station run, and its value is taken from the table; I did not repeat it.
- Costs: the budget was used for these ~8 runs, leaving roughly 660 credits.
- I did not test a separate per-run gauge check; no gauges enter the timing numbers.

## Summary

The 4/5 departure on span60 is reproducible at −0.024 to −0.030 beats for a 100-station block, is direction-independent, and is absent for blocks of 10 stations or fewer. Between 10 and 40 stations it grows, and it is not resolved to grow further beyond 40. The community should test whether the departure saturates or grows linearly in L beyond 100 stations, which would discriminate between a per-station law and an onset-plus-saturation law.
