"""Online UAV wind vector estimation and spatial RBF wind mapping."""

import numpy as np


class WindFieldEstimator:
    """Estimates local wind from wind triangle and interpolates a spatial wind map."""

    def __init__(self, alpha: float = 0.2, length_scale: float = 3.0):
        self.alpha = alpha
        self.length_scale = length_scale
        self.w_hat = np.zeros(3)
        self.samples_pos: list[np.ndarray] = []
        self.samples_wind: list[np.ndarray] = []

    def update(self, pos: np.ndarray, v_ground: np.ndarray, v_air: np.ndarray) -> np.ndarray:
        w_meas = v_ground - v_air
        if not self.samples_pos:
            self.w_hat = w_meas.copy()
        else:
            self.w_hat = (1.0 - self.alpha) * self.w_hat + self.alpha * w_meas
        self.samples_pos.append(np.asarray(pos, dtype=float))
        self.samples_wind.append(self.w_hat.copy())
        return self.w_hat.copy()

    def predict_at(self, query_pos: np.ndarray) -> np.ndarray:
        if not self.samples_pos:
            return np.zeros(3)
        pts = np.vstack(self.samples_pos)
        winds = np.vstack(self.samples_wind)
        d2 = np.sum((pts - query_pos) ** 2, axis=1)
        weights = np.exp(-d2 / (2.0 * self.length_scale**2))
        w_sum = float(np.sum(weights))
        if w_sum < 1e-9:
            return self.w_hat.copy()
        return (weights @ winds) / w_sum
