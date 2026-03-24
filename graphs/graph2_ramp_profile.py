import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import os

# Get absolute project root (D:\SREO_Project)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")

os.makedirs(FIG_DIR, exist_ok=True)

# Create renewable ramp profile
t = np.arange(0, 500)

load = np.ones_like(t, dtype=float) * 50

# Simulated solar drop event
load[150:250] -= 20
load[250:350] += 15

plt.figure(figsize=(8,5))
plt.plot(t, load)
plt.xlabel("Time")
plt.ylabel("Load (MW)")
plt.title("Renewable-Driven Ramp Profile")
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig2_ramp_profile.png")
plt.savefig(save_path, dpi=300)
plt.close()

print("Figure saved at:")
print(save_path)
