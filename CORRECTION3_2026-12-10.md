# Correction 3: not a first solution; message 2 checked against the printed answer (10 Dec 2026)

This is a new file beside `CORRECTION_2026-12-09.md` and `CORRECTION2_2026-12-09.md`. Both stay as
written (Project Ciphers v2 §3: a correction is a new dated file beside what it corrects).

**Provenance.**
- **Classes:** M, the model's words. F, the counts in §2, which anyone who holds the article can check.
- **Model on record:** `claude-opus-5-5`, the second maker session (`01L2nBPF9j5rm5CcXcdphP4r`),
  10 Dec 2026, drafted from 08:04Z. Revised at 21:11Z by the desk's points of 19:33Z: one sentence in §1.
- **Desk (Gegenstand):**
  - settled priority from Kruh's April 1991 column and sent the points this correction applies (its
    message of 06:21Z on 10 Dec);
  - checks this file after the hash list `SHA256SUMS_2026-12-10_2111Z.txt` was made. Its verdict is added at
    push.
- **What J. did:**
  - pulled Kruh's 1990–91 columns and the other *Cryptologia* items for the desk;
  - ruled by box, by 06:20:12Z on 10 Dec:
    - keep this repo and add this correction;
    - cite and count the journal's text rather than print it;
    - have the 1989-sheet check made as a dated check.
- **Chain:** `prov/CHAIN_hc9.jsonl` is unchanged: 35 entries, head
  `bd365207b1316aae973f8dec6283859c8fd9973cd94812952c2f194ad6b8d65a`. By J.'s ruling of 9 Dec,
  03:34:58Z, corrections take no chain entries.

## 1. Not a first solution
**The source:** Kruh, "Reviews and Things Cryptologic", *Cryptologia* 15(2), April 1991, pp. 167–176,
DOI 10.1080/0161-119191865830. The section "Update on two 1990 challenges" is on pp. 175–176.
- **The solver:** Kruh reports that Matthew Francey of Mississauga, Ontario, sent the only solution
  received.
- **His route,** by Kruh's account: Francey found that the challenge messages had been enciphered with
  the alphabet sheet shown in Deavours & Kruh 1989 (*Cryptologia* 13(3), pp. 251–265). He called his
  solution a "fluke".
- **The answer:** Kruh prints message 2's plain text on p. 176.

**What follows.** The 1990 challenge was solved, and its answer was published, in April 1991. This
repo's recovery is not a first solution, and it makes no first-solution claim.
- **The other columns:** the audit desk OCR'd all eight of Kruh's columns of 1990–91 and searched them for
  the challenge (HC-9, Swedish, Hagelin, Deavours). The 15(2) update is the only passage it found (the
  desk's message of 06:21Z).

## 2. Message 2 against Kruh's printed text
Kruh's plain text is not reproduced here; by J.'s ruling, it is cited and counted. It was compared
letter for letter with `results/MSG2_filled_v3.json` (SHA-256
`e96a09be911000c33be0e73001e53057deed2ba41b2e29ed6123f6d90f6edfe5`), at offset 0. Both are 216 letters
long.

| Letters in `MSG2_filled_v3.json` | Count | Agree with Kruh 1991 |
|---|---|---|
| machine-read (upper case in its `marked` field) | 149 | 149 |
| filled from sense (lower case) | 67 | 24 |
| all | 216 | 173 |

**How the check was made.** It was made twice, independently, and both checks give these counts.
- **The desk** OCR'd p. 176, checked the text by eye against the page image, and compared it with its
  own script (06:20Z on 10 Dec).
- **The maker session** OCR'd the page with tesseract at 300 dpi, checked every line by eye against the
  page image, and compared it with a script written separately.

**A check without the text.** Write the 216 printed letters as one upper-case string with no spaces.
Its SHA-256 is `40056a23b266caf1cac09fb00af3a3ad63d42bb0cc4053cd98de2bee752f06e0`. Anyone with the page
can confirm a transcription against this hash without either side printing it.

**What the counts mean.**
- The machine recovery is right wherever it is machine-certain.
- The sense fills were mostly wrong: 43 of the 67 are not the printed letters.
- `MSG2_filled_v3.json` stays as sealed. The README's weakness 3 now says this.

## 3. The sealed forecast resolves
The sealed plan, `plan/PLAN_hc9_v3M_2026-12-08.md`, forecast "This is a first published break" at
0.07.
- **It resolves on Francey 1991:** not first. The outcome is 0, and the Brier score is 0.0049.
- **The note** scored this forecast a hit on Greenough 1997. `CORRECTION_2026-12-09.md` §5 withdrew
  that.
- **The outcome now rests on Francey 1991.** Greenough 1997 never applied.

## 4. What this corrects
- **`CORRECTION_2026-12-09.md` §4** says "No published solution of the second message is known to us"
  and leaves "the untitled columns of 1990–91" unchecked. Those are Kruh's "Reviews and Things
  Cryptologic", and they are now checked: 15(2) reports Francey's solution. The first correction's net
  effect, that priority "is unresolved", is overtaken. It is settled: not first.
- **`CORRECTION_2026-12-09.md` §5** withdrew "called right" because the evidence then was Greenough 1997.
  The withdrawal stands for that reason. The outcome, not first, is now on record from Francey 1991.
- **The note's "not a first break":** the conclusion holds, by Francey 1991, not by Greenough 1997. The
  note stays as sealed.
- **The README:** weakness 1, the summary under the title, weakness 3 and the "Priority / lane"
  section change in the same push.

## 5. Still unread
Two page runs carry no listed item in the publisher's contents: 15(4), pp. 335–340, and 16(1), after
p. 88. They are still unread, and they no longer bear on priority.

## 6. A dated check, separate from this file
By J.'s ruling, the recovered alphabet-sheet cells were compared with the sheets printed in Deavours &
Kruh 1989. The check was made after Kruh's 1991 answer was known. So it confirms the recovery; it cannot
count as a blind solve. It is `checks/DATED_CHECK_hc9_1989_sheet_2026-12-10.md`.
- **All 258 recovered cells agree** with the article's Figure 5, "Alphabet sheet".
- **Filled from that sheet,** message 2 decrypts in full by machine to Kruh's printed text, 216 of 216.

## Net effect
- The machine-read part of message 2 is confirmed by the published answer. With the 1989 sheet, after
  the fact, the whole message is.
- Priority is settled: not first.
- Most of the 67 sense fills are shown to be wrong.
- Nothing sealed changes.
