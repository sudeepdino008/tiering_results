#!/erigon-data/tv2_scripts/.venv/bin/python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

series = [
    ('earlier (matrix run, c604cf14)',          [201, 1900, 5860], '#257de0'),
    ('optimized (main merge + gate + 64 workers)', [147, 883, 2466], '#f47230'),
    ('all-SSD',                                   [107, 376, 777],  '#00b894'),
]
groups = ['p50', 'p99', 'worst']
x = np.arange(len(groups)); w = 0.26
fig, ax = plt.subplots(figsize=(9, 5.2))
for i, (name, vals, col) in enumerate(series):
    bars = ax.bar(x + (i - 1) * w, vals, w * 0.92, label=name, color=col)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.06, f'{v:,} ms', ha='center', va='bottom', fontsize=9)
ax.set_yscale('log'); ax.set_ylim(60, 12000)
ax.set_yticks([100, 200, 500, 1000, 2000, 5000, 10000]); ax.set_yticklabels(['100', '200', '500', '1,000', '2,000', '5,000', '10,000'])
ax.set_xticks(x); ax.set_xticklabels(groups)
ax.set_ylabel('block processing time, ms (log scale)')
ax.set_title('Block processing time, 6mo lookback, M=128, at W (10,000 blocks)')
ax.yaxis.grid(True, color='#dddddd', linewidth=0.8); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc='upper left')
fig.tight_layout()
for ext in ('png', 'svg'): fig.savefig(f'bpt_6mo_m128_earlier_vs_optimized.{ext}', dpi=150)
