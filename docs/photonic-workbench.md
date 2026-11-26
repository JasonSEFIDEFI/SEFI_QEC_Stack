# SEFI photonics workbench

Run from the repository root with Python 3.10+:

~~~sh
python3 -B -m photonic_workbench
~~~

Open http://127.0.0.1:8765/. No third-party Python or JavaScript packages
are needed. Use --port 8766 if the default port is occupied.

## Optical circuit

One photon occupies a superposition of two spatial rails, with a normalized
temporal wave packet on each branch. This is the usual two-mode, one-photon
qubit representation. The simulated pulse intensity is Gaussian with
standard deviation sigma in picoseconds. The optical order is:

1. Prepare the dual-rail qubit and a shared temporal packet.
2. Encode with rail delays \(a_i=\lambda(1+h_i)\), where the saddle heights
   are \(h=(-1,1)\) and scale \(\lambda\geq0\).
3. Apply the shared timing offset, rail-1 differential delay, relative phase
   and independent rail attenuation. Then mix the rails using a real unitary
   rotation of angle theta.
4. Apply output delays \(b_j=\lambda(1-h_j)\) and trace out arrival time.
   Both physical delays are nonnegative. A paired direct path has
   \(a_i+b_i=2\lambda\), so the inverse is realized up to a common delay.
   Signed timing controls are offsets relative to an arbitrary clock origin.

The bypass control keeps the saddle encoder and omits output delays.
The matched flat setup gives both rails delay lambda at each stage.
The same attenuation, rotation, timing and phase model is used for all
three. The plot draws normalized direct-path intensities at their mean
times, while the channel calculation includes crossed paths and jitter.

## Quantum channel

Each input rail is attenuated in a beam-splitter dilation with a separate
loss environment. Lost photons map to vacuum, the third output basis
state. The surviving amplitude on output rail j from input i is
\(M_{ji}\sqrt{\eta_i}\exp(i\phi_i)\), with output packet center
\(a_i+d_i+b_j\). The simulator forms the reduced density matrix by
multiplying each amplitude product by the overlap of its two temporal
packets. Loss, rail rotation and controlled delays compose to a CPTP
channel after including vacuum and tracing the environments.

For a fixed difference \(\Delta\) between two Gaussian packet centers,
the amplitude overlap is \(\exp(-\Delta^2/(8\sigma^2))\). For paths from
different input rails, centered Gaussian differential delay jitter with
variance \(v\) changes the overlap to
\(\sqrt{4\sigma^2/(4\sigma^2+v)}
 \exp(-\Delta^2/[2(4\sigma^2+v)])\).
Relative phase jitter multiplies it by \(\exp(-v_\phi/2)\), where
\(v_\phi\) is in radians squared. These averages assume independent
timing and phase jitter. The Bell score includes every photon emitted
in the model. Vacuum has zero overlap with the target Bell state.
The workbench also shows survival and the Bell overlap conditioned on
survival, with the latter undefined at zero survival.

With 5 ps pulse width and 5 ps saddle scale, shared timing displacement
gives fidelity 1 for the saddle and flat protocols and 0.803265 for the
bypass. A 180-degree relative phase gives zero fidelity despite unit
survival. A complete rail swap likewise gives zero Bell fidelity with
unit survival. Losing one entire rail gives Bell fidelity 0.25 and
survival 0.5. These cases test different aspects of the channel.

## Prior work and remaining hardware questions

- The [Stack saddle branch](https://github.com/JasonSEFIDEFI/SEFI_QEC_Stack/tree/research/saddle-qec)
  contains the abstract finite and continuous recovery experiments. This
  workbench maps the continuous height register to photon arrival time
  using explicit nonnegative delays.
- The [SEFI-PY intervention gate](https://github.com/JasonSEFIDEFI/SEFI-PY/tree/research/photonics-intervention-gate-2026-10-21/research/photonics-intervention-gate-2026-10-21)
  studies a separate pilot-assisted displacement actuator. Its matched
  conventional gate ties the geometry-informed gate within uncertainty.
  This workbench does not use those pilot measurements.
- The optical circuit is an idealized simulator. A lab comparison would
  characterize source width, actual insertion losses, phase drift,
  differential timing jitter, and detector acceptance. Time-integrated
  rail measurements in the X, Y and Z bases, with a separate vacuum count,
  can support process reconstruction with known input states. To infer a
  benefit, compare a device with complementary delays against a flat
  implementation using the same loss budget and input ensemble.

References for the optical representation and temporal mode overlap:
[Knill, Laflamme and Milburn](https://doi.org/10.1038/35051009) and
[Observation of detection-dependent multi-photon coherence times](https://doi.org/10.1038/ncomms3451).
