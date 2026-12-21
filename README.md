# UAV Spatial Wind Field Estimation & Mapping

A pure-Python (**NumPy + Matplotlib**) framework for online **3D wind vector estimation** (using the airspeed/ground-speed wind triangle) and **Gaussian-kernel spatial wind field mapping** for UAVs.

---

## 1. Module & I/O Specification

| Module | File | Method / Formulation | Inputs (`in`) | Outputs (`out`) |
| :--- | :--- | :--- | :--- | :--- |
| **Wind Estimator** | `uav_wind/estimator.py` | Wind triangle $w = v_g - v_a$ + RLS smoothing | Ground vel $v_g$, airspeed $v_a$ | Wind estimate $\hat{w} \in \mathbb{R}^3$ |
| **Spatial Wind Map** | `uav_wind/estimator.py` | Gaussian RBF kernel interpolation | Sample $(p_i, \hat{w}_i)$, query $p$ | Predicted wind $\hat{w}(p)$ |
| **Demo Script** | `scripts/run_wind_map.py` | Survey flight over 3D shear wind field | — | Wind vector quiver & error plot |
| **Unit Tests** | `tests/test_wind.py` | Wind triangle & spatial interpolation check | — | `unittest` pass/fail |

---

## 2. Run & Test Commands

```bash
pip install -r requirements.txt
python scripts/run_wind_map.py
python -m unittest discover -s tests -v
```

## License
MIT License — **Sailaja Kolluru** ([@sailajasyam](https://github.com/sailajasyam)).
