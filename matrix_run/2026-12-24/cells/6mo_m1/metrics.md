# 6mo_m1

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_6mo_m1` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_6mo_m1_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,410,000 |
| time | 2026-12-24T19:30:42Z → 2026-12-24T20:27:25Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=1 --tiering.lookback-blocks=1296000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_6mo_m1/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 10,000 |
| wall time | 0.95 h |
| blocks per second (mean) | 2.94 |
| Mgas/s per block mean / p50 / p5 / p1 | 174.94 / 167.41 / 57.44 / 33.92 |
| Mgas/s wall clock (all-in) | 89.21 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 161.8 ms / 405.6 ms / 614.1 ms / 1.10 s |
| exec time per block (exec + commitment) worst | 3.55 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 232.5 ms ± 16.4 ms (n=111) |
| commitment time per block p50 / p90 / p95 / p99 | 19.2 ms / 40.4 ms / 46.9 ms / 76.8 ms |
| commitment time per block worst | 206.1 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 21.1 ms ± 704.8 µs (n=111) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 176,707 / 103,159 / 577,386 / 819,433 / 1,432,000 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 345.24 / 494.67 / 958.17 / 2,958 / 8,592 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 60.31 / 58.98 / 341.85 / 672.25 / 936.56 |
| share of probes on HDD | 0.19% |
| share of lookups that reached HDD | 8.35% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.0 µs / 23.8 ms / 51.6 ms / 180.3 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.0 µs / 2.0 µs / 9.4 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 3.95 / 99.73% / 29.07% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 189.28 GB |
| commitment data size on SSD (end) | 729.37 GB |
| commitment index size on SSD (end) | 12.93 GB |
| commitment data + index size, SSD + HDD (end) | 931.58 GB |
| duplicate bytes (max) | 1.31 GB |
| movement lag, straddling_file (blocks: max / end) | 1,952 / 344 |
| movement lag, copy_pending (blocks: max / end) | 1,952 / 0 |
| HDD end block / SSD start block (end) | 24,113,651 / 24,113,651 |
| cold merges: count / total seconds / paused seconds | 3.00 / 597.05 s / 10.92 s |
| cold merges: bytes read / written | 13.07 GB / 9.86 GB |
| major page faults per block | 861.58 |
| hdd reads per block / read bytes per block | 60.38 / 1.66 MB |
| hdd r_await (mean) / utilization (mean) | 39.2 ms / 37.70% |
| ssd reads per block / read bytes per block | 2,354 / 12.38 MB |
| ssd r_await (mean) / utilization (mean) | 209.8 µs / 33.10% |

## Graphs

### Execution block

![Execution block](images/exec_height.png)

### Blocks per second

![Blocks per second](images/blk_s.png)

### Mgas/s per block

![Mgas/s per block](images/mgas_s.png)

### Exec time per block (exec + commitment)

![Exec time per block (exec + commitment)](images/exec_block_seconds.png)

### Commitment time per block

![Commitment time per block](images/commitment_seconds.png)

### Commitment file probes per block

![Commitment file probes per block](images/probes_per_block.png)

*probe = one file checked during a key lookup, newest file first; more files, more probes per lookup.*

### Share of probes and lookups on HDD

![Share of probes and lookups on HDD](images/hdd_probe_share.png)

*lookup = one commitment key read that missed the state cache and the DB; probe = one file checked in it, newest file first, until the key is found. A lookup reaches HDD when no SSD file has the key.*

### Slow probes (> 1 ms) per second

![Slow probes (> 1 ms) per second](images/slow_probes.png)

*HDD: every probe timed (actual count). SSD: only 1 in 16 lookups timed; the line is that sample x16.*

### HDD probe latency

![HDD probe latency](images/probe_latency_hdd.png)

### SSD probe latency (sampled)

![SSD probe latency (sampled)](images/probe_latency_ssd.png)

### HDD probes per lookup (lookups that reached HDD)

![HDD probes per lookup (lookups that reached HDD)](images/probes_per_lookup_hdd.png)

### Commitment data size per tier

![Commitment data size per tier](images/commitment_data_size.png)

### Commitment index size per tier

![Commitment index size per tier](images/commitment_index_size.png)

### SSD space saved and duplicate size

![SSD space saved and duplicate size](images/ssd_saved_duplicate.png)

### Cold data still on SSD (commitment)

![Cold data still on SSD (commitment)](images/lag_bytes.png)

### Movement lag behind the cold boundary (commitment)

![Movement lag behind the cold boundary (commitment)](images/lag_blocks.png)

### Tier edges (blocks)

![Tier edges (blocks)](images/tier_edges.png)

### Demotions (commitment)

![Demotions (commitment)](images/demotions.png)

### Demoted bytes and copy rate

![Demoted bytes and copy rate](images/demotion_bytes.png)

### Demotion time and pauses

![Demotion time and pauses](images/demotion_seconds.png)

### Cold merges (commitment, HDD)

![Cold merges (commitment, HDD)](images/cold_merge.png)

### Cold merge bytes

![Cold merge bytes](images/cold_merge_bytes.png)

### Major page faults per second

![Major page faults per second](images/major_faults.png)

### Disk reads per second

![Disk reads per second](images/disk_reads.png)

### Disk read bytes per second

![Disk read bytes per second](images/disk_read_bytes.png)

### SSD read latency (r_await)

![SSD read latency (r_await)](images/disk_r_await_ssd.png)

### HDD read latency (r_await)

![HDD read latency (r_await)](images/disk_r_await_hdd.png)

### Disk utilization

![Disk utilization](images/disk_util.png)
