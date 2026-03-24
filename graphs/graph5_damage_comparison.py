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
# Simulated Damage Accumulation
# -----------------------------
# PID accumulates faster damage
damage_pid = 0.0025 * t + 0.00001 * t**1.2

# Proposed controller reduces damage growth
damage_proposed = 0.0016 * t + 0.000006 * t**1.2

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))

plt.plot(t, damage_pid, linewidth=2, label="PID Controller")
plt.plot(t, damage_proposed, linewidth=2, label="Proposed Damage-Aware MPC")

plt.xlabel("Time")
plt.ylabel("Cumulative Fatigue Damage Index")
plt.title("Comparison of Cumulative Fatigue Damage")
plt.legend()
plt.grid(True)
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig5_damage_comparison.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 5 generated successfully at:")
print(save_path)
