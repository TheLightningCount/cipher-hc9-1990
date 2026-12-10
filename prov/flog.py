#!/usr/bin/env python3
"""Fetch log v2: one JSON line per fetch, timed and hashed as made.
Usage: flog.py <tool> <target> <utc_before> <utc_after> <status> <notes-file-or-text>
The 'returned' text is what reached this chat (a WebFetch summary, a search result list, or bytes for curl); its SHA-256 is recorded."""
import json, sys, hashlib, os, datetime
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FETCHLOG_hc9_v2.jsonl')
tool, target, t0, t1, status, notes = sys.argv[1:7]
txt = open(notes, encoding='utf-8').read() if os.path.exists(notes) else notes
rec = {"logged_utc": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ'),
       "tool": tool, "target": target, "utc_before": t0, "utc_after": t1, "status": status,
       "returned_sha256": hashlib.sha256(txt.encode('utf-8')).hexdigest(), "returned": txt}
open(L, 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n')
print(f"logged {tool} {target[:70]} -> {status} sha {rec['returned_sha256'][:12]}")
