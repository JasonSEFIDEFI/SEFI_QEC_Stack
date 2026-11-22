"""Exact noisy-pilot variance comparison for two equal-length saddle layouts."""

from fractions import Fraction
import json
import math


def _dot(first, second):
    return sum(a*b for a, b in zip(first, second, strict=True))


def residual_variances(separation):
    """Use A=[[5,3],[3,5]] with independent unit-variance drift and pilot noise."""
    sx, sy = separation
    response = (5*sx + 3*sy, 3*sx + 5*sy)
    saddle = (sx, -sy)
    uncorrected = _dot(response, response)
    gain = Fraction(_dot(response, saddle), 2 * _dot(saddle, saddle))
    return {
        "uncorrected": Fraction(uncorrected),
        "saddle": uncorrected - gain * _dot(response, saddle),
        "unrestricted": Fraction(uncorrected, 2),
    }


def mean_bell_fidelity(variance, sigma):
    """Average the Gaussian height-packet overlap over zero-mean Gaussian error."""
    return (1 + 1 / math.sqrt(1 + variance / (4 * sigma**2))) / 2


def report():
    sigma = 5
    return {
        name: {
            method: {"residual_variance": str(variance),
                     "mean_bell_fidelity": mean_bell_fidelity(variance, sigma)}
            for method, variance in residual_variances(separation).items()
        }
        for name, separation in (("aligned_(3,-1)", (3, -1)), ("misaligned_(3,1)", (3, 1)))
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
