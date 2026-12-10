# Mobile maker chat, 10 Dec 2026. Model on record: claude-opus-5-5. A dated check, made AFTER Kruh's 1991
# answer was known: it can confirm the recovery, not solve. Compares the recovered alphabet cells of
# results/RESULTS_hc9_real_v3.json with the alphabet sheets printed in Deavours & Kruh 1989 (Figures 5
# and 11), transcribed by eye. Prints counts and hashes only, never the journal's letters.
# Usage: python3 -I this.py REPO_DIR SHEET_FIG5.txt SHEET_FIG11.txt KRUH1991_OCR_p176.txt
import hashlib, json, os, re, sys
D, F5, F11, K = sys.argv[1:5]
SZ, W = (29, 31, 33, 34, 35), (1, 2, 4, 8)
res = json.load(open(os.path.join(D, "results", "RESULTS_hc9_real_v3.json")))
sol = res["solution"]
card = [[int(c) for c in r] for r in sol["card"]]
alph = [[ord(c) - 65 for c in r] for r in sol["alphabets"]]
known = [[c == "1" for c in r] for r in sol["known_mask"]]
rd = lambda n: "".join(open(os.path.join(D, "source", n)).read().split())
P1, C1, C2 = rd("msg1_plain.txt"), rd("msg1_cipher.txt"), rd("msg2_cipher.txt")
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()

def sheet(path):
    rows = [l.split() for l in open(path) if l.strip()]
    tab = []
    for r in rows:
        # Each printed row is a 26-letter strip read under the ordered alphabet A-Z, as the article's BASIC
        # program reads A$(i); the two-letter groups are only spacing. Every strip must be reciprocal.
        s = "".join(r)
        m = [ord(c) - 65 for c in s]
        assert len(m) == 26 and sorted(m) == list(range(26)) and all(m[m[x]] == x for x in range(26)), r
        tab.append(m)
    assert len(tab) == 16
    return tab, sha("\n".join("".join(r) for r in rows) + "\n")

def line(start, i):
    b = [card[r][(start[r] + i + 1) % SZ[r]] for r in range(5)]
    return 15 - sum(W[k] * (b[k] ^ b[k + 1]) for k in range(4))

print("known cells in the sealed result:", sum(map(sum, known)))
best = None
for name, path in (("Figure 5", F5), ("Figure 11", F11)):
    tab, h = sheet(path)
    full = [[s for s in range(16) if all(alph[l][x] == tab[s][x] for x in range(26) if known[l][x])] for l in range(16)]
    agree_best = sum(max(sum(alph[l][x] == tab[s][x] for x in range(26) if known[l][x]) for s in range(16)) for l in range(16))
    print(f"{name}: transcription sha256 {h}")
    print(f"  drum lines whose known cells all match one sheet row: {sum(len(f) == 1 for f in full)} of 16; "
          f"lines matching no row: {sum(len(f) == 0 for f in full)}; best-row agreement on known cells: {agree_best} of 258")
    if all(len(f) == 1 for f in full):
        mp = [f[0] for f in full]
        best = (name, tab, mp)
        print("  line -> sheet row:", mp, "| a permutation:", sorted(mp) == list(range(16)),
              "| row = 15 - line:", mp == [15 - l for l in range(16)], "| row = line:", mp == list(range(16)))
if best:
    name, tab, mp = best
    A = [tab[mp[l]] for l in range(16)]
    ok1 = sum(A[line((0,) * 5, i)][ord(p) - 65] == ord(c) - 65 for i, (p, c) in enumerate(zip(P1, C1)))
    print(f"with {name} filling every cell: message 1 re-enciphers {ok1} of {len(C1)}")
    st = [ord(c) - 65 for c in sol["msg2_start"]]
    dec = "".join(chr(A[line(st, i)][ord(c) - 65] + 65) for i, c in enumerate(C2))
    mk = sol["msg2_decrypt"]
    kn = [known[line(st, i)][ord(c) - 65] for i, c in enumerate(C2)]
    print(f"message 2 at {sol['msg2_start']}: agrees with the sealed decrypt at its {sum(kn)} known-cell letters: "
          f"{sum(dec[i] == mk[i] for i in range(len(C2)) if kn[i])}")
    kt = open(K).read()
    printed = "".join(c for c in re.search(r"plaintext is:(.*?)The article on Chaocipher", kt, re.S).group(1).upper() if "A" <= c <= "Z")
    print(f"message 2 decrypted in full by machine: {len(dec)} letters; agree with Kruh 1991 p. 176: "
          f"{sum(a == b for a, b in zip(dec, printed))} of {len(printed)}")
    print("sha256 of the full machine decrypt:", sha(dec))
    print("sha256 of Kruh's printed letters:   ", sha(printed))
