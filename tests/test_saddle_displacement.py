"""Channel, phase and entanglement checks for coherent vertical recovery."""

import math
import unittest

from quantum.saddle_displacement import (
    BELL, HEIGHT_BINS, decode, encode, gaussian_entanglement_fidelity, report, translate,
)


class SaddleDisplacementTest(unittest.TestCase):
    def test_all_matrix_units_under_every_shift(self):
        for shift in range(HEIGHT_BINS):
            for row in range(2):
                for column in range(2):
                    with self.subTest(shift=shift, row=row, column=column):
                        unit = {(row, column): 1}
                        self.assertEqual(decode(translate(encode(unit), shift)), unit)

    def test_bell_state_and_flat_ablation(self):
        for shift in range(HEIGHT_BINS):
            with self.subTest(shift=shift):
                noisy = translate(encode(BELL, reference=True), shift, reference=True)
                self.assertEqual(decode(noisy, reference=True), BELL)
                self.assertEqual(decode(noisy, reference=True, flat=True),
                                 {key: BELL[key] for key in ((0, 0), (3, 3))})
                flat = encode(BELL, reference=True, flat=True)
                self.assertEqual(decode(translate(flat, shift, reference=True),
                                        reference=True, flat=True), BELL)
        self.assertEqual(report()["cyclic_bell_fidelity"],
                         {"saddle_decoder": "1", "flat_decoder": "1/2"})

    def test_gaussian_overlap_against_numerical_integral(self):
        sigma = 0.5
        spacing = 0.002
        for difference in (0, 0.2, 2):
            def packet(height):
                return (2 * math.pi * sigma**2)**(-0.25) * math.exp(
                    -height**2 / (4 * sigma**2)
                )

            overlap = spacing * sum(
                packet(index * spacing) * packet(index * spacing - difference)
                for index in range(-4000, 4001)
            )
            self.assertAlmostEqual(gaussian_entanglement_fidelity(sigma, difference),
                                   (1 + overlap) / 2, places=12)


if __name__ == "__main__":
    unittest.main()
