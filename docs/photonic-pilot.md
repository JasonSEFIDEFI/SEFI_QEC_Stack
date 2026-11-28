# Differential timing pilot and rail leakage

Run from the Stack root:

```sh
python3 -B -m quantum.photonic_pilot
python3 -B -m quantum.photonic_pilot --noise-ps 10 --rail-offset-ps 0 5 10 20
```

This extends the dual-rail arrival-time model with a continuous Gaussian
measurement instrument before delay feed-forward. For fixed differential drift
`D`, pilot outcome `y` has a normal density on rail `b` with mean
`D+(b-1/2)L` and standard deviation `N`. The positive diagonal Kraus
operator has entries equal to the square roots of the two densities. The
integral of the Kraus effect equals the identity. `L` is the difference
between the two mean readings for the same drift. It measures how strongly
the readout depends on the payload rail.

For centered Gaussian drift of RMS width `S`, the controller compensates
`g y`, where `g = S² / (S² + N²)`. The product of the two Kraus amplitudes
is the centered readout density times `exp(−L² / (8N²))`. The centered
density leaves RMS timing error `SN / sqrt(S² + N²)`. Thus the integrated
logical channel combines the Gaussian timing overlap with measurement-induced
dephasing. Rail populations are retained apart from optical loss. The same
pilot and loss model are used in the flat and saddle channels.

The CLI reports unconditional Bell fidelity, including vacuum, and the loss
fraction that makes feed-forward break even with the channel using no pilot.
It also reports optimal rail classification success from the marginal pilot
record for equally likely basis inputs. The quadrature test integrates the
Kraus instrument directly and checks normalization on both rails.

A separate probe sensing the same differential drift motivates the
rail-independent case `L=0`. The leakage model represents a residual
coupling between the payload and probe. The computation assumes Gaussian
statistics, no rail mixing, and ideal coherent delays with sufficient
range. Bench use would require measuring pilot-to-payload drift correlation,
rail-conditioned record distributions, and loss and latency from the
feed-forward stage.
