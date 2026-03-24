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
# Performance Metrics
# Higher is better (normalized)
# -----------------------------
categories = [
    "Efficiency",
    "Low Fatigue Damage",
    "Low NOx Emission",
    "Control Smoothness"
]

# Normalized performance scores
pid =        [0.65, 0.40, 0.50, 0.45]
mpc =        [0.75, 0.60, 0.65, 0.70]
proposed =   [0.90, 0.85, 0.88, 0.92]

# -----------------------------
# Radar Setup
# -----------------------------
num_vars = len(categories)
angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()

pid += pid[:1]
mpc += mpc[:1]
proposed += proposed[:1]
angles += angles[:1]

# -----------------------------
# Plot
# -----------------------------
fig, ax = plt.subplots(figsize=(7,7), subplot_kw=dict(polar=True))

ax.plot(angles, pid, linewidth=2, label="PID")
ax.fill(angles, pid, alpha=0.1)

ax.plot(angles, mpc, linewidth=2, label="Standard MPC")
ax.fill(angles, mpc, alpha=0.1)

ax.plot(angles, proposed, linewidth=2, label="Proposed Damage-Aware MPC")
ax.fill(angles, proposed, alpha=0.2)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories)

ax.set_yticklabels([])
ax.set_title("Integrated Performance Comparison")

plt.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig10_integrated_performance_radar.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Final essential graph generated at:")
print(save_path)
