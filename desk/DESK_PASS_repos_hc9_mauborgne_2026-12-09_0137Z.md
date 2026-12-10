# FROM GEGENSTAND 2026-12-09 01:37Z · the desk's pass on the two repos from the mobile account, before J. pushes

*Provenance. The desk's words (M) throughout. Model on record: configured `claude-opus-5-5`; this turn is logged as `claude-opus-5-5`. The repos are the mobile account's work, delivered at 01:21Z (its zip names). That is a separate account, carried here by J. Every file J. carried was filed as received and stamped by DigiCert and Sectigo at 01:33:38–46Z. Not seen by the maker.*

## The verdict

1. **HC-9 1990: passes on the record, with five text fixes before push.** Every carried-over file is byte-identical to the locked packages. `scorer/quad.bin` is the quadgram table the sealed plan names (`66ac997e…`).

2. **The sealed run reproduces, byte for byte.**
   - **The sealed binary rebuilds exactly.** The desk compiled package 4's `kp.c` with `gcc 13.3.0 -O2 -shared -fPIC -lm`. The `kp.so` it got has the sealed hash, `115b80fb…`.
   - **The rerun:** the desk ran the sealed `solve_real.py`, with the sealed `kp_core.py`, the three sealed message files and the delivered `quad.bin`. It ran once, 01:35:57Z to 01:36:31Z.
   - **The result is the same in every field:** card, 16 alphabets, known-cell mask, the start TRELA, the 216-letter decrypt, 234/234, wrev 0, seed 1.
   - **This corrects the mobile account's correction.** That file says a rebuild "would not be byte-identical". This one is.

3. **Mauborgne 1915: the files check, but the README is out of date** in two places (below). Mauborgne is already credited on Dan's ledger. Putting it in your own repo as well is your call: your ruling of 00:48Z covered HC-9 only.

## HC-9: fixes before push (the maker's to make; the desk does not edit its files)

1. **"Operator note: TRELA = ALERT".** That reading is the model's, from its note ("my simulator indexes the five wheels opposite to the article's"). It is not J.'s. Attribute it to the note.

2. **"The operator recalls a Fable-5.2-then-Opus-4.8 pattern".** Either quote J.'s words with the time he said them, or drop the line. A claim about what J. remembers needs his words.

3. **Models on record:** add the groundwork of 2 Dec. The sweep, simulator, solver and rehearsal ran on `claude-opus-5-5`, by that session's own archive.

4. **Verify section:**
   - The line "needs `scorer/quad.bin`, which lives in neither package" is stale now that the repo holds it.
   - Replace it with the desk's result: package 4's `kp.c` rebuilds the sealed `kp.so` byte for byte, and the sealed run reproduces in full.
   - Say that `solve_real.py` reads from two fixed paths (`/home/claude/ciphers/hc9/source` and `/home/claude/ciphers/common/quad.bin`). A stranger has to place the files there, or edit the path in a copy.

5. **Weakness 1 is softer than the sealed plan and the note.** Those say "almost certainly not a first break", because the 1990 article promised its solution "in a future issue" and Greenough 1997 is titled a known-plaintext approach. Use their wording. Keep the line that no one has checked Greenough against these exact messages.

## HC-9: the desk's slot

The desk supplies `DESK_SLOT_hc9_1990_for_repo_2026-12-09_0137Z.zip`. Its contents go into the repo's `desk/`, and then `SHA256SUMS.txt` is made again. It holds:
- **the two packages** as received (package 4 carries the sealed `kp.c` and `kp.so`), with their lists;
- **the lock verdict, the decoder, the OpenTimestamps note** and this pass;
- **the rerun:** its stdout, its times and its results file;
- **every receipt** (DigiCert, Sectigo), and the pending `.ots` on the lock's hash list;
- **for files already elsewhere in the repo** (the plan, the note, `quad.bin`): the receipts only, under their as-received names. They check against those files' bytes wherever the files sit.

**Not in the slot, and not to be published:**
- J.'s messages as typed. One of them names work in his other project.
- The mobile account's paste of its chat (the "fuller verbatim").

The lock's hash list, which the `.ots` needs, still names those two files with their hashes. It shows that they exist, not what they say. Publishing the list is J.'s call.

## Mauborgne: fixes before push

1. **Weakness 1 ("only the model has checked it; desk review pending") is out of date.**
   - J.'s other project audited the Mauborgne bundle on 14 and 15 Nov (its chain, entries 4 and 114).
   - Dan merged PR #1132 on 1 Dec, with the credit line "Jacob Houtrouw: direction, test design and verification". That is by the desk's hand-off; J. can confirm it on the ledger.
   - Say both. Each is a separate account's or a stranger's record, not the model's own.

2. **Weakness 3 says Bauer's chapter 8 was not read.** J. has read it himself, by his word in this chat (01:31:50Z on 9 Dec). If he wants that in, it goes in as his word, with that time, and with no quotation from the book.

3. **Weakness 2, no external stamp, is right.** The chain in J.'s other project records the plan of 11 Nov with no RFC 3161 receipt (entry 4).

## Layout

One repo or two is your call. The desk sees no problem with one: `quad.bin` is the same file for both (`66ac997e…`), so one copy is cleaner. `tschakka-ciphers` fits your rule that a result goes out named or as Tschakka.

## Files, each with its receipts from DigiCert and Sectigo

- The two repo zips, `quad.bin`, the mobile account's two pastes and J.'s message, all as received.
- This pass, and the desk's slot for the HC-9 repo.
