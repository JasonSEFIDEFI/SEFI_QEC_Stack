# Coherent saddle encoding and vertical displacement recovery

From the SEFI_QEC_Stack checkout, run:

```sh
python3 -B -m quantum.saddle_displacement
python3 -B -m unittest discover -s tests -p 'test_saddle*.py' -v
```

The model uses a two-dimensional location register and a height register.
The logical basis locations are (0,1) and (1,0), with heights −1 and +1
on the unit saddle z = x² − y². With a fixed height packet g, the encoder
coherently maps each basis state b to its location tensored with the packet
translated by that location's saddle height. Thus a superposition is encoded
across the two locations and their respective heights.

Write T(d) for height translation by d, h(b) for saddle height and U for the
unitary that applies T(h(b)) controlled by location b. The encoder appends g
and applies U. The decoder applies U† and traces out height. These operations
are CPTP. The inverse shear implements the manuscript's residual
z − h(b) while coherently retaining the location amplitude. Physically
measuring the location would destroy the phase this encoding carries.

For a common vertical translation T(d), every encoded branch transforms as
T(−h(b)) T(d) T(h(b))g = T(d)g. The displaced packet is therefore identical
in both branches after decoding, and tracing it out preserves the full
logical density matrix and any reference entanglement. The argument holds
for all real d on a continuous height register, all modular shifts in the
finite simulation, and mixtures of these shifts. The decoder uses the
surface and the noisy register. It receives neither d nor the logical state.

The finite experiment uses seven cyclic height bins. It checks all logical
matrix units and the Bell state for every shift. Its exact Bell fidelity is
1 with the saddle decoder and 1/2 when the decoder simply discards height
from the same noisy saddle encoding. With a Gaussian height packet of
position standard deviation 0.5, the corresponding analytic fidelities
are 1 and about 0.567668. The Gaussian calculation uses the overlap of the
two residual packets, exp(−gap² / (8 sigma²)), and the test independently
integrates that overlap.

The ablation shows that the decoder must account for the saddle heights
when the encoder uses them. An encoder and decoder that both use a flat
surface also score 1 for this noise. The protected degree of freedom is
the location register, and the common vertical noise acts only on height
in the decoded coordinates. A conventional controlled translation
implements the same inverse shear. This establishes coherent geometric
encoding and decoding in the stated register model. A SEFI-specific
photonic mechanism still requires a demonstrable physical location/height
mapping, a feasible coherent shear, and a noise model that includes
location-dependent displacement and phase errors.

## Location-dependent noise control

Run:

```sh
python3 -m quantum.saddle_displacement --differential --bin-gap 1 --gaussian-gap 0.2
```

The differential translation shifts both locations by the common amount and
adds an extra shift at logical location 1. After the same saddle decoder,
the residual packets now differ by that extra shift. Tracing them out leaves
the logical populations unchanged and multiplies the off-diagonal entries
by their overlap. For seven discrete bins, any nonzero difference modulo
seven gives orthogonal residuals and Bell fidelity 1/2. In the continuous
Gaussian model, a gap of 0.2 and width 0.5 gives about 0.990099. Use
`--sigma` to change the width. Bin counts and continuous packet coordinates
use separate model units.
