#!/usr/bin/env python3
"""Block time vs found cold (HDD-file) commitment reads per block, and the distribution of those reads; 10k-block runs.
usage: tv2_bpt_vs_hdd_reads.py <out.png> <name=blocks.csv>...   (also writes <out>_scatter.png with the left panel only)"""
import csv, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

C = ['#2a78d6', '#1baf7a']
INK, INK2, GRID, SURF = '#0b0b0b', '#52514e', '#e6e5e0', '#fcfcfb'
SKIP = 25400050
out, runs = sys.argv[1], [a.split('=', 1) for a in sys.argv[2:]]


def pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


def style(ax):
    ax.set_facecolor(SURF)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    for s in ('left', 'bottom'):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5), facecolor=SURF, gridspec_kw={'width_ratios': [1.35, 1], 'wspace': 0.22})
for ax in (a, b):
    style(ax)
for i, (name, path) in enumerate(runs):
    rows = [r for r in csv.DictReader(open(path)) if int(r['block']) > SKIP]
    x = [float(r['cold_found'] or 0) for r in rows]
    y = [float(r['bpt_ms'] or 0) for r in rows]
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    k = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
    r = k * sum((u - mx) ** 2 for u in x) ** .5 / sum((v - my) ** 2 for v in y) ** .5
    a.scatter(x, y, s=7, color=C[i], alpha=0.35, linewidths=0)
    xm = max(x)
    a.plot([0, xm], [my - k * mx, my - k * mx + k * xm], color=C[i], lw=2,
           label=f'{name}: {k:.2f} ms per read + {my - k * mx:.0f} ms, r = {r:.2f}')
    p = {q: pct(x, q) for q in (.5, .9, .99)}
    b.hist(x, bins=range(0, int(xm) + 25, 25), color=C[i], alpha=0.55 if i else 0.8, edgecolor=SURF, lw=0.3,
           label=f'{name}: p50 {p[.5]:.0f}, p90 {p[.9]:.0f}, p99 {p[.99]:.0f}, max {xm:.0f}')
a.set_xlabel('cold reads (HDD commitment files) per block', color=INK2)
a.set_ylabel('block processing time, ms', color=INK2)
a.set_title('Block processing time vs HDD-file reads', loc='left', fontsize=11, color=INK)
a.legend(frameon=False, fontsize=8.5, loc='upper left')
a.set_ylim(0)
a.set_xlim(0)
b.set_yscale('log')
b.set_xlabel('cold reads (HDD commitment files) per block', color=INK2)
b.set_ylabel('blocks (log scale)', color=INK2)
if len(runs) > 1:
    b.set_title('Distribution of HDD-file reads per block', loc='left', fontsize=11, color=INK)
    b.legend(frameon=False, fontsize=8.5, loc='upper right')
else:
    b.set_title(f'Distribution of HDD-file reads per block\np50 {p[.5]:.0f}, p90 {p[.9]:.0f}, p99 {p[.99]:.0f}, max {xm:.0f}',
                loc='left', fontsize=11, color=INK)
b.set_xlim(0)
fig.suptitle('6mo lookback, M=128 (~27 d), at W: blocks 25,400,051..25,410,000, gate + 64 workers', x=0.06, y=1.04, ha='left', fontsize=12, color=INK)
fig.text(0.06, -0.03, 'read = a cold probe (lookup that missed the SSD files) that passed the SSD index filter and reads the HDD file; ~90 % go to the disk.',
         fontsize=8, color=INK2)
fig.savefig(out, dpi=130, bbox_inches='tight', facecolor=SURF)
b.remove()
a.set_subplotspec(fig.add_gridspec(1, 1)[0, 0])
fig.set_size_inches(7.5, 5)
fig.savefig(out.rsplit('.', 1)[0] + '_scatter.png', dpi=130, bbox_inches='tight', facecolor=SURF)
