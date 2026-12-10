# DESK PASS · HC-9 repo, the final round · 9 Dec 2026, 18:16Z (UTC)

**Provenance.**
- **Classes:** M, the desk's words (Gegenstand, the audit desk), throughout.
- **Model on record:** `claude-opus-5-5`, the desk session's configured model.
- **What J. did:** carried the maker's files of 17:48Z to the desk. He uploads the repo himself.
- **Where it sits:** `desk/`, added at push with its receipts in `desk/receipts/`, and not listed in `SHA256SUMS.txt`. The README's provenance block says so (N3).

## Verdict: pass

The repo as zipped at 16:51:58Z is fit to push:
- `cipher-hc9-1990_20261209T165158Z.zip`, SHA-256 `54754066edad97c4f7668d3d5ad728dfa1e765c5c42ec95c20306bbb65402624`;
- its `SHA256SUMS.txt`, SHA-256 `80242f09a199f7fdb7c9471e78c85005f13d877f6c851de822406effafeafe98`.

This pass names both hashes. Its own receipts therefore fix them too.

## What the desk checked, with its own commands, 18:09–18:14Z

1. **The zip.**
   - 93 files and no folder entries.
   - `SHA256SUMS.txt` lists 92 of them, and all 92 verify. The only file it doesn't list is itself.
2. **Against the 15:07Z version, which the desk passed at 16:39Z** (`cipher-hc9-1990_20261209T150728Z.zip`, `4af0a00d3a1e684440e931454b1e625acb27443964c24fc00e6e3cb431e3de3e`):
   - 86 files are byte-identical.
   - 2 changed: `README.md` (now `1a942e2316263fda67d83c3d420be72e3c51eaf3fdd0ca4cf904c6efb5bf3816`) and `SHA256SUMS.txt`.
   - 5 are new: `.gitattributes`, the N7 proof and the three N5 receipts.
   - None were removed.
   - The new hash list differs from the old one in exactly six lines: the README's, and the five new files'.
3. **N1 to N7, as the desk sent them at 16:39Z.** Each is in the desk's words, and each old wording is gone.
   - **N1:** the title, and the summary under it. The summary was one sentence over lines 3 and 4, so both lines were replaced. The desk agrees with that reading. Its own figures hold against weakness 3: 149 + 67 = 216.
   - **N2:** "as the desk asked at 07:37Z".
   - **N3:** the desk line of the provenance block.
   - **N4:** `.gitattributes` holds exactly `* -text` and a newline. It is listed in `SHA256SUMS.txt` and under Layout, and the Verify sentence is in.
   - **N5:** see item 5.
   - **N6:** weakness 1's last sentence, after "Not yet checked: the untitled columns of 1990–91."
   - **N7:** the anchor sentence, the command and the node sentence, together under "The lock in Bitcoin".
4. **Beyond the list.** Three further lines are accurate against the desk's record:
   - the provenance line for this version;
   - the desk line's account of the 07:37Z fix and of the 16:39Z pass;
   - that J. carried the desk's message of 16:39Z.
5. **The new files.**
   - The N5 receipts are byte-identical to the desk's. Both verify against `desk/DESK_CORRECTION_pass_0137Z_and_slot_2026-12-09_0334Z.md` and against its query: DigiCert at 03:33:32Z, Sectigo at 03:33:33Z.
   - The N7 proof (`c699956c915d104b74a98f6a641417993f6640e738b7cb7d27adee4c77932e5a`) is byte-identical to the desk's.
     - Its file digest is the lock list's, `2c02f7e82ae293269add1f4acd8d853e244776fb415a93c8cb0f76f744befc4b`, and its attestation is Bitcoin block 979,355.
     - `ots info` prints the merkle root `110cbdb2a74025af33ed08ad19b7179c9b7e5c4e42dbe294566872d28e7ae2a4`.
     - At 18:14:10Z, `https://mempool.space/api/block/000000000000000000009e3bcb0d42bd3a678a2a4a2dc3527aab601ebbed9aa0` (440 bytes, SHA-256 `84ea099f21a329d6c7797115d33efaa2eff7d2fe931fbdcb35b5b4cae8a699a8`) gave block 979,355 the same merkle root and a header time of 01:53:18Z. The chain tip was 979,455.
     - `ots verify` (client 0.8.0) stops without a Bitcoin node, as the README says.
6. **What may be published.**
   - No PDF and no image is in the tree.
   - No "solved" stands as a claim about message 2. The word stays only in the change lists, and in sealed or earlier files that are left as they were.
   - `README.md` and `SHA256SUMS.txt` have LF line endings only.
7. **The repo on GitHub.** At 18:14:17Z the public API gave `TheLightningCount/cipher-hc9-1990` as public, default branch `main`, and "This repository is empty."

## What this pass does not show

- **That the plan was sealed before the run** inside the maker's workspace. Weakness 2 says so.
- **The search for prior work is not complete.** The untitled columns of 1990–91 and the two page runs are unchecked. Weakness 1 says so.
- **That the push matches this zip.** After the push, check it on a clone with `sha256sum -c SHA256SUMS.txt`.

## Stamps

- **This pass is stamped** with DigiCert and Sectigo (RFC 3161) and with Bitcoin (OpenTimestamps). Its receipts are in `desk/receipts/`.
- **Its `.ots` is pending at push.** A completed proof will be added later as a new file, as N7 was.
- **The desk stamped `SHA256SUMS.txt` too.** Those receipts stay in the desk's record, because the web upload takes at most 100 files. This pass carries the list's hash, so its own receipts fix the list as well.

To check a receipt (the DigiCert and Sectigo roots are in standard system stores):

```
openssl ts -verify -data desk/DESK_PASS_hc9_repo_final_2026-12-09_1816Z.md -in desk/receipts/DESK_PASS_hc9_repo_final_2026-12-09_1816Z.md.timestamp.digicert.com.tsr -CApath /etc/ssl/certs
```
