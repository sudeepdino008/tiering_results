# 4mo_m4

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_4mo_m4` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_4mo_m4_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,993 |
| time | 2026-12-25T08:07:51Z → 2026-12-25T09:20:00Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=4 --tiering.lookback-blocks=864000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_4mo_m4/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,993 |
| wall time | 1.20 h |
| blocks per second (mean) | 2.31 |
| Mgas/s per block mean / p50 / p5 / p1 | 132.53 / 126.06 / 35.12 / 21.08 |
| Mgas/s wall clock (all-in) | 70.10 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 211.1 ms / 654.3 ms / 978.8 ms / 2.05 s |
| exec time per block (exec + commitment) worst | 7.56 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 352.5 ms ± 24.9 ms (n=142) |
| commitment time per block p50 / p90 / p95 / p99 | 18.9 ms / 38.2 ms / 44.9 ms / 54.8 ms |
| commitment time per block worst | 373.8 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.3 ms ± 400.0 µs (n=142) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 37,455 / 23,395 / 96,391 / 192,064 / 286,337 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 585.25 / 606.06 / 3,772 / 6,886 / 9,377 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 92.43 / 65.08 / 545.89 / 779.01 / 965.51 |
| share of probes on HDD | 1.54% |
| share of lookups that reached HDD | 11.84% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.0 µs / 38.8 ms / 90.6 ms / 225.3 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.9 µs / 2.4 µs / 1.3 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 4.68 / 99.79% / 71.21% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 239.30 GB |
| commitment data size on SSD (end) | 326.64 GB |
| commitment index size on SSD (end) | 9.25 GB |
| commitment data + index size, SSD + HDD (end) | 575.19 GB |
| duplicate bytes (max) | 1.68 GB |
| movement lag, straddling_file (blocks: max / end) | 5,200 / 796 |
| movement lag, copy_pending (blocks: max / end) | 5,206 / 0 |
| HDD end block / SSD start block (end) | 24,545,181 / 24,545,181 |
| cold merges: count / total seconds / paused seconds | 2.00 / 341.21 s / 4.13 s |
| cold merges: bytes read / written | 6.12 GB / 5.07 GB |
| major page faults per block | 460.30 |
| hdd reads per block / read bytes per block | 79.67 / 685.24 KB |
| hdd r_await (mean) / utilization (mean) | 68.8 ms / 49.57% |
| ssd reads per block / read bytes per block | 1,362 / 7.54 MB |
| ssd r_await (mean) / utilization (mean) | 193.9 µs / 26.50% |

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
