# SEFI QEC Stack | Quantum information research software

**Reference quantum channels, decoder benchmarks and exploratory recovery prototypes**

How can we test a recovery method against a fair conventional baseline? This repository separates the standard quantum software from the original identity-state prototype and the more specialized photonic studies.

<p align="center"><img src="https://raw.githubusercontent.com/JasonSEFIDEFI/Research/54994877645af3b1de3e001b54b78e431ac64ea3/assets/geometry-aware-qec/qec-geometry.webp" alt="Three geometries in quantum error correction" width="820"></p>

*Conceptual artwork from the December 2026 perspective, not a new hardware code. [Research perspective](https://github.com/JasonSEFIDEFI/Research/blob/main/Geometric-QEC/README.md).*

## Pick the correct track

| Track | Where to begin | What it establishes |
|---|---|---|
| Standard quantum reference benchmark | [Benchmark guide](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/feat/quantum-benchmark-v1/benchmark_pipeline) | Seeded channels and ideal repetition codes, documented tests and CI |
| Saddle recovery models | [Saddle research guide](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/blob/research/saddle-qec/docs/saddle-qec.md) | Explicit model assumptions and matched comparisons |
| Photonic design workbench | [Workbench guide](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/blob/research/photonic-workbench/docs/photonic-workbench.md) | Exploratory photonic models and reference comparisons |
| Legacy identity pipeline | [main](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/main) | Rule-based software; identity match score is not quantum fidelity |
| Current exact quantum recovery result | [Separate frozen SEFI-PY evidence](https://github.com/JasonSEFIDEFI/SEFI-PY/tree/f437656f92f06d8948e1241a0b41bb075361ceab/research/quantum_recovery) | A model-specific certificate; not an outcome of the legacy Stack |

The branches are separate. Start with the standard quantum benchmark if you are evaluating the software as a QEC researcher or developer.

## Standard quantum benchmark package

The [benchmark guide](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/blob/feat/quantum-benchmark-v1/benchmark_pipeline/README.md) documents seeded state generation, Kraus noise channels, reusable APIs, a packaged CLI, syndrome-only reference decoder comparisons, train/test boundaries, and input hashes. The [research ledger](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/blob/feat/quantum-benchmark-v1/benchmark_pipeline/RESEARCH_LEDGER.md) records 37 benchmark tests and 25 existing Stack tests for that implementation.

The [three Linux CI jobs](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/actions/runs/40046229740) passed on Python 3.10, 3.12 and 3.14, including installation, tests, and CLI examples. The [separate SEFI-PY adapter job](https://github.com/JasonSEFIDEFI/SEFI-PY/actions/runs/40046235231) also passed. These results apply to the implementation commits in the linked runs, not every branch or later revision.

```sh
git clone --branch feat/quantum-benchmark-v1 https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack.git sefi-quantum-benchmark
cd sefi-quantum-benchmark
python -m pip install -e "./benchmark_pipeline[test]"
python -m pytest benchmark_pipeline/tests -q
sefi-benchmark qec runs/phase3 --seed 42 --shots 1000 --code phase3
sefi-benchmark benchmark runs/phase3
```

The output directory must be new. These are small-system numerical reference models with ideal one-round matched-Pauli repetition-code assumptions. They do not demonstrate fault tolerance, a SEFI advantage, or hardware execution.

## Legacy main-branch implementation

- [`stack.py`](stack.py) — `sefi_qec_pipeline(observables, channel_model)`, which orchestrates identity construction, propagation, encoding, a supplied channel, decoding, rule-based correction, and diagnostics.
- [`core/identity_types.py`](core/identity_types.py) — `Phi` identity-state data object.
- [`codec/sefi_codec.py`](codec/sefi_codec.py) — encoding and decoding wrappers.
- [`qec/stabilizer.py`](qec/stabilizer.py) — rule-based identity checks and corrections; not a demonstrated physical stabilizer code.
- [`fidelity/fidelity.py`](fidelity/fidelity.py) — a **heuristic identity-match score**, despite its historical function name. It is **not quantum-state fidelity** and does not establish a physical fidelity bound.
- [`quantum/circuits.py`](quantum/circuits.py) — a 20-bit representation and parity calculation; its `syndrome()` implementation is explicitly a placeholder, not stabilizer syndrome measurement.
- [`tests/test_stack.py`](tests/test_stack.py) — source-level software tests for the pipeline and selected behaviors.

**Correction to earlier documentation:** the main orchestrator is `stack.py` at repository root, **not** `qec_stack/stack.py`. There is no verified `QECStack().run()` API here.

## Reproduce the legacy main-branch pipeline

From the repository root in a suitable Python environment:

```bash
python -m pytest tests/test_stack.py
python stack.py
```

These commands concern the legacy main-branch pipeline. The benchmark CI results above apply to the separately named benchmark implementation. Review the test results, environment, and dependencies before reporting success. The direct pipeline entry point is `sefi_qec_pipeline(observables, channel_model)`.


## Optional Azure integration

The repository contains [`quantum/azure_job.py`](quantum/azure_job.py) with an Azure Quantum submission wrapper and an optional `azure-quantum` dependency declared in [`pyproject.toml`](pyproject.toml). This is an integration path, **not evidence of a successful cloud job or a hardware QEC demonstration**. Actual target compatibility, credentials, backend execution, and results must be checked independently.


## Photonics: what comes next

The next research question is whether a candidate recovery strategy remains useful when photon loss, imperfect measurements, hardware constraints, and resource accounting are specified. Matched controls have not established a curvature-dependent advantage; no fault-tolerant threshold or hardware performance is claimed.

[Current quantum recovery research](https://github.com/JasonSEFIDEFI/Research/blob/main/QUANTUM-RECOVERY.md) · [QEC design perspective](https://github.com/JasonSEFIDEFI/Research/blob/main/Geometric-QEC/README.md) · [Graphical abstracts](https://github.com/JasonSEFIDEFI/SEFI-Manuscripts/tree/main/media/video-abstracts)

---
[Previous README (Git history)](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/blob/b41fd74bb0c54c2c280223cbbe48b4ff6e22e320/README.md) · [Research programme](https://github.com/JasonSEFIDEFI/Research)

## Rights and attribution

See [research license](LICENSE.txt); commercial use requires prior written permission. Dependency-specific terms apply separately. [Rights, image credits and licensing](https://github.com/JasonSEFIDEFI/Research/blob/main/RIGHTS_AND_LICENSING.md).
