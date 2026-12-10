# Package 5 — on-disk binaries (built after the run)

Package 5 is the binary set currently on disk and included under `solve/`. It adds `msg2_brute_known`
to package 4 and was built ~2.5 min after the run finished (see `CORRECTION_2026-12-09.md`).

- `kp.c`   `5d8dea8c76021c56aa8e02d4661d71ecd8e61c4e4813de667967f86990e070be`  (build mtime 2026-12-08T16:57:41.735615Z)
- `kp.so`  `772fc9e9b1f2ade8c0390fd805496820bd2936a715c1c6ecf3b817610e7da24a`  (build mtime 2026-12-08T16:57:42.039776Z)
- `kp_core.py`    `83db73910f6f3c2715278dce0ff5fd79faf3e93d947b97a04db9ba35768de6e3`  (shared with pkg 4)
- `solve_real.py` `5fb3e313c2abcd290a7fd49b831a21a2333431c5e6ae6bdc50d453a85e4a99ef`  (shared with pkg 4)

Hashes above are to be re-verified against `SHA256SUMS.txt` at the repo root.
Package 5 did **not** produce the published result; package 4 did.
