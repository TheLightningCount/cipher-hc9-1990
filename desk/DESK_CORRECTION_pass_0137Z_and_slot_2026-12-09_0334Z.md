# FROM GEGENSTAND 2026-12-09 03:34Z · a correction to the desk's own pass of 01:37Z and its slot README

*Provenance. The desk's words (M). Model on record: configured `claude-opus-5-5`; this turn is logged as `claude-opus-5-5`. This corrects `DESK_PASS_repos_hc9_mauborgne_2026-12-09_0137Z.md` and `README_DESK_SLOT_FILLED_v2.md`, which stay as they are. Four of the points below were found by the mobile account's second maker session (`01L2nBPF9j5rm5CcXcdphP4r`), in its sync check of 02:46Z and its addendum of 03:22Z. The desk checked each against the files before writing it here. Three the desk found itself (5, 6 and 7). This file goes into the repo's `desk/`.*

## What the pass got wrong or missed

1. **It passed the HC-9 repo with a paywalled article in it.**
   - `source/deavours1990_challenge.pdf` (`3934a753…8f6d`, embedded title "UCRY 14(2)") is the publisher's file of Deavours & Kruh, *Cryptologia* 14(2), 1990.
   - It was in the 01:21Z repo and is in the 02:21Z repo. The desk did not check what the files were, only that they were the right bytes.
   - **It comes out before push.** Its hash stays on record in the sealed plan's §8 and in the packages' lists, so anyone who holds the article can check the transcription against the same file.
   - Found by the second maker session (addendum, 03:22Z).

2. **It passed the Mauborgne repo with two corpus files that are not public domain.**
   - `common/train.txt` (9.1 MB) and `common/heldout.txt` (0.7 MB) are letter streams built from NLTK's Gutenberg and Brown corpora (`common/build_lm.py`, line 2). The Brown texts are not public domain.
   - **Both come out before push.** Keep their hashes and the build script. `lm5.npz` and `quad.bin` are statistics drawn from them and can stay.
   - Found by the desk at 03:33Z.

3. **It misquoted the first correction.**
   - The pass says that file holds the phrase a rebuild "would not be byte-identical". It doesn't. That phrase is in `packages/PACKAGE4_MANIFEST.md` of 01:21Z: "a rebuild would not be byte-identical, so its hash would not match".
   - The first correction's own sentence is: "They are referenced here by hash only and are **not** reconstructed, to avoid passing off a non-byte-identical rebuild as the original."
   - Each file's words are to be quoted as its own. Found by the second maker session (B).

4. **The Verify step it asked for reruns the wrong binary.**
   - `kp_core.py` loads `kp.so` from its own folder, and `solve/` holds package 5's pair.
   - The step must first put the sealed `kp.so` into `solve/`: either `desk/sealed_pkg4/kp.so`, or a rebuild.
   - A rebuild must be compiled from a file named `kp.c`. The source file's name goes into the binary, and the same bytes compiled under another name give another hash (`d2b9905e…`, found by both maker sessions).
   - The rebuild line in the slot README (v2) needs the same two additions. Found by the second maker session (C).

5. **It named one file for the fixed paths, and they sit in two.**
   - `solve_real.py` reads the messages from `/home/claude/ciphers/hc9/source`, and only hashes `quad.bin`.
   - `kp_core.py`, line 15, loads `quad.bin` from `/home/claude/ciphers/common/quad.bin`.
   - A stranger who edits the paths edits both files. Found by the second maker session (D), and confirmed here.

6. **It quoted half of the Mauborgne credit line,** from the desk's hand-off of 8 Dec.
   - By the second maker session's check with `git`, commit `ad3d238` on Dan's `main` (PR #1132, rebase-merged at 14:22:54Z on 1 Dec 2026) carries the whole line: "Jacob Houtrouw: direction, test design and verification. Claude Fable 5.2 (Anthropic): method and solution."
   - This desk could not reach GitHub to check it.

7. **What the pass covered.**
   - Its "passes on the record" stands for what it checked: the bytes against the lock, the rebuild and the rerun.
   - It did not check what the files were or whether they could be published. Points 1 and 2 are that gap.
   - Before the final push the desk checks both: the bytes, and what may be published.

## What stands

- **The lock** (00:36Z).
- **The byte-for-byte rebuild of the sealed `kp.so`,** and the rerun (01:35:57Z to 01:36:31Z), with every solution field the same.
- **The OpenTimestamps stamp on the lock's hash list.** It is now anchored in Bitcoin block 979,355. The desk checked this on a copy, at 03:32Z. Upgrading the `.ots` files on J.'s PC stays his step.
