# 6mo_m128

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_6mo_m128` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_6mo_m128_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,410,000 |
| time | 2026-12-24T20:30:39Z → 2026-12-24T21:24:07Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=128 --tiering.lookback-blocks=1296000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_6mo_m128/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 10,000 |
| wall time | 0.89 h |
| blocks per second (mean) | 3.12 |
| Mgas/s per block mean / p50 / p5 / p1 | 187.37 / 178.83 / 63.33 / 40.69 |
| Mgas/s wall clock (all-in) | 94.70 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 149.7 ms / 378.2 ms / 551.2 ms / 937.5 ms |
| exec time per block (exec + commitment) worst | 2.72 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 209.3 ms ± 12.1 ms (n=104) |
| commitment time per block p50 / p90 / p95 / p99 | 18.9 ms / 38.2 ms / 45.0 ms / 58.2 ms |
| commitment time per block worst | 159.6 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.1 ms ± 435.1 µs (n=104) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 4,496 / 5,716 / 9,928 / 19,829 / 28,931 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 337.17 / 494.17 / 955.59 / 2,683 / 8,537 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 57.88 / 58.42 / 310.46 / 656.62 / 933.54 |
| share of probes on HDD | 6.98% |
| share of lookups that reached HDD | 8.18% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.8 µs / 26.7 ms / 56.0 ms / 179.0 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.8 µs / 130.0 µs / 1.5 ms / 12.5 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 3.98 / 99.66% / 0.00% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 185.62 GB |
| commitment data size on SSD (end) | 168.83 GB |
| commitment index size on SSD (end) | 7.28 GB |
| commitment data + index size, SSD + HDD (end) | 361.73 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,341 / 10,341 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,103,642 / 24,103,642 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 366.74 |
| hdd reads per block / read bytes per block | 48.42 / 199.93 KB |
| hdd r_await (mean) / utilization (mean) | 47.7 ms / 37.48% |
| ssd reads per block / read bytes per block | 1,119 / 7.88 MB |
| ssd r_await (mean) / utilization (mean) | 227.5 µs / 31.00% |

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
