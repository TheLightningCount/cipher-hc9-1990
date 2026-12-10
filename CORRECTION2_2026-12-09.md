# Correction 2 — the sealed build IS byte-reproducible — 2026-12-09

New file beside the first correction, `CORRECTION_2026-12-09.md`, which stays as written (Project
Ciphers v2 §3: a correction is a new dated file beside what it corrects).

**This version, and what changed in it.** First written at 02:20:34Z by the maker chat (that version's
SHA-256: `ae322c4bad1001fab167fd7ba302725e8c19d6fb16152ffb3caafe8b0eca4c32`). Revised 07:09Z on
9 Dec 2026 by a second maker session (`claude-opus-5-5`, session `01L2nBPF9j5rm5CcXcdphP4r`), applying
two of the audit desk's fixes:
- **A. This is now the only second correction.** An earlier one, `CORRECTION_2_2026-12-09.md`, written
  at 01:53:40Z in an earlier pass of the maker chat, came out of the repo (its SHA-256:
  `25df31712db0319fcb6bd0dc67d736b409d6f3af6d9ce2245fe384b2b2cf4206`). What it had and this file lacked,
  its own rebuild and the file-name caveat, is folded into §3.
- **B. The quotation is corrected.** The 02:20:34Z version, and the earlier file, put in quotation marks
  words that the first correction does not contain. §1 now quotes what the first correction says.

The desk's own correction of 03:34Z, which covers both points, is
`desk/DESK_CORRECTION_pass_0137Z_and_slot_2026-12-09_0334Z.md`.

## 1. What the first correction said, and what was wrong with it

The first correction's own sentence, in its §2, is:

> They are referenced here by hash only and are **not** reconstructed, to avoid passing off a
> non-byte-identical rebuild as the original.

The stronger wording, "a rebuild would not be byte-identical, so its hash would not match", was not in
the first correction. It was in `packages/PACKAGE4_MANIFEST.md` as shipped in the 01:21Z version of this
repo, by the desk's copy of that version (the desk's correction, point 3). That manifest was rewritten at
02:20:41Z and no longer carries it.

What was wrong in both: the premise that a rebuild of package 4's `kp.so` would not be byte-identical.
It is.

## 2. The desk's rebuild and rerun

The audit desk (Gegenstand) compiled package 4's `kp.c` with gcc 13.3.0 (`-O2 -shared -fPIC -lm`) and got
the sealed `kp.so`, `115b80fb7ad5c2e7c604a9815eda9c87ff0ad0e3f4ca2dea03fa85f2a6b8d4b7`, byte for byte.
It then reran the sealed `solve_real.py` (with the sealed `kp_core.py`, the three sealed message files and
the delivered `quad.bin`) once, 01:35:57Z to 01:36:31Z on 9 Dec 2026. Every field of the solution
reproduced: card, 16 alphabets, known-cell mask, start `TRELA`, the 216-letter decrypt, 234/234,
`wrev` 0, `seed` 1. The rerun's files and receipts are in `desk/rerun/` and `desk/receipts/`.

## 3. Rebuilt again by both maker sessions, and why the file name matters

- **The maker chat** (by the account in its file of 01:53:40Z): from `desk/sealed_pkg4/kp.c`
  (`8e3137e7…`), compiled from a file named `kp.c` with gcc 13.3.0 `-O2 -shared -fPIC -lm`, it got
  `kp.so` = `115b80fb…` byte for byte, GNU Build ID `6b1235b3…`. It also checked the desk's rerun file,
  `desk/rerun/RESULTS_hc9_real_v3_desk_rerun_2026-12-09_0136Z.json`, against the sealed
  `results/RESULTS_hc9_real_v3.json` on `msg2_start` (`TRELA`), the full `msg2_decrypt`,
  `recover_score` (234) and `msg1_reenciphers` (true).
- **The second maker session** (by its record): `gcc -O2 -shared -fPIC -o kp.so kp.c -lm` gave the same
  `115b80fb…` at 02:09:17Z, and again at 07:05:42Z for this version.

**The source file's name goes into the binary's symbol table.** The same bytes compiled from a file with
another name, for example `kp_rebuild_src.c`, give a different `kp.so` (`d2b9905e…`, with another Build
ID) that behaves the same. Both maker sessions found this. Compiled from a file named `kp.c`, the build
is byte-identical. Anyone can check this with gcc 13.3.0; no one's word is needed.

## 4. The originals are here anyway

Package 4's actual sealed binaries are in `desk/sealed_pkg4/kp.c` and `desk/sealed_pkg4/kp.so`, supplied
by the desk from the locked package. Their hashes match package 4's list (`kp.c 8e3137e7…`,
`kp.so 115b80fb…`). So package 4 is here both as its original bytes and as a reproducible build.

## Net

None on the solution. The run's binaries are included, and they reproduce both the binary and the result.
The first correction's caution about rebuilding is superseded here; the first correction stays as written.
