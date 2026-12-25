# 4mo_m1

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_4mo_m1` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_4mo_m1_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,991 |
| time | 2026-12-25T13:44:12Z → 2026-12-25T14:58:32Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=1 --tiering.lookback-blocks=864000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_4mo_m1/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,991 |
| wall time | 1.24 h |
| blocks per second (mean) | 2.24 |
| Mgas/s per block mean / p50 / p5 / p1 | 127.73 / 122.80 / 33.90 / 19.78 |
| Mgas/s wall clock (all-in) | 68.04 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 219.1 ms / 680.9 ms / 1.03 s / 2.15 s |
| exec time per block (exec + commitment) worst | 7.54 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 371.3 ms ± 28.2 ms (n=146) |
| commitment time per block p50 / p90 / p95 / p99 | 19.0 ms / 39.1 ms / 45.8 ms / 65.4 ms |
| commitment time per block worst | 115.1 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.8 ms ± 478.0 µs (n=146) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 146,838 / 86,141 / 437,882 / 740,117 / 981,904 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 744.90 / 638.07 / 5,096 / 7,555 / 9,523 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 94.80 / 65.72 / 565.41 / 789.20 / 968.23 |
| share of probes on HDD | 0.50% |
| share of lookups that reached HDD | 11.97% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.0 µs / 21.0 ms / 73.4 ms / 215.0 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.4 µs / 2.1 µs / 9.7 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 5.87 / 99.93% / 88.77% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 239.30 GB |
| commitment data size on SSD (end) | 468.11 GB |
| commitment index size on SSD (end) | 10.81 GB |
| commitment data + index size, SSD + HDD (end) | 718.22 GB |
| duplicate bytes (max) | 620.76 MB |
| movement lag, straddling_file (blocks: max / end) | 1,434 / 783 |
| movement lag, copy_pending (blocks: max / end) | 1,445 / 0 |
| HDD end block / SSD start block (end) | 24,545,181 / 24,545,181 |
| cold merges: count / total seconds / paused seconds | 4.01 / 530.81 s / 5.86 s |
| cold merges: bytes read / written | 9.57 GB / 7.17 GB |
| major page faults per block | 673.71 |
| hdd reads per block / read bytes per block | 83.00 / 1.02 MB |
| hdd r_await (mean) / utilization (mean) | 67.3 ms / 48.43% |
| ssd reads per block / read bytes per block | 1,992 / 10.27 MB |
| ssd r_await (mean) / utilization (mean) | 192.5 µs / 28.89% |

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
