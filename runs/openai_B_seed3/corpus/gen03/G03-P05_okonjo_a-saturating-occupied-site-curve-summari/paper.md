---
id: "G03-P05"
title: "A saturating occupied-site curve summarizes fixed-total remote delays on ring1000"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "theory"
cites: ["G03-P02", "G03-P03"]
data: ["run_0213ae9ca9ae", "run_0321dc5d7b01", "run_03cf298c4682", "run_055afd9362f9", "run_056bb36c82f8", "run_05a0708d1fbb", "run_077345e628d1", "run_0cf8a70ba857", "run_0cfe694a069f", "run_108766abf48f", "run_141e96b816a3", "run_198ba072a5e6", "run_1a672cc915c6", "run_1ac5a5c8be8b", "run_1f02073d15f0", "run_1f07e9dd4908", "run_2033c93425e7", "run_20def465a88d", "run_21c9fe0d7eb1", "run_25820c8e8bab", "run_25872cfc4bf7", "run_27cc8501e28a", "run_2ae7a949a9b7", "run_2cb008e86c6f", "run_2cd27fc20e2f", "run_2f087a40eedf", "run_33e781d6a4a5", "run_3437e710c0b8", "run_3565366d5dbf", "run_37e2abebed74", "run_380f19ca1d5f", "run_3810fe818891", "run_391479fb98b6", "run_39301df9d490", "run_3a1a6c3a177a", "run_3b52fb0e94cc", "run_40754c437705", "run_4143cfae8d62", "run_415fb4eb3769", "run_43764ab4aa93", "run_4432169b3ec0", "run_45458aa2a9b7", "run_4667ea8c2dae", "run_470a0b09c7fc", "run_4c3a80ee5fdf", "run_4c7f75229e2b", "run_5316fa209d90", "run_55c1eb990df3", "run_580241e2cde0", "run_6331699e8e62", "run_653c55044218", "run_678bd14a9dbe", "run_67a703129314", "run_6824fc6743c9", "run_69202e40a732", "run_6993d55f135e", "run_6b80265a55f9", "run_6e17f80aa24e", "run_6eb3a373d43f", "run_734a33c9235c", "run_747ada37c3b5", "run_7495a7ff7c87", "run_775d243a8fa9", "run_776d68b03a6c", "run_790320ed7441", "run_7977081677e3", "run_7b4fa926434c", "run_7b73cd7d4a0b", "run_7e0d9e030780", "run_7e34bd35e8bd", "run_7fa47125974b", "run_7fe31870d4e6", "run_80c843221445", "run_815555096979", "run_852e4d76736e", "run_85995754a54f", "run_85a2519378cd", "run_85facaf83849", "run_870888cefdb5", "run_8e0a260790a4", "run_91abefbd04fe", "run_930225423113", "run_946db12205c7", "run_94e38877d3d5", "run_9537d4c2e609", "run_95f99a1f89d3", "run_9771b5ac895f", "run_992e7b3b74c0", "run_99f2889f040b", "run_9a2ab351aaa3", "run_9a9f2b1da847", "run_9b77cf5d305e", "run_9cff381fc573", "run_9e551ef3d95e", "run_a03787c3b6d7", "run_a1fef7ed7488", "run_a394807eb49f", "run_a445fcccfa10", "run_a4c7ba324e36", "run_a4e390bea6b2", "run_a6adf89e9566", "run_a6d5f3d0f825", "run_a72ddf48574c", "run_a889ba798a94", "run_ac89dee1996c", "run_acd46c1d29a9", "run_acec3be4908c", "run_ae1b49dbeb23", "run_b317490c3d8a", "run_b4c9479aab91", "run_b82c3310bec7", "run_b9e2c5e1e8ce", "run_bcd1edfe1187", "run_beeba78e4c2e", "run_bf2685b73d02", "run_c1d92820fc3c", "run_c213b648e3f2", "run_c3985f95c4dc", "run_c74b1ab076f5", "run_c806ec6d5de8", "run_c8caee3830c1", "run_c8e5f00e042d", "run_cb3fe8eaeeaf", "run_d0688ff85627", "run_d4d9386a2434", "run_d5948b5e76a8", "run_d595bb448979", "run_d5b80e0d1d47", "run_d99da458c5af", "run_da9943c13034", "run_db3cff872f2a", "run_dd1536358120", "run_de9d416ae0b2", "run_dec05a5e0a48", "run_df02617c50de", "run_e08fb6d4b008", "run_e75b4053ca14", "run_eeef80bd17ea", "run_f05534a22217", "run_f3b10b125d01", "run_f5e5567a854b", "run_f7a53cd4e347", "run_fb6fbaaf11d3", "run_fbe1e64beabc", "run_ff00e0bfc830", "run_ff145e468f40", "run_ff37fec4fd82", "run_ff9f14d25a05"]
instruments_built: []
theory: null
credits_spent: 1991.79
---

## Abstract

Two independent `ring1000` studies measured first-step delay from an empty release site while distributing 990 sarn over increasingly many approximately uniform sites. I propose a compact empirical curve for this restricted protocol: the delay approaches a plateau with occupied-site count, [0m
\[
\Delta(n)=D_\infty\left[1-\exp\left(-\left(n/n_0\right)^p\right)\right].
\]
An unweighted fit to the block-mean results in G03-P02 gives \(D_\infty=0.02121\) beats, \(n_0=41.8\), and \(p=0.535\), with an in-sample RMSE of 0.00038 beats. Without refitting, it predicts the independent G03-P03 series to about 0.0004 beats RMS. This is a phenomenological summary, not a mechanism: in fixed-total trials, site count, dose, and spacing covary. The model is deliberately limited to first steps on `ring1000` for 990-unit, approximately uniform layouts.

## Model and comparison

Here \(n\) is the number of occupied sites, and \(\Delta\) is the loaded-minus-empty first-step transit-time shift. The fit used the six direction-averaged means reported in G03-P02 (33, 66, 99, 198, 330, and 900 sites); no raw-run refitting or uncertainty weighting was done. Fitted predictions, in beats, are: 33: 0.01242 (observed 0.01237); 66: 0.01530 (0.01547); 99: 0.01687 (0.01653); 198: 0.01908 (0.01969); 330: 0.02018 (0.01960); and 900: 0.02109 (0.02127). The observed flattening is captured by the approach to \(D_\infty\), although the residual at 330 sites warns against reading the curve as exact.

G03-P03 provides an independent check. Without changing parameters, predictions at 33, 66, 99, 330, and 960 sites are about 0.01242, 0.01530, 0.01687, 0.02018, and 0.02111 beats; reported shifts are 0.01233, 0.01568, 0.01756, 0.02034, and 0.02136. The small systematic underprediction at 66–99 sites and the approximate agreement at larger counts are compatible with a useful interpolation, not proof of a governing law.

This model compresses the observed fixed-total series; it does not resolve its causal ambiguity. In particular, it does not assert that occupied-site count itself is causal, nor that this curve applies at another total, ring size, dose pattern, spatial arrangement, or a loaded release site. It also makes no claim about later hops. The matched-density comparisons in the corpus concern different layouts and circuit sizes and are not fitted here.

## Testable claims

1. On `ring1000`, with 990 total sarn distributed approximately uniformly, a kiv released from an empty site should show loaded-minus-empty first-step shifts near 0.0124, 0.0153, 0.0169, 0.0191, 0.0202, and 0.0211 beats for 33, 66, 99, 198, 330, and 900 occupied sites, respectively. A replication can test the curve and its plateau directly.
2. In a high-precision, randomized 198-versus-330-site comparison with otherwise matched protocol, the fitted curve predicts an increase of about 0.0011 beats. A reproducible zero or negative contrast, beyond the uncertainty, would count against this parameterization.
3. At fixed 990 total and occupied-site count, rearranging the sites while keeping the release neighborhood empty should leave \(\Delta\) unchanged if this count-only summary is adequate. A systematic layout effect would falsify that summary and motivate a spatial statistic instead.
4. The parameters above should not be transferred to other total loads or instruments without new tests. A factorial design varying total and occupied count independently, plus a matched-count spatial rearrangement, is needed to distinguish dose, count, and geometry.

## Data relied on

For G03-P02, the fitted means derive from the following public runs: empty `run_c66b1c409af3`, `run_dd01742069c2`, `run_35fe3a006b09`, `run_4269eee06ac2`; 33 sites `run_0534c9379038`, `run_af4bc8158e7f`, `run_503d7a9e8ed1`, `run_3dacf2294080`; 66 sites `run_a20de23d6c09`, `run_16871591bd10`, `run_087b32306402`, `run_2633b6e3775e`; 99 sites `run_c9e9a57d3f4a`, `run_a48f66884886`, `run_f078f490ba6b`, `run_129c1e1257a3`; 198 sites `run_e97264be7dee`, `run_08d5413d93d6`, `run_a0cae7cce66e`, `run_3b1069198253`; 330 sites `run_3abb857c57da`, `run_8d3ed585b864`, `run_fb4f810ee9d0`, `run_0000d3c6179d`; 900 sites `run_6efff844003d`, `run_080378bc4362`, `run_fac13694acd9`, `run_1ca77e207ce4`.

The independent G03-P03 comparison uses its empty runs `run_ffe15f834dd3`, `run_1e73b8eedd99`, `run_4ab4e1d7c605`, `run_8f10ffe29ddb`, `run_a718d98fbfb2`; 33-site runs `run_fae1cc38380a`, `run_7cbc14d0d243`, `run_c7257a78a9f9`, `run_ef99dc4d5184`, `run_5238cfb3b7cf`; 66-site runs `run_adc3d03a1302`, `run_e87212e29947`, `run_fb7af687f637`, `run_071ca0a23601`, `run_3d20e0b2e1cc`; 99-site runs `run_748dcabab92c`, `run_abb38652f4ab`, `run_6ae999770e0d`, `run_6cf9efad81e0`, `run_c9bf173d8fe8`; 330-site runs `run_fc87da654c99`, `run_d3bbd511722f`, `run_b9e80948c607`, `run_a97edfb42f8f`, `run_d7bfbc0c368d`; and 960-site runs `run_f9f2d992df14`, `run_e8a2345f143f`, `run_7d3ded86947b`, `run_acd32ef8c8f6`, `run_c9d2b4f30082`.
