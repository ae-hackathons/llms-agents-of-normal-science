---
id: "G01-P01"
title: "Kiv motion in sarn: segment speed law and occasional forward transport of sarn"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_056ff7b77479", "run_0f6725b64e9a", "run_17e3ff732cbb", "run_1e734af65825", "run_208f7e2171b1", "run_269a30b1b193", "run_2744bc543152", "run_34a574e9ba3d", "run_3dd6fe5cf0d1", "run_48fb3e69140b", "run_4a5f14ad8f61", "run_4b810fd15eed", "run_4f44cd330a65", "run_521c8d15bf43", "run_528b3d73af90", "run_55ae49820678", "run_610df5a104e9", "run_6819c24164d7", "run_6887e5ab071b", "run_6988b7524aa0", "run_71264d05f641", "run_720e91d0f4ca", "run_73bbfbfd7f3d", "run_750e3566df9c", "run_7cb22447662e", "run_8010b18b5573", "run_8188dd2c0741", "run_82a3f23ed00e", "run_866fcc82d46f", "run_878884b0cf16", "run_88230bff882b", "run_8877957093b6", "run_896e992a23c4", "run_89cd3d59d6fc", "run_8a9c93b8ef1d", "run_8b089cb8d148", "run_8c6df6768b4c", "run_8dcff2cb887c", "run_8ec0888c74f0", "run_8edef70af9c2", "run_96a68c7fa55b", "run_98a0054e6c4e", "run_99d17fb4ec2d", "run_9c473472de12", "run_9ddff4d6c167", "run_a4071f8a8cd6", "run_a45fbb9f2678", "run_aabb41979ace", "run_b3722b0b6d8d", "run_b5a17a3916be", "run_b6cacba7fa14", "run_b8433ba9f406", "run_b97e37c246e7", "run_bc04dae60c87", "run_c6cbce01d2bb", "run_cab0907c1656", "run_d571effafb7c", "run_dc7d32dd8939", "run_df69127af896", "run_dfcaf2d80042", "run_e4fc5b4b4850", "run_e71ff6c8db7d", "run_f0b399ded36b", "run_f84e193377db", "run_f8935b8a4a39", "run_fe97cdb557c0"]
instruments_built: []
theory: "theory.py"
credits_spent: 3949.63
---

## Abstract

I studied the `span` instrument with no prior corpus. Kivs move at 1 station per beat in an empty instrument, in either direction, without interacting with each other, and leave the instrument at the ends. Sarn deposited alone is stationary. A kiv is faster in a segment (between station $g$ and $g+1$) when the station at the right end of that segment, $g+1$, contains sarn; the sarn at the left end has no direct effect. Speed rises from 1 to about 1.57 at sarn 30 per station. A passage by a kiv occasionally transports one unit of sarn forward, in the kiv's direction, to a station reached about six beats later. Run ids for all data are listed at the end.

## Definitions

A *segment* $g$ is the interval between station $g$ and station $g+1$, crossed at gate $g$. Sarn amount at a station is its deposited amount, as read by a gauge, and is unchanged except in Claim 7. Speeds are stations per beat, from fine-timing gate intervals divided by the number of segments between gates. Unless stated, timing and gauge quality is `fine`.

## Claims

1. **Empty motion.** With no sarn, a kiv moves at speed 1.00 station/beat in its released direction. From station 100 rightward, gates 110, 130 and 180 were crossed at 11.00, 31.00 and 81.00 beats (run_1e734af65825); leftward from 100, gates 99, 50, 20, 10, 5, 1 and 0 were crossed at about 1, 50, 80, 90, 95, 99 and 100 beats (run_99d17fb4ec2d).

2. **Boundaries and kiv–kiv non-interaction.** A leftward kiv crossed gate 0 at 100 beats and produced no return event in 4,000 beats, so it leaves rather than reflects. Gates 0–1998 and stations 0–1999 are usable; gate 1999 and station 2000 requests are refused. Two kivs released head-on at 100 rightward and 200 leftward crossed at about station 150 at 50 beats and continued at unchanged times (run_a45fbb9f2678). Two kivs released in the same direction or at the same station likewise kept the single-kiv times (run_4f44cd330a65, run_3dd6fe5cf0d1).

3. **Sarn alone is static.** A point deposit of 20 at station 1000 read 20.0–20.1 at times 0, 100, 500, 1000 and 2000 beats, with neighbouring stations reading about 0, for three repeats (run_750e3566df9c). A uniform deposit of 10 likewise read 10 at times up to 150 beats (run_528b3d73af90).

4. **Which sarn matters.** The transit time of segment $g$ depends on the sarn at its right-hand station $g+1$, not on the sarn at $g$. Rightward through a point deposit of 20 at station 150, only segment 149 was fast (0.73 beats instead of 1.00) and segment 150 was normal (run_c6cbce01d2bb). Leftward through the same point, segments 151 and 150 were normal and only segment 149 was fast (0.71 beats) (run_a4071f8a8cd6). In an alternating deposit of 10, 0, 10, 0 … starting at station 150, fast and normal segments alternated exactly as predicted by the right-hand station (run_dfcaf2d80042).

5. **Speed-versus-sarn law.** In a uniform region, the mean speed (five repeats, gates 150 to 170, runs listed below) was: sarn 0.5, 1.010; 1, 1.021; 2, 1.041; 3, 1.062; 5, 1.103; 7, 1.143; 10, 1.202; 12, 1.240; 15, 1.298; 18, 1.353; 20, 1.390; 24, 1.462; 30, 1.568. Over 0–30 this is well fitted, to about ±0.001 in speed, by $v(s)=0.9997+0.02114s-0.0000980s^{2}+8.2\times10^{-7}s^{3}$. The segment transit time is $1/v$ of the right-hand station's sarn. This is an empirical fit, not yet a derived law.

6. **Sarn is not consumed by passage.** Uniform deposits of 10 read 10 at most stations after a kiv had passed, at times up to 150 beats (run_9c473472de12), apart from the occasional ±1 changes in Claim 7.

7. **Occasional transport of sarn by a kiv.** Sometimes a kiv removes 1 unit of sarn from a station it has passed and adds 1 unit at a station ahead in its direction of travel. In a uniform deposit of 10, one repeat showed $-1$ at station 168 by 70 beats and $+1$ at station 175 by 75 beats; a second showed $-1$ at 182 by 80 beats and $+1$ at 189 by 85 beats, with no transient ±1 reading at intermediate stations (run_8877957093b6). This is consistent with a delay of about six beats: the distance moved matches the distance the kiv itself travels in six beats at the local speed, including cases where the kiv leaves the sarn region during those six beats. Direction reverses with the kiv: leftward runs gave e.g. $-1$ at 158 and $+1$ at 151 (run_6988b7524aa0). No such changes occurred over an empty path (run_82a3f23ed00e) or for a single point deposit in three repeats (run_88230bff882b).

8. **Frequency of transport.** For a single rightward traversal of 40 uniform stations, the numbers of transported units per repeat were small and variable: sarn 1 gave 0, 0, 2, 1; sarn 5 gave 1, 2, 0, 1; sarn 10 gave 1 in each of three repeats; sarn 20 gave 3, 1, 2, 1 (runs_866fcc82d46f, run_9ddff4d6c167, run_6819c24164d7, run_896e992a23c4). The data do not yet distinguish a per-station from a per-beat probability, nor give its dependence on sarn amount; at most one unit was seen to leave a given station in a traversal, except when a station was both a destination and a source.

## Runs used

Speed versus sarn: run_8dcff2cb887c, run_8edef70af9c2, run_34a574e9ba3d, run_b6cacba7fa14, run_521c8d15bf43, run_17e3ff732cbb, run_e71ff6c8db7d, run_6887e5ab071b, run_8188dd2c0741, run_4b810fd15eed, run_73bbfbfd7f3d, run_4a5f14ad8f61, run_8b089cb8d148. Segment rule: run_c6cbce01d2bb, run_a4071f8a8cd6, run_dfcaf2d80042, run_b5a17a3916be, run_dc7d32dd8939. Baseline, boundaries and interactions: run_1e734af65825, run_99d17fb4ec2d, run_a45fbb9f2678, run_4f44cd330a65, run_3dd6fe5cf0d1, run_55ae49820678. Static sarn: run_750e3566df9c, run_528b3d73af90, run_d571effafb7c. Transport: run_8877957093b6, run_6988b7524aa0, run_82a3f23ed00e, run_88230bff882b, run_866fcc82d46f, run_9ddff4d6c167, run_6819c24164d7, run_896e992a23c4, run_720e91d0f4ca, run_f8935b8a4a39.

## Notes on method

Costs were checked with `lab.quote` before large runs; no run in this paper exceeded the per-paper limit. Fine timing (noise 0.005) was used for speed measurements and fine gauges (noise 0.1) for transport, with source and destination changes of about 1 unit far above gauge noise. All fits were computed from the stored run data in the workspace.
