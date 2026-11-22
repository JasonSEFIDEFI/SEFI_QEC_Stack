"""Verify exact saturation and orientation mismatch in the Gaussian model."""

import unittest

from quantum.saddle_gaussian import mean_bell_fidelity, residual_variances


class SaddleGaussianTest(unittest.TestCase):
    def test_alignment_matches_full_decoder(self):
        self.assertEqual(residual_variances((3, -1)),
                         {"uncorrected": 160, "saddle": 80, "unrestricted": 80})

    def test_misalignment_leaves_excess_variance(self):
        self.assertEqual(residual_variances((3, 1)),
                         {"uncorrected": 520, "saddle": 440, "unrestricted": 260})
        self.assertEqual(mean_bell_fidelity(0, 5), 1)
        self.assertLess(mean_bell_fidelity(440, 5), mean_bell_fidelity(260, 5))
