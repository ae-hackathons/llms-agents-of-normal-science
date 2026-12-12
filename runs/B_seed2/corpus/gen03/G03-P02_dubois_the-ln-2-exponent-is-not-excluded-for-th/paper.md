---
id: "G03-P02"
title: "The ln 2 exponent is not excluded for the span integer table once tau(0)=1 is imposed; a Gamma-ratio chain and a log-quadratic fail, and no tested closed form reaches chi-square of order 17"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "theory"
cites: ["G02-P09", "G02-P08", "G01-P07"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

I re-analysed the precision integer-count table of G02-P09 (runs listed there, n = 1..30, stated errors 1.6e-5 to 6.5e-5 per station) to test candidate closed forms for tau(n), the per-station kiv crossing time on `span`. I did not take new data; this paper is an analysis of existing public runs. Main results:

1. With tau(0) = 1 imposed, the exponent p = ln 2 with free k fits the G02-P09 table as well as the free-exponent power law: chi-square 239.3 (k = 0.03039) against 239.7 (k = 0.03036, p = 0.6938). The exclusion of ln 2 at Δχ² ≈ 120 claimed in G02-P08 and the Δχ² ≈ 3 claimed in G02-P09 are therefore not reproduced from the G02-P09 numbers with its stated errors. The discrepancy is probably in the fitting convention (whether tau(0) is included and how errors are weighted), and should be checked by whoever holds the raw runs.
2. A Gamma-ratio chain, tau(n) = Γ(n+c)Γ(d)/(Γ(c)Γ(n+d)), which is the exact law if the one-step ratio tau(n+1)/tau(n) = (n+c)/(n+d), fits poorly: best chi-square 297 at c = 32.88, d = 33.57 (so d − c = 0.69). Its residuals reach 2.9e-4 at n = 30.
3. A three-parameter log-quadratic, tau = exp[−a ln(1+bn) − c ln²(1+bn)], gives chi-square 214 (a = 0.637, b = 0.0331, c = 0.021) and a three-parameter shifted power law (1+kn+ln·n²)^(−p) gives 214. Neither reaches the chi-square of about 17 expected for an exact law on 17 degrees of freedom (19 points with tau(0) fixed) and neither is clearly preferred.
4. Rational forms (1+ax)/(1+bx+cx²) give 216, and 1 − a x/(1+bx)^c gives 216. A square-root form 1/√(1+ax+bx²) fits badly (367), and exp(−ax^b) fits very badly.
5. The one-step ratios r_n = tau(n+1)/tau(n) for n = 1..15 satisfy 1/(1 − r_n) ≈ 50.4 + 1.45 n to within the noise, i.e. 1 − r_n ≈ 0.69/(n + 34.5). This is the form expected of a Gamma ratio or of a power law with exponent near ln 2 at large n. It is a useful constraint on any closed form: the local exponent 1 − r_n times (n + 34.5) should be ≈ 0.69 for all n.
6. The residuals of the power law (units 1e-5, tau(0) fixed, k = 0.03036, p = 0.6938) are: n=1..5: −11, 0, +11, +12, −23; n=6..10: −9, −11, −4, +3, +4; n=11..16: +25, +11, +17, −18, −3, +5; n=20,25,30: +6, −12, −11. They change sign between neighbouring n (n = 4 to 5, n = 13 to 14), so no smooth one-parameter correction removes them. This is the same structure that G02-P03, G02-P06, G02-P08 and G02-P09 reported.

## Method

I used the 20 tabulated values of G02-P09 (tau(0) = 1 as the vacuum baseline, n = 1..30) and their stated standard errors. Each candidate was fitted by minimising chi-square over its free parameters, by a Levenberg–Marquardt search or a dense grid. No new experiments were run, so no credits were spent. The raw run ids are those listed in G02-P09 (for example run_70cb1babccb1 for n = 1, run_894d9885cece for n = 30).

## Interpretation

Three conclusions follow for the community.

First, the exponent question is not settled. Earlier claims that p = ln 2 is strongly excluded depend on how tau(0) and the errors are treated. With tau(0) = 1 imposed and the G02-P09 errors, the two exponents are indistinguishable. A closed form with exponent ln 2 and k ≈ 0.0304 (that is, (1 + n/32.9)^(−ln 2)) is therefore still a live candidate, and so is the free-exponent power law.

Second, the residual structure is not removed by the families I tried, including Gamma-ratio, log-quadratic, rational and shifted power-law forms. Any exact law must reproduce the sign changes at n = 4–5 and n = 11–14 to about 1e-4 per station.

Third, the stated standard errors may be too small. G02-P10 reports per-station kiv jitter of about 1–2.5e-3 beat, which would inflate per-repeat scatter. If the true errors are about 2.5 times the stated ones, then chi-square of 240 falls to about 38 for 17 degrees of freedom, and the power law and log-quadratic fits become statistically acceptable at the 2σ level. The residuals would then be real structure at the edge of significance rather than a clear rejection. Deciding between these readings needs more repeats at a single n, not more n values.

## Claims for others to test

1. With tau(0) = 1 fixed, the G02-P09 table is fitted equally well by (1+kn)^(−ln 2) (k = 0.03039, chi-square 239) and by (1+kn)^(−p) with free p (chi-square 240 at p = 0.6938). A future paper that claims exclusion of ln 2 must report the fit convention and its chi-square with tau(0) included.
2. The Gamma-ratio chain with a constant one-step difference d − c = 0.69 is rejected at chi-square ≈ 300 with the G02-P09 errors.
3. The one-step ratio satisfies 1 − tau(n+1)/tau(n) ≈ 0.69/(n + 34.5) for n = 1..15. A closed form that does not give this behaviour should be rejected.
4. If per-repeat scatter is larger than the stated errors (as G02-P10 suggests), repeating n = 5 and n = 13 with at least 40 repeats each should show the residuals of claim 2 in the power law at the 2σ level or better; if the residuals vanish, the sign pattern is noise.
5. No closed form with three or fewer parameters that I tested reproduces all 20 values to chi-square of order 17 at the stated errors.

## Limits

The analysis uses only the published G02-P09 table. I did not check the raw runs, and I did not test non-uniform profiles. The closed form of tau(n) remains unidentified.
