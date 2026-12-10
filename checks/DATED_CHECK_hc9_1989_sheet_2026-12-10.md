# Dated check: the 1989 alphabet sheet against the recovered machine (10 Dec 2026, 08:09Z UTC)

**Made after the answer was known.** Kruh printed message 2's plain text in April 1991, and the maker
session had read that page before this check ran. So this check confirms the recovery. It is not a blind
solve, and it is no hit under any sealed plan.

**Provenance.**
- **Classes:** M, the model's words. F, the counts and hashes in the two output files.
- **Model on record:** `claude-opus-5-5`, the second maker session (`01L2nBPF9j5rm5CcXcdphP4r`).
- **Desk:** checks this file before push. Its verdict is added at push.
- **What J. did:**
  - ruled by box, by 06:20:12Z on 10 Dec, that this check be made as a dated check;
  - carried the 1989 article here on 9 Dec, and Kruh's columns on 10 Dec.

## Weaknesses first
1. **It comes after the answer.** See above.
2. **The first reading of the figures was wrong.**
   - Version 1 of the script read each printed row as 13 letter pairs. No row matched any drum line: the
     best agreement was 52 and 48 of 258, about what chance gives.
   - Version 2 reads each row as a 26-letter strip under the ordered alphabet A to Z, as the article's own
     BASIC program reads its sheet. The two-letter groups are only spacing.
   - Version 2 was written after version 1 failed. Both scripts and both outputs are here.
3. **The sheets were transcribed by eye** from the article's page images. They are not reproduced here,
   because the article is in copyright.
   - The canonical form is 16 lines of 26 capital letters, each line ending in a newline.
   - Its SHA-256 is `b312d0b1b0d3e1c781b7fb2a2a9f0061dafb40f6230d925c9a0c9dcafb3032e1` for Figure 5 and
     `660f52b177f07892456893caf8c552dd96b86b7ed51a6a2901c482d8c9412c54` for Figure 11.
   - So a reader with the article can check a transcription without either side printing it.
4. **The map from drum lines to sheet rows was found from the data,** not from the article's account of
   the drum. Its Figures 3 and 9 were not used. The solver's drum line *l* uses Figure 5's row *m*[*l*],
   counting rows from 0 at the top: *m* = [5, 13, 1, 9, 7, 15, 3, 11, 6, 14, 2, 10, 8, 0, 4, 12]. It is a
   permutation.
5. **Message 1's 234 of 234 is not independent.** The 258 known cells came from message 1.

## What it shows
- **Figure 5 is the sheet.** Its caption is "Alphabet sheet". All 258 recovered cells agree with it, and
  each drum line matches exactly one of its rows.
- **Figure 11 is not.** Its caption is "Alphabet sheet used in Basic program". Its best agreement is
  50 of 258.
- **Filled from Figure 5,** the other 158 cells give:
  - message 1 re-enciphered, 234 of 234;
  - message 2 at `TRELA`: all 149 machine-read letters kept, and the message decrypted in full by
    machine to Kruh's printed text, 216 of 216.
- **The new evidence is in 67 letters.** They pass through cells that message 1 never fixed, and now they
  all agree, 67 of 67.
- **The two texts are equal by hash.** The full decrypt's SHA-256 equals that of Kruh's 216 printed
  letters: `40056a23b266caf1cac09fb00af3a3ad63d42bb0cc4053cd98de2bee752f06e0`.
- **It fits Kruh's account** that Francey found the 1989 sheet had been used.

## Files here
| File | What |
|---|---|
| `hc9_sheet1989_check_mobile_v1.py`, `OUTPUT_hc9_sheet1989_check_mobile_v1.txt` | the wrong reading (pairs): no match |
| `hc9_sheet1989_check_mobile_v2.py`, `OUTPUT_hc9_sheet1989_check_mobile_v2.txt` | the strip reading: this check |
| `hc9_msg2_vs_kruh1991_mobile_v1.py`, `OUTPUT_hc9_msg2_vs_kruh1991_mobile_v1.txt` | the counts in `CORRECTION3_2026-12-10.md` §2 |

**To rerun.** You need two inputs that are not here:
- your own transcription of the two figures, as 13 two-letter groups per line;
- an OCR of p. 176 of *Cryptologia* 15(2). The scripts take the plain text between the words
  "plaintext is:" and "The article on Chaocipher".

```
python3 -I hc9_sheet1989_check_mobile_v2.py REPO_DIR FIG5.txt FIG11.txt KRUH_P176.txt
python3 -I hc9_msg2_vs_kruh1991_mobile_v1.py REPO_DIR/results/MSG2_filled_v3.json KRUH_P176.txt
```

The scripts print counts and hashes only, never the journals' letters.
