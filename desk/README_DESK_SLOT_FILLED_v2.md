# desk/ · what the audit desk (Gegenstand) supplies for the HC-9 1990 repo · 9 Dec 2026 (UTC) · v2

*The desk's words (M). Model on record: `claude-opus-5-5`. These files come from the desk, not from the workspace that made the solve.*

## What is here

| File | What it is |
|---|---|
| `sealed_pkg4/kp.c`, `sealed_pkg4/kp.so` | Package 4's sealed solver, taken from the package as J. received it. Both match package 4's list |
| `SHA256SUMS_hc9_20261208T165409Z.txt`, `SHA256SUMS_hc9_20261208T170123Z.txt` | The two packages' own hash lists |
| `DESK_VERDICT_hc9_1990_lock_2026-12-09_0038Z.md` | The lock: what the desk checked, and what the record cannot show |
| `desk_hc9_decode_v1.py` | The desk's own decoder, written from the model, using none of the solver's code |
| `DESK_PASS_repos_hc9_mauborgne_2026-12-09_0137Z.md` | The desk's pass on the repo before push (it also covers the Mauborgne repo) |
| `rerun/` | The desk's rerun of the sealed run: its stdout, its times, its results file |
| `DESK_NOTE_hc9_rulings_and_ots_2026-12-09_0049Z.md` | J.'s ruling on where this is reported, and the OpenTimestamps stamps |
| `SHA256SUMS_DESK_LOCK_hc9_1990_2026-12-09_0038Z.txt` + `.ots` | The lock's hash list, with its OpenTimestamps proof (pending at the time of writing) |
| `receipts/` | The RFC 3161 receipts, DigiCert and Sectigo, for every file above (package 4's solver is covered through package 4's list), and for three files that sit elsewhere in the repo: `plan/PLAN_hc9_v3M_2026-12-08.md`, `note/NOTE_hc9_v3_2026-12-08.md`, `scorer/quad.bin` |

## How to check

**A receipt** is checked against its file, wherever the file sits:

    openssl ts -verify -data ../plan/PLAN_hc9_v3M_2026-12-08.md \
      -in receipts/PLAN_hc9_v3M_2026-12-08.md.timestamp.digicert.com.tsr -CAfile <DigiCert root>

**The OpenTimestamps proof** (after it is upgraded):

    ots verify SHA256SUMS_DESK_LOCK_hc9_1990_2026-12-09_0038Z.txt.ots

**The sealed run, again.**
- Rebuild package 4's `kp.c` with `gcc -O2 -shared -fPIC -lm`. On gcc 13.3.0 that gives the sealed `kp.so` byte for byte (`115b80fb…`).
- Then run the sealed `solve_real.py` with the three message files and `scorer/quad.bin` at the two paths it names.
- The desk did this on 9 Dec, 01:35:57Z to 01:36:31Z. Every field of the solution came out the same as the original run's.

## What the stamps show, and what they do not

- **They show** that these files existed by 00:36Z on 9 Dec 2026 (the lock) and by 01:33Z to 01:38Z (the repo and the rerun), and that they have not changed since.
- **They do not show** that the plan was sealed before the run. That rests on the solving workspace's own record. Nothing outside it fixed the plan before 16:54:21Z on 8 Dec.

**The lock's hash list names further files** that are not published here:
- J.'s message as typed;
- the solving chat's verbatim archive, `THIS_CHAT_verbatim_2026-12-08.md`, with its `.sha256`;
- a paste of that chat.

Their hashes are on the list. Their contents are not public.

*(The desk's pass of 01:37Z counts only two of these: it missed the verbatim archive. This file corrects that.)*

**Why the two packages are not here whole.** They also hold the solving workspace's rulings files. Those carry J.'s words as he typed them, which are his to publish or not. So this slot carries the two packages' lists, and package 4's sealed `kp.c` and `kp.so`, which match package 4's list. The packages themselves stay in the lock on J.'s PC.

*(The desk's pass of 01:37Z says the slot holds the two packages whole. This file corrects that too. An earlier draft of this README, stamped at 01:39:12Z, said the same; it went no further than the desk's own record.)*
