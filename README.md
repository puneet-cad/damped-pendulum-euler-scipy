# Damped Pendulum Simulation: Explicit Euler vs. SciPy `solve_ivp`

A Python simulation comparing the numerical accuracy of the **Explicit Euler method** against SciPy's **`solve_ivp`** solver for modeling the motion of a damped pendulum.

## Overview

The motion of a damped pendulum is governed by a second-order nonlinear ordinary differential equation (ODE), broken down into two coupled first-order equations:

$$\frac{d\theta}{dt} = \omega$$

$$\frac{d\omega}{dt} = -b\omega - \frac{g}{L}\sin(\theta)$$

This script solves the system over a 10-second interval using:
1. **SciPy's `solve_ivp`** as a high-accuracy reference baseline.
2. **A custom Explicit Euler solver** tested across three step sizes (`dt = 0.2`, `0.05`, and `0.01` seconds) to demonstrate how step size affects numerical stability and accuracy.

## Prerequisites

Make sure you have Python 3 installed along with the required libraries:

```bash
pip install numpy scipy matplotlib
```

## Simulation Parameters

| Parameter | Value | Description |
| :--- | :--- | :--- |
| `t0` | `0.0` s | Start time |
| `tf` | `10.0` s | End time |
| `theta0` | `0.5` rad | Initial angle |
| `omega0` | `0.0` rad/s | Initial angular velocity |
| `damping` | `0.2` | Damping coefficient ($b$) |
| `gravity_factor` | `9.81` | Gravitational acceleration ratio ($g/L$) |

## Implementation Details

- **Floating-Point Tolerance (`+ 1e-9`):** In `euler_pendulum`, the loop condition `while t + dt <= tf + 1e-9:` adds a tiny tolerance buffer ($10^{-9}$) to `tf`. Repeatedly adding decimal step sizes like `0.01` in binary floating-point arithmetic can cause accumulated rounding errors (e.g., `10.000000000000016`), which would otherwise terminate the loop one step early before reaching $t = 10.0\text{ s}$.
- **Modular Entry Point (`if __name__ == "__main__":`):** Wrapping the simulation execution and Matplotlib plotting logic inside this guard ensures the script only runs when executed directly. Other Python scripts can safely import `pendulum_ode` or `euler_pendulum` for reuse without triggering simulations or blocking plot windows.
- **Smooth Reference Sampling (`t_eval`):** The `solve_ivp` baseline evaluates 500 evenly spaced points via `np.linspace(t0, tf, 500)`, ensuring a smooth continuous curve for visual comparison against coarser Euler step sizes.

## Usage

Run the script from your terminal:

```bash
python pendulum.py
```

## Output

Running the script generates two outputs:

1. **Console Log:** Prints the total number of evaluated points and the final angle ($\theta$) at $t = 10.0\text{ s}$ for each Euler step size.
2. **Comparison Plot (`pendulum_comparison.png`):** Saves a 150 DPI graph plotting angle ($\theta$) vs. time ($t$) for the reference solution and all three Euler approximations.

![Damped Pendulum: Euler vs solve_ivp](pendulum_comparison.png)

