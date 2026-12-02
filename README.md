# Shaded lightcones (SLC)

> [!WARNING]
> The `qiskit-addon-slc` package is deprecated and will not receive further updates. Its
> functionality has moved to the `qiskit_mitigation.slc` module of the `qiskit-mitigation` package.

- Documentation: https://qiskit.github.io/qiskit-mitigation/
- GitHub: https://github.com/Qiskit/qiskit-mitigation
- PyPI: https://pypi.org/project/qiskit-mitigation/

To migrate, install `qiskit-mitigation` and update your import locations as follows:

| Deprecated location              | New location                          |
|----------------------------------|---------------------------------------|
| `qiskit_addon_slc.bounds`        | `qiskit_mitigation.slc.bounds`        |
| `qiskit_addon_slc.utils`         | `qiskit_mitigation.slc.utils`         |
| `qiskit_addon_slc.visualization` | `qiskit_mitigation.slc.visualization` |
| `qiskit_addon_slc.globals`       | `qiskit_mitigation.slc.globals`       |

----------------------------------------------------------------------------------------------------

### License

[Apache License 2.0](LICENSE.txt)

----------------------------------------------------------------------------------------------------

### References

[1] Andrew Eddins, et al., [Lightcone shading for classically accelerated quantum error mitigation](https://arxiv.org/abs/2409.04401v1), arXiv:2409.04401v1 [quant-ph].

[2] Samantha V. Barron et al., [Observable Estimation in the Absence of Classical Verification](https://arxiv.org/pdf/2607.25998), arXiv:2607.25998 [quant-ph].
