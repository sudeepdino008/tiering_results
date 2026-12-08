"""Worst-case curve: block processing time vs cold reads, per-bin p50 / p95 / max, and a p95 line (least squares through the bin p95s, weighted by n).
usage: bpt_worst_case.py <out.png> <blocks.csv> [title suffix]"""
import csv, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

INK, INK2, GRID, SURF = '#0b0b0b', '#52514e', '#e6e5e0', '#fcfcfb'
out, path = sys.argv[1], sys.argv[2]
suffix = sys.argv[3] if len(sys.argv) > 3 else ''
rows = [r for r in csv.DictReader(open(path)) if int(r['block']) > 25400050]
x = np.array([float(r['cold_found'] or 0) for r in rows]); y = np.array([float(r['bpt_ms']) for r in rows])
edges = [0, 10, 25, 50, 100, 200, 300, 400, 600, 800, 1200, 1600]
bins = []
for lo, hi in zip(edges, edges[1:]):
    m = (x >= lo) & (x < hi)
    if m.sum() >= 3:
        bins.append((np.median(x[m]), m.sum(), np.median(y[m]), np.percentile(y[m], 95), y[m].max()))
bx, bn, b50, b95, bmax = map(np.array, zip(*bins))
w = np.sqrt(bn)
k95, c95 = np.polyfit(bx, b95, 1, w=w)
fig, ax = plt.subplots(figsize=(9, 5.5), facecolor=SURF)
ax.set_facecolor(SURF)
ax.scatter(x, y, s=6, color='#9a9a9a', alpha=0.3, linewidths=0, label=f'blocks (n = {len(x):,})')
ax.plot(bx, b50, '-o', color='#257de0', lw=2, ms=5, label='per-bin p50')
ax.plot(bx, b95, '-o', color='#f47230', lw=2, ms=5, label='per-bin p95')
ax.plot(bx, bmax, '-o', color='#c62828', lw=2, ms=5, label='per-bin max')
xm = bx.max() * 1.05
ax.plot([0, xm], [c95, c95 + k95 * xm], '--', color='#f47230', lw=1.5, label=f'p95 line: {k95:.2f} ms per read + {c95:.0f} ms')
for s in ('top', 'right'):
    ax.spines[s].set_visible(False)
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.set_xlim(0); ax.set_ylim(0)
ax.set_xlabel('cold reads (HDD commitment files) per block', color=INK2)
ax.set_ylabel('block processing time, ms', color=INK2)
ax.set_title('Worst case: block processing time vs cold reads' + suffix, loc='left', fontsize=11, color=INK)
ax.legend(frameon=False, fontsize=8.5, loc='upper left')
fig.text(0.01, 0.005, 'bins: 0-10, 10-25, 25-50, 50-100, 100-200, 200-300, 300-400, 400-600, 600-800, 800-1200, 1200-1600 reads; lines fitted through the bin values, weighted by sqrt(n)', fontsize=7.5, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(out, dpi=130, facecolor=SURF)
print('bin  x_med  n  p50  p95  max')
for b in bins: print('  %5.0f %5d %6.0f %6.0f %6.0f' % b)
print(f'p95 line {k95:.2f} ms/read + {c95:.0f}')
