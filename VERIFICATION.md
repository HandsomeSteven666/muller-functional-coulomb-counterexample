# Verification

From the repository root:

```sh
python -m pip install -r verification/requirements.txt
python verification/muller_unit_charge_certificate.py
python verification/muller_finite_mechanism_independent_check_round2.py
sha256sum -c SHA256SUMS.txt
```

The first script reports 52 checks on exact finite-model algebra and cubature identities. The second reports 46 exact zero identities and separately reports numerical diagnostics in the 220-dimensional three-electron space. Neither is a certification of the Dirichlet realization, full-space variational limits, or existence of the final nuclear configuration. Those steps are analytic arguments in the manuscript. The public release excludes earlier versions and working notes.
