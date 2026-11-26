# SEFI QEC Stack

Research software for geometric quantum recovery and classical SEFI identity
transport. The quantum experiments run locally with Python 3.10 or newer and
use only the standard library.

## Open the photonics workbench

Run `python3 -B -m photonic_workbench` from the repository root and open
http://127.0.0.1:8765/. Explore a single-photon dual-rail channel under
timing, phase, loss and mixing errors. See the [optical model and launch
instructions](docs/photonic-workbench.md).

## Run the quantum experiments

From the repository root:

```sh
python3 -m quantum.saddle_displacement
python3 -m quantum.saddle_displacement --differential --bin-gap 1 --gaussian-gap 0.2
python3 -m quantum.saddle_qec
python3 -m quantum.saddle_calibration
python3 -m quantum.saddle_transfer
python3 -m quantum.saddle_noise_lab
python3 -m unittest discover -s tests -p 'test_saddle*.py' -v
```

- [Saddle displacement](docs/saddle-displacement.md) encodes a logical qubit
  across two saddle locations and coherently removes the surface height after
  a common vertical displacement. The differential control imposes an extra
  shift at one location and measures the loss of coherence.
- [Saddle repetition code](docs/saddle-qec.md) implements exact three-qubit
  bit-flip recovery with geometrically labelled syndrome sectors.
- [Calibration benchmark](docs/saddle-calibration.md) compares the saddle
  correction against conventional fits under aligned and off-model drift.

Run the full repository suite with `python3 -m pytest` in an environment
with pytest installed.

## Classical identity pipeline

`python3 stack.py` runs the corruption examples. The Python entry point is
`stack.sefi_qec_pipeline(observables, channel_model)`. It encodes identity
fields into a bitstring and scores field reconstruction. Its fidelity score
describes classical fields. The quantum experiments above use density
matrices and entangled-reference fidelity.

## Azure Quantum

Install the optional Azure integration with:

    pip install -e ".[azure]"

Set these workspace variables before running an Azure job:

    AZURE_QUANTUM_SUBSCRIPTION_ID
    AZURE_QUANTUM_RESOURCE_GROUP
    AZURE_QUANTUM_WORKSPACE_NAME
    AZURE_QUANTUM_LOCATION
    AZURE_QUANTUM_TARGET
    AZURE_QUANTUM_PROVIDER_ID (optional)

Authenticate through the standard Azure credential chain, for example with
`az login`. The Python integration generates a 20-qubit OpenQASM circuit and
supports submission, status refresh, result retrieval, and cancellation:

    from quantum.azure_job import AzureSEFIJob
    from quantum.circuits import build_circuit

    job = AzureSEFIJob()
    job.connect()
    job.submit_register(build_circuit(phi))
    job.refresh()
    results = job.result()

The Q# source files are under `quantum/qsharp/` and are included as package
data for downstream QDK workflows.

## License

See [LICENSE.txt](LICENSE.txt).
