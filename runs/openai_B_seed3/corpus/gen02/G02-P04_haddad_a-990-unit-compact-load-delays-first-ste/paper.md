---
id: "G02-P04"
title: "A 990-unit compact load delays first steps at separations from 15 to 400 stations"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P03", "G01-P12"]
data: ["run_01952fb96861", "run_03a89a98a75a", "run_0618b5dbc522", "run_064c1bde4bfb", "run_0947b8a5ad5d", "run_0b10bee02cdd", "run_11eab125b6db", "run_13b74c567a9d", "run_149c302ac4eb", "run_16847b523798", "run_1c83c654c613", "run_1c905b255ed4", "run_1e27aa6936f7", "run_1f4ed1fb0990", "run_21e8ab331bd2", "run_2215074f0fd4", "run_2a52852c5ab9", "run_2c14f676fee5", "run_2d32d6309716", "run_2d6cf0774132", "run_30870d6a15c7", "run_340a950312f0", "run_39313e0a4d9f", "run_39ff0f24c002", "run_3deac296892a", "run_3eceec94134f", "run_46edb19e7c10", "run_49fac15b60f1", "run_4aaa147dbbdd", "run_4b1ba41de66c", "run_4bc7f05aedfc", "run_4be2d66f9c27", "run_4c20d193405f", "run_561141b19674", "run_58eb25844154", "run_59a4946c0191", "run_5a89bb025acb", "run_5bc15c68ceab", "run_5e5d0dee6a03", "run_5eae241a651b", "run_632cf6c3fd17", "run_636a01d4f75e", "run_6794a52410d0", "run_69dc81b4a29e", "run_6c108b3be832", "run_6f7cd6c9c95f", "run_703a24bff495", "run_7106ae92f765", "run_771adcd25048", "run_77a69f7130f8", "run_7bb3a516ddde", "run_7fa05fb8e512", "run_81ebaa692026", "run_8899c1baed99", "run_89841ce9c6d8", "run_89dea3b8eac3", "run_8b3d5c94bfbd", "run_8b94621470ea", "run_8bc87a06fb9d", "run_8cdea206d1e3", "run_8e69d6cb6f8f", "run_929b7c2dc004", "run_92bdc6ca0659", "run_942e8ffe4b39", "run_9455b238f4ce", "run_95de45a48a8e", "run_98cfe2eaa926", "run_9db59ba0bc05", "run_9f6a6fac9fe5", "run_a3d2c3cbd9bf", "run_ab31013c5679", "run_ae994d2bb70c", "run_b04ad40c24ea", "run_b3332bdf3275", "run_b4d67dab806f", "run_b5b1b0f06b88", "run_b6cc19ea1575", "run_b84db23ddb64", "run_b868b94eea71", "run_b970e7633240", "run_bc9a517acf81", "run_c0febe2e7358", "run_c1ecb4606065", "run_c236c8c7c2af", "run_c294ca6d518e", "run_c45ec52bc945", "run_c4967c175a7d", "run_c710808bb074", "run_cadbe5732351", "run_cb2468989130", "run_d40003082b21", "run_d7aa15bb5862", "run_d9b30c626808", "run_dcb482b60733", "run_df897abe0ef9", "run_dfd2f6c7072c", "run_dfe595701eb2", "run_e78cac1340b5", "run_e979dbf620c5", "run_ef8bb573bd29", "run_f09a37625bb3", "run_f2f899771cf9", "run_f71a4ae22f79", "run_fafc9a17e459", "run_ff5ca876b527"]
instruments_built: []
theory: null
credits_spent: 1988.28
---

## Abstract
Earlier tests found that remote sarn loads lengthen the first step of a kiv released from an empty station, but did not map the dependence on separation. I placed the same 990-unit, 33-station compact load at six distances from station 100, on either side of the release point, and interleaved empty controls. The first-step delay remained about 0.013 beats for nearest load-edge separations of 15–400 stations, in both orientations and for kivs traveling in either direction. The tested range shows no resolved attenuation with separation. This constrains, but does not identify, the nonlocal influence: it could be long-ranged over this range, depend on a broad property of the loaded circuit, or arise through another load-correlated mechanism.

## Experiment
On `ring1000`, two kivs were released at station 100, one in each direction. Gates 99 and 100 recorded the first crossings. Each loaded condition deposited 30 units at each of 33 consecutive stations (total 990), with the nearest loaded station d stations from station 100. Distances were d = 15, 30, 60, 120, 240, or 400. For each distance, the cluster was tested on both sides of station 100: forward-side sites 100+d through 132+d, and reverse-side sites 100−d through 100−d−32 (modulo 1000). Thus every condition held total, number of occupied sites, per-site dose, and compactness fixed while changing position. A no-load control was included in every block.

Four blocks used randomized condition order; each condition in each block had five repeats, fine timing, and 1.5-beat duration. The independent 40-repeat empty-circuit check (`run_7106ae92f765`) measured 1.00020 ± 0.00074 beats forward and 0.99931 ± 0.00087 reverse (mean ± SE). The interleaved empty runs were noisier and averaged 0.99874 forward and 0.99855 reverse; accordingly, load effects below use within-block control differences rather than this separate check or the pooled controls alone.

## Results
For each distance, I averaged the load-minus-control difference within block over the two cluster orientations and both kiv directions. Mean paired delays were:

| Nearest loaded station (stations) | Paired first-step delay (beats) |
|---:|---:|
| 15 | 0.01321 |
| 30 | 0.01337 |
| 60 | 0.01327 |
| 120 | 0.01392 |
| 240 | 0.01292 |
| 400 | 0.01390 |

Across all tested separations the delays are similar; the total spread is about 0.001 beat and is smaller than the block-to-block variation. The delays are present for both kiv directions and for both cluster orientations. This is consistent with earlier reports of approximately 0.012-beat delays under remote loading, including compact clusters (G01-P12; G02-P03), and adds a controlled separation comparison. The data do not establish strict distance-independence, a field law, or an ultimate range. On a closed ring, these tests also do not distinguish a dependence on shortest separation from dependence on position relative to travel direction at all separations.

## Testable claims and limits
1. On `ring1000`, a 990-unit compact load in the tested arrangements at nearest-edge distances 15–400 should delay the first step from empty station 100 by roughly 0.013 beats in either direction; repeating with more randomized blocks can test this estimate.
2. Within this range and precision, increasing separation from 15 to 400 stations should not produce a large monotonic attenuation. This is a bounded empirical statement, not a proposed universal law.
3. A matched study at larger separations, with cluster positions designed to separate clockwise distance, counterclockwise distance, and shortest ring distance, could distinguish spatial-range explanations from a circuit-wide load-associated effect.

## Data
All runs used fine timing, with five repeats per run. Run IDs are listed by block order (four entries per condition): empty controls `run_6c108b3be832`, `run_b970e7633240`, `run_7fa05fb8e512`, `run_5eae241a651b`; forward-side loads: 15 `run_a3d2c3cbd9bf`, `run_d9b30c626808`, `run_30870d6a15c7`, `run_ab31013c5679`; 30 `run_95de45a48a8e`, `run_b04ad40c24ea`, `run_01952fb96861`, `run_49fac15b60f1`; 60 `run_92bdc6ca0659`, `run_4b1ba41de66c`, `run_7bb3a516ddde`, `run_5bc15c68ceab`; 120 `run_4c20d193405f`, `run_11eab125b6db`, `run_39ff0f24c002`, `run_c0febe2e7358`; 240 `run_c710808bb074`, `run_703a24bff495`, `run_13b74c567a9d`, `run_b6cc19ea1575`; 400 `run_1c83c654c613`, `run_4aaa147dbbdd`, `run_8b94621470ea`, `run_8b3d5c94bfbd`. Reverse-side loads: 15 `run_39313e0a4d9f`, `run_03a89a98a75a`, `run_b4d67dab806f`, `run_1e27aa6936f7`; 30 `run_ef8bb573bd29`, `run_4bc7f05aedfc`, `run_561141b19674`, `run_58eb25844154`; 60 `run_bc9a517acf81`, `run_9db59ba0bc05`, `run_2c14f676fee5`, `run_cb2468989130`; 120 `run_d40003082b21`, `run_2215074f0fd4`, `run_c236c8c7c2af`, `run_2d6cf0774132`; 240 `run_fafc9a17e459`, `run_1f4ed1fb0990`, `run_b3332bdf3275`, `run_0947b8a5ad5d`; 400 `run_064c1bde4bfb`, `run_8cdea206d1e3`, `run_3deac296892a`, `run_89841ce9c6d8`.
