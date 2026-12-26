# 9mo_m4_w2

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_9mo_m4_w2` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_9mo_m4_w26130000_2026-12-24` |
| blocks | 26,130,000 → 26,139,979 |
| time | 2026-12-26T05:45:50Z → 2026-12-26T06:34:32Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=26140000 --tiering.commitment-hot-merge-steps=4 --tiering.lookback-blocks=1944000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_9mo_m4_w2/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,979 |
| wall time | 0.81 h |
| blocks per second (mean) | 3.41 |
| Mgas/s per block mean / p50 / p5 / p1 | 188.25 / 182.74 / 81.69 / 52.45 |
| Mgas/s wall clock (all-in) | 103.77 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 158.4 ms / 282.8 ms / 364.6 ms / 617.4 ms |
| exec time per block (exec + commitment) worst | 1.85 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 184.9 ms ± 11.0 ms (n=95) |
| commitment time per block p50 / p90 / p95 / p99 | 18.5 ms / 35.3 ms / 43.1 ms / 49.3 ms |
| commitment time per block worst | 154.3 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 19.7 ms ± 382.0 µs (n=95) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 37,468 / 35,590 / 91,029 / 97,959 / 243,709 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 170.96 / 350.07 / 872.53 / 937.83 / 990.08 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 37.43 / 52.24 / 94.44 / 99.72 / 809.72 |
| share of probes on HDD | 0.45% |
| share of lookups that reached HDD | 6.33% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.0 µs / 35.7 ms / 67.4 ms / 182.4 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.6 µs / 2.4 µs / 394.0 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 3.11 / 99.77% / 0.00% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 199.55 GB |
| commitment data size on SSD (end) | 753.67 GB |
| commitment index size on SSD (end) | 13.49 GB |
| commitment data + index size, SSD + HDD (end) | 966.71 GB |
| duplicate bytes (max) | 2.15 GB |
| movement lag, straddling_file (blocks: max / end) | 5,368 / 1,242 |
| movement lag, copy_pending (blocks: max / end) | 5,380 / 0 |
| HDD end block / SSD start block (end) | 24,194,709 / 24,194,709 |
| cold merges: count / total seconds / paused seconds | 2.01 / 319.20 s / 7.08 s |
| cold merges: bytes read / written | 7.54 GB / 6.32 GB |
| major page faults per block | 463.08 |
| hdd reads per block / read bytes per block | 33.42 / 677.92 KB |
| hdd r_await (mean) / utilization (mean) | 39.4 ms / 34.77% |
| ssd reads per block / read bytes per block | 1,236 / 7.29 MB |
| ssd r_await (mean) / utilization (mean) | 200.2 µs / 28.45% |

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
