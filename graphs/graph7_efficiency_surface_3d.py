import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import os

# -----------------------------
# Save Directory Setup
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# -----------------------------
# Generate Simulation Grid
# -----------------------------
ramp = np.linspace(0, 10, 50)
damage = np.linspace(0, 1, 50)

R, D = np.meshgrid(ramp, damage)

# -----------------------------
# Efficiency Model (Simulated)
# -----------------------------
# Base efficiency 90%
# Reduced by ramp stress and accumulated damage
efficiency = 0.90 - 0.015*R - 0.08*D

# -----------------------------
# Plot 3D Surface
# -----------------------------
fig = plt.figure(figsize=(9,6))
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(R, D, efficiency,
                       cmap='viridis',
                       edgecolor='none')

ax.set_xlabel("Ramp Rate")
ax.set_ylabel("Damage Index")
ax.set_zlabel("Boiler Efficiency")

ax.set_title("3D Efficiency Degradation Surface")

fig.colorbar(surf, shrink=0.5, aspect=10)

plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig7_efficiency_3d_surface.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 7 (3D Surface) generated successfully at:")
print(save_path)
