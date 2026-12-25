# 3mo_m32

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_3mo_m32` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_3mo_m32_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,982 |
| time | 2026-12-25T00:23:11Z → 2026-12-25T01:44:33Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=32 --tiering.lookback-blocks=648000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_3mo_m32/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,982 |
| wall time | 1.36 h |
| blocks per second (mean) | 2.04 |
| Mgas/s per block mean / p50 / p5 / p1 | 117.29 / 112.41 / 28.59 / 15.05 |
| Mgas/s wall clock (all-in) | 62.14 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 236.1 ms / 796.0 ms / 1.30 s / 2.42 s |
| exec time per block (exec + commitment) worst | 6.85 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 423.7 ms ± 31.6 ms (n=160) |
| commitment time per block p50 / p90 / p95 / p99 | 18.9 ms / 37.5 ms / 44.4 ms / 49.9 ms |
| commitment time per block worst | 162.2 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.0 ms ± 337.4 µs (n=160) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 6,596 / 6,263 / 18,637 / 25,860 / 67,548 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 636.99 / 624.48 / 4,522 / 7,269 / 9,467 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 115.79 / 68.81 / 636.94 / 827.84 / 980.56 |
| share of probes on HDD | 8.80% |
| share of lookups that reached HDD | 14.11% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.9 µs / 60.2 ms / 122.7 ms / 235.7 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.8 µs / 5.4 µs / 440.6 µs / 27.3 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 4.27 / 99.88% / 56.75% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 247.59 GB |
| commitment data size on SSD (end) | 124.94 GB |
| commitment index size on SSD (end) | 7.55 GB |
| commitment data + index size, SSD + HDD (end) | 380.08 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,697 / 10,697 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,751,258 / 24,751,258 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 376.82 |
| hdd reads per block / read bytes per block | 100.21 / 413.87 KB |
| hdd r_await (mean) / utilization (mean) | 73.7 ms / 54.78% |
| ssd reads per block / read bytes per block | 1,111 / 8.39 MB |
| ssd r_await (mean) / utilization (mean) | 211.6 µs / 23.91% |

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
