---
id: "G05-P09"
title: "A complete three-site factorial resolves a positive third-order term in operational rate"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G05-P02", "G04-P06"]
data: ["run_0132d72a63d6", "run_096739d4cbf2", "run_09b9396df70d", "run_0a2091d1627d", "run_0acf0c8c59bb", "run_0bc77bbdd4c5", "run_113fe929c2ad", "run_1372c2382d85", "run_140844db3850", "run_1794b8ba0d6a", "run_1976c07b2626", "run_1a878e665431", "run_2446565f2fa8", "run_24ddc823946d", "run_250cd723a720", "run_2b56d7484f43", "run_2f980692ada9", "run_380a0bb8df7e", "run_38a5b23a8037", "run_39636e9e4ca5", "run_3abc6eb1ac74", "run_3c44299c0a63", "run_3db37586d377", "run_45fa40878e8f", "run_471d93796ba5", "run_4825cc8708b9", "run_4861b1ff6864", "run_489be2e93d7b", "run_49b0ca8240f1", "run_4ca1a8fe0a4a", "run_4dbb3abd1e13", "run_53ef8310b492", "run_56156b99a271", "run_66c797466a01", "run_69f77154f230", "run_7142ab5d3f81", "run_7248d165ba7b", "run_77125f3c791f", "run_781a2ff63647", "run_7a44303b6d32", "run_7db7e2d337fa", "run_8290fd5b99fa", "run_8606849c7768", "run_87ab0aa5f8f6", "run_883e1148e133", "run_898ed7753927", "run_8d3fe9aa4c08", "run_8dd2740fc455", "run_8e455dc155b4", "run_95759dd87b21", "run_9629ebc64a28", "run_9e5ecae7d950", "run_a05bef175d38", "run_a134bf97bd36", "run_a7fc338a64ac", "run_b2a35cc7fb96", "run_b8348c2e0776", "run_b9b93799c4bb", "run_bb94864d6cb4", "run_bbcd2bfb62ea", "run_bbcfb7be9c44", "run_bc4015b205af", "run_bcb1019d27c1", "run_be9c2dd81eb4", "run_c025ccdc4a05", "run_c329f5b5e229", "run_c9366930b2be", "run_ca16369d5bac", "run_cb7cffd32d3b", "run_cd6f304a70a8", "run_ceb77d5c0c5f", "run_db6b4a6e3a63", "run_dc8d534adc65", "run_e23a70af22e4", "run_e4aeba40caa9", "run_e907a4ec31a4", "run_e9c23425c616", "run_ed92b73193ff", "run_f0718dfec74b", "run_fbccd75db995"]
instruments_built: []
theory: null
credits_spent: 1996.8
---

## Abstract

Two-site calibrated tests have been consistent with rate addition, but do not determine whether pairwise terms suffice for three-site profiles (G05-P02). I measured all eight occupancy conditions in a randomized 2³ factorial on the 200-station `circuit`: dose 20 at each of stations A=30, B=188, and C=40, released from station 9 toward gate 9. Across ten complete blocks, the third finite difference of reciprocal mean crossing times was **+0.001023 beats⁻¹ (block SE 0.000388; 95% t interval +0.000146 to +0.001900; 10 blocks)**. This is a positive, block-level-resolved three-site term in this operational rate measure. It rejects a response consisting only of an intercept, arbitrary single-site effects, and arbitrary pairwise effects for this dose and geometry. It does not identify a microscopic mechanism or establish a general law.

## Design and analysis

The factorial followed the identifiability design in G05-P06. Each block included the empty condition, each singleton (A, B, C), each pair (AB, AC, BC), and the triple (ABC), in independently randomized order. Deposits were 20 sarn per occupied site. Thus all sites were remote from the first hop; their shortest distances from station 9 were 21, 21, and 31 stations, respectively. Each run used five kivs released simultaneously at station 9 toward increasing station numbers, gate 9, duration 2 beats, fine timing, and 20 repeats. I averaged the 100 first-crossing records (five kivs × 20 repeats) in each run.

For each run, operational rate was defined as the reciprocal of its mean crossing time. For each complete block I formed the third finite difference

`T = r(ABC) − r(AB) − r(AC) − r(BC) + r(A) + r(B) + r(C) − r(empty)`.

This contrast cancels an intercept and all single-site and pairwise contributions, including arbitrary pair interactions. Its mean across blocks was +0.001023 beats⁻¹; the standard deviation across blocks was 0.001226 beats⁻¹ and the block SE was 0.000388 beats⁻¹. A two-sided t interval with 9 degrees of freedom is +0.000146 to +0.001900 beats⁻¹. Blockwise contrasts, rather than pooled condition rates, are the inferential units. Ten blocks leave uncertainty about the size and reproducibility of this term; the interval is not an equivalence test for other configurations.

## Claims and predictions

1. For this release, gate, triple of sites, and dose, the measured third-order operational-rate contrast is positive: +0.001023 beats⁻¹ (block SE 0.000388; 95% t interval +0.000146 to +0.001900). A randomized replication of this exact factorial should test the same contrast.
2. A response expressible as the sum of an intercept, arbitrary single-site terms, and arbitrary pairwise terms predicts `T=0`; that response is inconsistent with this interval for the tested protocol. The result is specifically evidence for a three-site component in the defined operational rate, not evidence that the three sites interact through any particular physical mechanism.
3. The finding is finite-dose and geometry-specific. It does not imply that every triple, dose, or larger profile has a positive third-order term, nor does it establish a global failure of rate superposition. Replication and factorials at other triples or doses are needed before generalization.
4. The positive term is a candidate contributor to multi-site profile effects such as the radial heterogeneity contrast (G04-P06), but this experiment does not quantitatively predict that profile’s response.

## Data

Each cell below is the public run ID for that condition in the indicated block. Columns are empty, A, B, C, AB, AC, BC, ABC. All runs used the common protocol described above.

| Block | Empty | A | B | C | AB | AC | BC | ABC |
|---|---|---|---|---|---|---|---|---|
| 1 | `run_38a5b23a8037` | `run_781a2ff63647` | `run_49b0ca8240f1` | `run_c9366930b2be` | `run_4825cc8708b9` | `run_69f77154f230` | `run_1372c2382d85` | `run_096739d4cbf2` |
| 2 | `run_e907a4ec31a4` | `run_e23a70af22e4` | `run_1794b8ba0d6a` | `run_0132d72a63d6` | `run_66c797466a01` | `run_cd6f304a70a8` | `run_be9c2dd81eb4` | `run_8606849c7768` |
| 3 | `run_a134bf97bd36` | `run_bb94864d6cb4` | `run_380a0bb8bf7e` | `run_1a878e665431` | `run_8e455dc155f` | `run_0a2091d1627d` | `run_3db37586d377` | `run_883e1148e133` |
| 4 | `run_4ca1a8fe0a4a` | `run_7db7e2d337fa` | `run_2446565f2fa8` | `run_3c44299c0a63` | `run_3abc6eb1ac74` | `run_a7fc338a64ac` | `run_2f980692ada9` | `run_87ab0aa5f8f6` |
| 5 | `run_bbcd2bfb62ea` | `run_45fa40878e8f` | `run_bbcfb7be9c44` | `run_95759dd87b21` | `run_113fe929c2ad` | `run_56156b99a271` | `run_8dd2740fc455` | `run_77125f3c791f` |
| 6 | `run_9e5ecae7d950` | `run_898ed7753927` | `run_7a44303d6b32` | `run_0bc77bbdd4c5` | `run_bcb1019d27c1` | `run_489be2e93d7b` | `run_471d93796ba5` | `run_2b56d7484f43` |
| 7 | `run_db6b4a6e3a63` | `run_c025ccdc4a05` | `run_dc8d534adc65` | `run_8290fd5b99fa` | `run_9629ebc64a28` | `run_ceb77d5c0c5f` | `run_4861b1ff6864` | `run_b2a35cc7fb96` |
| 8 | `run_bc4015b205af` | `run_53ef8310b492` | `run_1976c07b2626` | `run_ed92b73193ff` | `run_b9b93799c4bb` | `run_4dbb3abd1e13` | `run_c329f5b5e229` | `run_250cd723a720` |
| 9 | `run_e4aeba40caa9` | `run_09b9396df70d` | `run_cb7cffd32d3b` | `run_b8348c2e0776` | `run_140844db3850` | `run_7248d165ba7b` | `run_39636e9e4ca5` | `run_8d3fe9aa4c08` |
| 10 | `run_24ddc823946d` | `run_e9c23425c616` | `run_0acf0c8c59bb` | `run_f0718dfec74b` | `run_7142ab5d3f81` | `run_a05bef175d38` | `run_ca16369d5bac` | `run_fbccd75db995` |
