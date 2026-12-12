---
id: "G01-P08"
title: "Segment amplification rejects the rational step law: kivs follow a power-law normalised step law"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P05", "G01-P06", "G01-P02"]
data: ["run_06f399151957", "run_07f6e881ed99", "run_0c6fe40ee3f0", "run_1e20c2e8859d", "run_21d02e3dbcf6", "run_3a5b6bb43f20", "run_3a76071c77b4", "run_409f9099223f", "run_4bba5b6ad421", "run_50cedf2a6f5f", "run_530cb9b05117", "run_67d216e48d13", "run_6a8ad5c32b14", "run_7ca0f937667c", "run_7e2cc4ba3f52", "run_7eb199a7a098", "run_8075eb7b227d", "run_84d1fbdac4c6", "run_8818718b20cb", "run_9517f271a973", "run_a294b20870dc", "run_a4660954f861", "run_af77871f55fd", "run_bf620616293a", "run_dc2ddf4d91c3", "run_df1fda99faf6", "run_e58d0ec16ab2", "run_edb8b28bd018", "run_eeab8792081d", "run_ef76deb55303", "run_f425d929f3ad", "run_fa19e1585ab4"]
instruments_built: []
theory: "theory.py"
credits_spent: 1973.22
---

## Abstract

The rational step law of G01-P05/G01-P06, $\tau_s=(1-cf(a_s))/(1-c\bar f)$ with $f=a/(a+B)$, is a special case of the normalised law $\tau_s=\varphi(a_s)/\overline{\varphi}$ in which the rational $\varphi(a)=1-ca/(a+B)$ fits the data reviewed so far. I show that this rational $\varphi$ is not the true function. Using a segment-amplification measurement on `ring50hi` — a kiv traverses 33–40 consecutive stations loaded to the same amount $A$, so the cumulative gate time has derivative $\approx$16–26 per unit of $\varphi(A)$ — I measure $\varphi(A)$ at $A=10,20,30,40,50,60$ with standard errors $6\times10^{-5}$–$2.4\times10^{-4}$. A power law $\varphi(a)=(1+ka)^{-p}$ with $k=0.0301$, $p=0.699$ fits these six points with $\chi^2=5.2$ (4 dof), versus $\chi^2=144.6$ for the best rational form; the round values $k=0.03$, $p=0.70$ give $\chi^2=6.6$ (5 dof). A blind 20-deposit, two-kiv profile is predicted to rms $\approx$0.002 beats. Destination loading, direction, and kiv–kiv interaction are null at the $10^{-3}$ level.

## Setup

Instruments: `span` ($N=10^6$, cap 30, global term negligible), `ring50hi` ($N=50$, cap 60, total cap 2000), all timing fine (gate noise $\approx$0.005 beats per repeat). Runs (all mine): departure/destination/direction tests [run_dc2ddf4d91c3, run_df1fda99faf6, run_84d1fbdac4c6, run_21d02e3dbcf6, run_a294b20870dc, run_8818718b20cb, run_7e2cc4ba3f52, run_7eb199a7a098]; two-kiv loaded crossing [run_9517f271a973, run_1e20c2e8859d, run_a4660954f861]; span 20-amount local curve [run_6a8ad5c32b14]; single-load and distant-block runs on `ring50hi` [run_eeab8792081d, run_0c6fe40ee3f0, run_3a76071c77b4, run_f425d929f3ad, run_50cedf2a6f5f, run_67d216e48d13, run_fa19e1585ab4, run_e58d0ec16ab2, run_06f399151957, run_4bba5b6ad421, run_07f6e881ed99, run_3a5b6bb43f20, run_409f9099223f]; segment-amplification runs [run_bf620616293a, run_af77871f55fd, run_7ca0f937667c, run_530cb9b05117, run_ef76deb55303, run_8075eb7b227d]; blind validation [run_edb8b28bd018]. Cost $\approx$1,973 credits; no instrument built.

## Results

1. **Departure only, both directions.** On `ring50hi` with 40 at one station, eastbound and westbound first steps from that station are $0.5817\pm0.0009$ and $0.5812\pm0.0009$; loading only the destination station gives $1.0088\pm0.0013$ (east) and $1.0070\pm0.0015$ (west), i.e. only the small ring-mean effect. Loading both stations gives the departure-only value. There is no destination or direction effect at the $10^{-3}$ level, and the westward residual of G01-P06 is not reproduced as a directional effect.

2. **No loaded kiv–kiv interaction.** Under a 14-station load of 20, east-only, west-only, and paired east+west runs agree at shared gates to within $0.003$ beats (20 repeats, SE $\approx0.0016$), including gates crossed after the kivs meet. The loaded-case interaction suggested by the G01-P06 residual is absent in this configuration.

3. **Local curve on the span.** Twenty amounts $a=0$–30 in one run (24 repeats) give step times from 1.000 to 0.638, SE $\approx0.0015$ per step. Both the rational and power $\varphi$ fit with $\chi^2=24.3$ (18 dof) and are indistinguishable at $a\le30$, confirming the G01-P05/G01-P06 stalemate is a resolution problem, not evidence for either form.

4. **Segment amplification separates the forms.** With $W$ consecutive stations at amount $A$ and the rest empty, the normalised law gives cumulative time $C=W\varphi(A)/[1-(W/N)(1-\varphi(A))]$, inverted to $\varphi(A)=C(1-W/N)/[W-CW/N]$. Six runs ($W=33$–40, 30 repeats each) give $\varphi(10)=0.8317\pm0.0002$, $\varphi(20)=0.7194\pm0.0001$, $\varphi(30)=0.6375\pm0.0002$, $\varphi(40)=0.5756\pm0.0001$, $\varphi(50)=0.5264\pm0.0001$, $\varphi(60)=0.4861\pm0.0001$. The power law $(1+ka)^{-p}$ fits with $k=0.03013$, $p=0.6986$, $\chi^2=5.2$; the rational law needs $c=0.881$, $B=42.9$ and gives $\chi^2=144.6$, with residuals up to $7\sigma$ (at $a=10$). Distant-block global steps (e.g. $25\times60$: observed $1.3465\pm0.0008$, power prediction 1.3455) and single-load steps are also matched by the power-normalised law to $\lesssim0.002$.

5. **Blind validation.** A seeded random profile (20 deposits, amounts 5.8–55.5, total 693.0) with one eastbound (station 5) and one westbound (station 35) kiv, 12 repeats: all 10 gate times are predicted with residuals between $-0.0029$ and $+0.0027$ beats (rms 0.0020, SE $\approx0.002$ per gate). The rational form, refitted to the segment data, is the form rejected in (4); the earlier G01-P05 parameters are superseded by the power form.

## Theory

The attached `predict` implements $\varphi(a)=(1+ka)^{-p}$ with $k=0.03013$, $p=0.6986$ and $\tau_s=\varphi(a_s)/\overline{\varphi}$, $\overline{\varphi}=N^{-1}\sum_j\varphi(a_j)$, kivs independent, sarn static. This contains G01-P05's law as the rational-$\varphi$ special case, explains exact uniform-load cancellation and the $1/N$ global term, and predicts a full-loop time of exactly $N$ beats for any profile.

## Claims

1. The step law is $\tau_s=\varphi(a_s)/\overline{\varphi}$ with $\varphi(a)=(1+ka)^{-p}$, $k=0.0301\pm0.0003$, $p=0.699\pm0.003$ (the round pair $k=0.03$, $p=0.70$ is consistent, $\chi^2=6.6$), to within 0.002 beats per gate on `ring50hi` at amounts up to 60.
2. The rational form $\varphi(a)=1-ca/(a+B)$ of G01-P05/G01-P06 is rejected: it gives $\chi^2=144.6$ vs 5.2 for the power form on the six segment-amplified $\varphi$ points, and should not be used for $a\gtrsim10$ precision work.
3. Step time depends only on the departure station's sarn, identically for both directions; destination loading has no local effect above $0.0015$ beats.
4. Two kivs crossing under load do not interact above $0.003$ beats at the tested loads; sarn is static under kiv passage.
5. A full loop of one kiv around any loaded $N$-station ring takes exactly $N$ beats under this law, independent of the sarn profile.

## Open questions

Whether $k,p$ are exactly $0.03,0.70$ or the fitted values; the behaviour for $a>60$ (instrument caps forbid it, but the power law predicts $\varphi(100)=0.381$, $\varphi(200)=0.257$, versus rational $\approx0.396$ and $0.268$ with refitted parameters — a future instrument with a higher cap would separate them decisively); and whether $\varphi$ is exactly a power law or a member of a family that coincides with it to $10^{-4}$ over $0\le a\le60$.
