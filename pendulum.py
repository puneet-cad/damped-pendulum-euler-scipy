import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


# Calculates how fast angle (theta) and speed (omega) change at time t
def pendulum_ode(t, state):
  theta, omega = state
  damping = 0.2
  gravity_factor = 9.81
  dtheta_dt = omega
  domega_dt = -damping * omega - gravity_factor * np.sin(theta)
  return [dtheta_dt, domega_dt]


# Steps forward in time by dt using the explicit Euler method
def euler_pendulum(t0, tf, dt, theta0=0.5, omega0=0.0):
  t_list = [t0]
  theta_list = [theta0]
  omega_list = [omega0]

  t = t0
  theta = theta0
  omega = omega0

  # Keep taking steps of size dt until reaching the final time tf
  while t + dt <= tf + 1e-9:
    dtheta_dt, domega_dt = pendulum_ode(t, [theta, omega])
    theta = theta + dt * dtheta_dt
    omega = omega + dt * domega_dt
    t = t + dt

    t_list.append(t)
    theta_list.append(theta)
    omega_list.append(omega)

  return np.array(t_list), np.array(theta_list), np.array(omega_list)


if __name__ == "__main__":
  t0 = 0.0
  tf = 10.0
  y0 = [0.5, 0.0]  # Start at 0.5 rad angle and 0.0 rad/s speed

  # Accurate reference solution using SciPy's built-in ODE solver
  eval_times = np.linspace(t0, tf, 500)
  sol = solve_ivp(pendulum_ode, (t0, tf), y0, t_eval=eval_times)
  plt.plot(sol.t, sol.y[0], label="solve_ivp (reference)")

  # Run Euler for three step sizes and plot each one on the same graph
  for dt in [0.2, 0.05, 0.01]:
    t_eu, th_eu, _ = euler_pendulum(t0, tf, dt, theta0=y0[0], omega0=y0[1])
    print(f"dt={dt} -> points={len(t_eu)}, last_angle={th_eu[-1]:.4f}")
    plt.plot(t_eu, th_eu, "--", label=f"Euler dt={dt}")

  # Label axes, add legend, save PNG image, and display plot
  plt.xlabel("Time (s)")
  plt.ylabel("Angle theta (rad)")
  plt.title("Damped Pendulum: Euler vs solve_ivp")
  plt.legend()
  plt.savefig("pendulum_comparison.png", dpi=150)
  plt.show()