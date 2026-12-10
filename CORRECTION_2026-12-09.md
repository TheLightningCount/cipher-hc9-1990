# Correction — HC-9 1990 package/record discrepancies — 2026-12-09

This is a correction, filed as a new document (the note `NOTE_hc9_v3_2026-12-08.md` is left unaltered).
Issued at the audit desk's (GEGENSTAND) request, 9 Dec 2026. Every claim below was re-verified against
the on-disk files on 2026-12-09. Sections 4 and 5 were added at 15:06Z, at the desk's request of
07:37Z. The desk's own words are section 4's first paragraph and section 5's reason; the rest of
both is the maker's. The articles they rest on are not in this repo.

## 1. The run used package 4's binaries, not the ones now on disk
`results/RESULTS_hc9_real_v3.json` records, under `scripts`, the binaries that actually produced the
solution:
- `kp.c`  = `8e3137e71a1134b599c44c45fbba65a91923b75c03a1e00d9da98e673f4c4dc4`  **(package 4)**
- `kp.so` = `115b80fb7ad5c2e7c604a9815eda9c87ff0ad0e3f4ca2dea03fa85f2a6b8d4b7`  **(package 4)**
- `kp_core.py`   = `83db73910f6f3c2715278dce0ff5fd79faf3e93d947b97a04db9ba35768de6e3`
- `solve_real.py`= `5fb3e313c2abcd290a7fd49b831a21a2333431c5e6ae6bdc50d453a85e4a99ef`
- `quad.bin` (scorer) = `66ac997e74c63e5fd747a42603e52658697445115a6a00d3608e2cf956cb346e`

Run window: `started 2026-12-08T16:54:21.906978Z`, `finished 16:55:09.120587Z`.

## 2. Package 5 was built after the run and is what is on disk now
The current `solve/kp.c` and `solve/kp.so` are **package 5**:
- `kp.c`  = `5d8dea8c76021c56aa8e02d4661d71ecd8e61c4e4813de667967f86990e070be`
- `kp.so` = `772fc9e9b1f2ade8c0390fd805496820bd2936a715c1c6ecf3b817610e7da24a`

Package 5 **adds the function `msg2_brute_known`** (absent from package 4). Build times (filesystem
mtime, UTC): `kp.c` `2026-12-08T16:57:41.735615Z`, `kp.so` `2026-12-08T16:57:42.039776Z` — i.e.
**~2.5 minutes after the run finished (16:55:09Z).** Package 5 therefore played no part in producing
`RESULTS_hc9_real_v3.json`; it exists only for the post-hoc known-cell re-brute described in the note.
Package 4's authoritative binaries are **not on disk** (overwritten by package 5); they are held at the
desk as part of the locked package set. They are referenced here by hash only and are **not**
reconstructed, to avoid passing off a non-byte-identical rebuild as the original.

## 3. The note's file list undercounts the chain: it says 33, the chain has 35
`note/NOTE_hc9_v3_2026-12-08.md` (file list) states `chain/CHAIN_hc9.jsonl (33 entries)`. The chain
actually has **35** entries (`prov/CHAIN_hc9.jsonl`; `wc -l` = 35; HEAD = `35  bd365207b1316aae…`).
Cause: the count was written into the note body while the note was being drafted, when the chain stood
at 33. The note itself was then appended as **entry 34** and `profile.json` as **entry 35** — both
after the body's text froze. (The note's own header already says "results chained (entry 32); this note
after.") No entry is missing or spurious; the published count is simply pre-final. Correct count: **35**,
head `bd365207b1316aae973f8dec6283859c8fd9973cd94812952c2f194ad6b8d65a`.

## 4. Greenough 1997 and the 1990 challenge
Greenough 1997 (Cryptologia 21(4), 353–367) does not solve the 1990 challenge. Its worked example is its
own: 984 characters from Lewis 1990, enciphered with example settings. It does not cite the 1990
challenge. The 1990 article promised the solution in a future issue. No such item appears by title in
Cryptologia 14(3) to 17(4). No published solution of the second message is known to us. Not yet checked:
the untitled columns of 1990–91.

This corrects the note where it says Greenough 1997 solved this challenge: its result line, its
weakness 1, and its section "What would close the gaps". The note stays as sealed.

## 5. The note's "called right" is withdrawn
The note's weakness 5 says "not a first break" was "called right". That claim is withdrawn: on the
record now that forecast is unresolved, and the evidence runs against it.

## Net effect
None of this changes the solution. It tightens the record: the run is package 4 (as RESULTS already
states), package 5 is a later convenience, and the final chain length is 35. Sections 4 and 5 change
what the record claims about priority: on the record now, it is unresolved.
