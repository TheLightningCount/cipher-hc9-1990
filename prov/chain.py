#!/usr/bin/env python3
"""Append-only hash chain for the HC-9 target (model-drafted).
Each entry: {n, utc, kind, what, sha256 (of the object entered, or null), prev}; head_n = SHA-256(prev_head || canonical JSON of the entry).
Usage: chain.py add <kind> <what> [<file-or-hash>]   |   chain.py verify"""
import json, sys, hashlib, datetime, os
CH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'chain', 'CHAIN_hc9.jsonl')
def canon(d): return json.dumps(d, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
def load():
    return [json.loads(l) for l in open(CH)] if os.path.exists(CH) else []
def head_of(entries):
    h = '0' * 64
    for e in entries:
        body = {k: e[k] for k in ('n', 'utc', 'kind', 'what', 'sha256', 'prev')}
        if body['prev'] != h: raise SystemExit(f"BROKEN at entry {e['n']}: prev {body['prev'][:12]} != head {h[:12]}")
        h = hashlib.sha256(h.encode() + canon(body)).hexdigest()
        if e['head'] != h: raise SystemExit(f"BROKEN at entry {e['n']}: stored head mismatch")
    return h
def add(kind, what, obj=None):
    entries = load(); prev = head_of(entries)
    sha = None
    if obj:
        sha = hashlib.sha256(open(obj, 'rb').read()).hexdigest() if os.path.exists(obj) else obj
    body = {'n': len(entries) + 1, 'utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ'),
            'kind': kind, 'what': what, 'sha256': sha, 'prev': prev}
    body['head'] = hashlib.sha256(prev.encode() + canon({k: body[k] for k in ('n','utc','kind','what','sha256','prev')})).hexdigest()
    with open(CH, 'a') as f: f.write(json.dumps(body, ensure_ascii=False) + '\n')
    open(os.path.join(os.path.dirname(CH), 'HEAD'), 'w').write(f"{body['n']} {body['head']}\n")
    print(f"entry {body['n']}  {body['utc']}  {kind:10s} head {body['head']}")
if __name__ == '__main__':
    if sys.argv[1] == 'verify': e = load(); print(f"chain OK: {len(e)} entries, head {head_of(e)}")
    elif sys.argv[1] == 'add': add(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
