# Stage 17.2 — worst blocks at W: why they are slow

Setup: 6mo lookback, M=128, at W = 25,400,000. Cold files are on `/sbackup` (0-8192, 8192-8196, 8196-8198, 8198-8199).
64 GB scope, caches dropped, offline BALs, `BAL_BATCH_PREFETCH=false KV_READ_METRICS=false`.
Replay: one kept base datadir executed W..25,405,500. Each replay is a fresh mirror of it and runs blocks 25,405,501..25,407,300
(1,800 blocks, about 12 minutes).
Terms: a cold **probe** is a commitment lookup that missed the state cache and the SSD files and is checked against the cold
file set; a cold **read** is a probe that passed the SSD `.kvi` index filter and reads the HDD file (about 1 in 4.4 probes).

## Replay check

| run | binary | p50 | p99 | worst (25,406,648) | > 1 s |
|---|---|---|---|---|---|
| long_m128_nokv (10,000-block run, same window) | f32236ec74 | 151 ms | 1,496 ms | 3,071 ms | 47 |
| rp_check | f32236ec74 | 155 ms | 1,533 ms | 3,133 ms | 44 |
| rp_diag (`TV2_BLOCK_DIAG=true`) | 95c4c937ec (diag commit on f32236ec74) | 155 ms | 1,550 ms | 3,145 ms | 44 |

Per-block ratio rp_check / long run: p10 0.84, p50 1.01, p90 1.23. The diag line does not change the timing (ratio p50 1.00).
All runs: rc 0, 0 root errors, oom_kill 0, precheck_after OK. Files: `rp_check_vs_long.txt`, `rp_diag_vs_check.txt`.

## What the slow blocks are

All 44 blocks above 1 s are XEN batch-mint blocks. 4–9 transactions (to `0x0a252663…` selector `0xf5878b9b` or
`0x0de8bf93…` selector `0xc2580804`) write 2,300–4,500 storage slots of the XEN Crypto contract
`0x06450dee7fd2fb8e39061434babcfc05599a6fb8` and touch about 800–1,300 accounts (the mint proxies).

| group | blocks | time p50 | gas p50 | txs p50 | BAL accounts p50 | slots written p50 | found cold reads p50 |
|---|---|---|---|---|---|---|---|
| 15 slowest | 15 | 1,771 ms | 55.9 M | 180 | 1,079 | 3,143 | 697 |
| p50 blocks | 10 | 155 ms | 25.9 M | 186 | 558 | 815 | 41 |
| heavy (> 40 Mgas) but < 300 ms | 10 | 154 ms | 60.0 M | 252 | 604 | 1,350 | 25 |

The heavy fast blocks also write about 800 slots of one contract (`0xc0114f14…`, transfers plus CREATE). That contract is new,
so its trie is on SSD. Gas does not decide the speed. Cold trie paths decide it. Per block (`block_content.json`).

![block processing time vs XEN cold probes](bpt_vs_xen_cold_reads.png)

Block processing time vs cold probes in the XEN storage trie: linear, 0.61 ms per probe + 139 ms, r = 0.97 (1,800 blocks).

| XEN slots written in the block | blocks | time p50 | > 1 s |
|---|---|---|---|
| 0 | 1,266 | 126 ms | 0 |
| 1–499 | 195 | 330 ms | 0 |
| 500–999 | 189 | 510 ms | 0 |
| 1,000–1,999 | 126 | 822 ms | 20 |
| ≥ 2,000 | 24 | 1,636 ms | 24 |

## Which commitment data goes to the HDD

Cold probes per block by trie part and depth (nibbles; storage depth counted below the account):

| group | account trie | storage trie | storage depth 6 / 7 / 8 |
|---|---|---|---|
| > 1 s (44 blocks) | 48 | 2,365 | 149 / 1,938 / 185 |
| 500 ms – 1 s | 79 | 1,029 | 69 / 712 / 74 |
| < 250 ms | 59 | 266 | 14 / 7 / 1 |

- Nearly all cold probes on slow blocks are the deep levels (6–8) of the XEN storage trie, one path per old touched slot.
  The upper levels are hot already. Keeping the "top N levels" on SSD would need about 8 storage levels of this one contract.
- Account-trie cold probes are about the same in all groups (~50 per block).
- A found cold probe costs ~35 ms (HDD latency). A miss costs ~0 ms: the `.kvi` fingerprint on SSD filters it (fit over all
  blocks; 145k found vs 793k miss probes). A wider existence filter (stage 19) would not help here.
- On the worst block: 4,877 cold probes, 1,228 found, 43.7 s of summed read time in 3.1 s, so ~14–16 reads in flight.

## Where the time goes

![phases of the 15 slowest blocks](slowest_phases.png)

The extra time over all-SSD (black tick) is in one of two places, about the same total:
- **After exec, before compute** (green). The committer goroutine handles each tx result. For each touched key, it calls
  `prefetchKey` → `Warmuper.WarmKey`, a blocking send into a queue of `workers*64` items (16 workers). Each worker walks one key
  depth by depth, so each cold level is one sequential HDD read. When the queue is full, the committer waits. `compute` then
  starts with `finishPrefetch`, which waits for all queued keys (prefetch wait: 678 ms on the worst block). On the worst block
  exec ends at 405 ms, compute starts at 2,396 ms, and 4,307 of the 4,877 cold probes happen after exec.
- **Exec** (orange) grows from ~200–460 ms (all-SSD) to 0.9–1.8 s on some blocks, although exec reads no commitment data.
  On these blocks the BAL trie warmup runs as long as exec (when not cancelled, exec ends a median of 14 ms after the warmup).
  Why exec waits is not proved here. Hypothesis: goroutines that take major page faults on mmapped cold files hold their
  thread and P (16 warmup workers, GOMAXPROCS 16), so exec workers get less CPU. Test in 17.3 (Go trace on a slow block,
  fewer warmup workers or a higher GOMAXPROCS).

### Why the BAL trie warmup is cancelled

`executeBlocks` runs under `executorContext`, and the offline-BAL warmup context is derived from it. Very likely the exec loop
stops that context as soon as the last block of the cycle has executed (one block per cycle at chaintip); the timing agrees,
the exact cancel call was not traced. So the warmup ends at exec end, before the commitment fold needs the
branches. Data: on 1,251 of 1,800 blocks the warmup is cancelled, a
median of 33 ms after exec ends (p90 141 ms). The cancel is the end of the block, not a separate event: the warmup was slower
than exec, and the committer prefetch then walks each touched key again from depth 0 (upper levels from cache).

## Residency gate and more prefetch workers (replays)

Same window and diag binary. `rp_gate`: `FILES_BLOCKING_ASYNC_IO=true` (cold `.kv` pages that are not in the page cache are
read with a blocking io_uring read, which releases the P; 32 rings). `rp_gate_w64`: the same plus `TRIE_BAL_WARMUPERS=64`
(BAL trie warmup and committer prefetch). All runs rc 0, 0 root errors, oom_kill 0, precheck_after OK, no io_uring disable line.

| run | worst (25,406,648) | p99 | p50 | > 500 ms | > 1 s |
|---|---|---|---|---|---|
| rp_diag (faults) | 3,145 ms | 1,550 ms | 155 ms | 251 | 44 |
| rp_gate | 2,995 ms | 1,583 ms | 147 ms | 234 | 45 |
| rp_gate_w64 | 2,482 ms | 1,351 ms | 150 ms | 202 | 33 |

Blocks above 1 s in rp_diag (44 blocks), p50:

| | rp_diag | rp_gate | rp_gate_w64 |
|---|---|---|---|
| block time | 1,408 ms | 1,388 ms | 1,207 ms |
| exec | 830 ms | 135 ms | 1,034 ms |
| exec end -> compute | 302 ms | 728 ms | 2 ms |
| prefetch wait | 170 ms | 508 ms | 70 ms |
| found cold reads | 562 | 554 | 566 |
| time per found cold read | 35.5 ms | 35.8 ms | 64.2 ms |

- The gate confirms the page-fault / P hypothesis: exec on slow blocks drops from 830 to 135 ms. The block time does not change:
  the same HDD reads now happen after exec.
- 64 workers give 15–20 % on the worst blocks (> 1 s: 45 -> 33). The reads finish before exec ends, but exec grows again
  (1,034 ms; cause not known).
- Both runs make the same 135.5k reads on sda (4 KB, no merges). About 90 % of the found cold probes go to the disk.

sda (HGST HUS726060AL, 7,200 rpm, mq-deadline, NCQ 32), 1 s iostat samples by queue depth:

| queue depth | rp_gate r/s | rp_gate r_await | rp_gate_w64 r/s | rp_gate_w64 r_await |
|---|---|---|---|---|
| 4–8 | 144–190 | 34–36 ms | 139 | 43 ms |
| 12–16 | 325–413 | 36–39 ms | 263 | 53 ms |
| 20–24 | – | – | 393 | 55 ms |
| 28–32 | – | – | 521 | 57 ms |
| 32–36 | – | – | 549 | 64 ms |

The disk reorders the queued reads (r/s grows with depth), and it flattens at ~520–550 r/s from depth 28. The wait per read
is mostly queue time (depth / r/s). A worst block needs ~1,200 HDD reads, so ~2.2 s at best on this disk: more speed needs
fewer HDD reads (read each path once; deep levels of hot storage tries on SSD; a layout that keeps a block's paths close).

Files: `rp_gate_vs_diag.txt`, `rp_gate_w64_vs_gate.txt`, `rp_gate_blocks.csv`, `rp_gate_w64_blocks.csv`, `rp_gate_iostat.txt`,
`rp_gate_w64_iostat.txt`.

## Locking hot cold pages, and preloading XEN (10,000-block runs)

All runs: 6mo M=128 at W, blocks 25,400,001..25,410,000, `FILES_BLOCKING_ASYNC_IO=true TRIE_BAL_WARMUPERS=64`.
rc 0, 0 root errors, oom_kill 0. precheck_after FAIL on all of them: the 9216-9248 merge had no accessor yet at stop
(the stage 17.1 10k run had the same).

![slowest blocks per run](preload_tail.png)

| run | p99 | > 500 ms | > 1 s | worst |
|---|---|---|---|---|
| long_m128_nokv (stage 17.1: page faults, 16 workers) | 1,022 ms | 682 | 106 | 3,071 ms |
| long_gate_w64 (gate + 64 workers) | 883 ms | 532 | 58 | 2,466 ms |
| long_hot2gb (+ 2 GB of the most visited cold pages mlocked) | 855 ms | 520 | 64 | 2,510 ms |
| long_prexen2g (+ 2 GB of XEN storage branches preloaded) | 680 ms | 303 | 14 | 8,282 ms (1,687 ms without the first 50 blocks) |

- **Most visited pages** (`TV2_HOT_PAGES_MB=2048`): 450k pages (1.75 GB) touched in 10k blocks, so the budget did not fill;
  71 % of them were read once. Reads of a page locked before: 3.5 % (5.7 % in the last 10 minutes). No gain.
  Owners of the pages: XEN storage 37 %, account trie 28 % (depth 7), USDT 3 %, USDC, Permit2, WETH ~1 % each
  (`long_hot2gb_owners.txt`). The first version of the recorder held its mutex while it sorted and dumped all pages, so cold reads
  stalled (`long_hot2g_vs_gate_w64.txt`); `long_hot2gb` is the fixed version. Single-page mlocks split the mmap: 830k VMAs.
- **XEN preload** (`TV2_PRELOAD_MB=2048`, XEN): at start, find XEN's odd-length storage key range in `0-8192.kv`
  (depths 7, 5, ...; ~4.7 GB, keys hashed so reads are spread evenly), read the first 2 GB sequentially (10.7 s) and mlock it as one
  range. 14 % of all reads of `0-8192.kv` fall in that range (about half of the XEN depth-7 reads). The 15 slowest blocks are
  27–36 % faster than with gate + 64 workers; blocks above 1 s drop from 58 to 14.
  Block 25,400,002 took 8.3 s: it ran while the preload read held the HDD. The preload must end before execution starts, or read
  at low priority.
- Next: promote XEN storage (and the next hot contracts) to SSD instead of locking it in memory.

### HDD-file reads per block (10,000 blocks)

![block processing time vs HDD-file reads](bpt_vs_hdd_reads_scatter.png)

With the distribution of reads per block: `bpt_vs_hdd_reads.png`.

Cold reads per block (probes that passed the SSD index; ~90 % go to the disk), gate + 64 workers:
p50 35, p90 132, p99 387, max 1,469. Block processing time grows by 1.88 ms per read (r = 0.93).

#### Without the XEN blocks

![block processing time vs HDD-file reads, XEN blocks removed](bpt_vs_hdd_reads_noxen_scatter.png)

XEN block = the BAL writes storage of `0x06450dee…` (1,554 of 10,000 blocks; list `long_gate_w64_xen_blocks.json`, script `tv2_xen_blocks.py`).
The other 8,446 blocks: block processing time p50 135 ms, p99 359 ms, worst 976 ms, none above 1 s; cold reads p50 31, p99 116.
Fit 1.06 ms per read + 106 ms, r = 0.54: the reads of these blocks happen during exec, where 64 workers run them in parallel
(block 25,403,823: 1,469 reads, 28 s of summed read time in 546 ms). With the distribution of reads: `bpt_vs_hdd_reads_noxen.png`.

#### Worst case per read count

Blocks grouped by cold reads per block (bins 0-10, 10-25, 25-50, 50-100, 100-200, 200-300, 300-400, 400-600, 600-800, 800-1200, 1200-1600);
per bin the p50, p95 and max of block processing time. The dashed line is a least-squares fit through the bin p95 values, weighted by sqrt(n):
the 95th-percentile budget for a block with N cold reads. Script: `tv2_bpt_worst_case.py`.

![worst case: block processing time vs cold reads](bpt_worst_case.png)

| reads per block | blocks | p50 | p95 | max |
|---|---|---|---|---|
| 0-10 | 551 | 67 ms | 167 ms | 749 ms |
| 10-25 | 2,484 | 101 ms | 190 ms | 923 ms |
| 25-50 | 3,665 | 139 ms | 218 ms | 976 ms |
| 50-100 | 1,934 | 194 ms | 298 ms | 787 ms |
| 100-200 | 789 | 367 ms | 512 ms | 668 ms |
| 200-300 | 315 | 563 ms | 748 ms | 872 ms |
| 300-400 | 117 | 769 ms | 897 ms | 987 ms |
| 400-600 | 60 | 988 ms | 1,237 ms | 1,269 ms |
| 600-800 | 24 | 1,354 ms | 1,519 ms | 1,588 ms |
| 800-1200 | 8 | 1,604 ms | 2,215 ms | 2,437 ms |
| 1200-1600 | 3 | 2,260 ms | 2,445 ms | 2,466 ms |

p95 line: 2.35 ms per read + 148 ms. Above 100 reads p50, p95 and max of a bin lie within about 20 % of each other.
Below 100 reads the bin max (750-976 ms) is not read-driven.

![worst case: block processing time vs cold reads, XEN blocks removed](bpt_worst_case_noxen.png)

XEN blocks removed: p95 line 2.18 ms per read + 146 ms (bins up to 200-300 reads only; 6 blocks above that).
Per-block data: `long_gate_w64_blocks.csv`, `long_prexen2g_blocks.csv` (`cold_found`, `bpt_ms`); chart `tv2_bpt_vs_hdd_reads.py`.

Files: `long_gate_w64_vs_m128.txt`, `long_hot2g_vs_gate_w64.txt`, `long_hot2gb_vs_gate_w64.txt`, `long_hot2gb_owners.txt`,
`long_prexen2g_vs_gate_w64.txt`. Chart: `tv2_preload_tail_chart.py`. Code: local commits ec5790d4a0, e167de9f92, 3e2c0e3c5d
(not pushed).

## Tail shares (10,000-block runs)

| run | > 500 ms | > 1 s | > 2 s |
|---|---|---|---|
| W all-SSD | 0.17 % | 0 | 0 |
| W 6mo M=32 / M=128 | 6.82 % | 1.02 / 1.06 % | 0.05 % |
| W2 all-SSD (3 runs) | 0.02–0.05 % | 0 | 0 |
| W2 6mo, cold files spread (M=32/64/128) | 4.23–4.37 % | 0.24–0.28 % | 0 |
| W2 6mo, cold files contiguous | 3.78–3.88 % | 0.14–0.16 % | 0 |

## Fix candidates for 17.3

1. One reader of the cold paths per block: let the BAL trie warmup run until the fold needs it (not cancelled at exec end),
   and have the committer prefetch skip keys the warmup already loaded.
2. More HDD reads in flight: the cost is ~35 ms per found read at ~16 in flight. More readers (or one batch of sorted
   offsets per block) lets the disk reorder; measure r_await and queue depth.
3. Read the cold paths of a block before exec: the BAL lists every written slot, so the XEN paths are known at block start.
4. Check the exec slowdown (page-fault / P hypothesis) with a Go trace.
5. Not promising here: top N trie levels on SSD (the cold probes are levels 6–8 of one contract), wider existence filter.

## Files
- `rp_diag_blocks.csv`: one row per block (spans, cold probes by part, depth, top owners, warmup, block time); `tv2_blockdiag.py`.
- `block_content.json`: gas, txs, BAL counts and the top-contract txs for the three groups; `tv2_block_content.py`, `tv2_bal_blocks.py`.
- Charts: `tv2_worst_blocks_charts.py`. Diag code: local commit 95c4c937ec (not pushed), env `TV2_BLOCK_DIAG=true`.
