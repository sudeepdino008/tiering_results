# Matrix run: lookback × SSD merge limit (stage 17)

Updated 2026-12-26T06:36:00Z. 21/21 cells done.

Each cell: 10,000 chaintip blocks 25,400,001..25,410,000 from W = 25,400,000, demotion on, offline BALs, state cache on,
`--tiering.cold-io-max-mbps=50`, erigon 3e2c0e3c5d (gate FILES_BLOCKING_ASYNC_IO=true, TRIE_BAL_WARMUPERS=64, BAL_BATCH_PREFETCH=false, KV_READ_METRICS=false), 64 GiB memory scope (page cache included), page caches dropped before the start.
L = lookback (cold boundary = W − L), M = SSD merge limit for commitment files (`--tiering.commitment-hot-merge-steps`).
Cold files are pre-merged and on HDD; hot files on SSD are merged up to M steps. All-SSD baseline (256-step merges):
275.6 Mgas/s per block, block processing time p50 / p99 / worst 104.6 / 352.9 / 1486.8 ms, SSD commitment 307 GB (`baseline_allssd_3e2c0e3c5d_w25400000_2026-12-24`).
All-SSD commitment at W2 (default `seg retire` of `tv2_1s_base_w2`, size only, no run): 380 GB.
Mgas/s per block = mean of the per-block value; p50/p5/p1 come from the `exec_block_mgas_per_sec` histogram
(bucket edges 5, 10, 20, 30, 40, 50, 60, 80, 100, 125, 150, 200, 300; linear inside a bucket). SSD/HDD GB = commitment `.kv` bytes per tier at the run end.

### W2 (second start block, for 9mo)

W2 = 26,130,000. Cells marked `@W2` (diamonds in the frontier) run blocks 26,130,001..26,140,000 from base `tv2_1s_base_w2`.
Commitment data below block 24,091,854 is one 180 GB file (0-8192), and tiering moves only whole files. At W the 9mo boundary
is 25,400,000 − 1,944,000 = 23,456,000, inside that file, so nothing could go to HDD. At W2 it is 24,186,000, above it.
`6mo@W2/32` is the anchor: compared with `6mo/32` at W, it shows how much the block range alone changes the numbers.
12mo would need W2 ≥ ~26.69M, beyond the data on this box (ends at 26,147,580).


## Charts

![frontier: Mgas/s](frontier_mgas.png)

![frontier: commitment p50](frontier_p50.png)

![frontier: commitment p99](frontier_p99.png)

![frontier: commitment worst](frontier_worst.png)

![frontier: block processing time p50 at W](frontier_bpt_p50.png)

![frontier: block processing time p99 at W](frontier_bpt_p99.png)

![frontier: block processing time worst at W](frontier_bpt_worst.png)

![frontier: block processing time p50 at W2](frontier_bpt_p50_w2.png)

![frontier: block processing time p99 at W2](frontier_bpt_p99_w2.png)

![frontier: block processing time worst at W2](frontier_bpt_worst_w2.png)


![trends](trends.png)

![progress](progress.png)

## Cells (in run order, `order.txt`)

| # | L | M | Mgas/s per block mean / p50 / p5 / p1 | wall Mgas/s | block processing time p50 / p99 / worst ms | commit p50 / p95 / p99 ms | SSD GB | HDD GB | hot files | SSD / HDD probes per block | demotions (GB) | cold merges | duration h | rc / root err / OOM / peak GiB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [6mo/32](cells/6mo_m32/) | 32 | 186.0 / 177.7 / 62.2 / 40.5 | 93.4 | 150 / 896 / 2,697 | 19.0 / 45.3 / 60.6 | 269.6 | 185.6 | 35 | 8,177 / 338 | 0 (0) | 0 | 0.90 | 0 / 0 / 0 / 64.0 |
| 2 | [3mo/64](cells/3mo_m64/) | 64 | 118.0 / 113.5 / 28.8 / 15.3 | 62.6 | 232 / 2,160 / 6,770 | 18.8 / 44.1 / 49.7 | 100.1 | 247.6 | 9 | 4,912 / 637 | 0 (0) | 0 | 1.35 | 0 / 0 / 0 / 64.0 |
| 3 | [6mo/1](cells/6mo_m1/) | 1 | 174.9 / 167.4 / 57.4 / 33.9 | 89.2 | 159 / 1,060 / 3,551 | 19.2 / 46.9 / 76.8 | 729.4 | 189.3 | 1,043 | 176,707 / 345 | 5 (6.0) | 3 | 0.95 | 0 / 0 / 0 / 64.0 |
| 4 | [6mo/128](cells/6mo_m128/) | 128 | 187.4 / 178.8 / 63.3 / 40.7 | 94.7 | 149 / 895 / 2,720 | 18.9 / 45.0 / 58.2 | 168.8 | 185.6 | 15 | 4,496 / 337 | 0 (0) | 0 | 0.89 | 0 / 0 / 0 / 64.0 |
| 5 | [3mo/128](cells/3mo_m128/) | 128 | 117.5 / 112.9 / 28.6 / 15.3 | 62.5 | 234 / 2,162 / 6,968 | 18.9 / 44.3 / 49.7 | 79.6 | 247.6 | 5 | 4,071 / 636 | 0 (0) | 0 | 1.35 | 0 / 0 / 0 / 64.0 |
| 6 | [3mo/32](cells/3mo_m32/) | 32 | 117.3 / 112.4 / 28.6 / 15.0 | 62.1 | 233 / 2,200 / 6,845 | 18.9 / 44.4 / 49.9 | 124.9 | 247.6 | 17 | 6,596 / 637 | 0 (0) | 0 | 1.36 | 0 / 0 / 0 / 64.0 |
| 7 | [6mo/64](cells/6mo_m64/) | 64 | 186.2 / 178.5 / 62.6 / 40.2 | 94.3 | 151 / 904 / 2,862 | 18.9 / 45.0 / 57.6 | 214.6 | 185.6 | 23 | 5,721 / 338 | 0 (0) | 0 | 0.90 | 0 / 0 / 0 / 64.0 |
| 8 | [6mo/4](cells/6mo_m4/) | 4 | 184.3 / 176.2 / 61.4 / 38.4 | 93.5 | 153 / 934 / 2,732 | 19.0 / 45.3 / 60.7 | 510.9 | 188.4 | 261 | 44,867 / 233 | 1 (3.6) | 1 | 0.90 | 0 / 0 / 0 / 64.0 |
| 9 | [4mo/64](cells/4mo_m64/) | 64 | 134.7 / 128.7 / 36.2 / 21.8 | 71.5 | 206 / 1,712 / 5,109 | 18.9 / 44.5 / 50.0 | 137.0 | 236.8 | 12 | 5,314 / 555 | 0 (0) | 0 | 1.18 | 0 / 0 / 0 / 64.0 |
| 10 | [4mo/4](cells/4mo_m4/) | 4 | 132.5 / 126.1 / 35.1 / 21.1 | 70.1 | 208 / 1,838 / 7,559 | 18.9 / 44.9 / 54.8 | 326.6 | 239.3 | 176 | 37,455 / 585 | 1 (1.9) | 2 | 1.20 | 0 / 0 / 0 / 64.0 |
| 11 | [4mo/32](cells/4mo_m32/) | 32 | 134.0 / 128.2 / 36.1 / 21.7 | 71.1 | 207 / 1,746 / 5,254 | 18.9 / 44.5 / 49.9 | 169.6 | 236.8 | 22 | 7,247 / 556 | 0 (0) | 0 | 1.19 | 0 / 0 / 0 / 64.0 |
| 12 | [3mo/1](cells/3mo_m1/) | 1 | 110.9 / 107.1 / 25.9 / 13.4 | 58.3 | 247 / 2,470 / 8,142 | 19.0 / 45.0 / 57.4 | 343.7 | 249.7 | 526 | 124,757 / 930 | 7 (4.8) | 4 | 1.45 | 0 / 0 / 0 / 64.0 |
| 13 | [4mo/1](cells/4mo_m1/) | 1 | 127.7 / 122.8 / 33.9 / 19.8 | 68.0 | 216 / 1,930 / 7,541 | 19.0 / 45.8 / 65.4 | 468.1 | 239.3 | 696 | 146,838 / 745 | 6 (4.2) | 4 | 1.24 | 0 / 0 / 0 / 64.0 |
| 14 | [3mo/4](cells/3mo_m4/) | 4 | 113.1 / 108.5 / 26.4 / 13.9 | 59.4 | 242 / 2,407 / 7,832 | 18.8 / 44.2 / 49.8 | 238.9 | 248.2 | 132 | 32,020 / 669 | 1 (1.7) | 2 | 1.42 | 0 / 0 / 0 / 64.0 |
| 15 | [4mo/128](cells/4mo_m128/) | 128 | 132.3 / 126.9 / 35.3 / 21.3 | 70.3 | 209 / 1,780 / 5,194 | 18.9 / 44.5 / 51.8 | 109.9 | 236.8 | 7 | 4,353 / 556 | 0 (0) | 0 | 1.20 | 0 / 0 / 0 / 64.0 |
| 21 | [6mo@W2/32](cells/6mo_m32_w2/) | 32 | 148.8 / 144.0 / 61.3 / 41.0 | 89.3 | 198 / 788 / 1,445 | 18.5 / 42.7 / 49.2 | 258.5 | 261.6 | 36 | 5,504 / 481 | 0 (0) | 0 | 0.94 | 0 / 0 / 0 / 64.0 |
| 22 | [9mo@W2/32](cells/9mo_m32_w2/) | 32 | 193.9 / 188.7 / 86.0 / 56.5 | 106.6 | 151 / 543 / 1,498 | 18.5 / 42.7 / 49.1 | 396.7 | 196.3 | 52 | 6,258 / 159 | 0 (0) | 0 | 0.79 | 0 / 0 / 0 / 64.0 |
| 23 | [9mo@W2/64](cells/9mo_m64_w2/) | 64 | 193.7 / 187.5 / 86.2 / 55.4 | 106.8 | 152 / 537 / 1,672 | 18.4 / 42.4 / 49.1 | 315.4 | 196.3 | 28 | 4,089 / 159 | 0 (0) | 0 | 0.79 | 0 / 0 / 0 / 64.0 |
| 24 | [9mo@W2/128](cells/9mo_m128_w2/) | 128 | 193.8 / 188.1 / 85.5 / 55.6 | 106.8 | 152 / 541 / 1,750 | 18.5 / 42.7 / 49.3 | 253.8 | 196.3 | 17 | 3,150 / 159 | 0 (0) | 0 | 0.79 | 0 / 0 / 0 / 64.0 |
| 25 | [9mo@W2/1](cells/9mo_m1_w2/) | 1 | 178.9 / 173.0 / 78.1 / 49.2 | 100.2 | 165 / 573 / 1,546 | 18.6 / 43.7 / 49.8 | 1,072.8 | 201.1 | 1,543 | 150,032 / 247 | 6 (5.2) | 4 | 0.84 | 0 / 0 / 0 / 64.0 |
| 26 | [9mo@W2/4](cells/9mo_m4_w2/) | 4 | 188.3 / 182.7 / 81.7 / 52.5 | 103.8 | 156 / 566 / 1,847 | 18.5 / 43.1 / 49.3 | 753.7 | 199.6 | 387 | 37,468 / 171 | 1 (2.5) | 2 | 0.81 | 0 / 0 / 0 / 64.0 |

Data: [`runs.csv`](runs.csv). Each cell folder has `layout_before.md`, `stats.json`, `metrics.md` + `images/`, and logs.

## Geometry (plan estimates; the real boundary is in each cell's `layout_before.md`)

| L | boundary block / step | cold set on HDD (besides 0-8192) | HDD GB | hot steps on SSD | 1-step hot GB |
|---|---|---|---|---|---|
| 6mo | 24,104,000 / 8199 | 8192-8196, 8196-8198 | ~186 | 1,043 | ~730 |
| 4mo | 24,536,000 / ~8543 | 8192-8448, 8448-8512, 8512-8528, +8+4+2+1 | ~225 | ~700 | ~490 |
| 3mo | 24,752,000 / 8714 | 8192-8448, 8448-8704, 8704-8712, 8712-8714 | ~248 | 528 | ~370 |
| 1mo | 25,184,000 / ~9066 | 8192-8448, 8448-8704, 8704-8960, 8960-9024, 9024-9056, +8+2 | ~290 | ~176 | ~125 |

## Setup diagram

![W and W2 setup: start blocks, lookback boundaries, commitment files, cold and hot tiers](setup_diagram.svg)
