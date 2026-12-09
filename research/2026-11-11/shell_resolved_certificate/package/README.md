# Jeromie Beasley — SU(3) connection-energy reproduction package

Packaged November 11, 2026. Jeromie Beasley authored the underlying research, the
three mathematical constructions and the SU(3) source repository. The
application to these cutoff blocks, the residual calculation, and this package
were prepared with ChatGPT assistance. The three upstream Python files are
unchanged from commit `3422e89cc966a32ca41b54a6245904a6cb24563b` and retain the
repository's MIT license. This package records attribution and the exact source
revision used for the calculation.

- [Jeromie Beasley, Non-Normality Is Connection Energy, v15](https://zenodo.org/records/23787997)
- [Jeromie Beasley, The Square Case, §11.4](https://zenodo.org/records/21855591)
- [Jeromie Beasley, IQGT, §§2 and 7.2, public release](https://zenodo.org/records/23351266)
- [Jeromie Beasley, IQGT v7.3.1, source consulted](https://drive.google.com/file/d/1yQeqVAXQwICNl4Ey26Qd50YVJSHk9AoV/view)
- [Jeromie Beasley, yang-mills-lean, pinned revision](https://github.com/dicipler-pixel/yang-mills-lean/tree/3422e89cc966a32ca41b54a6245904a6cb24563b)

## Reproduce offline

Extract the ZIP and run these commands from this directory using Python 3.10 or
later. The files are bundled, and the calculations use only the standard
library. Running them is optional. See `recorded_results.txt` for the results
already obtained before packaging.

```sh
python verify_one_loop.py
python verify_two_plaquette.py
```

See `METHOD.md` for the identities, assumptions and interpretation.
`SHA256SUMS.txt` records the packaged file hashes.
