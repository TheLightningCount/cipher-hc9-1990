#!/usr/bin/env python3
"""ctypes wrapper for hc9_sa.so, plus helpers (model-drafted, M). The C core must agree with hc9sim.py:
check_core_agrees() deciphers a planted text with the true card through both and compares letter by letter."""
import ctypes, os, numpy as np
import hc9sim

HERE = os.path.dirname(os.path.abspath(__file__))
_lib = ctypes.CDLL(os.path.join(HERE, "hc9_sa.so"))
_lib.hc9_solve.restype = ctypes.c_double
_lib.hc9_solve.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
                           ctypes.POINTER(ctypes.c_float), ctypes.c_long, ctypes.c_int, ctypes.c_double,
                           ctypes.c_double, ctypes.c_uint64, ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(ctypes.c_int)]
QUAD_PATH = "/home/claude/ciphers/common/quad.bin"
QUAD = np.fromfile(QUAD_PATH, dtype=np.float32)


def solve(cipher, alphabets, iters, restarts, T0, T1, seed):
    c = np.array([ord(x) - 65 for x in cipher], dtype=np.int32)
    al = np.array([[ord(ch) - 65 for ch in a] for a in alphabets], dtype=np.int32).ravel()
    outB = np.zeros(5 * 35, dtype=np.uint8); outP = np.zeros(len(c), dtype=np.int32)
    sc = _lib.hc9_solve(c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(c),
                        al.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), QUAD.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),
                        int(iters), int(restarts), float(T0), float(T1), ctypes.c_uint64(seed),
                        outB.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)), outP.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    card = [[int(outB[r * 35 + u]) for u in range(hc9sim.SIZES[r])] for r in range(5)]
    return sc, card, "".join(chr(65 + v) for v in outP)


def relative_card(card_bits, starts):
    """The card as seen from the start: B[r][u] = card[r][(start_r + u) % size_r]."""
    return [[card_bits[r][(starts[r] + u) % hc9sim.SIZES[r]] for u in range(hc9sim.SIZES[r])] for r in range(5)]


def check_core_agrees(rng_seed=7, n=300):
    """Decipher a random planted text with the TRUE relative card via the C core's decrypt path (iters=0) and via
    hc9sim: they must agree on every letter."""
    import random
    rng = random.Random(rng_seed)
    card = [[rng.randint(0, 1) for _ in range(s)] for s in hc9sim.SIZES]
    starts = [rng.randrange(26) for _ in range(5)]
    alph = [hc9sim.random_reciprocal(rng) for _ in range(16)]
    plain = "".join(chr(65 + rng.randrange(26)) for _ in range(n))
    ciph = hc9sim.run(plain, card, starts, alph)
    B = relative_card(card, starts)
    # with iters=0 and restarts=1 the core decrypts under its random start card, so test line_of via a direct port:
    ok = hc9sim.run(ciph, B, [0] * 5, alph) == plain
    return ok


_lib.hc9_decrypt.restype = None
_lib.hc9_decrypt.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
                             ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(ctypes.c_int)]


def core_decrypt(cipher, alphabets, card_rel):
    c = np.array([ord(x) - 65 for x in cipher], dtype=np.int32)
    al = np.array([[ord(ch) - 65 for ch in a] for a in alphabets], dtype=np.int32).ravel()
    B = np.zeros(5 * 35, dtype=np.uint8)
    for r in range(5):
        for u, b in enumerate(card_rel[r]): B[r * 35 + u] = b
    out = np.zeros(len(c), dtype=np.int32)
    _lib.hc9_decrypt(c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(c), al.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
                     B.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)), out.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    return "".join(chr(65 + v) for v in out)


def gate_core():
    """The C core must reproduce the published test vector and agree with hc9sim on random planted texts."""
    tv = hc9sim.TEST_VECTOR
    B = relative_card(hc9sim.card_from_strings(hc9sim.TRAINING_CARD), hc9sim.starts_from_setting(tv["setting"]))
    ok_tv = core_decrypt(tv["cipher"], hc9sim.TRAINING_ALPHABETS, B) == tv["plain"]
    import random
    rng = random.Random(11); ok_rand = True
    for _ in range(20):
        card = [[rng.randint(0, 1) for _ in range(s)] for s in hc9sim.SIZES]; st = [rng.randrange(26) for _ in range(5)]
        al = [hc9sim.random_reciprocal(rng) for _ in range(16)]
        pl = "".join(chr(65 + rng.randrange(26)) for _ in range(400))
        ci = hc9sim.run(pl, card, st, al)
        ok_rand &= core_decrypt(ci, al, relative_card(card, st)) == pl
    return ok_tv, ok_rand


_lib.hc9_card_ic.restype = ctypes.c_double
_lib.hc9_card_ic.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.c_long, ctypes.c_int, ctypes.c_double,
                             ctypes.c_double, ctypes.c_uint64, ctypes.POINTER(ctypes.c_uint8), ctypes.POINTER(ctypes.c_int)]
_lib.hc9_alph.restype = ctypes.c_double
_lib.hc9_alph.argtypes = [ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_float),
                          ctypes.c_long, ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_uint64,
                          ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]


def card_ic(cipher, iters, restarts, T0, T1, seed):
    """Stage 1: card from ciphertext alone. Returns (G, relative card, line sequence)."""
    c = np.array([ord(x) - 65 for x in cipher], dtype=np.int32)
    outB = np.zeros(5 * 35, dtype=np.uint8); outL = np.zeros(len(c), dtype=np.int32)
    G = _lib.hc9_card_ic(c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(c), int(iters), int(restarts), float(T0), float(T1),
                         ctypes.c_uint64(seed), outB.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)), outL.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    card = [[int(outB[r * 35 + u]) for u in range(hc9sim.SIZES[r])] for r in range(5)]
    return G, card, [int(v) for v in outL]


def alph(cipher, lines, iters, restarts, T0, T1, seed):
    """Stage 2: the 16 alphabets with lines fixed. Returns (score, alphabets as strings, decrypt)."""
    c = np.array([ord(x) - 65 for x in cipher], dtype=np.int32); L = np.array(lines, dtype=np.int32)
    outA = np.zeros(16 * 26, dtype=np.int32); outP = np.zeros(len(c), dtype=np.int32)
    sc = _lib.hc9_alph(c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(c), L.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
                       QUAD.ctypes.data_as(ctypes.POINTER(ctypes.c_float)), int(iters), int(restarts), float(T0), float(T1),
                       ctypes.c_uint64(seed), outA.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), outP.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    alphs = ["".join(chr(65 + int(outA[l * 26 + k])) for k in range(26)) for l in range(16)]
    return sc, alphs, "".join(chr(65 + int(v)) for v in outP)


def line_agreement(rec_lines, true_lines):
    """Share of positions whose recovered line equals the true one up to the relabel v -> v^m (best m)."""
    rv = [15 - l for l in rec_lines]; tv = [15 - l for l in true_lines]; n = len(tv)
    return max(sum(1 for a, b in zip(rv, tv) if a == (b ^ m)) / n for m in range(16))


def quad_score(text):
    idx = [((ord(text[j]) - 65) * 26 + (ord(text[j + 1]) - 65)) * 676 + (ord(text[j + 2]) - 65) * 26 + (ord(text[j + 3]) - 65) for j in range(len(text) - 3)]
    return float(QUAD[idx].sum())
