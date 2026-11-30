#!/usr/bin/env python3
"""Parse TV2_BLOCK_DIAG lines ([blockdiag]), the [warmBAL] stats lines and 'parallel done' of a run log into one CSV row per block.
usage: tv2_blockdiag.py <run.log> <out.csv>   |   --selftest"""
import csv, re, sys

sys.path.insert(0, '/erigon-data/tv2_scripts')
from tv2_block_processing import dur_ms, parse as parse_done

KV = re.compile(r'(\w+)=("(?:[^"\\]|\\.)*"|\S+)')
SPAN = re.compile(r'([\d.]+)ms/(\d+)@(-?\d+)-(-?\d+)')
AGG = re.compile(r'n=(\d+)(?: found=(\d+))? ms=([\d.]+)')
SPANS = ['execV3', 'blockExec', 'computeAhead', 'balEmit', 'prefetchWait', 'compute', 'fold']


def fields(line):
    return {k: v.strip('"') for k, v in KV.findall(line)}


def diag_row(f):
    r = {'block': int(f['block'])}
    for s in SPANS:
        m = SPAN.fullmatch(f.get(s, ''))
        r[s + '_ms'], r[s + '_n'], r[s + '_from'], r[s + '_to'] = (float(m[1]), int(m[2]), int(m[3]), int(m[4])) if m else ('', 0, '', '')
    for a in ['cold', 'coldDuringExec', 'coldAfterExec', 'coldAcc', 'coldSto']:
        m = AGG.fullmatch(f.get(a, ''))
        r[a + '_n'], r[a + '_ms'] = (int(m[1]), float(m[3])) if m else (0, 0.0)
        if a == 'cold':
            r['cold_found'] = int(m[2]) if m and m[2] else 0
    r['accDepth'], r['stoDepth'], r['topOwners'] = f.get('accDepth', ''), f.get('stoDepth', ''), f.get('topOwners', '')
    return r


def parse(lines):
    rows, warm = {}, {}
    for line in lines:
        if '[blockdiag]' in line:
            f = fields(line)
            if f.get('block', '0') != '0':
                rows[int(f['block'])] = diag_row(f)
        elif '[warmBAL] prefetch stats' in line:
            f = fields(line)
            warm[int(f['block'])] = {'warm_ms': dur_ms(f['elapsed']), 'warm_cancelled': f['cancelled'] == 'true', 'bal_accounts': int(f['accounts']),
                                     'trieWarm_ms': dur_ms(f.get('trieWarm', '0s')), 'perKey_ms': dur_ms(f.get('perKey', '0s'))}
    return rows, warm


def main(log, out):
    lines = open(log, errors='replace').readlines()
    rows, warm = parse(lines)
    done = parse_done(lines)
    keys = None
    with open(out, 'w', newline='') as fh:
        for b in sorted(rows):
            r = rows[b] | warm.get(b, {}) | {'bpt_ms': done.get(b, ('', ''))[0], 'mgas_s': done.get(b, ('', ''))[1]}
            if keys is None:
                keys = list(r) if b in warm else list(r) + ['warm_ms', 'warm_cancelled', 'bal_accounts', 'trieWarm_ms', 'perKey_ms']
                w = csv.DictWriter(fh, keys, restval='')
                w.writeheader()
            w.writerow(r)
    print(f'{len(rows)} blockdiag rows, {len(warm)} warmBAL rows, {len(done)} done rows -> {out}')


def selftest():
    line = ('[INFO] [11-30|07:50:00.000] [blockdiag] block=9 t0=1 execV3=100.0ms/1@0-100 blockExec=60.0ms/1@5-65 fold=20.5ms/1@66-87 '
            'cold="n=3 found=2 ms=40.0" coldDuringExec="n=1 ms=8.0" coldAfterExec="n=2 ms=32.0" coldAcc="n=1 ms=8.0" coldSto="n=2 ms=32.0" '
            'accDepth=3:1 stoDepth=2:2 topOwners=0x42:2:32.0')
    warm = '[INFO] [11-30|07:50:00.000] [warmBAL] prefetch stats block=9 elapsed=1.2s cancelled=true accounts=1200 trieWarm=900ms perKey=300ms'
    rows, w = parse([line, warm])
    r = rows[9]
    assert r['execV3_ms'] == 100.0 and r['blockExec_to'] == 65 and r['fold_from'] == 66 and r['compute_ms'] == '', r
    assert r['cold_n'] == 3 and r['cold_found'] == 2 and r['coldAfterExec_ms'] == 32.0 and r['stoDepth'] == '2:2', r
    assert w[9] == {'warm_ms': 1200.0, 'warm_cancelled': True, 'bal_accounts': 1200, 'trieWarm_ms': 900.0, 'perKey_ms': 300.0}, w
    print('selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1] == '--selftest' else main(sys.argv[1], sys.argv[2])
