# First release and validation

Status: 0.3.0-rc.1 public source release candidate, not separately tagged, independently validated, or empirically evaluated. Repository publication does not by itself establish an installed skill, independent agents or empirical effectiveness. Run from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/build_packages.py
python scripts/build_packages.py --check
```

The P-series and commission tests are deterministic synthetic contract checks of the reference gates. Package contract tests also confirm that both ZIPs contain the exact reference code and that their checksums match. These checks verify decision boundaries on supplied input and package contents, not actual model quality, source authenticity, execution, observed remote readback, or independent judgment. Before publication: review documentation and code, inspect the output against each scenario, verify license/attribution, run tests and package checks on the destination, publish only public-safe artifacts, read back canonical URL and HEAD, check downstream links, and register actual release evidence. Do not publish private test fixtures. The ZIPs support offline use; they do not install a skill or run an autonomous service. Manual installation remains host-dependent.

ADR adds deterministic receipt checks and synthetic examples, not an empirical claim. Compare direct, simulated, actual delegated and mixed runs on source fidelity, corrected errors, useful disagreement, cost and continuity before claiming benefit.
