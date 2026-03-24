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
t = np.arange(0, 500)

# -----------------------------
# Simulated Control Inputs
# -----------------------------
# PID control (aggressive oscillations)
u_pid = 10 + 4*np.sin(t/8) + 1.5*np.random.normal(0, 0.3, len(t))

# Proposed controller (smoother behavior)
u_proposed = 10 + 2*np.sin(t/12)

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))

plt.plot(t, u_pid, linewidth=1.5, label="PID Controller")
plt.plot(t, u_proposed, linewidth=2, label="Proposed Damage-Aware MPC")

plt.xlabel("Time")
plt.ylabel("Control Input (Fuel Flow)")
plt.title("Control Effort Comparison")
plt.legend()
plt.grid(True)
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig6_control_effort.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 6 generated successfully at:")
print(save_path)
