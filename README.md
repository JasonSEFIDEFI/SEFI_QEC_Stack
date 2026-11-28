# SEFI QEC Stack

Research software for geometric quantum recovery and classical SEFI identity
transport. The quantum experiments run locally with Python 3.10 or newer and
use only the standard library.

## Open the photonics workbench

Run `python3 -B -m photonic_workbench` from the repository root and open
http://127.0.0.1:8765/. Explore a single-photon dual-rail channel under
timing, phase, loss and mixing errors. See the [optical model and launch
instructions](docs/photonic-workbench.md).

## Photonic saddle recovery and a lab validation proposal

We study whether the saddle-coordinate retraction can be implemented as a
coherent optical operation on an unknown qubit. The current prototype uses a
single photon in two spatial rails for the logical qubit and its temporal
wave packet for the height coordinate. Rail-dependent delays encode the two
saddle heights. Complementary nonnegative delays implement the inverse up to
a shared delay, without measuring the payload rail. We score the recovered
channel by its Bell entanglement fidelity, including vacuum from loss.

The coherent construction preserves logical states and reference entanglement
under common arrival-time translations in the ideal model. A matched flat
encoding and decoder give the same result. Differential timing shifts can
leave distinguishable temporal wave packets and reduce logical coherence.
Separately, the finite three-qubit experiment verifies active recovery from a
single bit flip. The optical study below targets timing-induced dephasing in a
single-photon channel.

### What the pilot experiment tests

A separate probe is modeled as sensing the differential delay seen by the
payload. An explicit Gaussian measurement instrument lets us vary how much
the pilot record depends on the payload rail. The controller uses only that
record to set a coherent differential delay. The simulated drift is used to
generate and score trials. The model integrates over every outcome and reports
both photon survival and unconditional Bell fidelity.

The following benchmark uses a 5 ps RMS pulse width, 10 ps RMS differential
drift, 10 ps RMS pilot readout noise, 10° RMS relative phase jitter, and 90%
transmission per rail before any additional loss from the feed-forward stage.
The no-pilot Bell fidelity is **0.7634**. Saddle and flat controls use the same
pilot, correction rule, and optical noise model and give equal scores.

| Difference in mean pilot reading between rails at fixed drift | Bell fidelity with feed-forward, before added loss | Added optical loss at break-even |
| ---: | ---: | ---: |
| 0 ps | 0.8119 | 5.97% |
| 5 ps | 0.8007 | 4.66% |
| 10 ps | 0.7693 | 0.77% |
| 20 ps | 0.6695 | Below baseline even at zero added loss |

The break-even column gives the additional rail-independent loss fraction
that reduces the corrected unconditional Bell fidelity to the no-pilot
baseline. With a rail-independent reading, the model predicts 7.07 ps RMS
residual timing jitter and a 0.0485 absolute increase in Bell fidelity before
added loss. At 10 ps rail dependence, the available loss budget drops below
1%. These values are model predictions for the stated settings. The model
assumes Gaussian timing statistics, zero rail mixing, and ideal coherent
delay control with sufficient range. The [instrument derivation and
assumptions](docs/photonic-pilot.md) describe how the record affects coherence.

### Proposed bench comparison

1. **Characterize the optical path.** Prepare a single-photon dual-rail qubit.
   Measure each rail's transmission, temporal pulse width, relative phase
   drift, and any rail mixing. Characterize the programmed and realized delay
   range, insertion loss, and settling time of the feed-forward stage.
2. **Calibrate the pilot and check for rail information.** Use a known
   differential delay during calibration. Record the pilot and independently
   measured delay together to estimate correlation, calibration residuals,
   and latency. At matched drift settings, collect the pilot record with
   each basis rail prepared in turn. Compare the full distributions and
   report their overlap or held-out rail classification accuracy with
   uncertainty. Use superposition inputs to measure any coherence loss that
   the pilot records alone would miss.
3. **Compare recovery under matched conditions.** Interleave saddle and flat
   layouts under the same input ensemble and drift schedule. Within each
   layout, collect a no-pilot baseline, a pilot-on run with correction
   disabled, and a pilot-on run with correction enabled. Use the same
   pilot and actuator resources across the matched corrected runs. Fit and
   lock the controller on calibration data before scoring held-out drift
   traces. Include common-delay and differential-delay controls.
4. **Report the full logical channel and throughput.** Use known inputs such
   as the six Pauli eigenstates and measure in the X, Y, and Z bases.
   Track vacuum or no-detection outcomes against calibrated input trials,
   with detector inefficiency and dark counts accounted for. Report
   unconditional Bell entanglement fidelity against the identity channel
   from the reconstructed channel, survival, and fidelity conditioned on
   survival. Include trial counts and uncertainty on the paired fidelity
   differences, with drift blocks accounted for if successive trials are
   correlated.

The first experimental question is whether pilot-assisted recovery improves
unconditional fidelity over its no-pilot baseline on held-out drift. The
matched flat control then tests whether the saddle layout changes the
recovered channel under the same conditions. A lab collaboration could start
with paired timing traces and a measured loss budget, then use those data to
choose a drift regime for a single-photon coherence test.

### Reproduce the pilot calculation

From the Stack root, run with Python 3.10 or newer:

```sh
python3 -B -m quantum.photonic_pilot
python3 -B -m quantum.photonic_pilot --noise-ps 10 --rail-offset-ps 0 5 10 20
python3 -B -m pytest -q tests/test_photonic_pilot.py tests/test_photonic_rails.py
```

The simulator emits JSON. The tests check the coherent channel and compare
the analytic pilot result with numerical integration of the measurement
instrument. Pytest is needed for the test command.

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
