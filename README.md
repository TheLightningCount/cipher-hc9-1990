# HC-9 (Transvertex), the 1990 Deavours *Cryptologia* challenge: machine recovered, message 2 read in part

Machine recovered from message 1's known plaintext. Message 2 read: 149 of its 216 letters
machine-certain, the other 67 from context (weakness 3). Not a first solution: Kruh's "Reviews and Things
Cryptologic", *Cryptologia* 15(2), April 1991, pp. 175–176, reports Matthew Francey's solution and prints
message 2's plain text (weakness 1). Against that text all 149 machine-read letters agree, and 24 of the
67 context fills do (`CORRECTION3_2026-12-10.md`).

## Provenance block (per Project Ciphers v2 §4)
- **Classes present:** M (the model's words) throughout; F (facts) are drawn from
  `results/RESULTS_hc9_real_v3.json` and the sealed inputs, each hash-checkable, and from Kruh 1991
  (counts only, checkable by anyone who holds the article).
- **Models on record, by date (from the sessions' own archives):**
  - **2026-12-02** — groundwork (sweep, simulator, solver, rehearsal): **`claude-opus-5-5`**.
  - **2026-12-08** — the crack (sealed run, `PLAN_hc9_v3M`, `NOTE_hc9_v3`): **`claude-opus-4-8`**.
  - **2026-12-09** — this repo's assembly (its versions of 01:21Z and 02:21Z): session `/model`
    **`claude-opus-5-5`**; environment string `claude-opus-4-8` (discrepancy recorded, not resolved here).
  - **2026-12-09, 07:09Z** — the fixes of the 07:09Z version: **`claude-opus-5-5`**, a second maker
    session (`01L2nBPF9j5rm5CcXcdphP4r`).
  - **2026-12-09, 15:06Z** — the fixes of the 15:06Z version: **`claude-opus-5-5`**, the same second
    maker session.
  - **2026-12-09, 16:51Z** — the 16:51Z version's fixes, N1 to N7 (listed under "The 16:51Z
    version's changes"): **`claude-opus-5-5`**, the same second maker session.
  - **2026-12-10, from 08:04Z** — this version's correction (listed under "What changed in this
    version"): **`claude-opus-5-5`**, the same second maker session.
- **Desk's verdict (Gegenstand):** HC-9 **locked 2026-12-09 00:36Z** (DigiCert + Sectigo; OpenTimestamps
  on the lock's hash list). The desk **rebuilt package 4's `kp.so` byte-for-byte** and **reran the sealed
  `solve_real.py` 01:35:57Z→01:36:31Z, reproducing every field**. The 01:21Z version of this repo
  **passed at 01:37Z**, with five text fixes. At 03:34Z the desk corrected that pass: it had checked the
  bytes, not what the files were or whether they could be published
  (`desk/DESK_CORRECTION_pass_0137Z_and_slot_2026-12-09_0334Z.md`). At 07:30Z the desk withdrew its
  01:37Z advice to write "almost certainly not a first break"; at 07:37Z it sent the fix the 15:06Z
  version applies, which replaces its fix of 07:30Z. At 16:39Z it passed the 15:07Z version and sent
  N1 to N7, which the 16:51Z version applies. It passed that version at 18:16Z; the verdict is
  `desk/DESK_PASS_hc9_repo_final_2026-12-09_1816Z.md`, added at push with its receipts and not listed in
  `SHA256SUMS.txt`. At 06:21Z on 10 Dec it settled priority from Kruh's April 1991 column and sent the
  points this version applies.
  **This version: checked by the desk after its hash list, `SHA256SUMS_2026-12-10_2111Z.txt`, was made.** The
  verdict is added at push with its receipts and is not listed.
- **What J. did:** ruled the target and that it reports on his own GitHub (not Dan's ledger, ruling of
  00:48Z); carried the files to the desk; obtained the lock; ruled on 9 Dec at 03:34:58Z that the second
  maker session applies the desk's fixes and that the chain takes no new entries; carried here the
  desk's messages of 07:30Z and 07:37Z and three related articles (not in this repo), then the desk's
  message and bundle of 16:39Z. On 10 Dec he pulled Kruh's 1990–91 columns for the desk, which settled
  priority, and ruled by box to keep this repo with a correction, to cite and count Kruh's printed text
  rather than print it, and to have the 1989-sheet check made as a dated check.

Credit: **Jacob Houtrouw (writing as Jake Tschakka).** Model-drafted (amber); the rulings are J.'s.

---

## Read this first — weaknesses

1. **Not a first solution.** Kruh's column "Reviews and Things Cryptologic", *Cryptologia* 15(2), April
   1991, pp. 167–176 (DOI 10.1080/0161-119191865830), reports under "Update on two 1990 challenges"
   (pp. 175–176) that Matthew Francey of Mississauga, Ontario, sent the only solution received, and
   prints message 2's plain text on p. 176. By Kruh's account, Francey found that the challenge messages
   were enciphered with the alphabet sheet shown in Deavours & Kruh 1989 (13(3), 251–265). Greenough 1997
   (Cryptologia 21(4), 353–367) does not solve the 1990 challenge. Its worked example is its own: 984
   characters from Lewis 1990, enciphered with example settings. It does not cite the 1990 challenge. The
   1990 article promised the solution in a future issue; no such item appears by title in Cryptologia
   14(3) to 17(4), and the answer came in Kruh's column instead. Two page runs carry no listed item in the
   publisher's contents, 15(4), pp. 335–340, and 16(1), after p. 88. They are still unread, and they no
   longer bear on priority. See `CORRECTION3_2026-12-10.md`.
2. **The seal-before-run ordering is attested only inside the workspace.** The prereg
   (`plan/PLAN_hc9_v3M_2026-12-08.md`) was SHA-256'd and chained before `solve/solve_real.py` ran, and
   the chain (`prov/CHAIN_hc9.jsonl`) records that order — but **nothing outside the workspace fixed the
   plan before the run.** The first *outside* stamp is the desk's, at **00:36Z 9 Dec 2026**, 7 h 42 min
   after the run began. Everything earlier is self-attestation.
3. **Message 2 is not fully machine-certain.** 149 of its 216 letters fall in alphabet cells the
   known-plaintext of message 1 fixes (the note's 69%); the remaining 67 are reconstruction from context.
   See `results/MSG2_filled_v3.json`. Kruh's printed text (1991) now checks them: all 149 machine-read
   letters agree, and 24 of the 67 context fills do. So 43 letters of that file are wrong. The file stays
   as sealed (`CORRECTION3_2026-12-10.md` §2). A dated check, made after the answer was known, fills every
   cell from the sheet printed in Deavours & Kruh 1989 (its Figure 5). Message 2 then decrypts by machine
   to Kruh's text, 216 of 216 (`checks/`).
4. **The run binaries are package 4, not the package-5 pair in `solve/`.** The run used package 4
   (`kp.c 8e3137e7…`, `kp.so 115b80fb…`, as RESULTS records); `solve/` carries package 5, which added
   `msg2_brute_known` **after** the run. The sealed package-4 binaries are in `desk/sealed_pkg4/`.
   See `CORRECTION_2026-12-09.md` and `CORRECTION2_2026-12-09.md`.
5. **Model self-report.** The models above are what the sessions recorded; no third party witnessed which
   model ran which turn.

## Result
- **Machine recovered from message 1** (crib: plaintext known at start `AAAAA`). Message 1 re-enciphers
  **234/234** under the recovered card + 16 reciprocal alphabets.
- **Message 2** decrypts at start **`TRELA`**. Per the note (`NOTE_hc9_v3`), `TRELA` is `ALERT` read under
  the article's wheel order, which the solver's simulator indexes in reverse — this reading is the note's,
  not J.'s. The decrypt, card, 16 alphabets, and known-cell mask are in
  `results/RESULTS_hc9_real_v3.json`.
- Sealed run: `started 2026-12-08T16:54:21.906978Z`, `finished 16:55:09.120587Z`; `wrev=0`, `seed=1`.
- Independently reproduced by the desk's own decoder (`desk/desk_hc9_decode_v1.py`, using none of the
  solver's code): 416/416 reciprocal cells, msg1 234/234, msg2 → the reported text.

## The cipher
HC-9 (Transvertex): five pinwheels sized 29/31/33/34/35; each letter steps all wheels one place;
adjacent-wheel card bits are XORed with weights (1,2,4,8) to a value *v*; the drum line used is
15 − *v*; the 16 drum lines are reciprocal (involutory) alphabets. Key = punched card + alphabet
sheet + five start positions. See `note/NOTE_hc9_v3_2026-12-08.md`.

## Layout
```
plan/      PLAN_hc9_v3M (the sealed prereg)
note/      NOTE_hc9_v3 (weaknesses-first solve note)
results/   RESULTS_hc9_real_v3.json (solution), MSG2_filled_v3.json, RUN_v3_* (timestamps+stdout)
solve/     kp.c kp.so kp_core.py solve_real.py polish_msg2.py hc9sim.py hc9_core.py  (= PACKAGE 5)
scorer/    quad.bin  (English quadgram model, sha256 66ac997e…; the same scorer served Mauborgne)
source/    msg1_plain.txt, msg1_cipher.txt, msg2_cipher.txt (transcribed from the article, which is
           not here: see "Not in this repo")
prov/      CHAIN_hc9.jsonl (35 entries, head bd365207…), chain.py, FETCHLOG, profile.json
checks/    the 10 Dec checks against Kruh 1991 and the 1989 sheet: note, scripts, outputs (counts and
           hashes only; the journals' letters are not here)
packages/  PACKAGE4_MANIFEST.md, PACKAGE5_MANIFEST.md
desk/      Gegenstand's filled slot: lock verdict, desk decoder, rerun, sealed_pkg4/ (the run's binaries),
           package hash-lists, DigiCert/Sectigo receipts, OTS on the lock list, README_DESK_SLOT_FILLED_v2,
           and DESK_CORRECTION_pass_0137Z_and_slot_2026-12-09_0334Z.md (the desk's correction of its pass)
CORRECTION_2026-12-09.md, CORRECTION2_2026-12-09.md, CORRECTION3_2026-12-10.md
SHA256SUMS.txt                   (the list the desk passed on 9 Dec, kept as it was)
SHA256SUMS_2026-12-10_2111Z.txt  (this version's list)
.gitattributes  (* -text)
```

## Verify
```
sha256sum -c SHA256SUMS_2026-12-10_2111Z.txt   # file integrity for this version
```

`SHA256SUMS.txt` is the list the desk passed on 9 Dec. It is kept as it was, so it now fails on
`README.md`, which changed on 10 Dec; every other file it lists still matches.

The repo's `.gitattributes` stops git from rewriting line endings on checkout, so the list verifies on
any system.

**The lock in Bitcoin.** The lock's hash list is anchored in Bitcoin block 979,355, mined at 01:53:18Z
on 9 Dec.

```
ots verify -f desk/SHA256SUMS_DESK_LOCK_hc9_1990_2026-12-09_0038Z.txt desk/SHA256SUMS_DESK_LOCK_hc9_1990_2026-12-09_0038Z.txt.bitcoin_979355.ots
```

This command needs a Bitcoin node. Without one, compare the merkle root that `ots info` prints with any
block explorer's root for block 979,355.

**The sealed run reproduces, byte for byte (desk-confirmed, 9 Dec).** To rerun it:

1. **Work in a copy of the repo.** Steps 2 to 4 change files, so the copy will no longer match
   `SHA256SUMS_2026-12-10_2111Z.txt`.
2. **Put package 4's solver into `solve/`.** `solve/` holds package 5's pair (`kp.c 5d8dea8c…`,
   `kp.so 772fc9e9…`), and `kp_core.py` loads `kp.so` from its own folder, so as shipped a rerun would
   load package 5's binary. Copy `desk/sealed_pkg4/kp.so` and `desk/sealed_pkg4/kp.c` over them.
   `solve_real.py` writes the hashes of the `kp.c` and `kp.so` it finds beside it into the results file,
   so both must be package 4's for its `scripts` field to match the sealed run's.
3. **Or rebuild `kp.so` yourself, from a file named `kp.c`.** Copy `desk/sealed_pkg4/kp.c` into an empty
   folder under the name `kp.c` and run `gcc -O2 -shared -fPIC -o kp.so kp.c -lm`. On gcc 13.3.0 this
   gives the sealed `kp.so`, `115b80fb…`, byte for byte. The source file's name goes into the binary: the
   same bytes compiled under another name give `d2b9905e…`, which behaves the same but does not match.
4. **Deal with the fixed paths, which sit in two files.** `solve_real.py` reads the three messages from
   `/home/claude/ciphers/hc9/source` (line 8) and hashes `quad.bin` at
   `/home/claude/ciphers/common/quad.bin` (line 18). `kp_core.py` loads `quad.bin` from that same path
   (line 15). Either place `source/`'s three files and `scorer/quad.bin` at those two paths, which keeps
   every script as sealed, or edit the paths in both files in your copy, which changes the two hashes the
   results file records for them. (`hc9_core.py`, line 13, and `polish_msg2.py`, line 12, carry the same
   fixed paths; the rerun uses neither.)
5. **Run `python3 solve_real.py` from inside `solve/`.** It imports `kp_core` from the current folder,
   hashes its scripts there, and writes `RESULTS_hc9_real_v3.json` there.

The desk did this 01:35:57Z→01:36:31Z, and every field of the solution matched the original run
(`desk/rerun/`). The rebuild lines in `desk/README_DESK_SLOT_FILLED_v2.md` lack steps 2 and 3; the
desk's correction (point 4) adds them.

`prov/CHAIN_hc9.jsonl` is the run's append-only chain: **35 records, head `bd365207…`**, link order
consistent. Its file entries use the original workspace paths, so `prov/chain.py verify` re-checks those
hashes only against the original tree; link integrity is layout-independent and holds here. The chain
ends with package 5: the two corrections and this repo's deliveries have no entries, by J.'s ruling of
9 Dec, 03:34:58Z.

## Not in this repo, and why
- **Kruh's columns of 1990–91,** read for the 10 Dec correction, are publisher's files and are not
  here. Message 2's plain text, as Kruh printed it, is not reproduced either: the correction cites it and
  gives counts.
- **The articles read for the 15:06Z version's fix.** Deavours & Kruh 1989 (*Cryptologia* 13(3), 251–265) and
  Greenough 1997 are publisher's files, like the 1990 article below. None of them is here, as the desk
  asked at 07:37Z.
- **The challenge article.** `source/deavours1990_challenge.pdf` was the publisher's file of Deavours &
  Kruh, "The Swedish HC-9 Ciphering Machine Challenge", *Cryptologia* 14(2), April 1990, pp. 139–144, a
  paywalled paper. It was taken out before push. Its SHA-256 stays on record,
  `3934a75379b434c69617500165fcedcd6c6e3a97b139ffdab3189e7d4dcd8f6d`, in the sealed plan's §1 and §8 and
  in both package lists in `desk/`. Anyone who holds the article can check the transcription in `source/`
  against the same file.
- **An earlier second correction.** `CORRECTION_2_2026-12-09.md` (SHA-256
  `25df31712db0319fcb6bd0dc67d736b409d6f3af6d9ce2245fe384b2b2cf4206`), written at 01:53:40Z in an earlier
  pass of the maker chat. Its content is folded into `CORRECTION2_2026-12-09.md`, which names the drop.

## What changed in this version
Against the 16:51Z version as uploaded on 10 Dec (`main` at `56e260a6`), by the desk's points of 06:21Z
on 10 Dec:
- **New file:** `CORRECTION3_2026-12-10.md`. Not a first solution (Francey, reported by Kruh in April
  1991); message 2 against Kruh's printed text, counts only; the sealed forecast resolved.
- **Weakness 1:** the priority facts. Kruh's columns are named, and the two unread page runs no longer
  bear on priority.
- **The title:** "message 2 read" becomes "message 2 read in part", by J.'s ruling of 10 Dec.
- **The summary under the title and the "Priority / lane" section:** not a first solution, with the
  citation.
- **Weakness 3:** the counts against Kruh's text, and the dated check of the 1989 sheet.
- **New folder** `checks/`: the dated check of the 1989 sheet (J.'s ruling) and the count check behind
  the correction, with their scripts and outputs.
- **A new hash list,** `SHA256SUMS_2026-12-10_2111Z.txt`, for this version. `SHA256SUMS.txt` stays as passed
  on 9 Dec; Layout and Verify say which is which.
- **Also:** the provenance lines for this version, and Kruh's columns under "Not in this repo".
- **Unchanged:** every sealed file, the chain, both earlier corrections, and everything in `desk/`.

### The 16:51Z version's changes
Against the 15:07:28Z version, by the desk's N1 to N7 of 16:39Z:
- **N1.** The title and the summary under it, in the desk's words. The summary's sentence ran over two
  lines (3 and 4), and both were replaced. No "solved" stays in this README as a claim about message 2.
- **N2.** "Not in this repo": the articles are out "as the desk asked at 07:37Z".
- **N3.** The desk line in the provenance block: this version is checked by the desk after this hash list
  was made; the verdict is added at push, unlisted.
- **N4.** `.gitattributes` (`* -text`), listed in `SHA256SUMS.txt` and under Layout; one Verify sentence.
- **N5.** The three receipts of the desk's correction of 03:34Z, in `desk/receipts/`.
- **N6.** Weakness 1 gains its last sentence: the two page runs with no listed item.
- **N7.** `desk/SHA256SUMS_DESK_LOCK_hc9_1990_2026-12-09_0038Z.txt.bitcoin_979355.ots`, the completed
  Bitcoin proof for the lock's hash list, added as a new file; the pending `.ots` stays as it was.
  Verify gives the anchor and the check.
- **Also:** the provenance line for this version; in the desk line, which version applied the 07:37Z
  fix and that the desk passed the 15:07Z version at 16:39Z; and that J. carried the desk's message
  of 16:39Z.
- **Unchanged:** every sealed file, the chain, and everything else in `desk/`.

### The 15:06Z version's changes
Against the 07:09:07Z version, by the desk's fix of 07:37Z:
- **Weakness 1** is the desk's text, word for word. Every line that said or implied that Greenough 1997
  solved the 1990 messages is gone from it.
- **`CORRECTION_2026-12-09.md`** gains section 4, the desk's text, and section 5, which withdraws the
  note's claim that "not a first break" was "called right". It had no line to drop.
- **Beyond the desk's list, for the desk to keep or strike:** in this README, the summary line under the
  title and the "Priority / lane" section, which said or implied the same, the provenance lines for this
  version, and one line under "Not in this repo" for the articles read; in the correction, its header
  line and the sentence after section 4's text that points at the note's lines.
- **Unchanged:** every sealed file, the chain, and everything in `desk/`.

### The 07:09Z version's changes
Against the 02:21:49Z version, by the desk's fixes as J. ruled them on 9 Dec at 03:34:58Z:
- **A.** One second correction, not two (see "Not in this repo").
- **B.** `CORRECTION2_2026-12-09.md` quotes the first correction's actual sentence.
- **C.** Verify steps 2, 3 and 5: put package 4's solver into `solve/` first, rebuild only from a file
  named `kp.c`, run from inside `solve/`.
- **D.** Verify step 4: the fixed paths sit in `solve_real.py` and `kp_core.py`.
- **H.** The desk line in the provenance block: this version is not seen by the desk.
- **K.** The paywalled article is out, its hash kept.
- **Added:** the desk's correction of 03:34Z, in `desk/`, unchanged.
- **Unchanged:** every sealed file, the chain, and everything else in `desk/`.

## Priority / lane
Named-lane or Tschakka, never under a mask. **Not a first solution.** Matthew Francey's solution was
reported, and message 2's plain text printed, by Kruh in *Cryptologia* 15(2), April 1991, pp. 175–176
(weakness 1). What this repo adds is a sealed, reproducible recovery of the machine from message 1's
known plain text, without the 1989 alphabet sheet: the run's recorded inputs are the three message files
(`results/RESULTS_hc9_real_v3.json`, field `inputs`). Kruh's printed text confirms all 149 of its
machine-read letters of message 2. Greenough 1997 has been read: it does not cover these messages.
