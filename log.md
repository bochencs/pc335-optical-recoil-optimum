# Reproduction record · PC-000335

2026-12-13 · Python 3.13.13 · standard library only.

- Expanded the initial field observables by polarization of their quadratic forms. Both energy blocks passed the positivity check. The determinant coefficients in ascending order, multiplied by 160000, were `(2304, 0, -4704, 0, 2401)`.
- Checked both independent vectors at each signed eigenvalue over the rationals with a formal square root of three. The squared lower and upper tick margins were 30903599 and 66091264.
- Generated four rational squares, reconstructed the complete Gram matrix and obtained `C = 61859/62500`. The official checker verified the local balances and returned L3, score 989744, against 2000000. Its stdout is `check_output.txt`.

SHA-256 of the official `tests/verifier/check.py`: `dd778f5d91dbb86da1a3eadcaa5ccbde9e0937ecc5add4af8388e6690e5af88a`.

SHA-256 of `submission/certificate.json`: `b3dce2249353a6db6585864e1b8ed443607ece4d3898aedf3e9a37190f642a1d`.
