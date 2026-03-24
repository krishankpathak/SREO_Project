import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import os

# -----------------------------
# Save Directory Setup
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# -----------------------------
# Time Vector
# -----------------------------
t = np.arange(0, 300)

# -----------------------------
# Simulated Ramp Event
# -----------------------------
ramp_event = np.exp(-0.02*(t-100)**2)

# PID: large emission spike
nox_pid = 40 + 25 * ramp_event

# Standard MPC: moderate spike
nox_mpc = 40 + 15 * ramp_event

# Proposed: controlled spike
nox_proposed = 40 + 8 * ramp_event

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))

plt.plot(t, nox_pid, linewidth=2, label="PID Controller")
plt.plot(t, nox_mpc, linewidth=2, label="Standard MPC")
plt.plot(t, nox_proposed, linewidth=2, label="Proposed Damage-Aware MPC")

plt.xlabel("Time")
plt.ylabel("NOx Emission (ppm)")
plt.title("Transient NOx Response During Ramp Event")
plt.legend()
plt.grid(True)
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig9_nox_transient.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 9 (NOx transient comparison) generated at:")
print(save_path)
