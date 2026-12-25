# 4mo_m32

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_4mo_m32` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_4mo_m32_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,994 |
| time | 2026-12-25T10:12:31Z → 2026-12-25T11:23:38Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=32 --tiering.lookback-blocks=864000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_4mo_m32/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,994 |
| wall time | 1.19 h |
| blocks per second (mean) | 2.34 |
| Mgas/s per block mean / p50 / p5 / p1 | 134.03 / 128.16 / 36.13 / 21.73 |
| Mgas/s wall clock (all-in) | 71.13 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 208.4 ms / 640.1 ms / 959.8 ms / 1.90 s |
| exec time per block (exec + commitment) worst | 5.26 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 338.2 ms ± 24.1 ms (n=140) |
| commitment time per block p50 / p90 / p95 / p99 | 18.9 ms / 37.6 ms / 44.5 ms / 49.9 ms |
| commitment time per block worst | 270.5 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 19.9 ms ± 339.4 µs (n=140) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 7,247 / 6,382 / 20,265 / 27,008 / 75,324 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 555.76 / 599.49 / 3,362 / 6,681 / 9,336 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 91.53 / 64.85 / 538.20 / 775.02 / 964.48 |
| share of probes on HDD | 7.12% |
| share of lookups that reached HDD | 11.79% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.9 µs / 43.1 ms / 94.4 ms / 226.9 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.7 µs / 4.7 µs / 325.1 µs / 19.9 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 4.48 / 99.94% / 67.26% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 236.84 GB |
| commitment data size on SSD (end) | 169.58 GB |
| commitment index size on SSD (end) | 8.00 GB |
| commitment data + index size, SSD + HDD (end) | 414.42 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,048 / 10,048 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,535,923 / 24,535,923 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 388.69 |
| hdd reads per block / read bytes per block | 76.39 / 315.57 KB |
| hdd r_await (mean) / utilization (mean) | 70.1 ms / 50.15% |
| ssd reads per block / read bytes per block | 1,144 / 8.26 MB |
| ssd r_await (mean) / utilization (mean) | 218.5 µs / 26.10% |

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
