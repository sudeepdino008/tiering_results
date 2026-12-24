# 6mo_m32

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_6mo_m32` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_6mo_m32_w25400000_2026-12-24` |
| blocks | 25,400,049 → 25,410,000 |
| time | 2026-12-24T16:22:32Z → 2026-12-24T17:16:37Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=32 --tiering.lookback-blocks=1296000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_6mo_m32/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,951 |
| wall time | 0.90 h |
| blocks per second (mean) | 3.07 |
| Mgas/s per block mean / p50 / p5 / p1 | 186.04 / 177.73 / 62.19 / 40.55 |
| Mgas/s wall clock (all-in) | 93.43 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 150.7 ms / 380.5 ms / 555.8 ms / 952.0 ms |
| exec time per block (exec + commitment) worst | 2.70 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 211.1 ms ± 12.0 ms (n=105) |
| commitment time per block p50 / p90 / p95 / p99 | 19.0 ms / 38.6 ms / 45.3 ms / 60.6 ms |
| commitment time per block worst | 144.5 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.2 ms ± 462.7 µs (n=105) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 8,177 / 6,526 / 22,237 / 28,673 / 82,901 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 337.62 / 493.98 / 956.10 / 2,742 / 8,548 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 58.04 / 58.33 / 308.53 / 655.66 / 933.37 |
| share of probes on HDD | 3.97% |
| share of lookups that reached HDD | 8.20% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.8 µs / 26.5 ms / 55.5 ms / 178.5 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.7 µs / 4.2 µs / 222.4 µs / 7.8 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 3.97 / 99.66% / 0.00% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 185.62 GB |
| commitment data size on SSD (end) | 269.64 GB |
| commitment index size on SSD (end) | 8.60 GB |
| commitment data + index size, SSD + HDD (end) | 463.86 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,322 / 10,322 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,103,642 / 24,103,642 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 298.42 |
| hdd reads per block / read bytes per block | 48.70 / 201.01 KB |
| hdd r_await (mean) / utilization (mean) | 47.7 ms / 37.34% |
| ssd reads per block / read bytes per block | 1,188 / 8.33 MB |
| ssd r_await (mean) / utilization (mean) | 233.5 µs / 31.55% |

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
