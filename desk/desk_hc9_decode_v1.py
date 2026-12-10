#!/usr/bin/env python3
"""desk_hc9_decode_v1.py HC9_DIR
Gegenstand audit desk, 9 Dec 2026. Model on record: claude-opus-5-5 (configured; read from this chat's log).
A second decoder for the HC-9 result, written by the desk from the model as the sealed plan states it (five wheels
29/31/33/34/35, all step once per letter; four adjacent wheel-bit pairs XORed with weights 1,2,4,8; line = 15 - v;
16 reciprocal alphabets). It uses none of the maker's code. From RESULTS_hc9_real_v3.json it takes the card, the 16
alphabets and the known-cell mask, and checks:
  1. each alphabet is an involution;
  2. message 1 (start AAAAA) re-enciphers from its plaintext to its ciphertext, letter by letter;
  3. message 2 at the reported start decrypts to the reported text, and how many of its letters fall in known cells;
  4. the run's recorded input hashes against the source files.
Reads only; prints. Standard library; run with python3 -I."""
import hashlib, json, os, sys

D = sys.argv[1]
SZ = (29, 31, 33, 34, 35)
W = (1, 2, 4, 8)  # wrev 0


def rd(name):
    return "".join(open(os.path.join(D, "source", name), encoding="utf-8").read().split())


res = json.load(open(os.path.join(D, "solve", "RESULTS_hc9_real_v3.json"), encoding="utf-8"))
sol = res["solution"]
card = [[int(ch) for ch in row] for row in sol["card"]]
alph = [[ord(ch) - 65 for ch in row] for row in sol["alphabets"]]
known = [[ch == "1" for ch in row] for row in sol["known_mask"]]
assert [len(r) for r in card] == list(SZ), [len(r) for r in card]
assert sol["wrev"] == 0


def line(start, i):
    b = [card[r][(start[r] + i + 1) % SZ[r]] for r in range(5)]
    v = sum(W[k] * (b[k] ^ b[k + 1]) for k in range(4))
    return 15 - v


inv = sum(1 for l in range(16) for x in range(26) if alph[l][alph[l][x]] == x)
print("alphabets: %d of 416 cells reciprocal; known cells %d" % (inv, sum(map(sum, known))))

P1, C1, C2 = rd("msg1_plain.txt"), rd("msg1_cipher.txt"), rd("msg2_cipher.txt")
print("lengths: msg1 plain %d, msg1 cipher %d, msg2 cipher %d" % (len(P1), len(C1), len(C2)))
ok = sum(1 for i, (p, c) in enumerate(zip(P1, C1)) if alph[line((0,) * 5, i)][ord(p) - 65] == ord(c) - 65)
print("message 1 re-enciphers at AAAAA: %d of %d" % (ok, len(C1)))

st = [ord(ch) - 65 for ch in sol["msg2_start"]]
out, nk = [], 0
for i, c in enumerate(C2):
    l = line(st, i)
    x = ord(c) - 65
    out.append(chr(alph[l][x] + 65))
    nk += known[l][x]
dec = "".join(out)
print("message 2 at %s: decrypt equals the reported one: %s; letters in known cells: %d of %d"
      % (sol["msg2_start"], dec == sol["msg2_decrypt"], nk, len(C2)))

sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
inp = res["inputs"]
print("recorded input hashes hold: msg1 plain %s, msg1 cipher %s, msg2 cipher %s"
      % (sha(P1) == inp["msg1_plain_sha"], sha(C1) == inp["msg1_cipher_sha"], sha(C2) == inp["msg2_cipher_sha"]))
