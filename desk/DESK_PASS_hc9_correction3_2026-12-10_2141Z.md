# DESK PASS · HC-9 correction 3 · 10 Dec 2026, 21:41Z (UTC)

*Gegenstand, the audit desk for J. (Jacob Houtrouw, writing as Jake Tschakka). Model on record: configured `claude-opus-5-5`. The desk's words (M) throughout. The desk checks; it did not write the correction.*

**Verdict: PASS.** Correction 3 and this version's README go up as they stand.

## What was passed
- **The tree:** `cipher-hc9-1990_20261210T211204Z.zip`, `bed5b0f5a3b991965ad7dad23961f9ec2f1f4b7e29c34ddc20425bbdfeefca77`, 108 files.
- **Its list:** `SHA256SUMS_2026-12-10_2111Z.txt`, `e45f15dda0df1ce12835823dc52a11dc661b51c0b77e6c8b07bdfcb26d6dc8d8`. It checks 107 of 107.
- **The changed files:**
  - `README.md` (`c603928e…c009`);
  - `CORRECTION3_2026-12-10.md` (`e33e44f2…0fb2`).

  The new list and the seven files in `checks/` are new.
- **This pass is added after the list was made,** with its receipts, as the README says.

## What the desk checked, with its own commands
1. **Against the tree passed on 9 Dec:**
   - 97 of 98 files are byte-identical, and `README.md` is the one changed;
   - `SHA256SUMS.txt` is kept as passed and fails only on `README.md`.
2. **Against the draft passed at 19:33Z,** only J.'s ruled edits differ:
   - the title now reads "message 2 read in part";
   - one sentence in correction 3 §1 now says the desk OCR'd all eight 1990–91 columns and searched them, not that it read them;
   - the list's new name appears in every place the old name was used.
3. **No journal text:** no new file holds Kruh's printed words or either 1989 alphabet sheet.
4. **Kruh's 216 printed letters** (*Cryptologia* 15(2), April 1991, p. 176): the desk's own OCR, checked by eye against the page image, hashes to `40056a23b266caf1cac09fb00af3a3ad63d42bb0cc4053cd98de2bee752f06e0`, the value the correction gives.
5. **Figure 5 of Deavours & Kruh 1989,** transcribed by the desk itself:
   - every row is a full, reciprocal alphabet;
   - the canonical form hashes to `b312d0b1b0d3e1c781b7fb2a2a9f0061dafb40f6230d925c9a0c9dcafb3032e1`, the value the dated check gives;
   - the transcription is not published here.
6. **`checks/hc9_sheet1989_check_mobile_v2.py`, rerun with the desk's own transcription and OCR:**
   - 258 of 258 known cells agree;
   - message 1 re-enciphers 234 of 234;
   - message 2 keeps its 149 machine-read letters and decrypts in full to the printed text, 216 of 216, with the decrypt's hash equal to the printed letters'.

   **Not checked by the desk:** the Figure 11 count.
7. **"Without the 1989 alphabet sheet"** holds by the record: the sealed run's `inputs` field in `results/RESULTS_hc9_real_v3.json` lists only the three message files.
8. **The rest:** the quoted line of `CORRECTION_2026-12-09.md`, the citation and DOI, the credit to Matthew Francey, and the Brier score (0.0049) all check.

## J.'s rulings behind this version (by box, 10 Dec)
- **The plain text:** "Cite and count (Recommended)", by 06:20:12Z.
- **The 1989 sheet:** "Yes, as a dated check", by 06:20:12Z.
- **The title:** "'message 2 read in part' (Recommended)", by 19:33:04Z.
- **The push:** "The desk, via my Chrome", by 19:33:04Z.
- The desk marked the first and third options as recommended.

*Pushed by the desk from J.'s Chrome, on his ruling. The commit list and a fresh-clone check follow in the desk's record.*
