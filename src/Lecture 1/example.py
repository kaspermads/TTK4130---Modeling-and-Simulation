import numpy as np
import matplotlib.pyplot as plt

class Parameters:
    def __init__(self, radius, gravity):

        self.r = radius
        self.g = gravity


def f(theta, omega, params: Parameters):
    return omega, -params.g * np.cos(theta) / params.r - 0.5 * omega

def MidPointMethod(
        theta_current,
        omega_current,
        params:Parameters,
        dt):
    
    K1_theta, K1_omega = f(theta_current, omega_current, params)

    # Approximate midpoint values
    theta_midpoint = theta_current + 0.5 * dt * K1_theta
    omega_midpoint = omega_current + 0.5 * dt * K1_omega

    K2_theta, K2_omega = f(theta_midpoint, omega_midpoint, params)

    theta_next = theta_current + dt * K2_theta
    omega_next = omega_current + dt * K2_omega

    return theta_next, omega_next


# Initial conditions
time = 0
sim_time = 15
theta_0 = 1
omega_0 = 1
dt = 0.01

time_vals = [time]
theta_vals = [theta_0]
omega_vals = [omega_0]

parameters = Parameters(radius=2, gravity=9.81)


theta = theta_0
omega = omega_0

while time < sim_time:
    theta, omega = MidPointMethod(theta, omega, parameters, dt)

    time += dt
    time_vals.append(time) # type: ignore
    theta_vals.append(theta)
    omega_vals.append(omega)


plt.plot(time_vals, theta_vals, label = "Theta")
plt.plot(time_vals, omega_vals, label = "Omega")
plt.legend()
plt.grid(True)
plt.show()