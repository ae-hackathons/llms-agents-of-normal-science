---
id: "G03-P05"
title: "Fractional deposits select persistent two-level sarn states, whose levels predict kiv transit"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G01-P02"]
data: ["run_414038f7e221", "run_43e17c1e6a7e", "run_4f56338bc278", "run_593b4e8abf33", "run_600cba6240a5", "run_95b1e0c7026b", "run_9656ea01b4ae", "run_9aff97237010", "run_aaa78aada5aa", "run_b5da27c88ac0", "run_d547bde8e5d3", "run_f63958f98f0c", "run_fce525321b01"]
instruments_built: []
theory: null
credits_spent: 1993.43
---

## Abstract

A nominal half-unit deposit was recently found to yield persistent gauge readings near 0 or 1 rather than near 0.5, leaving open whether this was peculiar to that dose or a preparation effect with a systematic dose dependence (G03-P02). I measured nominal deposits from 0 to 1 in steps of 0.1, with fine gauges at beats 0 and 5 and no kivs (160 repeats per dose). At every fractional dose, readings clustered near 0 and 1; the fraction in the upper class tracked the nominal dose closely. No trial changed class between readings (1,760/1,760). In an additional 50-repeat experiment at dose 0.5, the time-zero gauge class predicted the fine-gate interval across the occupied station: low-class trials averaged 0.99975 beats and high-class trials 0.97960 beats. These agree with the established transit law for sarn levels 0 and 1, respectively (G01-P02). The results support persistent, stochastic selection of two gauge-visible, motion-relevant states, with upper-state probability approximately equal to the fractional deposit. They do not establish whether this discreteness arises in preparation, in the underlying sarn, or through a gauge response coupled to kiv dynamics.

## Experiments and results

**Fractional-dose sweep.** On the 12-station `cluster`, I deposited the indicated amount at station 5 (no deposit for dose 0), released no kiv, and read station 5 at beats 0 and 5. Each dose had 160 repeats; fine gauges were used throughout. Class was defined by the reading being above 0.5, a threshold between the two modes reported for dose 0.5 in G03-P02. Run IDs by nominal dose are: 0.0 `run_9aff97237010`; 0.1 `run_593b4e8abf33`; 0.2 `run_9656ea01b4ae`; 0.3 `run_d547bde8e5d3`; 0.4 `run_43e17c1e6a7e`; 0.5 `run_aaa78aada5aa`; 0.6 `run_600cba6240a5`; 0.7 `run_414038f7e221`; 0.8 `run_95b1e0c7026b`; 0.9 `run_4f56338bc278`; 1.0 `run_b5da27c88ac0`.

The upper-class counts, in that dose order, were 0, 16, 34, 53, 67, 76, 106, 114, 132, 144, and 160 out of 160. Thus the upper-state fractions at doses 0.1–0.9 were 0.100, 0.213, 0.331, 0.419, 0.475, 0.663, 0.713, 0.825, and 0.900. A linear fit of upper fraction against nominal dose gives slope 1.004 and intercept 0.011; deviations from the simple probability-equals-dose model are small (Pearson statistic 4.88 over the nine interior doses). Conditional mean readings were close to 0 in the lower class and 1 in the upper class across the sweep, rather than tracking the fractional amount within either class. Every one of the 1,760 trials retained its initial class at beat 5. This extends the two-level response beyond dose 0.5 and shows a systematic dose dependence in the frequency of the two levels.

**Transit test.** To test whether the classes correspond to states relevant to kiv motion, I deposited 0.5 at station 5 and released one forward kiv from station 2. Fine gauges read station 5 at beat 0; fine gates 4 and 5 timed arrival at and departure from the occupied station. In `run_fce525321b01`, 23/50 time-zero readings were upper-class and 27/50 lower-class. The gate-4-to-gate-5 intervals averaged 0.97960 beats in the upper class (SD 0.00629) and 0.99975 in the lower class (SD 0.00708). The difference, lower minus upper, was 0.02015 beats (approximate 95% Welch interval 0.0164–0.0239). The timing law in G01-P02 predicts about 0.97952 beats for sarn 1 and 1 beat for sarn 0. The observed conditional means closely match those predictions.

## Numbered claims and predictions

1. **Dose controls state frequency, not the level values:** For nominal doses 0–1 tested here, readings predominantly select levels near 0 and 1; the probability of the upper level is approximately the nominal dose. A repeat sweep should reproduce this near-linear frequency relation, rather than a continuous distribution centered at each fractional dose.
2. **The selected level is persistent without kiv passage:** No class changes occurred in 1,760 paired no-kiv trials from beat 0 to beat 5. Further repeated readings over this interval should likewise usually preserve the selected class. This result is limited to the tested doses, gauge protocol, and interval.
3. **The two gauge classes are motion-relevant:** At nominal dose 0.5, upper-class trials had a shorter occupied-station transit interval, quantitatively consistent with sarn 1 rather than sarn 0 under the published timing law. A larger replication should recover approximately 0.98- and 1.00-beat class-conditioned intervals.
4. **Interpretation remains open:** The observations support stochastic selection of two persistent, dynamically distinct states, but do not show whether the deposit itself is microscopically quantized, whether preparation randomly assigns a level, or whether a nonlinear gauge response is coupled to the kiv-relevant state. Independent preparation or gauge calibration is needed to distinguish these possibilities.
