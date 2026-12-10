#!/usr/bin/env python3
"""HC-9 simulator (model-drafted, M). Readable reference; the solver's C core must agree with it.

Conventions, as in N. Tsakonas's simulator (github.com/ntsakonas/HC-9-Cipher-Machine-Simulator @ e58911d4):
  - five wheels of 29, 31, 33, 34, 35 positions; start positions are letters A=0 .. Z=25;
  - for each letter: first every wheel advances one position, then the alphabet is computed, then the letter is mapped;
  - bit of wheel r = card[r][position]; value v = sum_k w[k] * (bit[k] XOR bit[k+1]), w = (1, 2, 4, 8) for the pairs
    (1-2, 2-3, 3-4, 4-5); alphabet index (0-based) = 15 - v;
  - each of the 16 alphabets is reciprocal, so enciphering and deciphering are the same operation.
OPEN CONVENTION (logged doubt): Jerry Proc's page gives the 29/31 pair weight 8, not 1. This matters for the real
challenge only (the 1989/1990 papers decide); for made-up data any consistent convention is equivalent.

The training card (TOTAL-UTB NR2) and the 16 training alphabets (TOTAL-UTB) are copied from that repository:
  KeyCard.java       sha256 1269e199c31239c4a1898e94b73f950422a2e1bff154d7d2cf257e027a5a2850
  AlphabetWheel.java sha256 2157fac61a02b16bb7d55743c044f342127c47ee687250a721bef01ba23e88ef
The test vector is from its README (sha256 d66b233c739cffaa364a9c91adb75344f2f9aef71177a910341fb297e0879c4a)."""
import random

SIZES = (29, 31, 33, 34, 35)
WEIGHTS = (1, 2, 4, 8)

TRAINING_CARD = (
    "01111001010011110010000101101",
    "1001101101101110100110000001100",
    "100100010011111010100101100011111",
    "0010001111101001101111101010110011",
    "01110011100101011000010000001111110",
)
TRAINING_ALPHABETS = (
    "KGTQFEBJXHAPUVRLDOZCMNYIWS", "JUDCGZEXLATINMWSRQPKBYOHVF", "ZOEJCWKVYDGNXLBRSPQUTHFMIA",
    "WCBEDSYLZKJHOTMQPVFNXRAUGI", "GXFKPCALWSDHNMYEUVJZQRIBOT", "CTAFODUQZXVNYLEWHSRBGKPJMI",
    "HVNYLQIAGPZEOCMJFXTSWBURDK", "DIRAQXOKBZHTVSGWECNLYMPFUJ", "EZLXAKWOQVFCUTHRIPYNMJGDSB",
    "QKNVLMOXUTBEFCGSAYPJIDZHRW", "YPDCOWVNKTIURHEBZMXJLGFSAQ", "ZPOEDRINGWUYTHCBVFXMKQJSLA",
    "OPDCVXZQUMLKJTABHWYNIERFSG", "EZSVAXRTJIWQNMYULGCHPDKFOB", "SXMQWJZUTFNPCKYLDVAIHREBOG",
    "QIKSLPWJBHCEYTUFAZDNOXGVMR",
)
TEST_VECTOR = {"setting": "BLVGM",
               "plain": "MEETMETOMORROWATMIDNIGHTATTHEUSUALPLACE",
               "cipher": "FQLMJCJCCEPVBFCNYGCTBAANKIKXOOTPYCEPZOP"}


def is_reciprocal(alpha):
    return len(alpha) == 26 and all(alpha[ord(alpha[i]) - 65] == chr(65 + i) for i in range(26))


def alphabet_index_sequence(card_bits, starts, n):
    """card_bits: 5 lists of 0/1 (lengths SIZES); starts: 5 ints. Returns the 0-based alphabet index for letters 0..n-1."""
    out = []
    pos = list(starts)
    for _ in range(n):
        pos = [(pos[r] + 1) % SIZES[r] for r in range(5)]
        b = [card_bits[r][pos[r]] for r in range(5)]
        v = sum(WEIGHTS[k] * (b[k] ^ b[k + 1]) for k in range(4))
        out.append(15 - v)
    return out


def run(text, card_bits, starts, alphabets):
    """Encipher = decipher. text: uppercase letters only."""
    idx = alphabet_index_sequence(card_bits, starts, len(text))
    return "".join(alphabets[l][ord(ch) - 65] for l, ch in zip(idx, text))


def card_from_strings(rows):
    return [[1 if ch == "1" else 0 for ch in row] for row in rows]


def starts_from_setting(setting):
    return [ord(ch) - 65 for ch in setting.upper()]


def random_reciprocal(rng):
    letters = list(range(26)); rng.shuffle(letters)
    a = [0] * 26
    for i in range(0, 26, 2):
        x, y = letters[i], letters[i + 1]; a[x] = y; a[y] = x
    return "".join(chr(65 + v) for v in a)


def gate():
    """Refuse to be used unless the published test vector is reproduced exactly and all alphabets are reciprocal."""
    assert all(len(r) == s for r, s in zip(TRAINING_CARD, SIZES)), "card row lengths"
    assert all(is_reciprocal(a) for a in TRAINING_ALPHABETS), "training alphabets not reciprocal"
    card = card_from_strings(TRAINING_CARD); st = starts_from_setting(TEST_VECTOR["setting"])
    c = run(TEST_VECTOR["plain"], card, st, TRAINING_ALPHABETS)
    p = run(TEST_VECTOR["cipher"], card, st, TRAINING_ALPHABETS)
    ok = (c == TEST_VECTOR["cipher"]) and (p == TEST_VECTOR["plain"])
    return ok, c, p


if __name__ == "__main__":
    ok, c, p = gate()
    print("test vector enciphers to:", c)
    print("expected                 :", TEST_VECTOR["cipher"])
    print("deciphers back to        :", p)
    print("GATE:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)
