import math

from quantum.photonic_pilot import Pilot, compare
from quantum.photonic_rails import OpticalSetup


def test_gaussian_instrument_against_quadrature():
    pilot = Pilot(2, 3)
    setup = OpticalSetup(pulse_width_ps=1.5, timing_jitter_ps=3)
    result = compare(setup, pilot, "saddle")
    # Integrate the off-diagonal Kraus product over the drift and record,
    # including the temporal overlap after applying the recorded correction.
    step = 0.25
    overlap = 0.0
    normalization = [0.0, 0.0]
    for drift_index in range(-90, 91):
        drift = drift_index * step
        density = math.exp(-0.5 * (drift / 3)**2) / (3 * math.sqrt(2 * math.pi))
        for reading_index in range(-120, 121):
            reading = reading_index * step
            amplitudes = [pilot.log_amplitude(reading, drift, rail) for rail in (0, 1)]
            error = drift - result["gain"] * reading
            overlap += density * step**2 * math.exp(
                sum(amplitudes) - error**2 / (8 * setup.pulse_width_ps**2)
            )
            for rail, amplitude in enumerate(amplitudes):
                normalization[rail] += density * step**2 * math.exp(2 * amplitude)
    assert all(math.isclose(total, 1, abs_tol=1e-10) for total in normalization)
    assert math.isclose(result["corrected_bell_fidelity"], (1 + overlap) / 2)


def test_matched_control_and_leakage_break_even():
    setup = OpticalSetup(timing_jitter_ps=10)
    independent = compare(setup, Pilot(10), "saddle")
    assert independent == compare(setup, Pilot(10), "flat")
    assert independent["rail_guess_probability"] == 0.5
    assert independent["corrected_bell_fidelity"] > independent["baseline_bell_fidelity"]
    budget = independent["break_even_added_loss"]
    at_threshold = compare(setup, Pilot(10, added_loss=budget), "saddle")
    assert math.isclose(at_threshold["corrected_bell_fidelity"],
                        at_threshold["baseline_bell_fidelity"])
    leaking = compare(setup, Pilot(10, 20), "saddle")
    assert leaking["rail_guess_probability"] > 0.5
    assert leaking["corrected_bell_fidelity"] < leaking["baseline_bell_fidelity"]
