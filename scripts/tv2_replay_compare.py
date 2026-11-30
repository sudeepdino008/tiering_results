#!/usr/bin/env python3
"""Compare per-block processing time of a replay log with a reference log over a block window.
usage: tv2_replay_compare.py <ref.log> <replay.log> <from> <to>"""
import sys
sys.path.insert(0, '/erigon-data/tv2_scripts')
from tv2_block_processing import parse, pct

ref_log, rep_log, lo, hi = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
ref = {b: v[0] for b, v in parse(open(ref_log, errors='replace')).items() if lo <= b <= hi}
rep = {b: v[0] for b, v in parse(open(rep_log, errors='replace')).items() if lo <= b <= hi}
both = sorted(set(ref) & set(rep))
print(f'blocks ref={len(ref)} replay={len(rep)} both={len(both)}')
for name, d in (('ref', ref), ('replay', rep)):
    xs = [d[b] for b in both]
    print(f'{name:7s} mean={sum(xs)/len(xs):.1f} p50={pct(xs,.5):.1f} p99={pct(xs,.99):.1f} max={max(xs):.1f} >500ms={sum(x>500 for x in xs)} >1s={sum(x>1000 for x in xs)}')
ratio = sorted(rep[b] / ref[b] for b in both)
print(f'ratio replay/ref p10={pct(ratio,.1):.2f} p50={pct(ratio,.5):.2f} p90={pct(ratio,.9):.2f}')
print('slowest ref blocks: block ref_ms replay_ms diff%')
for b in sorted(both, key=lambda b: -ref[b])[:15]:
    print(f'{b} {ref[b]:.0f} {rep[b]:.0f} {100*(rep[b]-ref[b])/ref[b]:+.0f}%')
