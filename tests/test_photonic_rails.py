"""Optical channel limits and preservation checks."""

from itertools import product
import math
import unittest

from quantum.photonic_rails import DECODERS, OpticalSetup, apply_point_channel, report
from quantum.saddle_displacement import gaussian_entanglement_fidelity


class PhotonicRailsTest(unittest.TestCase):
    def test_passive_delays_recover_shared_drift(self):
        for shift in (-17, 0, 35):
            controls = report(OpticalSetup(common_delay_ps=shift))
            self.assertEqual(controls["saddle"]["encoder_ps"], (0, 10))
            self.assertEqual(controls["saddle"]["decoder_ps"], (10, 0))
            self.assertEqual(controls["saddle"]["arrival_ps"], [10 + shift] * 2)
            self.assertEqual(controls["saddle"]["fidelity"], 1)
            self.assertEqual(controls["flat"]["fidelity"], 1)
            self.assertAlmostEqual(controls["bypass"]["fidelity"],
                                   gaussian_entanglement_fidelity(5, 10))

    def test_ideal_recovery_preserves_matrix_units(self):
        setup = OpticalSetup()
        for i, l in product(range(2), repeat=2):
            unit = tuple(tuple(int(i == j and l == k) for k in range(2))
                         for j in range(2))
            expected = (unit[0] + (0,), unit[1] + (0,), (0, 0, 0))
            self.assertEqual(apply_point_channel(unit, setup), expected)

    def test_phase_loss_rail_swap_and_differential_delay(self):
        for setup, fidelity, survival in (
            (OpticalSetup(phase_deg=180), 0, 1),
            (OpticalSetup(transmission_0=0, transmission_1=0), 0, 0),
            (OpticalSetup(transmission_0=1, transmission_1=0), 0.25, 0.5),
            (OpticalSetup(mixing_deg=90), 0, 1),
            (OpticalSetup(differential_delay_ps=7), gaussian_entanglement_fidelity(5, 7), 1),
        ):
            with self.subTest(setup=setup):
                result = report(setup)["saddle"]
                self.assertAlmostEqual(result["fidelity"], fidelity)
                self.assertAlmostEqual(result["survival"], survival)
                if not survival:
                    self.assertIsNone(result["conditional_fidelity"])

    def test_mixed_channel_preserves_trace_on_all_matrix_units(self):
        setup = OpticalSetup(transmission_0=0.8, transmission_1=0.25,
                             phase_deg=36, phase_jitter_deg=12, mixing_deg=34,
                             differential_delay_ps=5, timing_jitter_ps=3)
        for mode, i, l in product(DECODERS, range(2), range(2)):
            unit = tuple(tuple(int(i == j and l == k) for k in range(2))
                         for j in range(2))
            result = apply_point_channel(unit, setup, mode)
            adjoint_output = apply_point_channel(tuple(zip(*unit)), setup, mode)
            self.assertAlmostEqual(sum(result[j][j] for j in range(3)), int(i == l))
            for j, k in product(range(3), repeat=2):
                self.assertAlmostEqual(result[j][k].conjugate(), adjoint_output[k][j])

    def test_gaussian_jitter_matches_independent_quadrature(self):
        setup = OpticalSetup(differential_delay_ps=7, timing_jitter_ps=3,
                             phase_jitter_deg=25, phase_deg=40)
        step = 0.01
        width = setup.timing_jitter_ps
        overlap = 0
        for index in range(-3000, 3001):
            t = index * step
            density = math.exp(-(t/width)**2 / 2) / (math.sqrt(2 * math.pi) * width)
            overlap += density * step * math.exp(-(t + 7)**2 / (8 * 5**2))
        expected = (1 + overlap * math.cos(math.radians(40))
                    * math.exp(-math.radians(25)**2 / 2)) / 2
        self.assertAlmostEqual(report(setup)["saddle"]["fidelity"], expected, places=12)
