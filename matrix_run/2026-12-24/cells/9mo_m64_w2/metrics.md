# 9mo_m64_w2

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_9mo_m64_w2` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_9mo_m64_w26130000_2026-12-24` |
| blocks | 26,130,000 → 26,139,996 |
| time | 2026-12-26T00:45:51Z → 2026-12-26T01:33:11Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=26140000 --tiering.commitment-hot-merge-steps=64 --tiering.lookback-blocks=1944000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_9mo_m64_w2/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,996 |
| wall time | 0.79 h |
| blocks per second (mean) | 3.52 |
| Mgas/s per block mean / p50 / p5 / p1 | 193.66 / 187.53 / 86.19 / 55.41 |
| Mgas/s wall clock (all-in) | 106.82 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 153.4 ms / 268.7 ms / 346.6 ms / 584.6 ms |
| exec time per block (exec + commitment) worst | 1.67 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 175.0 ms ± 9.3 ms (n=92) |
| commitment time per block p50 / p90 / p95 / p99 | 18.4 ms / 34.1 ms / 42.4 ms / 49.1 ms |
| commitment time per block worst | 159.7 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 19.3 ms ± 302.0 µs (n=92) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 4,089 / 5,501 / 9,383 / 9,868 / 24,669 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 158.99 / 322.93 / 866.11 / 934.00 / 988.32 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 36.58 / 51.93 / 94.12 / 99.39 / 796.46 |
| share of probes on HDD | 3.74% |
| share of lookups that reached HDD | 6.25% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.9 µs / 38.6 ms / 70.4 ms / 182.6 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.8 µs / 17.7 µs / 432.9 µs / 3.6 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 2.94 / 99.93% / 0.00% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 196.31 GB |
| commitment data size on SSD (end) | 315.40 GB |
| commitment index size on SSD (end) | 9.65 GB |
| commitment data + index size, SSD + HDD (end) | 521.36 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,795 / 10,795 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,185,177 / 24,185,177 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 303.65 |
| hdd reads per block / read bytes per block | 28.89 / 119.66 KB |
| hdd r_await (mean) / utilization (mean) | 44.8 ms / 34.51% |
| ssd reads per block / read bytes per block | 865.22 / 4.76 MB |
| ssd r_await (mean) / utilization (mean) | 198.2 µs / 27.34% |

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
