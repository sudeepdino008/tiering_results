# 6mo_m4

| | |
|---|---|
| kind | demotion |
| datadir | `/erigon-data/tv2_mx_6mo_m4` |
| commit | `3e2c0e3c5d` |
| metrics run label | `mx_6mo_m4_w25400000_2026-12-24` |
| blocks | 25,400,000 → 25,409,981 |
| time | 2026-12-25T04:19:01Z → 2026-12-25T05:13:07Z |

Flags:

```
KV_READ_METRICS=false --prune.mode=full --prune.distance.blocks=10000000 --externalcl --no-downloader --maxpeers=0 --exec.state-cache=true --use-offline-bals --offline-bal.dir=/erigon-data/offline-bal-8192-tip --pfb.exec.stop-at-block=25410000 --tiering.commitment-hot-merge-steps=4 --tiering.lookback-blocks=1296000 --tiering.cold-dir=/backup/erigon-hdd/tv2_mx_6mo_m4/domain --tiering.demote --metrics --metrics.addr=127.0.0.1 --metrics.port=6080 --tiering.cold-io-max-mbps=50 --pfb.sync.mode.chaintip
```

## Summary

| Metric | Value |
|---|---|
| blocks executed | 9,981 |
| wall time | 0.90 h |
| blocks per second (mean) | 3.07 |
| Mgas/s per block mean / p50 / p5 / p1 | 184.27 / 176.17 / 61.37 / 38.42 |
| Mgas/s wall clock (all-in) | 93.49 |
| exec time per block (exec + commitment) p50 / p90 / p95 / p99 | 154.1 ms / 381.6 ms / 558.9 ms / 964.4 ms |
| exec time per block (exec + commitment) worst | 2.73 s |
| exec time per block (exec + commitment) mean ± 95% CI (30 s windows) | 212.3 ms ± 11.7 ms (n=106) |
| commitment time per block p50 / p90 / p95 / p99 | 19.0 ms / 38.6 ms / 45.3 ms / 60.7 ms |
| commitment time per block worst | 193.1 ms |
| commitment time per block mean ± 95% CI (30 s windows) | 20.1 ms ± 444.9 µs (n=106) |
| ssd probes per block mean / p50 / p90 / p95 / p99 | 44,867 / 26,288 / 120,329 / 217,045 / 294,417 |
| hdd probes per block mean / p50 / p90 / p95 / p99 | 232.98 / 343.34 / 902.15 / 972.00 / 6,996 |
| hdd slow probes per block mean / p50 / p90 / p95 / p99 | 58.36 / 58.41 / 312.83 / 657.80 / 933.77 |
| share of probes on HDD | 0.52% |
| share of lookups that reached HDD | 8.25% |
| HDD probe latency p50 / p90 / p95 / p99 | 1.2 µs / 41.7 ms / 76.6 ms / 207.9 ms |
| SSD probe latency p50 / p90 / p95 / p99 (sampled) | 0.6 µs / 1.7 µs / 2.4 µs / 764.3 µs |
| HDD probes per lookup that reached HDD: mean / share > 1 / share > 4 | 2.71 / 98.71% / 13.10% |
| existence-filter false positives (HDD / SSD) | 0 / 0 |
| commitment data size on HDD (end) | 188.40 GB |
| commitment data size on SSD (end) | 510.85 GB |
| commitment index size on SSD (end) | 10.52 GB |
| commitment data + index size, SSD + HDD (end) | 709.77 GB |
| duplicate bytes (max) | 3.14 GB |
| movement lag, straddling_file (blocks: max / end) | 6,944 / 1,821 |
| movement lag, copy_pending (blocks: max / end) | 6,956 / 0 |
| HDD end block / SSD start block (end) | 24,112,148 / 24,112,148 |
| cold merges: count / total seconds / paused seconds | 1.00 / 229.38 s / 4.58 s |
| cold merges: bytes read / written | 6.09 GB / 4.34 GB |
| major page faults per block | 529.63 |
| hdd reads per block / read bytes per block | 52.59 / 717.45 KB |
| hdd r_await (mean) / utilization (mean) | 44.0 ms / 37.42% |
| ssd reads per block / read bytes per block | 1,494 / 8.35 MB |
| ssd r_await (mean) / utilization (mean) | 215.9 µs / 31.66% |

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
