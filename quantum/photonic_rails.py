"""Single-photon dual-rail channel with Gaussian temporal modes and vacuum loss."""

from dataclasses import dataclass, fields
import cmath
import math

from quantum.saddle_displacement import surface_height

DECODERS = ("saddle", "bypass", "flat")


@dataclass(frozen=True)
class OpticalSetup:
    pulse_width_ps: float = 5
    saddle_delay_ps: float = 5
    common_delay_ps: float = 15
    differential_delay_ps: float = 0
    timing_jitter_ps: float = 0
    phase_deg: float = 0
    phase_jitter_deg: float = 0
    transmission_0: float = 1
    transmission_1: float = 1
    mixing_deg: float = 0

    def __post_init__(self):
        for field in fields(self):
            value = getattr(self, field.name)
            if type(value) not in (int, float) or not math.isfinite(value) or abs(value) > 10000:
                raise ValueError(f"{field.name} must be a finite number within ±10000")
        if self.pulse_width_ps < 0.01:
            raise ValueError("pulse_width_ps must be at least 0.01")
        for name in ("saddle_delay_ps", "timing_jitter_ps", "phase_jitter_deg"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be nonnegative")
        if any(not 0 <= value <= 1 for value in self.transmission):
            raise ValueError("transmissions must be between zero and one")

    @property
    def transmission(self):
        return self.transmission_0, self.transmission_1


def delays(setup, decoder):
    """Return physical encoder and decoder delays on each optical rail."""
    if decoder not in DECODERS:
        raise ValueError(f"unknown decoder {decoder}")
    if decoder == "flat":
        return (setup.saddle_delay_ps,) * 2, (setup.saddle_delay_ps,) * 2
    heights = tuple(surface_height(bit) for bit in range(2))
    encoder = tuple(setup.saddle_delay_ps * (1 + height) for height in heights)
    decoder_delay = tuple(setup.saddle_delay_ps * (1 - height) for height in heights)
    return encoder, decoder_delay if decoder == "saddle" else (0, 0)


def apply_point_channel(matrix, setup, decoder="saddle"):
    """Apply the loss-completed point channel to a 2×2 input matrix.

    Output indices 0 and 1 are the rails, and index 2 is vacuum. Gaussian
    jitter is averaged analytically. Input and output matrices are row-major.
    """
    encoder, recovery = delays(setup, decoder)
    angle = math.radians(setup.mixing_deg)
    c, s = math.cos(angle), math.sin(angle)
    mixing = ((c, -s), (s, c))
    phase = cmath.exp(1j * math.radians(setup.phase_deg))
    amplitudes = tuple(tuple(mixing[j][i] * math.sqrt(setup.transmission[i])
                             * (phase if i == 1 else 1) for i in range(2))
                       for j in range(2))
    centers = tuple(tuple(encoder[i] + setup.common_delay_ps
                          + i * setup.differential_delay_ps + recovery[j]
                          for i in range(2)) for j in range(2))

    def coherence(j, k, i, l):
        difference = centers[j][i] - centers[k][l]
        timing_variance = setup.timing_jitter_ps**2 if i != l else 0
        width = 4 * setup.pulse_width_ps**2
        envelope = math.sqrt(width / (width + timing_variance))
        envelope *= math.exp(-difference**2 / (2 * (width + timing_variance)))
        if i != l:
            envelope *= math.exp(-math.radians(setup.phase_jitter_deg)**2 / 2)
        return amplitudes[j][i] * amplitudes[k][l].conjugate() * envelope

    rails = [tuple(sum(matrix[i][l] * coherence(j, k, i, l)
                       for i in range(2) for l in range(2)) for k in range(2)) + (0,)
             for j in range(2)]
    vacuum = sum(matrix[i][i] * (1 - setup.transmission[i]) for i in range(2))
    return rails[0], rails[1], (0, 0, vacuum)


def evaluate(setup, decoder):
    """Report initial-Bell overlap and throughput including discarded vacuum."""
    encoder, recovery = delays(setup, decoder)
    bell = 0j
    for i in range(2):
        for j in range(2):
            unit = tuple(tuple(int(row == i and col == j) for col in range(2))
                         for row in range(2))
            bell += apply_point_channel(unit, setup, decoder)[i][j] / 4
    survival = sum(setup.transmission) / 2
    return {
        "fidelity": bell.real,
        "survival": survival,
        "conditional_fidelity": bell.real / survival if survival else None,
        "arrival_ps": [encoder[i] + setup.common_delay_ps
                       + i * setup.differential_delay_ps + recovery[i] for i in range(2)],
        "encoder_ps": encoder,
        "decoder_ps": recovery,
    }


def report(setup):
    return {decoder: evaluate(setup, decoder) for decoder in DECODERS}
