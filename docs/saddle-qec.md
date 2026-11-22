# Exact saddle-coordinate recovery

This experiment encodes one logical qubit in three physical qubits, corrects
one unknown bit flip or no flip, and returns one logical qubit. It uses a
finite quantum model inspired by the manuscript's saddle surface. The result
is the three-qubit repetition code in saddle coordinates.

## Run

From the Stack root with Python 3.10 or later:

```sh
python3 -B -m unittest discover -s tests -p test_saddle_qec.py -v
python3 -B -m quantum.saddle_qec
```

The report uses exact rational arithmetic for all channel coefficients and
Bell overlaps. It requires only the Python standard library and has no random
sampling. The tests include complex density matrices with exactly representable
dyadic entries.

## Construction and exact check

Set $V|0\rangle=|000\rangle$ and $V|1\rangle=|111\rangle$.
Let $E_s$, for $s=0,1,2,3$, be $I,X_{\rm low},X_{\rm middle},X_{\rm high}$.
The channel uses Kraus operators $\sqrt{p_s} E_s$, where nonnegative
$p_s$ sum to one. The eight vectors $E_s V|b\rangle$ form a physical
orthonormal basis. In particular the Knill–Laflamme compressions are
$V^\dagger E_r^\dagger E_s V=\delta_{rs}I_2$.
This suffices for errors whose Kraus operators lie in the same linear span,
provided those operators define a channel.
[Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034)

Use $x=b, y=1-b, z=x^2-y^2+s$ as basis labels. This samples two locations
on the manuscript's saddle with unit coefficients and four vertical offsets
at each location. Its residual is $s=z-(x^2-y^2)$. The projection sends both
labels in a fixed residual sector to their respective $s=0$ locations.
The quantum implementation coherently preserves the $b$ degree of freedom
within each sector and discards the sector label. Equivalently, recover
directly to the logical register using
$K_s=\sum_b |b\rangle\langle b|V^\dagger E_s^\dagger$.
Then $V^\dagger V=I_2$, $\sum_s K_s^\dagger K_s=I_8$, and
$K_r E_s V=\delta_{rs}I_2$. Encoding and recovery are CPTP.
For any input matrix $A$, recovery after noise returns
$\sum_s p_s A=A$, including when the channel acts on one half of an
entangled state. Recovery receives only the noisy register.

The first test verifies all four logical matrix units for each of the four
errors. The equivalence test compares all 64 physical matrix units against
both conventional repetition recovery and a flat surface with the same
syndrome assignments. The flat control therefore removes curvature without
changing the encoded channel, recovery, or their physical operators.

## Fixed benchmark

For (p=(1/2,1/8,1/8,1/4)) in the error order above, score the overlap of
the decoded joint state with the original logical–reference Bell state.

| Recovery or control | Bell entanglement fidelity |
|---|---:|
| Coherent saddle-coordinate recovery | 1 |
| Conventional repetition recovery | 1 |
| Flat-surface recovery | 1 |
| Uncoded qubit with the low-wire flip marginal | 7/8 |
| Code-space projection with reset to logical zero on leakage | 5/8 |
| Full coordinate measurement followed by projection | 1/2 |
| Deterministic low- and middle-wire double flip, saddle recovery | 0 |
| Deterministic low-wire phase flip, saddle recovery | 0 |

The uncoded baseline uses one wire and quantifies the cost of its marginal
noise. The conventional and flat controls use the same register and channel
as the saddle model. The projection control preserves coherence only in the
zero-residual sector and includes all failed projections in its score. The
full-measurement control distinguishes the two logical locations and
dephases the qubit.

## Scope

The manuscript's validation in
`SEFI-Manuscripts/photonic-qec-full/photonic-qec-full.tex` adds
\(\epsilon(0,0,\cos t)\) to a classical trajectory and applies its
vertical retraction. The finite model borrows that residual formula.
The Hilbert space, repetition isometry and physical X operators are
explicit new model assumptions. The geometric labels encode the repetition
syndrome by construction. The legacy Stack's bit-list codec and recovery
that accepts transmitted bits are independent of this experiment.

A claim of distinct geometric recovery requires a source-derived physical
Hilbert space, an encoding, and a noise-to-observable map that exposes a
syndrome without exposing logical amplitudes. The resulting channel must be
compared with the matched conventional decoder. This experiment's flat
control and exact channel equivalence close that claim for the present model.
The result applies to finite bit-flip noise. A physical link to continuous
photonic displacement and the foundational single-field dynamics remains open.
