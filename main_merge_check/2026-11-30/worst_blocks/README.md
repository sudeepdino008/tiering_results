# Stage 17.2 — worst blocks at W: why they are slow

Setup: 6mo lookback, M=128, at W = 25,400,000. Cold files are on `/sbackup` (0-8192, 8192-8196, 8196-8198, 8198-8199).
64 GB scope, caches dropped, offline BALs, `BAL_BATCH_PREFETCH=false KV_READ_METRICS=false`.
Replay: one kept base datadir executed W..25,405,500. Each replay is a fresh mirror of it and runs blocks 25,405,501..25,407,300
(1,800 blocks, about 12 minutes).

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

![block time vs XEN cold reads](bpt_vs_xen_cold_reads.png)

Block time vs cold commitment reads in the XEN storage trie: linear, 0.61 ms per read + 139 ms, r = 0.97 (1,800 blocks).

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

- Nearly all cold reads on slow blocks are the deep levels (6–8) of the XEN storage trie, one path per old touched slot.
  The upper levels are hot already. Keeping the "top N levels" on SSD would need about 8 storage levels of this one contract.
- Account-trie cold reads are about the same in all groups (~50 per block).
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
  exec ends at 405 ms, compute starts at 2,396 ms, and 4,307 of the 4,877 cold reads happen after exec.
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
5. Not promising here: top N trie levels on SSD (the cold reads are levels 6–8 of one contract), wider existence filter.

## Files
- `rp_diag_blocks.csv`: one row per block (spans, cold reads by part, depth, top owners, warmup, block time); `tv2_blockdiag.py`.
- `block_content.json`: gas, txs, BAL counts and the top-contract txs for the three groups; `tv2_block_content.py`, `tv2_bal_blocks.py`.
- Charts: `tv2_worst_blocks_charts.py`. Diag code: local commit 95c4c937ec (not pushed), env `TV2_BLOCK_DIAG=true`.
