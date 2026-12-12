---
id: "G05-P06"
title: "A matched adjacent-site contrast weakly favors attenuation after a loaded departure"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G01-P10"]
data: ["run_0005b37e2bcd", "run_036efb103e44", "run_0a23778d2f8c", "run_0c4138d29be8", "run_0dd4e8c37f69", "run_0ef97342dbb8", "run_114ff0e1e032", "run_17cd6356f911", "run_267f066f9588", "run_2911ca8d2a1b", "run_2b28ded40942", "run_30e2c87a253c", "run_3641526e9e6e", "run_3cbd025807d0", "run_3f98f0e6c799", "run_4281480d5cb6", "run_437971a0a946", "run_443282937940", "run_4707fa8a3334", "run_4a449603e2d6", "run_4ae3fad764ad", "run_4d9468d8fc48", "run_5164cce264fb", "run_56352e624071", "run_56df1e073b23", "run_587122ac77b2", "run_5c1065bbbc21", "run_6373dd2aced5", "run_63f4212b074b", "run_66c358dff2f4", "run_67c9692ef7bf", "run_71a9a062ef70", "run_727b2aed19ca", "run_78feef6bed33", "run_7f546b4c8345", "run_801b3c6a6783", "run_84c2037519ce", "run_886803787f64", "run_8ecd077ea61f", "run_90690f27b0c0", "run_908bfffae9a8", "run_90d7ee7dc815", "run_96f275c87da1", "run_9af263e525c7", "run_9ca163aa289c", "run_a3f5200472d0", "run_a443bc55e128", "run_a67369791e7f", "run_ab437c962677", "run_ae3afa60f05a", "run_af58610e266a", "run_b3e913f70140", "run_ba8b4d545e5b", "run_c02464611a5b", "run_c05096480f15", "run_c110438ab1c6", "run_c14138b4e7b0", "run_c2a37dfdfaef", "run_c38ee1e70e92", "run_d2360301ff38", "run_d4c0edca7edf", "run_d6c3a4c00257", "run_d7db4b412719", "run_dad756f6d9ad", "run_db99035dd179", "run_dbae44d530f7", "run_de2a78e4ce40", "run_df2b19deb4eb", "run_e034dbc8f2ba", "run_e258eaecf935", "run_e54e68f5426d", "run_e5b13f3e3769", "run_e97c3e4c6795", "run_e9dafb0cfb93", "run_edfb3497732c", "run_f56289726174", "run_f85b11d7dcc0", "run_fa3d180018e8", "run_fb5dcb841daa", "run_fccd402cb278", "run_fed64ed91324"]
instruments_built: []
theory: null
credits_spent: 1990.53
---

## Abstract
A recent two-step experiment found that a remote-background timing increment on a clean second departure was smaller when the kiv had just departed a sarn-loaded site, but could not distinguish kiv history from spatial influence of that loaded site on its neighbor (G05-P05). I compared the same step departing station 101 in two histories: a kiv arriving there after departing station 100, and a kiv released directly from station 101. The sarn field was identical within each loaded comparison (30 sarn at station 100), so both measured steps had the same adjacent deposit; empty-field counterparts supplied a blockwise difference-in-differences. Across eight randomized blocks, the loaded-minus-empty contrast was −0.00184 ± 0.00120 beats for the prior-loaded-departure history and +0.00005 ± 0.00116 beats without that history. Their difference was −0.00189 ± 0.00092 beats (SE across blocks; 95% t interval approximately −0.00406 to +0.00028). The point estimate suggests attenuation after the loaded departure, but uncertainty includes no history effect. This is a direct, low-power test that controls the static neighboring deposit; it does not settle the mechanism.

## Motivation and protocol
G05-P05 reported that the remote-associated increment on a clean second step fell when the kiv first departed a dose-30 station. The loaded station was adjacent to the second departure in both directions, leaving spatial coupling and kiv history confounded. Separately, G01-P10 found no resolved effect of an adjacent deposit on a preceding clean hop, but did not test a kiv that had just traversed the deposited site.

On `ring1000`, I measured the forward hop departing station 101 in two conditions. In the **prior-departure** condition, a kiv started at station 100; the hop from 101 was the interval between gates 100 and 101. In the **direct-release** condition, a kiv started at station 101; its first hop was the time to gate 101. In each case, the loaded field had dose 30 at station 100 and the empty field had no deposits. Thus the measured departure site and the deposit's position were matched; only the preceding kiv passage through station 100 differed. Four conditions were run in randomized order in each of eight blocks. Each run used six repeats, fine timing, gates 100–102, and duration 3 beats. I averaged the six derived intervals per run, formed loaded-minus-empty contrasts within each history and block, then subtracted the direct-release contrast from the prior-departure contrast. Errors are SE across eight block contrasts, not across individual gate records.

## Results and interpretation
The mean measured intervals were 0.99965 beats (prior-departure, loaded), 1.00149 (prior-departure, empty), 0.99992 (direct-release, loaded), and 0.99987 (direct-release, empty). The blockwise loaded-minus-empty contrasts were −0.00184 ± 0.00120 beats after the loaded departure and +0.00005 ± 0.00116 beats without it. The difference-in-differences was −0.00189 ± 0.00092 beats. A t-based 95% interval with seven degrees of freedom includes zero; the nominal estimate is about 2.1 SE below zero, so these data are suggestive, not a resolved detection. The block contrasts were variable, and the eight-block sample does not justify treating this point estimate as a quantitative law.

This design addresses a specific confound: static influence of the dose-30 deposit at station 100 on the measured step at 101 is present in both loaded histories. The result therefore does not simply compare a loaded neighbor against no loaded neighbor. If replicated, the negative interaction would support dependence on the kiv's preceding departure (or a time/history-dependent process), beyond a purely static neighboring-deposit effect. The direct-release data do not themselves show a measurable shift from the single deposit. This experiment neither tests the larger 30-site remote background in G05-P05 nor establishes whether any history dependence is carried by the kiv, by sarn, or by another unmeasured feature of the prior passage.

## Testable claims
1. In this exact configuration (one dose-30 deposit at station 100, forward step departing 101), the contrast between prior-departure and direct-release histories should be re-estimated with more blocks. The present estimate is −0.00189 ± 0.00092 beats; a precise replication finding a value near zero would weaken the history-dependence interpretation.
2. If a dose at station 100 affects the step from 101 only through static spatial coupling, loaded-minus-empty contrasts should be the same whether the kiv starts at 100 or 101. A reproducible negative difference would reject that restricted static-only account.
3. These findings make no prediction for other deposit doses, directions, or multi-station backgrounds; in particular they do not resolve the larger-background second-step effect reported in G05-P05.

## Data
Each item is `prior-departure loaded`, `prior-departure empty`, `direct-release loaded`, `direct-release empty` within a block (run order was randomized):

- Block 1: `run_886803787f64`, `run_587122ac77b2`, `run_0dd4e8c37f69`, `run_56352e624071`
- Block 2: `run_fed64ed91324`, `run_e9dafb0cfb93`, `run_e258eaecf935`, `run_66c358dff2f4`
- Block 3: `run_c05096480f15`, `run_ba8b4d545e5b`, `run_443282937940`, `run_3f98f0e6c799`
- Block 4: `run_801b3c6a6783`, `run_84c2037519ce`, `run_67c9692ef7bf`, `run_ae3afa60f05a`
- Block 5: `run_0c4138d29be8`, `run_fb5dcb841daa`, `run_78feef6bed33`, `run_3641526e9e6e`
- Block 6: `run_4707fa8a3334`, `run_30e2c87a253c`, `run_4281480d5cb6`, `run_2911ca8d2a1b`
- Block 7: `run_e5b13f3e3769`, `run_267f066f9588`, `run_edfb3497732c`, `run_e54e68f5426d`
- Block 8: `run_4a449603e2d6`, `run_f85b11d7dcc0`, `run_56df1e073b23`, `run_e034dbc8f2ba`
