# PC-000335 · Sharp recoil for reflected optical ringdowns

The sharp continuous ratio is **4√3/7**. The least possible integer score is **989744**, down from 2000000. The submitted four-square identity uses the rational upper endpoint `61859/62500`; the irrational optimum itself cannot be encoded as a rational Gram matrix.

Run from this directory with Python 3.10 or newer. No third-party packages are needed. Set `TASK` to the root of the official PC-000335 task, with its verifier files intact.

```sh
python3 generate_certificate.py
python3 -O verify_optimality.py
python3 -B "$TASK/tests/verifier/check.py" submission | cmp - check_output.txt
```

`submission/certificate.json` is the only submission file. `verify_optimality.py` derives the forms from the initial fields without loading the generator or official code. It checks the polynomial determinant, both equality spaces, the submitted Gram matrix and the score bracket. Checks remain active with `-O`.

See [Proof.md](Proof.md) for the physical reduction and [log.md](log.md) for the run record. The result concerns the fixed two-branch cell, not arbitrary dispersive media.
