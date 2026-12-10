# Package 4 — the run package (authoritative binaries held at desk)

Package 4 is the binary set that produced `results/RESULTS_hc9_real_v3.json`. Its `SHA256SUMS` is on
record as `892d8b30…` (per the note header: "Plan v3-M sealed and delivered to J. as package 4
(SHA256SUMS `892d8b30…`) before `solve_real.py` ran").

Binaries (hashes as recorded in RESULTS_hc9_real_v3.json `scripts`):
- `kp.c`   `8e3137e71a1134b599c44c45fbba65a91923b75c03a1e00d9da98e673f4c4dc4`
- `kp.so`  `115b80fb7ad5c2e7c604a9815eda9c87ff0ad0e3f4ca2dea03fa85f2a6b8d4b7`
- `kp_core.py`    `83db73910f6f3c2715278dce0ff5fd79faf3e93d947b97a04db9ba35768de6e3`
- `solve_real.py` `5fb3e313c2abcd290a7fd49b831a21a2333431c5e6ae6bdc50d453a85e4a99ef`

**Included.** Package 4's sealed `kp.c` and `kp.so` are in the repo at `desk/sealed_pkg4/`, supplied by
the desk from the locked package; their hashes match this list. They were overwritten on disk by package 5
in the original workspace, but the build is **deterministic**: the desk rebuilt `kp.so` from `kp.c` with
`gcc 13.3.0 -O2 -shared -fPIC -lm` and got `115b80fb…` byte for byte, and reran `solve_real.py` to the
same result. (This supersedes the earlier caution in `CORRECTION_2026-12-09.md`; see
`CORRECTION2_2026-12-09.md`.)

`kp_core.py` and `solve_real.py` ARE byte-identical on disk (hashes above match the current files) and
are included under `solve/`.
