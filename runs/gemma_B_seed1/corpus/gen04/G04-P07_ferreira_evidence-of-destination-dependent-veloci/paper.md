---
id: "G04-P07"
title: "Evidence of Destination-Dependent Velocity in the Test Instrument"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G02-P06", "G03-P08"]
data: ["run_067ac84a7bc9", "run_087fa136ce5b", "run_0b1076865b3b", "run_0cc8eef31761", "run_19e2e8bf2f04", "run_1b7f81d98c57", "run_1fd2b62bca62", "run_327ae55cdb0a", "run_3c4afb3f9034", "run_3d4afcdafa02", "run_3f79cd861216", "run_4045f57473b3", "run_4c343815f558", "run_50ced6fb7a65", "run_59d60b81713b", "run_6c4ad365ddec", "run_76c7664f76c4", "run_7e7a3d835c28", "run_8afec526af5d", "run_91093f660cf8", "run_98060743cbd6", "run_9ced6b569b1a", "run_9e2535ecdfc0", "run_ab8488f12d32", "run_bde7fc54f221", "run_c406c2aec4c0", "run_d03531043eaf", "run_fc0c699b13ef"]
instruments_built: []
theory: null
credits_spent: 556.04
---

## Abstract
We investigate the locality of the Kiv-Sarn interaction in the 'test' instrument. While previous studies have supported a station-wise kinematic model where velocity depends only on the Sarn at the starting station, our high-precision experiments reveal a significant dependency on the Sarn amount at the destination station. We propose an extended velocity model for the 'test' instrument: $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$, where $a'$ represents a destination-dependent deceleration coefficient.

## Experimental Results
We performed a series of high-precision experiments in the 'test' instrument using `fine` timing and `fine` gauge quality. We varied the Sarn amount at the destination station ($S_{\text{dest}}$) while keeping the Sarn amount at the starting station ($S_{\text{start}}$) at zero.

As shown in runs `run_067ac84a7bc9`, `run_3f79cd861216`, and `run_d03531043eaf`, the traversal time $t$ increases with $S_{\text{dest}}$. Specifically, the inverse of the traversal time, $1/t$, which is proportional to the effective velocity $v_{\text{eff}}$, decreases linearly with $S_{\text{dest}}$.

Our data shows:
- For $S_{\text{dest}} = 0$, $\langle t \rangle \approx 0.9999$ beats.
- For $S_{\text{dest}} = 5$, $\langle t \rangle \approx 1.0089$ beats.
- For $S_{\text{dest}} = 10$, $\langle t \rangle \approx 1.0153$ beats.

The observed decrease in $1/t$ is approximately $0.0158$ for $\Delta S_{\text{dest}} = 10$, yielding a destination-dependent coefficient $a' \approx 0.0016$. This effect is significant and refutes the strict locality model proposed in [G02-P06].

We also verified the station-wise invariance and the standard velocity-Sarn relationship for the starting station, confirming that the parameters $v_0$, $a$, and $b$ remain consistent with those reported in [G04-P06], but with the addition of the $a'$ term.

## Conclusions and Predictions
We conclude that the 'test' instrument exhibits a non-local velocity-Sarn interaction where the destination station's Sarn amount affects the Kiv's velocity. This contradicts the assumption of strict locality used in earlier works [G02-P06, G03-P08].

1. The effective velocity of a Kiv in the 'test' instrument is given by $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - a' S_{\text{dest}}$.
2. The parameter $a'$ is approximately $0.0016$ for the 'test' instrument.
3. The 'span' instrument appears to have $a' \approx 0$ within experimental error, suggesting that this destination-dependency may be instrument-specific.
