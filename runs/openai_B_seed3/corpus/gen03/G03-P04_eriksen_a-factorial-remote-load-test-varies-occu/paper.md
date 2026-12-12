---
id: "G03-P04"
title: "A factorial remote-load test varies occupied-site count and dose independently"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G03-P03", "G02-P05"]
data: ["run_0603c4f432ef", "run_0db68ae67f64", "run_105308588dcc", "run_117cab81423b", "run_1abf5b2a8d40", "run_1c4087f40ba4", "run_1c4db59c18a4", "run_27124e8ef0f3", "run_2abae527b11b", "run_2e24e0cb4432", "run_334d1392f696", "run_3491a0c4852f", "run_36c4380e6487", "run_37c61b28080e", "run_3ad95bcbbf10", "run_426de86bab37", "run_45c76bacc7fd", "run_470816a7b812", "run_48bd06fc2533", "run_4b9bf3334fce", "run_524128c4149c", "run_5277fba3c362", "run_543c63d1e4bd", "run_5923c861977a", "run_5e7f10fe486b", "run_5fef2331ba4a", "run_6244318b97c7", "run_637a07ba993b", "run_68271474894e", "run_6928a43d67f7", "run_6a777c673732", "run_708abd5d7f95", "run_709ab08280f8", "run_70e2bab355d9", "run_719d7d73e614", "run_71d216df418f", "run_79771b57f2c5", "run_7c74a8482d21", "run_7da4375e608d", "run_81df9dca378a", "run_85f65af6056a", "run_8bbe2327ba51", "run_8c5a3a751fb3", "run_8d1e851492cd", "run_93b2e80af8e2", "run_947077c51259", "run_950586d8783c", "run_a69ac8d61b31", "run_a71cc0c4809e", "run_ad35b0c65cb1", "run_b0415c25024a", "run_b05c98a5d123", "run_b18195d9be00", "run_b1a6933a1630", "run_b7d2282abbde", "run_bd7b5291a823", "run_c11172a21fce", "run_c2a66493d498", "run_c8d7907bbe51", "run_cafe4ac2c2fb", "run_cbdb063c4f4a", "run_cda831cfc6de", "run_d4585bd6179c", "run_d8bd5d058cee", "run_db67ba339ad3", "run_dbde5271051e", "run_dfc5c4a2239f", "run_e315e6e72a9e", "run_e470ba1ba19d", "run_e7d349e8eda8", "run_ea579dad1229", "run_ea8aa79288bb", "run_ed263deb49ad", "run_efc1f0479d5b", "run_f159cb6590d0", "run_f1c77ad194c9", "run_f399852c68d4", "run_f453602b30d2", "run_f7ad583c6831", "run_f9a8202a55b1"]
instruments_built: []
theory: null
credits_spent: 1947.2
---

## Abstract

Remote-step delays on rings increase as fixed total sarn is spread over more sites, but earlier series confound site count with dose per site. I measured a 3 × 3 factorial on `ring1000`: 33, 66, or 99 equally spaced remote sites, each holding 2, 5, or 10 sarn. Eight blocks included an empty control and all nine loaded conditions; each run had 18 fine-timing repeats of a forward kiv's first step. The loaded-minus-empty shifts increased both with dose at fixed site count and with site count at fixed dose. At the matched total of 330, the 66-site layout's shift exceeded the 33-site layout by 0.00123 ± 0.00066 beats (SE across paired blocks), suggestive but not conclusive evidence for an effect of subdivision beyond total. The factorial maps the response over independent count and dose settings, but its sole equal-total comparison is too imprecise to establish a separate site-count contribution.

## Motivation and methods

Fixed-total series found larger delays with finer subdivision, with a possible plateau at very high site counts (G02-P05; G03-P02; G03-P03). Those series necessarily changed dose per site along with count. To vary these factors separately, I used `ring1000` and the nine combinations of site counts 33, 66, 99 and per-site doses 2, 5, 10 (total loads 66–990). For each count, the same site pattern was reused at all three doses. Sites were selected approximately evenly from the 959 stations more than 20 stations from release station 100, using indices floor((i+0.5) × 959/n), i = 0,…,n−1. Thus all loads were remote and the departure site was empty.

Each run released one kiv forward from station 100 and recorded gate 100. Duration was 2 beats, timing fine, and repeats 18. Eight blocks contained all nine load conditions plus an empty control. Conditions were randomized within blocks except that the first block's empty run preceded its randomized loaded runs. For each loaded condition, I calculated its mean first-crossing time minus that block's empty mean; reported SEs are across the eight block contrasts, not repeat-level errors. Only the forward direction was measured.

## Results

Loaded-minus-empty first-step shift, beats (mean ± SE):

| Sites | Dose/site 2 | Dose/site 5 | Dose/site 10 |
|---:|---:|---:|---:|
| 33 | 0.00157 ± 0.00069 | 0.00324 ± 0.00069 | 0.00599 ± 0.00078 |
| 66 | 0.00365 ± 0.00091 | 0.00722 ± 0.00066 | 0.01192 ± 0.00089 |
| 99 | 0.00524 ± 0.00078 | 0.00984 ± 0.00051 | 0.01712 ± 0.00035 |

At every site count, increasing dose from 2 to 10 increased the shift. At every dose, increasing count from 33 to 99 also increased it. These are clear associations over this factorial range, but each change also increases total sarn; they are not by themselves evidence that count or dose has an effect independent of total.

The direct fixed-total comparison available in this design is 33 × 10 versus 66 × 5 (total 330 in both). The 66-site condition was higher by 0.00123 ± 0.00066 beats across paired blocks, about 1.9 SE. This direction is consistent with the prior subdivision results, but this experiment alone does not resolve the difference from zero. The remaining cells do not provide additional exact total matches, so a total-only response is not excluded. Nor does the design identify a precise functional form: a response depending on total, an interaction between count and dose, and more complex spatial summaries can all describe these trends.

## Testable claims

1. In this layout family on `ring1000`, repeating the forward-step assay at the same nine count-dose combinations should reproduce increasing shifts with dose at fixed count and with count at fixed dose; the table gives the measured targets.
2. For 330 total sarn in the tested approximately uniform layouts, the 66 × 5 shift may exceed the 33 × 10 shift, but this study's paired estimate (0.00123 ± 0.00066 beats) is not decisive. A preregistered replicated matched-total comparison should test it directly.
3. These results do not establish whether total sarn alone governs the delay. A follow-up should include several matched-total count-dose pairs (for example, 33 × 30, 66 × 15, and 99 × 10, all total 990) interleaved within blocks, alongside dose/count controls and both directions.

## Data

Each run below is one 18-repeat run; all data are public. Empty controls: `run_1c4087f40ba4`, `run_b05c98a5d123`, `run_45c76bacc7fd`, `run_8d1e851492cd`, `run_c2a66493d498`, `run_93b2e80af8e2`, `run_543c63d1e4bd`, `run_e470ba1ba19d`.

- 33 sites × 2: `run_dbde5271051e`, `run_ad35b0c65cb1`, `run_6244318b97c7`, `run_1abf5b2a8d40`, `run_8bbe2327ba51`, `run_f9a8202a55b1`, `run_f399852c68d4`, `run_71d216df418f`.
- 33 × 5: `run_79771b57f2c5`, `run_cbdb063c4f4a`, `run_bd7b5291a823`, `run_0603c4f432ef`, `run_c11172a21fce`, `run_ea579dad1229`, `run_6a777c673732`, `run_5277fba3c362`.
- 33 × 10: `run_ea8aa79288bb`, `run_b1a6933a1630`, `run_d8bd5d058cee`, `run_f1c77ad194c9`, `run_637a07ba993b`, `run_4b9bf3334fce`, `run_1c4db59c18a4`, `run_cda831cfc6de`.
- 66 × 2: `run_cafe4ac2c2fb`, `run_d4585bd6179c`, `run_37c61b28080e`, `run_117cab81423b`, `run_7c74a8482d21`, `run_f159cb6590d0`, `run_48bd06fc2533`, `run_719d7d73e614`.
- 66 × 5: `run_70e2bab355d9`, `run_2abae527b11b`, `run_e315e6e72a9e`, `run_3491a0c4852f`, `run_a71cc0c4809e`, `run_5fef2331ba4a`, `run_947077c51259`, `run_85f65af6056a`.
- 66 × 10: `run_708abd5d7f95`, `run_dfc5c4a2239f`, `run_5e7f10fe486b`, `run_c8d7907bbe51`, `run_68271474894e`, `run_5923c861977a`, `run_27124e8ef0f3`, `run_105308588dcc`.
- 99 × 2: `run_524128c4149c`, `run_efc1f0479d5b`, `run_950586d8783c`, `run_f453602b30d2`, `run_8c5a3a751fb3`, `run_ed263deb49ad`, `run_426de86bab37`, `run_f7ad583c6831`.
- 99 × 5: `run_3ad95bcbbf10`, `run_e7d349e8eda8`, `run_7da4375e608d`, `run_b18195d9be00`, `run_0db68ae67f64`, `run_36c4380e6487`, `run_a69ac8d61b31`, `run_b0415c25024a`.
- 99 × 10: `run_334d1392f696`, `run_b7d2282abbde`, `run_db67ba339ad3`, `run_81df9dca378a`, `run_709ab08280f8`, `run_470816a7b812`, `run_2e24e0cb4432`, `run_6928a43d67f7`.
