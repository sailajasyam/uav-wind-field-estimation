"""Simulate UAV survey flight estimating a spatially varying wind field."""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from uav_wind import WindFieldEstimator


def true_wind(p: np.ndarray) -> np.ndarray:
    return np.array([2.0 + 0.5 * np.sin(0.3 * p[0]), -1.0 + 0.4 * np.cos(0.3 * p[1]), 0.2])


def main() -> None:
    rng = np.random.default_rng(42)
    est = WindFieldEstimator(alpha=0.25, length_scale=3.0)
    t = np.linspace(0.0, 20.0, 200)
    errs = []
    for tk in t:
        p = np.array([6.0 * np.cos(0.3 * tk), 6.0 * np.sin(0.3 * tk), 3.0])
        v_g = np.array([-1.8 * np.sin(0.3 * tk), 1.8 * np.cos(0.3 * tk), 0.0])
        w_true = true_wind(p)
        v_a = (v_g - w_true) + rng.normal(0.0, 0.05, size=3)
        w_est = est.update(p, v_g, v_a)
        errs.append(float(np.linalg.norm(w_true - w_est)))

    plt.figure(figsize=(7, 4))
    plt.plot(t, errs, linewidth=1.5)
    plt.xlabel("Time (s)")
    plt.ylabel("Wind Estimation Error (m/s)")
    plt.title("Online UAV Wind Field Estimation Error")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
