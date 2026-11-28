"""Gaussian pilot instrument for the dual-rail optical model."""
from dataclasses import dataclass, replace
import argparse
import json
import math

from quantum.photonic_rails import OpticalSetup, evaluate


@dataclass(frozen=True)
class Pilot:
    noise_ps: float
    rail_offset_ps: float = 0.0
    added_loss: float = 0.0

    def __post_init__(self):
        if not math.isfinite(self.noise_ps) or self.noise_ps <= 0:
            raise ValueError("pilot noise must be finite and positive")
        if not math.isfinite(self.rail_offset_ps):
            raise ValueError("rail offset must be finite")
        if not 0 <= self.added_loss <= 1:
            raise ValueError("added loss must be between zero and one")

    def log_amplitude(self, reading_ps, drift_ps, rail):
        """Log of the positive diagonal Kraus amplitude density."""
        center = drift_ps + (rail - 0.5) * self.rail_offset_ps
        standardized = (reading_ps - center) / self.noise_ps
        return -0.25 * (math.log(2 * math.pi) + standardized**2) - (
            0.5 * math.log(self.noise_ps)
        )


def compare(setup, pilot, decoder):
    """Compare unconditional Bell overlap with and without feed-forward."""
    if setup.mixing_deg:
        raise ValueError("the pilot model requires zero rail mixing")
    drift = setup.timing_jitter_ps
    record_sd = math.hypot(drift, pilot.noise_ps)
    gain = (drift / record_sd)**2
    residual_sd = drift * (pilot.noise_ps / record_sd)

    # The product of the two Kraus amplitudes is a centered likelihood
    # multiplied by this overlap. The centered likelihood sets the residual.
    offset_ratio = (pilot.rail_offset_ps / pilot.noise_ps) / 2
    log_overlap = -0.5 * offset_ratio * offset_ratio
    timing_corrected = replace(setup, timing_jitter_ps=residual_sd)
    baseline = evaluate(setup, decoder)
    ideal = evaluate(timing_corrected, decoder)
    population_score = ideal["survival"] / 2
    corrected = population_score + math.exp(log_overlap) * (
        ideal["fidelity"] - population_score
    )
    return {
        "gain": gain,
        "residual_jitter_ps": residual_sd,
        "pilot_coherence_factor": math.exp(log_overlap),
        "rail_guess_probability": (
            1 + math.erf(abs(pilot.rail_offset_ps) / record_sd / (2 * math.sqrt(2)))
        ) / 2,
        "baseline_bell_fidelity": baseline["fidelity"],
        "corrected_bell_fidelity": corrected * (1 - pilot.added_loss),
        "survival": ideal["survival"] * (1 - pilot.added_loss),
        "break_even_added_loss": max(0, 1 - baseline["fidelity"] / corrected)
        if corrected > 0 else 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--noise-ps", type=float, default=10)
    parser.add_argument("--rail-offset-ps", type=float, nargs="+", default=[0, 5, 10, 20])
    parser.add_argument("--added-loss", type=float, default=0)
    parser.add_argument("--drift-ps", type=float, default=10)
    parser.add_argument("--pulse-width-ps", type=float, default=5)
    parser.add_argument("--transmission", type=float, default=0.9)
    parser.add_argument("--phase-jitter-deg", type=float, default=10)
    args = parser.parse_args()
    try:
        setup = OpticalSetup(pulse_width_ps=args.pulse_width_ps,
                             timing_jitter_ps=args.drift_ps,
                             transmission_0=args.transmission,
                             transmission_1=args.transmission,
                             phase_jitter_deg=args.phase_jitter_deg)
        rows = []
        for offset in args.rail_offset_ps:
            pilot = Pilot(args.noise_ps, offset, args.added_loss)
            rows.append({"rail_offset_ps": offset, **{
                decoder: compare(setup, pilot, decoder)
                for decoder in ("saddle", "flat")
            }})
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps({"settings": vars(args), "results": rows}, indent=2))


if __name__ == "__main__":
    main()
