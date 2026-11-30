#!/usr/bin/env python3
"""Per-block BAL content from the offline BAL store: accounts, storage slots written / read, top accounts by slots.
usage: tv2_bal_blocks.py <store dir> <from> <to> <out.json>   |   --selftest"""
import json, mmap, struct, sys


def rlp(b, i=0):
    """Decode one RLP item at b[i:]; return (item, next offset). Lists become python lists, strings bytes."""
    p = b[i]
    if p < 0x80:
        return b[i:i + 1], i + 1
    if p < 0xb8:
        n = p - 0x80
        return b[i + 1:i + 1 + n], i + 1 + n
    if p < 0xc0:
        ll = p - 0xb7
        n = int.from_bytes(b[i + 1:i + 1 + ll], 'big')
        return b[i + 1 + ll:i + 1 + ll + n], i + 1 + ll + n
    if p < 0xf8:
        n, s = p - 0xc0, i + 1
    else:
        ll = p - 0xf7
        n, s = int.from_bytes(b[i + 1:i + 1 + ll], 'big'), i + 1 + ll
    out, j = [], s
    while j < s + n:
        x, j = rlp(b, j)
        out.append(x)
    return out, s + n


def block_summary(payload):
    bal, _ = rlp(payload)
    accs = []
    for a in bal:
        addr, sc, sr, bc, nc, cc = a[:6]
        txs = {int.from_bytes(c[0], 'big') for s in sc for c in s[1]} | {int.from_bytes(c[0], 'big') for c in bc + nc + cc}
        accs.append({'addr': '0x' + bytes(addr).hex(), 'sw': len(sc), 'sr': len(sr), 'writes': sum(len(s[1]) for s in sc), 'txs': len(txs),
                     'code': len(cc) > 0, 'balidx': sorted(txs)[:20]})
    accs.sort(key=lambda x: -(x['sw'] + x['sr']))
    return {'accounts': len(accs), 'slots_written': sum(x['sw'] for x in accs), 'slots_read': sum(x['sr'] for x in accs),
            'accounts_with_storage': sum(1 for x in accs if x['sw'] + x['sr'] > 0), 'top': accs[:10]}


def read_store(d, lo, hi):
    with open(d + '/temp-bal.v1.idx', 'rb') as f:
        idx = f.read()
    first = struct.unpack_from('<Q', idx, 8)[0]
    with open(d + '/temp-bal.v1.log', 'rb') as f:
        m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        for b in range(lo, hi + 1):
            off = struct.unpack_from('<Q', idx, 16 + 8 * (b - first))[0]
            assert off and struct.unpack_from('<Q', m, off)[0] == b, b
            ln = struct.unpack_from('<I', m, off + 40)[0]
            yield b, bytes(m[off + 44:off + 44 + ln])


def selftest():
    def enc(x):
        if isinstance(x, list):
            body = b''.join(enc(y) for y in x)
            return (bytes([0xc0 + len(body)]) if len(body) < 56 else bytes([0xf8, len(body)])) + body
        if len(x) == 1 and x[0] < 0x80:
            return x
        return bytes([0x80 + len(x)]) + x
    a1 = [b'\x11' * 20, [[b'\x01', [[b'\x01', b'\x05']]], [b'\x02', [[b'\x02', b'\x06'], [b'\x03', b'\x07']]]], [b'\x03'], [[b'\x01', b'\x09']], [], []]
    a2 = [b'\x22' * 20, [], [], [[b'\x04', b'\x01']], [[b'\x04', b'\x01']], []]
    s = block_summary(enc([a1, a2]))
    assert s['accounts'] == 2 and s['slots_written'] == 2 and s['slots_read'] == 1, s
    assert s['top'][0] == {'addr': '0x' + '11' * 20, 'sw': 2, 'sr': 1, 'writes': 3, 'txs': 3, 'code': False, 'balidx': [1, 2, 3]}, s['top'][0]
    assert s['top'][1]['txs'] == 1
    print('selftest ok')


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        selftest()
        sys.exit()
    d, lo, hi, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    json.dump({b: block_summary(p) for b, p in read_store(d, lo, hi)}, open(out, 'w'))
