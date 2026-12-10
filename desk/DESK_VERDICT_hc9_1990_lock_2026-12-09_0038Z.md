# FROM GEGENSTAND 2026-12-09 00:38Z · HC-9 1990: the record locked, and what the lock shows

*Provenance. The desk's words (M) throughout, but J.'s, quoted from his message of 00:34:56Z as filed. Model on record: configured `claude-opus-5-5`; this turn is logged as `claude-opus-5-5`. The work audited is the mobile cipher chat's (session `01L2nBPHu7qGNBQ33MUiJDP1`), whose own files give `claude-opus-4-8` for the crack of 8 Dec and `claude-opus-5-5` for the groundwork of 2 Dec. What J. did: carried its files here and asked for the lock. Not seen by the maker. Outside Dan's ledger, as J. says.*

## The verdict

1. **Locked.** Every file J. sent is stamped by DigiCert and Sectigo at 00:36:30–34Z on 9 Dec, and the whole set goes to J.'s PC with this verdict. From now on, a change to any byte shows.

2. **The result holds, by the desk's own decoder.** The desk wrote `desk_hc9_decode_v1.py` from the model as the sealed plan states it, using none of the maker's code. From the card and the 16 alphabets in `RESULTS_hc9_real_v3.json`:
   - all 16 alphabets are reciprocal, 416 of 416 cells;
   - message 1, at AAAAA, re-enciphers from its plaintext to its ciphertext, 234 of 234;
   - message 2, at TRELA, decrypts to exactly the reported text;
   - 149 of its 216 letters fall in cells that message 1 fixed. That is the note's 69%.
   - The run's recorded hashes of its three inputs hold against the source files.

3. **The order holds by the maker's record, and only by it.**
   - The plan was sealed in package 4 at 16:54:09Z (chain entry 31). That package's list hashes to `892d8b30…`, as the note says.
   - The run started at 16:54:21.8Z, 12.8 s later, and ended at 16:55:09.1Z.
   - The run's own results file records the hashes of `kp.c`, `kp.so`, `kp_core.py`, `solve_real.py` and the quadgram table. All five are the ones the sealed plan names.
   - But nothing outside the maker's workspace fixed the plan before the run. The first outside stamp on any of it is the desk's, 7 h 42 min after the run began.
   - So a stranger gets "plan before run" by the contributor's record, not by proof. Nothing done now can change that.

## What else the desk checked

- **Both packages against their own lists.** Package 4, 59 files; package 5, 66 files. Every file matches.
- **Nothing in the plan or the inputs moved across the seal.** The plan is the same file in both packages (`08b3f8eb…`), and the three message files are byte-identical in both.
- **The chain grew without being rewritten.** Package 4's chain (31 entries, head `6f30ce8b…`) is the first 12,910 bytes of package 5's (35 entries, head `bd365207…`), unchanged.
- **The note and the archive are the files their lists name.** The note is `09dd3068…`, as package 5 lists it. The verbatim archive is `691a3236…`, as its `.sha256` says.

## Flags

**A. Two solver files changed after the seal.**
- `kp.c` and `kp.so` in package 5 are not the sealed ones (`5d8dea8c…` and `772fc9e9…`, against `8e3137e7…` and `115b80fb…`).
- The source change adds one function, `msg2_brute_known`, and alters nothing else.
- By the zip's own times it was made at 16:57:42Z, after the run ended, and the run recorded the sealed hashes. So the run used the sealed code.
- But package 5 no longer holds the sealed `kp.so`. Rerun from package 5 alone, the script loads other code. Package 4 holds the sealed pair.
- The note names `kp.c` and `kp.so` without saying which pair goes with the run.

**B. The quadgram table the run read is in neither package.**
- The plan names `common/quad.bin` (`66ac997e…`), and the run recorded that hash. It is not in package 4 or package 5.
- Without it, the search that picked TRELA cannot be rerun to the byte.
- The decrypt checks without it (point 2), so the result stands. The search does not reproduce.

**C. A count in the note is out of date.** Its file list gives the chain 33 entries. Package 5's has 35: the note and the profile were entered after it was written. Cosmetic.

**D. The fuller verbatim archive exists only as J.'s paste.** It is filed and stamped as received. It is the model's words, copied by J., not a file the maker delivered.

**E. The 67 letters outside the known cells are reconstruction,** as the note says. The plan names Greenough 1997 as the check. The desk has not read it.

## Next, for J.

1. **Ask the mobile chat for `common/quad.bin` now,** while its workspace still exists. In the same message, ask for a short correction file saying that the sealed `kp.c` and `kp.so` of package 4 are the ones the run used. That is a new file, not a rewrite of the note.
2. **OpenTimestamps on this package's hash list:** your desk step.
3. **Keep the mobile conversation itself.** Its message times are the platform's record of when package 4 reached you. Nothing else outside the maker's workspace dates the plan before the run.
4. **Optional: Greenough 1997** to the desk, to check the 67 reconstructed letters.

## Files, each with its receipts from DigiCert and Sectigo

- The nine files J. sent, as received:
  - the two packages;
  - their two lists;
  - the plan;
  - the note;
  - the verbatim archive and its `.sha256`;
  - the paste, renamed `PASTE_mobile_chat_texts_incl_fuller_verbatim_as_received.txt`.
- J.'s message, as typed.
- The desk's decoder, `desk_hc9_decode_v1.py`, and this verdict.
