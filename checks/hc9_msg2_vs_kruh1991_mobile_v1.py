# Mobile maker chat, 10 Dec 2026. Model on record: claude-opus-5-5. Written independently of the desk's
# hc9_vs_kruh1991_desk_v1.py. Compares the repo's message-2 reading with the plain text Kruh printed in
# Cryptologia 15(2), April 1991, p. 176, as OCR'd here with tesseract and checked by eye against the page
# image. Prints counts only; the journal's text is never printed or written out.
# Usage: python3 -I hc9_msg2_vs_kruh1991_mobile_v1.py MSG2_filled_v3.json OCR_p176.txt
import json, sys, re, hashlib
rep = json.load(open(sys.argv[1]))
ocr = open(sys.argv[2]).read()
m = re.search(r"plaintext is:(.*?)The article on Chaocipher", ocr, re.S)
printed = "".join(ch for ch in m.group(1).upper() if "A" <= ch <= "Z")
marked, filled = rep["marked"], rep["filled_decrypt"]
print("printed letters:", len(printed), "| repo letters:", len(filled), "| repo start:", rep.get("start"))
print("sha256 of the printed letters as OCR'd (to match the desk's, without the text):",
      hashlib.sha256(printed.encode()).hexdigest())
if len(printed) != len(filled):
    sys.exit("length differs: stop and read the page")
mach = [i for i, c in enumerate(marked) if c.isupper()]
fill = [i for i, c in enumerate(marked) if c.islower()]
print("machine-read:", len(mach), "agree:", sum(filled[i] == printed[i] for i in mach))
print("filled from sense:", len(fill), "agree:", sum(filled[i] == printed[i] for i in fill))
print("all:", sum(a == b for a, b in zip(filled, printed)), "of", len(printed))
best = max(range(-5, 6), key=lambda o: sum(filled[i] == printed[i + o] for i in range(len(filled)) if 0 <= i + o < len(printed)))
print("best offset in -5..5:", best)
