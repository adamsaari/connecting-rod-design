import numpy as np
import matplotlib.pyplot as plt

r = 20.7 / 1000    # crank radius, m
L = 94.0 / 1000    # rod length, m
rpm = 10000
omega = rpm * 2 * np.pi / 60    # crank speed, rad/s

def piston_position(theta_deg):
    theta = np.radians(theta_deg)
    x = r + L - r * np.cos(theta) - np.sqrt(L**2 - r**2 * np.sin(theta)**2)
    return x

def piston_acceleration(theta_deg):
    theta = np.radians(theta_deg)
    a = r * omega**2 * (np.cos(theta) + (r / L) * np.cos(2 * theta))
    return a

for angle in [0, 90, 180]:
    print(angle, piston_position(angle) * 1000, piston_acceleration(angle))

angles = np.linspace(0, 360, 361)
fig, (top, bottom) = plt.subplots(2, 1, sharex=True)
top.plot(angles, piston_position(angles) * 1000)
top.set_ylabel("Position (mm)")
bottom.plot(angles, piston_acceleration(angles))
bottom.set_ylabel("Acceleration (m/s²)")
bottom.set_xlabel("Crank angle (deg)")
plt.show()