import numpy as np
import matplotlib.pyplot as plt

# Engine
r = 20.7 / 1000       # crank radius, m
L = 94.0 / 1000       # rod length, m
bore = 39.0 / 1000    # m
CR = 10.0             # compression ratio
rpm = 10000
omega = rpm * 2 * np.pi / 60    # crank speed, rad/s

# Cylinder
area = np.pi * bore**2 / 4             # piston area, m^2
V_clear = area * 2 * r / (CR - 1)      # volume left at the top, m^3
V_max = V_clear + area * 2 * r         # volume at the bottom, m^3

# Pressure
p_atm = 0.1           # MPa, about 1 bar
p_peak = 5.0          # MPa above atmospheric, 50 bar
peak_angle = 370      # deg, 10 past the top
n = 1.3               # how fast pressure changes with volume

def piston_position(theta_deg):
    theta = np.radians(theta_deg)
    x = r + L - r * np.cos(theta) - np.sqrt(L**2 - r**2 * np.sin(theta)**2)
    return x

def piston_acceleration(theta_deg):
    theta = np.radians(theta_deg)
    a = r * omega**2 * (np.cos(theta) + (r / L) * np.cos(2 * theta))
    return a

def cylinder_volume(theta_deg):
    V = V_clear + area * piston_position(theta_deg)
    return V

def compression_pressure(theta_deg):
    p = p_atm * (V_max / cylinder_volume(theta_deg))**n - p_atm
    return p

def expansion_pressure(theta_deg):
    V = cylinder_volume(theta_deg)
    V_peak = cylinder_volume(peak_angle)
    return (p_peak + p_atm) * (V_peak / V)**n - p_atm

def cylinder_pressure(theta_deg):
    if theta_deg < 180:              # intake
        return 0.0
    elif theta_deg < 360:            # compression
        return compression_pressure(theta_deg)
    elif theta_deg < peak_angle:     # burn: straight line up to the peak
        p_start = compression_pressure(360)
        return p_start + (p_peak - p_start) * (theta_deg - 360) / (peak_angle - 360)
    elif theta_deg < 540:            # power
        return expansion_pressure(theta_deg)
    else:                            # exhaust
        return 0.0

m = 0.060    # piston, pin, rings and clips, kg

def rod_force(theta_deg):
    theta = np.radians(theta_deg)
    phi = np.arcsin(r / L * np.sin(theta))    # rod tilt angle
    p = cylinder_pressure(theta_deg) * 1e6    # MPa to Pa
    a = piston_acceleration(theta_deg)
    F = (p * area - m * a) / np.cos(phi)
    return F

def forces_over_cycle():
    return np.array([rod_force(angle) for angle in angles]) / 1000    # kN

angles = np.arange(0, 721)

# Peak loads for each speed and peak pressure
print("rpm, peak bar, compression kN, tension kN")
for rpm in [1000, 10000]:
    for p_peak in [4.0, 5.0, 7.0]:
        omega = rpm * 2 * np.pi / 60
        F = forces_over_cycle()
        print(rpm, p_peak * 10, round(F.max(), 2), round(-F.min(), 2))

# Curves at 50 bar, saved for MATLAB
p_peak = 5.0
omega = 1000 * 2 * np.pi / 60
F_low = forces_over_cycle()
omega = 10000 * 2 * np.pi / 60
F_high = forces_over_cycle()

np.savetxt("rod_forces.csv", np.column_stack([angles, F_low, F_high]),
           delimiter=",", header="angle_deg,force_1000rpm_kN,force_10000rpm_kN",
           comments="", fmt="%.4f")

plt.plot(angles, F_low, label="1,000 rpm")
plt.plot(angles, F_high, label="10,000 rpm")
plt.axhline(0, color="gray", linewidth=0.8)
plt.xlabel("Crank angle (deg)")
plt.ylabel("Rod force (kN), compression positive")
plt.legend()
plt.show()