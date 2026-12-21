"""Unit tests for WindFieldEstimator."""

import os
import sys
import unittest
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uav_wind import WindFieldEstimator


class TestWindEstimator(unittest.TestCase):
    def test_wind_triangle_and_spatial_prediction(self) -> None:
        est = WindFieldEstimator(alpha=0.35, length_scale=3.0)
        w_true = np.array([2.5, -1.2, 0.3])
        for k in range(30):
            p = np.array([0.2 * k, 0.1 * k, 2.0])
            v_g = np.array([3.0, 1.0, 0.0])
            v_a = v_g - w_true
            w_hat = est.update(p, v_g, v_a)
        self.assertLess(float(np.linalg.norm(w_hat - w_true)), 0.05)
        pred = est.predict_at(np.array([5.0, 2.5, 2.0]))
        self.assertLess(float(np.linalg.norm(pred - w_true)), 0.05)


if __name__ == "__main__":
    unittest.main()
