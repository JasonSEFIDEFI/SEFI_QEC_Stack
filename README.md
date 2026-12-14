> **Current research — December 2026:** [Geometry-dependent quantum recovery: start here](https://github.com/JasonSEFIDEFI/Research/blob/main/QUANTUM-RECOVERY.md). Includes exact results, frozen computational evidence and Windows/Linux/macOS reproduction instructions. Working research, not peer-reviewed or institutionally endorsed.

# SEFI QEC Stack — Research Software

## Research and software status — December 2, 2026

This repository contains distinct software tracks. The wider mathematical program is summarized in [SEFI-PY](https://github.com/JasonSEFIDEFI/SEFI-PY) and the [Research portfolio](https://github.com/JasonSEFIDEFI/Research); it does not establish QEC performance.

| Track | Where to find it | Evidence and scope |
| --- | --- | --- |
| Legacy identity-state pipeline | [main](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/main) | Rule-based software prototype; heuristic identity scores are not quantum fidelity |
| Standard quantum benchmark | [feat/quantum-benchmark-v1](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/feat/quantum-benchmark-v1/benchmark_pipeline) | Physical reference channels and ideal repetition-code models; 37 recorded benchmark tests and successful CI |
| Photonics workbench | [research/photonic-workbench](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/research/photonic-workbench) | Dual-rail encoding/recovery simulation, optical loss, timing, phase and mode-mixing controls |
| Saddle recovery investigations | [research/saddle-qec](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/research/saddle-qec) | Research models with explicit channel assumptions and matched comparisons |

The standard benchmark and photonics workbench remain on their named branches; a main-branch checkout does not include those additions. Use the instructions for the selected track.

### Relation to current foundational mathematics

The [December 1 public milestone](https://github.com/JasonSEFIDEFI/SEFI-PY/blob/0f573a96e0842ef78ec21064ded28ec2c9f3242f/research/foundational_audit/CP098/CHECKPOINT_R29FB_2026-12-01.md) records conditional canonical reconstruction and Lorentz covariance in a specified worldline model. [SEFI-PY's December 2 roadmap](https://github.com/JasonSEFIDEFI/SEFI-PY/pull/14) separately reports local compatibility and elimination work through R29FQ: 25 tested rational slices are excluded, 20 positive-N candidates require negative gamma, and the recovered gamma = −K branch is inadmissible for K > 0. Completeness and persistent existence remain open. The local development record awaits consolidated publication and isolated reproduction; boundary and exceptional-case work is reported in progress.

These results concern mathematical compatibility, not a new quantum channel, error-correction advantage, or hardware demonstration.

**SEFI Research — Scientific Engineering and Field Integration**

Broad scientific and engineering research spanning computational physics, photonics, quantum information, scientific software, and applied engineering. The original Single Entity Field Interpretation is a specific research hypothesis within this broader program; its historical terminology and mathematical definitions are retained.


**Status: experimental software prototype; not validated quantum error correction.**

This repository contains Python software exploring identity-state encoding, rule-based correction, simulated channel disturbances, and proposed geometric diagnostics associated with SEFI/GWFM. The terminology is part of a research model, not proof of a new physical quantum-error-correction mechanism.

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

## Featured photonics workbench

[Browse the workbench source and launch instructions](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/research/photonic-workbench#open-the-photonics-workbench). Run it locally with Python 3.10 or newer:

```sh
git clone --branch research/photonic-workbench https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack.git
cd SEFI_QEC_Stack
python3 -B -m photonic_workbench
```

Open `http://127.0.0.1:8765/`. The simulator includes optical loss in Bell fidelity and compares saddle, bypassed inverse, and flat setups. The default common-delay case gives unit fidelity for both matched encodings in the model. See the [latest manuscript](https://github.com/JasonSEFIDEFI/SEFI-Manuscripts/blob/cfb09bd14cdd97e31185a3328c46174ccb279b31/Conjugate_Phase_Geometry_AIP_Advances.pdf) for the separate oscillator realization and timing limits.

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

## Research videos and interactive demonstration

[![Photonics video abstract](https://raw.githubusercontent.com/JasonSEFIDEFI/SEFI-Manuscripts/main/media/video-abstracts/photonics_poster.png)](https://youtu.be/ICITJzIhq30)

- [Photonics video abstract](https://youtu.be/ICITJzIhq30).
- [Browser photonics workbench](https://sefi-photonics-workbench.jasondurandutton.chatgpt.site/).
- [All graphical abstracts](https://github.com/JasonSEFIDEFI/SEFI-Manuscripts/tree/main/media/video-abstracts).
- [Current profile and research navigation](https://github.com/JasonSEFIDEFI).

The video and browser interface explain specified simulations and proposals. Matched controls support established subsystem protection and do not establish a curvature-dependent advantage.

## Optional Azure integration

The repository contains [`quantum/azure_job.py`](quantum/azure_job.py) with an Azure Quantum submission wrapper and an optional `azure-quantum` dependency declared in [`pyproject.toml`](pyproject.toml). This is an integration path, **not evidence of a successful cloud job or a hardware QEC demonstration**. Actual target compatibility, credentials, backend execution, and results must be checked independently.

## Scientific and engineering limits

- The software's identity-field corrections are not equivalent to quantum stabilizer measurements or fault-tolerant logical correction.
- The historical fidelity function returns a rule-based score, not a physical overlap or measured logical fidelity.
- A 20-bit register representation is not, by itself, a quantum error-correcting code.
- No logical-error-rate advantage, threshold, latency guarantee, or experimental SEFI mechanism is established here.
- Before making performance claims, specify a physical noise model, reference code and decoder, matched baselines, reproducible seeds, uncertainty, and test hardware.

The SEFI/GWFM/DEFI interpretations remain hypotheses unless independently derived and tested. Preserve mathematical definitions, simulation outputs, and physical evidence as separate categories.

**Author:** Jason Duran Dutton. Research and software development in progress.
