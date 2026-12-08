"""Blocks whose BAL writes storage of the XEN contract (top-10 storage accounts of the BAL); filter a blocks CSV to the rest."""
import csv, json, sys
sys.path.insert(0, '/erigon-data/tv2_scripts')
from tv2_bal_blocks import read_store, block_summary
XEN = '0x06450dee7fd2fb8e39061434babcfc05599a6fb8'
store, csv_in, csv_out, lo, hi = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
xen = {}
for b, p in read_store(store, lo, hi):
    for a in block_summary(p)['top']:
        if a['addr'] == XEN and a['sw'] > 0:
            xen[b] = a['sw']
rows = list(csv.DictReader(open(csv_in)))
keep = [r for r in rows if int(r['block']) not in xen]
w = csv.DictWriter(open(csv_out, 'w'), fieldnames=rows[0].keys()); w.writeheader(); w.writerows(keep)
json.dump(xen, open(csv_out + '.xen.json', 'w'))
print(f'blocks {len(rows)}, XEN blocks {len(xen)}, kept {len(keep)}')
