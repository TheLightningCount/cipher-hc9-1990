#!/usr/bin/env python3
"""Labeled gap-fill for message 2 (model-drafted, M). Reads RESULTS_hc9_real_v3.json. The card, start, and the
alphabet cells OBSERVED in message 1 are fixed ground truth. Only the UNOBSERVED involution pairs are completed, by
SA maximizing message 2's quadgram score, constrained to valid involutions. Output marks observed cells UPPER and
filled cells lower, so machine output and reconstruction are never confused. Does not touch message 1's re-encipher."""
import sys, json, random, math, os
sys.path.insert(0,'.'); import kp_core as k
R=json.load(open("RESULTS_hc9_real_v3.json"))
sol=R["solution"]
if not isinstance(sol,dict): print("no solution to polish"); sys.exit(0)
wrev=sol["wrev"]; card=[[int(c) for c in row] for row in sol["card"]]
C2="".join(open("/home/claude/ciphers/hc9/source/msg2_cipher.txt").read().split())
alph=[[ord(ch)-65 for ch in a] for a in sol["alphabets"]]
known=[[c=='1' for c in row] for row in sol["known_mask"]]
start=[ord(c)-65 for c in sol["msg2_start"]]
# lines for msg2 under recovered card and start
lines=[k.line_of(card,[(start[r]+i+1)%k.SZ[r] for r in range(5)],wrev) for i in range(len(C2))]
QUAD=k.QUAD
def score(dec):
    idx=[((ord(dec[j])-65)*26+(ord(dec[j+1])-65))*676+(ord(dec[j+2])-65)*26+(ord(dec[j+3])-65) for j in range(len(dec)-3)]
    return float(QUAD[idx].sum())
def decode(al): return "".join(chr(65+al[lines[i]][ord(C2[i])-65]) for i in range(len(C2)))
raw=decode(alph)
# unobserved free pairs per line
rng=random.Random(12345)
def unknown_letters(l): return [x for x in range(26) if not known[l][x]]
cur=[row[:] for row in alph]; best=[row[:] for row in cur]; bestsc=score(decode(cur)); scur=bestsc
T=4.0
for it in range(200000):
    T=4.0*math.exp(math.log(0.05/4.0)*(it%40001)/40001)
    l=rng.randrange(16); free=unknown_letters(l)
    if len(free)<2: continue
    a=rng.choice(free); b=cur[l][a]
    if b==a or known[l][a]: continue
    x=rng.choice(free)
    if x in (a,b) or known[l][x]: continue
    y=cur[l][x]
    na=cur[l][:]
    # swap partners: (a-b),(x-y) -> (a-x),(b-y)
    na[a]=x; na[x]=a; na[b]=y; na[y]=b
    old=cur[l]; cur[l]=na; ns=score(decode(cur)); d=ns-scur
    if d>=0 or rng.random()<math.exp(d/T):
        scur=ns
        if scur>bestsc: bestsc=scur; best=[row[:] for row in cur]
    else: cur[l]=old
final=decode(best)
marked="".join(final[i] if known[lines[i]][ord(C2[i])-65] else final[i].lower() for i in range(len(C2)))
obs=sum(known[lines[i]][ord(C2[i])-65] for i in range(len(C2)))
out=dict(start=sol["msg2_start"],observed_letters=obs,total=len(C2),
         raw_decrypt_obs_cells_only="".join(raw[i] if known[lines[i]][ord(C2[i])-65] else '.' for i in range(len(C2))),
         filled_decrypt=final, marked=marked, filled_score_per_letter=round(bestsc/(len(C2)-3),3))
json.dump(out,open("MSG2_filled_v3.json","w"),indent=1)
print("observed",obs,"/",len(C2)); print("raw (obs cells only):"); print(out["raw_decrypt_obs_cells_only"])
print("filled (UPPER=machine, lower=reconstruction):"); print(marked)
