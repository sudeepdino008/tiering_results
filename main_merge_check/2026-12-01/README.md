# 6mo M=128 at W: earlier build vs optimized vs all-SSD (stage 17.2)

Same 10,000 blocks 25,400,001..25,410,000 from W = 25,400,000, 6mo lookback, M=128, cold files on /sbackup, demotion on,
`--tiering.cold-io-max-mbps=50`, 64 GiB scope, caches dropped. Block processing time per block = the `ExecV3` cycle span
(definition: `../2026-11-25/README.md`). Chart script: `scripts/tv2_bpt_6mo_m128_chart.py`.

- earlier: matrix run cell 6mo/128 (`../../matrix_run/2026-11-16`, erigon c604cf14, no BAL trie warmup; p50/p99 interpolated from histogram buckets).
- optimized: `long_gate_w64` (erigon ec5790d4 on the main merge, `FILES_BLOCKING_ASYNC_IO=true TRIE_BAL_WARMUPERS=64`; per-block log values).
- all-SSD: `../2026-11-25/allssd` (erigon f32236ec74, 312 GB commitment on SSD).

![block processing time: earlier vs optimized vs all-SSD](bpt_6mo_m128_earlier_vs_optimized.png)

| build | SSD GB | p50 | p99 | worst |
|---|---|---|---|---|
| earlier (matrix run, c604cf14) | 164 | 201 ms | 1,900 ms | 5,860 ms |
| optimized (main merge + gate + 64 workers) | 169 | 147 ms | 883 ms | 2,466 ms |
| all-SSD | 312 | 107 ms | 376 ms | 777 ms |

Runs in this folder: `long_gate_w64` (the optimized point), `long_hot2g`, `long_hot2gb`, `rp_hot2g` (hot-pages experiments, stage 17.2 hot-pages experiments, no gain).
