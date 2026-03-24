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
# Simulated Final Damage Values
# -----------------------------
damage_pid = 1.00      # Normalized baseline
damage_mpc = 0.82
damage_proposed = 0.63

methods = ["PID", "Standard MPC", "Proposed Damage-Aware MPC"]
damage_values = [damage_pid, damage_mpc, damage_proposed]

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))

bars = plt.bar(methods, damage_values)

plt.ylabel("Normalized Cumulative Damage")
plt.title("Comparative Fatigue Damage Reduction")

plt.ylim(0, 1.1)
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Annotate values
for i, v in enumerate(damage_values):
    plt.text(i, v + 0.03, f"{v:.2f}", ha='center')

plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig8_damage_reduction_bar.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 8 generated successfully at:")
print(save_path)
