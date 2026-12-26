# 9mo_m1_w2

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_9mo_m1_w2` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_9mo_m1_w26130000_2026-12-24` |
| blocks | 26,130,000 → 26,140,000 |
| time | 2026-12-26T03:34:44Z → 2026-12-26T04:25:10Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=26140000 --tiering.commitment-hot-merge-steps=1 --tiering.lookback-blocks=1944000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_9mo_m1_w2/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 10,000 |
| wall time | 0.84 h |
| blocks per second (mean) | 3.30 |
| Mgas/s per block mean / p50 / p5 / p1 | 178.91 / 173.04 / 78.08 / 49.15 |
| Mgas/s wall clock (all-in) | 100.20 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 168.0 ms / 295.9 ms / 380.9 ms / 634.7 ms |
| exec time per block (exec + commitment) worst | 1.55 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 191.8 ms ± 10.0 ms (n=98) |
| commitment time per block p50 / p90 / p95 / p99 | 18.6 ms / 36.0 ms / 43.7 ms / 49.8 ms |
| commitment time per block worst | 169.6 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.0 ms ± 367.0 µs (n=98) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 150,032 / 154,641 / 290,904 / 525,276 / 912,017 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 247.43 / 443.16 / 898.28 / 955.17 / 1,509 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 38.89 / 52.84 / 95.03 / 149.34 / 829.87 |
| share of probes on HDD | 0.16% |
| share of lookups that reached HDD | 6.46% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.0 µs / 19.7 ms / 45.3 ms / 135.9 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.0 µs / 2.0 µs / 8.6 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 4.38 / 99.92% / 44.42% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 201.09 GB |
| commitment data size on SSD (end) | 1.07 TB |
| commitment index size on SSD (end) | 17.01 GB |
| commitment data + index size, SSD + HDD (end) | 1.29 TB |
| duplicate bytes (max) | 878.71 MB |
| movement lag, straddling_file (blocks: max / end) | 1,568 / 1,283 |
| movement lag, copy_pending (blocks: max / end) | 1,570 / 0 |
| HDD end block / SSD start block (end) | 24,194,709 / 24,194,709 |
| cold merges: count / total seconds / paused seconds | 4.00 / 454.33 s / 9.71 s |
| cold merges: bytes read / written | 11.39 GB / 8.64 GB |
| major page faults per block | 808.53 |
| hdd reads per block / read bytes per block | 38.46 / 1.33 MB |
| hdd r_await (mean) / utilization (mean) | 31.8 ms / 34.19% |
| ssd reads per block / read bytes per block | 2,027 / 11.45 MB |
| ssd r_await (mean) / utilization (mean) | 205.5 µs / 31.17% |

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
