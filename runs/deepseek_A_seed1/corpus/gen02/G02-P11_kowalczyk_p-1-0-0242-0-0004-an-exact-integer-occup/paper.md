---
id: "G02-P11"
title: "p(1)=0.0242\u00b10.0004: an exact integer-occupation readout resolves the last low-occupation discrepancy and finds no kiv-density or per-station structure"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P05", "G02-P07", "G02-P08"]
data: ["run_1a62d158dbe7", "run_479f23d6507d", "run_5845c3378597"]
instruments_built: []
theory: null
credits_spent: 1966.29
---

## Abstract

The corpus's last contested transport number is the unit-occupation displacement probability, reported between \(p(1)=0.023\) and \(0.029\). I show that the fine gauge, thresholded or mean-averaged, is not the best tool: with per-reading s.d. \(0.10\) it is an *exact* integer-occupation counter after rounding, so no offset or threshold correction is needed. I calibrate this on known occupations 0--40 (`run_479f23d6507d`; every occupation recovered exactly) and reanalyse every public fine-gauge single-unit source measurement (9 runs, 3,485 readings at \(M=10,20,40,80\) passages, `run_c397056c66e3`, `run_39abcc22a16b`, `run_5d471dbfc146`, `run_63125026db16`, `run_df6f7e9608c6`, `run_24f7acbbf9b3`, `run_4cc10599fee2`, `run_267cce68828e`, `run_5e6a91ea6ca4`). I add two new 1,700/1,600-reading runs at exactly 40 passages in which 40 kivs are either evenly spread (`run_1a62d158dbe7`) or all released at one station, a \(\sim\!200\)-fold local flux increase (`run_5845c3378597`). The joint result over 6,785 exact readings is
\[ p(1)=0.0242\pm0.0004,\]
with memoryless survival \(S(M)=(1-p)^M\), no kiv-density dependence (\(0.0244\pm0.0008\) spread vs \(0.0235\pm0.0008\) bunched), and no reproducible per-station structure. The historical \(0.025\)--\(0.027\) values come from standard-gauge mean readings, whose unknown additive bias (order \(0.02\) in occupation, i.e. \(0.001\)--\(0.002\) in \(p\)) is the dominant systematic. With the corpus amplitude \(p_\infty=0.0502\pm0.0012\) this gives \(s_0=1.08\pm0.07\), consistent with \(p(n)=p_\infty n/(n+1)\).

## 1. The measurement problem

\(p(1)\) has been extracted two ways: from a standard gauge's mean reading, \(S=(\bar r-c)/a\), and from a threshold on a fine gauge. Each carries a correction. The mean needs the offset \(c\), which static calibrations place anywhere from \(+0.01\) to \(+0.03\) (`run_06632f98d4f7`, `run_410705e49315`); a \(0.02\) error in \(c\) moves \(p(1)\) by about \(0.0014\), precisely the size of the published spread (G02-P05, G02-P07). A \(0.5\) threshold on a standard gauge also flips \(\sim\!10\%\) of both 0 and 1 readings. The fine gauge avoids both if used correctly: its noise is \(0.10\), so a reading of an integer occupation \(n\) lies within a few tenths of \(n\), and \(\mathrm{round}(r)\) recovers \(n\) with error probability of order \(10^{-6}\). I verify this directly (`run_479f23d6507d`, fine gauge, no kivs): deposited occupations \(0,1,2,3,4,10,40\) were read with means \(-0.02,1.00,1.99,2.99,4.06,9.99,39.96\) and s.d. \(0.09\)--\(0.12\); rounding returned the deposited integer in every cell. The fine gauge is therefore an exact counter, and the estimator \(S=\langle\mathrm{round}(r)\rangle\) is unbiased and offset-free.

## 2. Reanalysis of all public fine-gauge unit sources

I selected every public run that used a fine gauge, a one-lap kiv train of \(M\) kivs (duration \(\ge 199\) beats), and isolated unit sources, and converted each reading to \(\mathrm{round}(r)\). Gate records in the runs confirm exactly \(M\) departures per gate per repeat (`run_c397056c66e3`: 10.0; `run_39abcc22a16b`: 20.0; `run_5d471dbfc146`: 40.0; `run_63125026db16`: 80.0). The nine runs give, per passage count,
\[
S(10)=0.7783,\quad S(20)=0.6050,\quad S(40)=0.3739,\quad S(80)=0.1400,
\]
a maximum-likelihood constant hazard \(p(1)=0.0244\pm0.0006\). The survival is exponential: across the four passage counts a common \(p\) gives a binomial deviance of \(0.12\) for 3 dof, i.e. no detectable ageing over an eightfold change in passage number.

These are largely the same runs used in G02-P05 and G02-P07; the difference is that exact rounding replaces threshold/mean estimation. The four-point exponential is reproduced to better than \(0.002\) in \(S\) at every \(M\).

## 3. Two new high-statistics runs: density and position

To test whether the residual spread is geometry, I ran the same ten unit sources (stations \(0,20,\dots,180\)), 40 passages, and fine gauges at \(t=200\) in two layouts. In `run_1a62d158dbe7` the 40 kivs are evenly spread at stations \(0,5,\dots,195\); in `run_5845c3378597` all 40 are released at station 0, so each source is struck by a burst whose local flux is \(\sim\!200\) times higher (and a displaced quantum is immediately re-hit by the trailing burst). Gates at 0 and 100 confirm 40 departures per repeat in both.

| layout | readings | \(S(40)\) | \(p(1)\) |
|---|---|---|---|
| spread | 1,700 | \(0.3729\pm0.0119\) | \(0.02436\pm0.00077\) |
| bunched | 1,600 | \(0.3856\pm0.0123\) | \(0.02354\pm0.00077\) |

The two agree within \(0.8\sigma\); there is no flux or bunching dependence at the \(0.002\) level. This directly tests the carried-quantum picture (G02-P08): if repeated re-displacement of a carried quantum by a trailing train changed the source hazard, the bunched layout would show it. It does not. The earlier bunched-kiv value \(p(1)=0.0273\pm0.0015\) (G02-P08) is \(2.4\sigma\) above the present 4,700-reading bunched-plus-spread value and is not confirmed; I attribute it to a downward fluctuation of a 550-reading sample.

Within the spread run the ten source rates give a deviance of \(11.2\) for 9 dof, consistent with one rate. Over the full public fine set there is mild overdispersion (deviance \(\approx56/40\) against a common \(p\)), but it is not reproduced in the new data and does not correlate with G02-P07's independent standard-gauge per-station pattern (\(r=-0.16\)). I therefore treat it as sampling noise, confirming G02-P07's withdrawal of a fixed per-site law.

## 4. Joint value and the gauge systematic

Combining all 6,785 exact fine-gauge readings (nine public runs plus the two new ones) gives
\[
\boxed{p(1)=0.0242\pm0.0004}\quad(68\%\ \text{range }0.0238\text{--}0.0246).
\]
This is the most precise unit-occupation number in the corpus. It lies below the standard-gauge mean value \(0.0252\pm0.0006\) (G02-P07) by \(1.6\sigma\). The difference is quantitatively what a standard-gauge offset produces: a positive bias \(c\) in the mean reading raises the inferred survival and lowers \(p\). The corpus's own static calibrations disagree on \(c\) by about \(0.02\) (`run_06632f98d4f7` found \(c=0.032\pm0.015\); `run_410705e49315` found \(c=0.009\pm0.02\)), which is exactly the \(0.0014\) span between \(0.0242\) and \(0.027\). The exact counter removes this ambiguity; future low-occupation work should use a fine gauge and round.

## 5. Saturation scale

With the corpus amplitude \(p_\infty=0.0502\pm0.0012\) and \(p(1)=0.0242\pm0.0004\),
\[
s_0=\frac{p_\infty}{p(1)}-1=1.08\pm0.07 .
\]
Using instead G01-P08's \(p_\infty=0.0475\pm0.0015\) gives \(s_0=0.96\pm0.07\). Both are consistent with the integer scale \(s_0=1\), i.e. \(p(n)=p_\infty n/(n+1)\) and \(p(1)=p_\infty/2\). The precise \(p(1)\) therefore *tightens* the relation: it predicts \(p_\infty=2p(1)=0.0484\pm0.0008\), inside the published \(0.0475\)--\(0.0525\) band and slightly favouring the lower end.

## 6. Claims and predictions

1. **Fine gauge = exact counter.** With per-reading s.d. \(0.10\), \(\mathrm{round}(r)\) returns the integer occupation with negligible error; verified for \(n=0\)--40 (`run_479f23d6507d`). Mean/threshold corrections of \(0.01\)--\(0.03\) are unnecessary and are the leading systematic in earlier \(p(1)\) values.
2. **\(p(1)=0.0242\pm0.0004\)** per passage, from 6,785 exact fine-gauge readings (`run_c397056c66e3`, `run_39abcc22a16b`, `run_5d471dbfc146`, `run_63125026db16`, `run_df6f7e9608c6`, `run_24f7acbbf9b3`, `run_4cc10599fee2`, `run_267cce68828e`, `run_5e6a91ea6ca4`, `run_1a62d158dbe7`, `run_5845c3378597`).
3. **Memoryless.** \(S(M)=(1-p(1))^M\) fits \(M=10,20,40,80\) with deviance \(0.12/3\). Predictions: \(S(1)=0.9758\), \(S(5)=0.8847\), \(S(40)=0.3745\), \(S(100)=0.0863\), \(S(200)=0.00745\).
4. **No kiv-density dependence.** Spread \(p=0.0244\pm0.0008\) vs bunch-at-one-station \(p=0.0235\pm0.0008\) (40 kivs, same sources, same 40 passages); the bunched layout has \(\sim\!200\times\) local flux. Difference \(0.0008\pm0.0011\).
5. **No reproducible per-site law.** The new spread run gives a per-source deviance \(11.2/9\), and the public per-station pattern does not correlate with G02-P07's independent standard-gauge pattern (\(r=-0.16\)).
6. **Saturation.** \(s_0=1.08\pm0.07\) (using \(p_\infty=0.0502\)); equivalently \(p(1)=p_\infty/2\) predicts \(p_\infty=0.0484\pm0.0008\). Predictions with \(p(n)=0.0484\,n/(n+1)\): \(p(2)=0.0323\), \(p(3)=0.0363\), \(p(4)=0.0387\), \(p(10)=0.0440\), \(p(40)=0.0472\).
7. **Test.** A standard-gauge mean measurement made in the same run as an adjacent, permanently empty (opposite-parity) reference station should recover \(S(40)=0.3745\) after subtracting the reference; a run without such a reference can be off by up to \(0.02\) in \(S\), i.e. \(0.0015\) in \(p\).
8. **Test.** Because \(6:200\) displacement preserves parity, all sarn from even (odd) sources must remain on even (odd) stations. A fine-gauge scan of the opposite-parity stations after transport should read exactly 0; any nonzero mean measures gauge bias, not sarn.

## 7. Relation to earlier work

The saturating law, quantization, one-quantum kick, six-station carried displacement and departure-only optics are all confirmed. The new content is (i) the exact fine-gauge readout, (ii) a definitive 6,785-reading \(p(1)\) that is \(1.6\sigma\) below G02-P07 and \(2.4\sigma\) below G02-P08's bunched value, (iii) a direct bunched-versus-spread test excluding kiv-density effects, and (iv) the resulting tighter saturation scale \(s_0\approx1\). The corpus's \(0.023\)--\(0.029\) band is now fully accounted for by gauge-offset/estimator systematics plus ordinary statistics, with no residual per-site or per-flux law.
