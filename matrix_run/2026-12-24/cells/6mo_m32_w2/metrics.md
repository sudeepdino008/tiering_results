# 6mo_m32_w2

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_6mo_m32_w2` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_6mo_m32_w26130000_2026-12-24` |
| blocks | 26,130,000 → 26,139,979 |
| time | 2026-12-25T20:34:03Z → 2026-12-25T21:30:37Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=26140000 --tiering.commitment-hot-merge-steps=32 --tiering.lookback-blocks=1296000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_6mo_m32_w2/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,979 |
| wall time | 0.94 h |
| blocks per second (mean) | 2.94 |
| Mgas/s per block mean / p50 / p5 / p1 | 148.78 / 144.02 / 61.29 / 40.97 |
| Mgas/s wall clock (all-in) | 89.33 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 198.6 ms / 366.3 ms / 468.9 ms / 809.5 ms |
| exec time per block (exec + commitment) worst | 1.45 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 238.9 ms ± 14.2 ms (n=111) |
| commitment time per block p50 / p90 / p95 / p99 | 18.5 ms / 34.6 ms / 42.7 ms / 49.2 ms |
| commitment time per block worst | 228.4 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 19.5 ms ± 280.8 µs (n=111) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 5,504 / 5,775 / 9,751 / 16,786 / 27,662 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 481.04 / 563.73 / 962.27 / 2,757 / 8,551 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 57.64 / 58.38 / 99.51 / 527.31 / 905.46 |
| share of probes on HDD | 8.04% |
| share of lookups that reached HDD | 8.51% |
| HDD probe latency p50 / p90 / p95 / p99 | 0.8 µs / 16.7 ms / 62.3 ms / 195.1 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.7 µs / 4.8 µs / 220.3 µs / 5.6 ms |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 6.46 / 99.90% / 95.78% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 261.55 GB |
| commitment data size on SSD (end) | 258.51 GB |
| commitment index size on SSD (end) | 9.73 GB |
| commitment data + index size, SSD + HDD (end) | 529.78 GB |
| duplicate bytes (max) | 0 B |
| movement lag, straddling_file (blocks: max / end) | 10,913 / 10,913 |
| movement lag, copy_pending (blocks: max / end) | 0 / 0 |
| HDD end block / SSD start block (end) | 24,833,066 / 24,833,066 |
| cold merges: count / total seconds / paused seconds | 0 / 0.0 µs / 0.0 µs |
| cold merges: bytes read / written | 0 B / 0 B |
| major page faults per block | 311.66 |
| hdd reads per block / read bytes per block | 44.08 / 182.20 KB |
| hdd r_await (mean) / utilization (mean) | 64.3 ms / 45.09% |
| ssd reads per block / read bytes per block | 877.13 / 4.89 MB |
| ssd r_await (mean) / utilization (mean) | 190.7 µs / 24.48% |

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
