# 3mo_m1

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_3mo_m1` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_3mo_m1_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,998 |
| time | 2026-12-25T11:53:34Z → 2026-12-25T13:20:19Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=1 --tiering.lookback-blocks=648000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_3mo_m1/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,998 |
| wall time | 1.45 h |
| blocks per second (mean) | 1.92 |
| Mgas/s per block mean / p50 / p5 / p1 | 110.95 / 107.10 / 25.91 / 13.44 |
| Mgas/s wall clock (all-in) | 58.30 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 248.0 ms / 891.2 ms / 1.40 s / 2.50 s |
| exec time per block (exec + commitment) worst | 8.15 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 477.4 ms ± 37.0 ms (n=171) |
| commitment time per block p50 / p90 / p95 / p99 | 19.0 ms / 38.4 ms / 45.0 ms / 57.4 ms |
| commitment time per block worst | 220.4 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.5 ms ± 394.1 µs (n=171) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 124,757 / 77,466 / 299,413 / 663,309 / 957,368 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 929.72 / 662.87 / 5,793 / 7,942 / 9,661 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 119.67 / 70.22 / 663.55 / 841.95 / 984.66 |
| share of probes on HDD | 0.74% |
| share of lookups that reached HDD | 14.30% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.2 µs / 26.5 ms / 84.8 ms / 224.2 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.6 µs / 2.2 µs / 12.3 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 6.09 / 99.89% / 84.67% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 249.67 GB |
| commitment data size on SSD (end) | 343.73 GB |
| commitment index size on SSD (end) | 9.62 GB |
| commitment data + index size, SSD + HDD (end) | 603.01 GB |
| duplicate bytes (max) | 982.25 MB |
| movement lag, straddling_file (blocks: max / end) | 1,853 / 1,360 |
| movement lag, copy_pending (blocks: max / end) | 1,860 / 0 |
| HDD end block / SSD start block (end) | 24,760,633 / 24,760,633 |
| cold merges: count / total seconds / paused seconds | 4.00 / 653.78 s / 6.52 s |
| cold merges: bytes read / written | 11.76 GB / 8.43 GB |
| major page faults per block | 615.03 |
| hdd reads per block / read bytes per block | 107.99 / 1.23 MB |
| hdd r_await (mean) / utilization (mean) | 73.0 ms / 53.20% |
| ssd reads per block / read bytes per block | 1,854 / 10.09 MB |
| ssd r_await (mean) / utilization (mean) | 191.1 µs / 26.88% |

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
