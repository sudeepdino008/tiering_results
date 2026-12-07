#!/usr/bin/env python3
"""Charts for stage 17.2: block processing time vs cold probes of the top contract; phase split of the slowest blocks.
usage: tv2_worst_blocks_charts.py <rp_diag_blocks.csv> <allssd log> <out dir>"""
import csv, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.path.insert(0, '/erigon-data/tv2_scripts')
from tv2_block_processing import parse

XEN = '0x06450dee7fd2fb8e39061434babcfc05599a6fb8'
C = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100']
INK, GRID = '#3d3d3a', '#e4e3dd'
diag_csv, ssd_log, out = sys.argv[1:4]
rows = [r for r in csv.DictReader(open(diag_csv))]
f = lambda r, k: float(r[k] or 0)
ssd = parse(open(ssd_log, errors='replace'))


def style(ax):
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.spines['left'].set_color(GRID)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(colors=INK, labelsize=9)
    ax.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def xen_reads(r):
    for p in r['topOwners'].split(','):
        if p.startswith(XEN):
            return int(p.split(':')[1])
    return 0


fig, ax = plt.subplots(figsize=(8, 4.5))
ax.scatter([xen_reads(r) for r in rows], [f(r, 'bpt_ms') for r in rows], s=10, color=C[0], alpha=0.6, linewidths=0)
ax.set_xlabel('cold probes in the XEN storage trie per block', color=INK)
fig.text(0.01, 0.005, 'probe = cold-file lookup before the SSD index filter; read = a probe that passed it and reads the HDD file (about 1 in 4.4)', fontsize=7.5, color=INK)
ax.set_ylabel('block processing time, ms', color=INK)
ax.set_title('6mo M=128 at W, blocks 25,405,501-25,407,300 (rp_diag)', color=INK, fontsize=10, loc='left')
style(ax)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(out, 'bpt_vs_xen_cold_reads.png'), dpi=120)

slow = sorted(rows, key=lambda r: -f(r, 'bpt_ms'))[:15]
labels = [r['block'] for r in slow]
parts = [('before exec', lambda r: f(r, 'blockExec_from')), ('exec', lambda r: f(r, 'blockExec_ms')),
         ('after exec, before compute', lambda r: f(r, 'compute_from') - f(r, 'blockExec_to')),
         ('compute (prefetch wait + fold)', lambda r: f(r, 'execV3_ms') - f(r, 'compute_from'))]
fig, ax = plt.subplots(figsize=(9, 5))
left = [0.0] * len(slow)
for (name, fn), c in zip(parts, C):
    w = [max(fn(r), 0) for r in slow]
    ax.barh(labels, w, left=left, color=c, label=name, edgecolor='white', linewidth=1)
    left = [a + b for a, b in zip(left, w)]
ax.scatter([ssd[int(b)][0] if int(b) in ssd else 0 for b in labels], labels, marker='|', s=160, color=INK, label='all-SSD block time', zorder=3)
ax.invert_yaxis()
ax.set_xlabel('ms from the start of the block cycle', color=INK)
ax.set_title('15 slowest blocks: where the time goes (tiered) vs all-SSD', color=INK, fontsize=10, loc='left')
ax.legend(frameon=False, fontsize=8, loc='lower right')
style(ax)
fig.tight_layout()
fig.savefig(os.path.join(out, 'slowest_phases.png'), dpi=120)
