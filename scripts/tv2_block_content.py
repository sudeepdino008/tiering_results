#!/usr/bin/env python3
"""Block content for slow vs reference blocks: gas, txs, the txs that touch the top storage contract (BAL index = tx index + 1),
their target and selector. Reads blocks from a local rpcdaemon.
usage: tv2_block_content.py <rp_diag_blocks.csv> <bal_blocks.json> <rpc url> <out.json>"""
import csv, json, statistics as st, sys, urllib.request

diag_csv, bal_json, url, out = sys.argv[1:5]
rows = {int(r['block']): r for r in csv.DictReader(open(diag_csv))}
bal = {int(k): v for k, v in json.load(open(bal_json)).items()}
bpt = {b: float(r['bpt_ms']) for b, r in rows.items()}


def block(n):
    req = json.dumps({'jsonrpc': '2.0', 'id': 1, 'method': 'eth_getBlockByNumber', 'params': [hex(n), True]}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request(url, req, {'Content-Type': 'application/json'}), timeout=60))['result']


def describe(n):
    b, s = block(n), bal[n]
    txs = b['transactions']
    top = s['top'][0]
    hot = [txs[i - 1] for i in top['balidx'] if 1 <= i <= len(txs)]
    return {'block': n, 'bpt_ms': bpt[n], 'gas_used': int(b['gasUsed'], 16), 'txs': len(txs), 'bal_accounts': s['accounts'],
            'slots_written': s['slots_written'], 'slots_read': s['slots_read'], 'cold_reads': int(rows[n]['cold_n']),
            'cold_found': int(rows[n]['cold_found']), 'top_storage_contract': top['addr'], 'top_sw': top['sw'], 'top_sr': top['sr'],
            'top_txs': [{'idx': int(t['transactionIndex'], 16), 'to': t['to'], 'selector': t['input'][:10], 'gas_limit': int(t['gas'], 16),
                         'from': t['from']} for t in hot]}


slow = sorted(rows, key=lambda b: -bpt[b])[:15]
by_time = sorted(rows, key=lambda b: bpt[b])
p50 = by_time[len(by_time) // 2 - 5:len(by_time) // 2 + 5]
gas = {b: float(rows[b]['mgas_s']) * bpt[b] / 1000 for b in rows}
heavy_fast = sorted((b for b in rows if gas[b] > 40 and bpt[b] < 300), key=lambda b: -gas[b])[:10]
res = {g: [describe(b) for b in bs] for g, bs in (('slow', slow), ('p50', p50), ('heavy_fast', heavy_fast))}
json.dump(res, open(out, 'w'), indent=1)
for g, ds in res.items():
    print(f"{g}: n={len(ds)} bpt p50={st.median(d['bpt_ms'] for d in ds):.0f} gas p50={st.median(d['gas_used'] for d in ds)/1e6:.1f}M "
          f"txs p50={st.median(d['txs'] for d in ds)} accounts p50={st.median(d['bal_accounts'] for d in ds)} "
          f"slots_w p50={st.median(d['slots_written'] for d in ds)} cold found p50={st.median(d['cold_found'] for d in ds)}")
    for d in ds[:15]:
        t = d['top_txs']
        print(f"  {d['block']} {d['bpt_ms']:.0f}ms gas={d['gas_used']/1e6:.1f}M txs={d['txs']} accts={d['bal_accounts']} top={d['top_storage_contract'][:10]} sw={d['top_sw']} "
              f"via {len(t)} txs: {sorted({(x['to'] or 'create')[:10] + ':' + x['selector'] for x in t})} gaslim={sum(x['gas_limit'] for x in t)/1e6:.1f}M")
