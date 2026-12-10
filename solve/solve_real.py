#!/usr/bin/env python3
"""Sealed real run (plan v3-M): HC-9 known-plaintext attack on the 1990 Deavours-Kruh challenge.
Recover card+alphabets from message 1 (plaintext+ciphertext, start AAAAA), both line conventions, several seeds;
success = message 1 re-enciphers 234/234. Then brute-force message 2's 5-letter start by English quadgrams.
Writes RESULTS_hc9_real_v3.json. Reads the real messages from ../source/. Usage: solve_real.py"""
import sys, json, time, hashlib, datetime, os
sys.path.insert(0,'.'); import kp_core as k
SRC="/home/claude/ciphers/hc9/source"
def rd(f): return "".join(open(os.path.join(SRC,f)).read().split())
P1, C1, C2 = rd("msg1_plain.txt"), rd("msg1_cipher.txt"), rd("msg2_cipher.txt")
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
def shaf(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
started=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
res={"plan":"PLAN_hc9_v3M_2026-12-08.md","started_utc":started,
     "inputs":{"msg1_plain_sha":sha(P1),"msg1_cipher_sha":sha(C1),"msg2_cipher_sha":sha(C2),
               "N1":len(P1),"N2":len(C2)},
     "scripts":{f:shaf(f) for f in("kp.c","kp.so","kp_core.py","solve_real.py")},
     "quad_sha":shaf("/home/claude/ciphers/common/quad.bin")}
solution=None
for wrev in (0,1):
    for seed in range(1,13):
        t=time.time(); sc,card,sub=k.recover3(P1,C1,wrev,800000,20,2.0,0.02,seed*7919+wrev); dt=time.time()-t
        full,known=k.build_full(sub); ok1=k.verify_msg1(card,full,P1,C1,wrev)
        print(f"wrev={wrev} seed={seed}: score {sc}/234 ({dt:.0f}s) msg1ok {ok1}", flush=True)
        if sc>=234 and ok1:
            cov=sum(sum(r) for r in known)
            t=time.time(); s2,bstart,dec,_=k.brute_msg2(C2,card,full,known,wrev); bt=time.time()-t
            solution=dict(wrev=wrev,seed=seed,recover_score=sc,msg1_reenciphers=ok1,alphabet_cells_known=cov,
                          msg2_start=bstart,msg2_decrypt=dec,msg2_brute_secs=round(bt,1),
                          card=[ "".join(map(str,row)) for row in card],
                          alphabets=["".join(chr(65+full[l][x]) for x in range(26)) for l in range(16)],
                          known_mask=["".join('1' if known[l][x] else '0' for x in range(26)) for l in range(16)])
            print(f"  SOLVED wrev={wrev}: msg2 start {bstart}  cov {cov}/416"); print(f"  decrypt: {dec}")
            break
    if solution: break
res["finished_utc"]=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%fZ')
res["solution"]=solution if solution else "NOT RECOVERED (no convention/seed reached 234 and re-enciphered msg1)"
json.dump(res,open("RESULTS_hc9_real_v3.json","w"),indent=1)
print("wrote RESULTS_hc9_real_v3.json")
