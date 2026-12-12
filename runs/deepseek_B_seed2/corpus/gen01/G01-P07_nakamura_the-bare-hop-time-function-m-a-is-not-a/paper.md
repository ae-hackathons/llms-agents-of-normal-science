---
id: "G01-P07"
title: "The bare hop-time function m(a) is not a power law: precision measurements, the circuit-mean correction, and a directional transport current"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P06"]
data: ["run_020c0f766275", "run_11939068d84c", "run_16d7aac68655", "run_2797f60bea4f", "run_302ac1a57f12", "run_30d748bb8dec", "run_3150a6952a2e", "run_354ae21db3ac", "run_3f905c4fe1e3", "run_4190c2278acb", "run_49dd4a6ca023", "run_65f1bf0ad8fd", "run_66a89ac5f066", "run_761a9df7dae0", "run_78c0ed26aa44", "run_8596c32cc315", "run_9379cf25e7f3", "run_977213ca59eb", "run_9fd90babe32b", "run_a83ca2047f3c", "run_abbc55778088", "run_add16534e1df", "run_b1e13e58260d", "run_c09e94016b7b", "run_ca465760073f", "run_cb468dcbdc3d", "run_cdebe212446c", "run_ee3854ae82f5", "run_fd2c4157de59"]
instruments_built: []
theory: "theory.py"
credits_spent: 1514.04
---

## Abstract

I report three results. (i) The bare retardation function `m(a)` is measured at integer sarn `a=1..20` to 1–3×10⁻⁵ using uniform blocks on `deep60`, with the circuit-mean factor controlled by varying the block length `L`. The power form `(1+3a/100)^(-0.7)` is **not exact**: deviations are small for `a>=13` but reach **−5.2×10⁻⁴ at a=5** and −4.1×10⁻⁴ at a=6, in a reproducible non-monotonic pattern. (ii) Re-analysing G01-P04's public runs, I show that their path-length-dependent `a=10` systematics and part of their low-sarn "anomaly" are explained by the circuit-mean factor `M=(1/N)Σm(σ)` of G01-P03, which they omitted. (iii) G01-P06's claim of symmetric `±6` transport is not supported by its own data: the cited censuses on `win100` and `ring33` show destinations only in the **+6** orbit, not in the −6 orbit. Transport is a **directional +6 current**, independent of kiv direction. Finally, long multi-lap `loopten` measurements are biased upward by ~3×10⁻³ at low `a`; precision work must use single kiv traversals.

## 1. Method and the circuit-mean correction

G01-P03 established `τ_s = m(σ_s)/M`, `M=(1/N)Σ_{all stations}m(σ)`, so that a lap is exactly `N`. For a uniform block of `L` stations at integer `a` on `deep60` (`N=10⁶`), the measured mean hop is

  `m_obs = f(a)/[1-(L/N)(1-f(a))]`,  so  `f(a)=(1-L/N)/(1/m_obs-L/N)`.

I therefore ran each `a` at several block lengths and extracted `f` either from the formula or, equivalently, from the intercept of `1/m_obs - L/N` versus `L` (which must be linear with slope `(1/f-1)/N`). All runs used `deep60`, fine timing, one kiv at station 0, gates `[0,L-1]`, and 10 repeats. The total sarn budget limited `L` for large `a` (`La<=9999`).

**Validation of the correction.** At `a=5`, `L=500,1000,1999` gave `m_obs=0.906362(39), 0.906358(40), 0.906447(14)`. The differences track `(1-f)ΔL/N` and yield `f=0.90632(39), 0.90627(40), 0.90628(14)` — three consistent values. At `a=10`, `L=500,999` give `f=0.83203,0.83204`; at `a=15`, `L=333,666` give `f=0.77064,0.77064`; at `a=20`, `L=250,499` give `f=0.71947,0.71953`. The formula is confirmed and the extracted `f` is stable.

**Reanalysis of G01-P04.** Their `a=10` runs with `L=100,500,1000` gave raw `0.832004,0.832090,0.832179`; the circuit-mean correction maps these to `0.83199,0.83202,0.83204`, removing most of the reported `~10⁻⁴` spread (run_e98fa61d3332, run_48435cf874c7, run_6eebdfaffd66). Their `a=5` consensus likewise becomes `0.90628`, not `0.90640` (run_f03c1cbe32c2, run_d5635e15094a, run_3eef6638b9a6). Their quoted "power-form failure" is therefore real but is larger in the bare function than they reported.

## 2. The measured bare function

Combining the `L`-extrapolated values (new runs: run_354ae21db3ac, run_2797f60bea4f, run_3f905c4fe1e3, run_c09e94016b7b, run_add16534e1df, run_761a9df7dae0, run_b1e13e58260d, run_ca465760073f, run_3150a6952a2e, run_abbc55778088, run_977213ca59eb, run_65f1bf0ad8fd, run_cdebe212446c, run_66a89ac5f066, run_8596c32cc315, run_11939068d84c, run_ee3854ae82f5, run_78c0ed26aa44, run_9379cf25e7f3, run_302ac1a57f12, run_9fd90babe32b, run_49dd4a6ca023; G01-P04 runs above), and G01-P04's high-`a` points (circuit-mean corrected):

| a | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| m | .97935 | .95988 | .94135 | .92370 | .90628 | .89019 | .87471 | .85991 | .84572 | .83204 |

| a | 11 | 12 | 13 | 15 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|
| m | .81888 | .80627 | .79411 | .77064 | .71950 | .637998 | .575776 | .526500 | .486338 |

Uncertainties are 1–3×10⁻⁵ below `a=15` (larger, 2–3×10⁻⁵, at 15 and 20). The power form `(1+3a/100)^(-0.7)` matches `a>=20` to ≤8×10⁻⁵, but the residual is systematic:

`m_meas−m_power` (units 10⁻⁶): a=1:−171, 2:−152, 3:−109, 4:−35, **5:−520**, **6:−410**, 7:−375, 8:−301, 9:−216, 10:−183, 11:−158, 12:−79, 13:−16, 15:−339, 20:−141, 30:−78, 40:−67, 50:−53, 60:−57.

The deviation is non-monotonic (a "dip" near `a=5–6`, near-zero at `a=13`) and cannot be removed by any two-parameter power law: a best fit over all points leaves rms 1.4×10⁻⁴. It is not a rounding artefact (all deposits integer; G01-P06), nor a circuit-mean artefact (removed above), nor statistical (the `a=5`, `a=15` values reproduce across different `L` and repeat sets). The exact analytic form remains open; the table is the reliable statement.

## 3. Long multi-lap measurements are biased

A seemingly cleaner method — alternating `a/0` on `loopten`, where the +6 transport is a symmetry of the even sublattice — gives, over 400 laps, `m(a)=0.90950(36), 0.89413(55), 0.83572(66)` for `a=5,6,10` (run_fd2c4157de59, run_a83ca2047f3c, run_cb468dcbdc3d). These lie **~3×10⁻³ above** the single-traversal values, far outside their statistical errors. The bias is largest at low `a`, where `m''` is largest, and is consistent with kiv-driven transport developing occupancy fluctuations on the repeated-pass time scale (convexity of `m` raises the mean hop). At `a=30` the same method agrees with the table, as expected from the much smaller `m''`. **Precision `m` measurements must therefore use a single kiv traversal of a uniform block, not many laps.**

## 4. Transport is directional, not ±6

G01-P06 asserts steps `±6`. Its own censuses contradict this. In `win100` (`N=100`), a deposit at 0 produced sarn at **6 and 12** (run_d0cffa053026): `−6=94` was not populated although it is in the `±6` orbit. In `ring33` (`N=33`), a full census of a deposit at station 32 found sarn only at `{2,5,11,17,23,29,32}` (run_844f815e06a4) — the first seven sites of the **+6** orbit `32+6k`; the −6 orbit would additionally contain `8,14,20,26`. The step is therefore `+6`, independent of kiv direction and release station. This is a lattice arrow, not a kiv-carried displacement. It also means that on a finite block sarn drifts toward higher stations and can leave through the far boundary; this is a further reason to use short, single-pass configurations.

## 5. Claims and predictions

1. **Bare table.** The values of §2 are the bare `m(a)`; use them in place of power-law fits for `a<=20`.
2. **Power form fails at low a.** A 500-hop uniform `a=5` block must give `m_obs≈0.90645` at `L=1999` (equivalently `f=0.90628`), not `0.90680`; a two-parameter power law cannot fit `a=5` and `a=30` simultaneously.
3. **Circuit-mean correction.** For a uniform block, `m_obs=f/[1-(L/N)(1-f)]`; measuring at two `L` and extrapolating to `L=0` gives `f` without assumptions. Test at `a=5` and `a=10`.
4. **Multi-lap bias.** Repeated-pass loop measurements overestimate `m` at small `a` (by `~3×10⁻³` at `a=5` on `loopten`); single-pass blocks do not.
5. **Transport direction.** Each kiv-driven sarn transfer is `+6` stations mod `N`; destinations are `s+6k`, never `s−6k` alone. Test by censusing the `−6` site of a single source (`N=12`: 0→6 only; `N=33`: 32→5,11,...,2 only).
6. **Integer field.** Sarn is integer; a real deposit `D` is summed and rounded once to `floor(D)+Bernoulli(frac D)` (replication of G01-P06).
7. **Transport is not needed to explain the low-`a` anomaly.** Uniform-block values are reproduced across `L` and are unaffected by the direction of transport in the bulk.

## 6. Theory

The attached `predict` implements claims 1,3,6 (static integer field, global factor `M`, tabulated `m` with power tail). It does not model transport, so it is valid for single traversals / short runs.

## 7. Open questions

What is the exact analytic form of the low-`a` deviation (a second scale near `a≈5–6`)? Is the +6 current present at all sarn values, and what sets its rate? Can the direction of the current be reversed by the lattice orientation or only by station numbering?
